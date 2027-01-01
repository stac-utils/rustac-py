"""The power of Rust for the Python STAC ecosystem."""

from collections.abc import AsyncIterator, Sequence
from pathlib import Path
from typing import Any, Literal

import arro3.core
from obstore.store import ObjectStore as ObstoreObjectStore

from rustac.store import ObjectStore

AnyObjectStore = ObjectStore | ObstoreObjectStore

class GeoparquetWriter:
    """A helper class to write geoparquet from batches of items."""

    @staticmethod
    async def open(
        items: list[dict[str, Any]],
        path: str,
        drop_invalid_attributes: bool = True,
        store: AnyObjectStore | None = None,
    ) -> GeoparquetWriter:
        """Creates a new writer for the provided items and the path.

        Args:
            items: The STAC items to write to geoparquet. The schema of these
                items will be used for the output file, and any additional items
                added to the writer need to have the same schema.
            path: The filesystem path to write the stac-geoparquet to.
            drop_invalid_attributes: Whether to drop invalid attributes in the
                items' `properties` (e.g. an additional `id` property). If false,
                raise an error instead.
            store: The object store to use for the geoparquet file. If not
                provided, a local object store will be used.

        Returns:
            A writer, ready for more items.
        """

    def add_collection(self, collection: dict[str, Any]) -> None:
        """Adds a collection to this writer's metadata.

        Will warn and overwrite if there's already a collection with the same id.

        Args:
            collection: The STAC collection.
        """

    async def write(self, items: list[dict[str, Any]]) -> None:
        """Writes more items to the geoparquet.

        Args:
            items: The items to write. They must have the same schema as the
                items used to initialize the writer.
        """

    async def finish(self) -> None:
        """Finishes writing the stac-geoparquet file."""

class RustacError(Exception):
    """The exception raised when an error occurs in the underlying Rust code."""

class ApiClient:
    """A client for searching a STAC API server."""

    def __init__(
        self,
        href: str,
        *,
        headers: dict[str, str] | None = None,
        max_extra_load: float | None = None,
        max_retries_per_request: int | None = None,
        retry_status_codes: list[int] | None = None,
    ) -> None:
        """Creates a new STAC API client.

        Args:
            href: The root href of the STAC API.
            headers: Additional headers to include in every request to the API.
            max_extra_load: The maximum extra load that retries are allowed to
                add to the server, as a fraction of the request rate. See the
                [reqwest docs](https://docs.rs/reqwest/latest/reqwest/retry/struct.Builder.html#method.max_extra_load).
            max_retries_per_request: The maximum number of retries for a single request.
            retry_status_codes: The HTTP status codes that should trigger a retry
                (e.g. `[408, 429, 500, 502, 503, 504]`).
        """

    async def search(
        self,
        *,
        intersects: str | dict[str, Any] | None = None,
        ids: str | list[str] | None = None,
        collections: str | list[str] | None = None,
        max_items: int | None = None,
        limit: int | None = None,
        bbox: list[float] | None = None,
        datetime: str | None = None,
        include: str | list[str] | None = None,
        exclude: str | list[str] | None = None,
        sortby: str | list[str | dict[str, str]] | None = None,
        filter: str | dict[str, Any] | None = None,
        query: dict[str, Any] | None = None,
        fields: str | list[str] | dict[str, Any] | None = None,
        **kwargs: str,
    ) -> list[dict[str, Any]]:
        """Searches the API, returning all matching items as a list.

        Args:
            intersects: Searches items by performing intersection between their
                geometry and provided GeoJSON geometry.
            ids: Array of Item ids to return.
            collections: Array of one or more Collection IDs that each matching
                Item must be in.
            max_items: The maximum number of items to iterate through.
            limit: The page size returned from the server. Use `max_items` to
                actually limit the number of items returned from this method.
            bbox: Requested bounding box.
            datetime: Single date+time, or a range (`/` separator), formatted to
                RFC 3339, section 5.6.  Use double dots .. for open date ranges.

                Partial dates are also supported and will be automatically expanded
                to full RFC 3339 datetime ranges:

                - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
                - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
                - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
                - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
            include: Fields to include in the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            exclude: Fields to exclude from the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            sortby: Fields by which to sort results (use `-field` to sort descending).
            filter: CQL2 filter expression. Strings will be interpreted as
                cql2-text, dictionaries as cql2-json.
            query: Additional filtering based on properties.  It is recommended
                to use filter instead, if possible.
            fields: Fields to include in or exclude from the response,
                per the [fields extension](https://github.com/stac-api-extensions/fields).
                Strings are interpreted as a comma-delimited list (e.g.
                `+properties.datetime,-geometry`); lists as the same
                `+`/`-` prefixed field names (e.g.
                `["properties.datetime", "-geometry"]`); dictionaries as
                `{"include": [...], "exclude": [...]}`.
                Any `include` or `exclude` arguments override the
                corresponding values set here.
            kwargs: Additional parameters to pass in to the search.

        Returns:
            The STAC items.
        """

    def search_sync(
        self,
        *,
        intersects: str | dict[str, Any] | None = None,
        ids: str | list[str] | None = None,
        collections: str | list[str] | None = None,
        max_items: int | None = None,
        limit: int | None = None,
        bbox: list[float] | None = None,
        datetime: str | None = None,
        include: str | list[str] | None = None,
        exclude: str | list[str] | None = None,
        sortby: str | list[str | dict[str, str]] | None = None,
        filter: str | dict[str, Any] | None = None,
        query: dict[str, Any] | None = None,
        fields: str | list[str] | dict[str, Any] | None = None,
        **kwargs: str,
    ) -> list[dict[str, Any]]:
        """Searches the API synchronously, returning all matching items as a list.

        Args:
            intersects: Searches items by performing intersection between their
                geometry and provided GeoJSON geometry.
            ids: Array of Item ids to return.
            collections: Array of one or more Collection IDs that each matching
                Item must be in.
            max_items: The maximum number of items to iterate through.
            limit: The page size returned from the server. Use `max_items` to
                actually limit the number of items returned from this method.
            bbox: Requested bounding box.
            datetime: Single date+time, or a range (`/` separator), formatted to
                RFC 3339, section 5.6.  Use double dots .. for open date ranges.

                Partial dates are also supported and will be automatically expanded
                to full RFC 3339 datetime ranges:

                - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
                - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
                - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
                - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
            include: Fields to include in the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            exclude: Fields to exclude from the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            sortby: Fields by which to sort results (use `-field` to sort descending).
            filter: CQL2 filter expression. Strings will be interpreted as
                cql2-text, dictionaries as cql2-json.
            query: Additional filtering based on properties.  It is recommended
                to use filter instead, if possible.
            fields: Fields to include in or exclude from the response,
                per the [fields extension](https://github.com/stac-api-extensions/fields).
                Strings are interpreted as a comma-delimited list (e.g.
                `+properties.datetime,-geometry`); lists as the same
                `+`/`-` prefixed field names (e.g.
                `["properties.datetime", "-geometry"]`); dictionaries as
                `{"include": [...], "exclude": [...]}`.
                Any `include` or `exclude` arguments override the
                corresponding values set here.
            kwargs: Additional parameters to pass in to the search.

        Returns:
            The STAC items.
        """

    async def iter_search(
        self,
        *,
        intersects: str | dict[str, Any] | None = None,
        ids: str | list[str] | None = None,
        collections: str | list[str] | None = None,
        limit: int | None = None,
        bbox: list[float] | None = None,
        datetime: str | None = None,
        include: str | list[str] | None = None,
        exclude: str | list[str] | None = None,
        sortby: str | list[str | dict[str, str]] | None = None,
        filter: str | dict[str, Any] | None = None,
        query: dict[str, Any] | None = None,
        fields: str | list[str] | dict[str, Any] | None = None,
        **kwargs: str,
    ) -> AsyncIterator[dict[str, Any]]:
        """Searches the API, asynchronously iterating over matching items.

        Args:
            intersects: Searches items by performing intersection between their
                geometry and provided GeoJSON geometry.
            ids: Array of Item ids to return.
            collections: Array of one or more Collection IDs that each matching
                Item must be in.
            limit: The page size returned from the server.
            bbox: Requested bounding box.
            datetime: Single date+time, or a range (`/` separator), formatted to
                RFC 3339, section 5.6.  Use double dots .. for open date ranges.

                Partial dates are also supported and will be automatically expanded
                to full RFC 3339 datetime ranges:

                - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
                - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
                - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
                - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
            include: Fields to include in the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            exclude: Fields to exclude from the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            sortby: Fields by which to sort results (use `-field` to sort descending).
            filter: CQL2 filter expression. Strings will be interpreted as
                cql2-text, dictionaries as cql2-json.
            query: Additional filtering based on properties.  It is recommended
                to use filter instead, if possible.
            fields: Fields to include in or exclude from the response,
                per the [fields extension](https://github.com/stac-api-extensions/fields).
                Strings are interpreted as a comma-delimited list (e.g.
                `+properties.datetime,-geometry`); lists as the same
                `+`/`-` prefixed field names (e.g.
                `["properties.datetime", "-geometry"]`); dictionaries as
                `{"include": [...], "exclude": [...]}`.
                Any `include` or `exclude` arguments override the
                corresponding values set here.
            kwargs: Additional parameters to pass in to the search.

        Returns:
            An asynchronous iterator over the STAC items.

        Examples:
            >>> async for item in await client.iter_search(collections="my-collection"):
            ...     ...
        """

    async def get_collection(self, id: str) -> dict[str, Any]:
        """Gets a single collection by id.

        Args:
            id: The collection id.

        Returns:
            The STAC collection.
        """

    def get_collection_sync(self, id: str) -> dict[str, Any]:
        """Gets a single collection by id, synchronously.

        Args:
            id: The collection id.

        Returns:
            The STAC collection.
        """

    async def get_collections(self) -> list[dict[str, Any]]:
        """Gets all collections from the API.

        Returns:
            The STAC collections.
        """

    def get_collections_sync(self) -> list[dict[str, Any]]:
        """Gets all collections from the API, synchronously.

        Returns:
            The STAC collections.
        """

class SourceFormat:
    """The source format for data queried by a `DuckdbClient`."""

    PARQUET: SourceFormat
    """Read STAC GeoParquet files."""

    ICEBERG: SourceFormat
    """Read STAC Iceberg tables.

    For spatial queries on Iceberg tables, use `intersects` or `bbox` rather
    than CQL2 `filter` expressions on `geometry`.
    """

class DuckdbClient:
    """A client for querying stac-geoparquet or Iceberg with DuckDB."""

    def __init__(
        self,
        *,
        extension_directory: Path | None = None,
        extensions: list[str] | None = None,
        install_extensions: bool = True,
        use_hive_partitioning: bool = False,
        source_format: SourceFormat = SourceFormat.PARQUET,
    ) -> None:
        """Creates a new duckdb client.

        Args:
            extension_directory: A non-standard extension directory to use.
            extensions: A list of extensions to LOAD on client initialization.
            install_extensions: Whether to install the required extensions on client initialization.
                Cannot be `False` when `source_format` is `SourceFormat.ICEBERG`.
            use_hive_partitioning: Whether to use hive partitioning for geoparquet queries.
            source_format: The source format to query. Defaults to `SourceFormat.PARQUET`.
        """

    def execute(self, sql: str, params: list[str] | None = None) -> int:
        """Execute an SQL command.

        This can be useful for configuring AWS credentials, for example.

        Args:
            sql: The SQL to execute.
            params: The parameters to pass in to the execution.

        Returns:
            The number of rows modified by the command.
        """

    def query_to_table(
        self, sql: str, params: list[str] | None = None
    ) -> arro3.core.Table:
        """Run a SQL query and return the results as an arrow table.

        Args:
            sql: The SQL query to execute.
            params: The parameters to pass in to the query.

        Returns:
            An arrow table of the query results.
        """

    def search(
        self,
        href: str,
        *,
        ids: str | list[str] | None = None,
        collections: str | list[str] | None = None,
        intersects: str | dict[str, Any] | None = None,
        limit: int | None = None,
        max_items: int | None = None,
        offset: int | None = None,
        bbox: list[float] | None = None,
        datetime: str | None = None,
        include: str | list[str] | None = None,
        exclude: str | list[str] | None = None,
        sortby: str | list[str | dict[str, str]] | None = None,
        filter: str | dict[str, Any] | None = None,
        query: dict[str, Any] | None = None,
        fields: str | list[str] | dict[str, Any] | None = None,
        **kwargs: str,
    ) -> list[dict[str, Any]]:
        """Search a stac-geoparquet file with duckdb, returning a list of items.

        Args:
            href: The stac-geoparquet file.
            ids: Array of Item ids to return.
            collections: Array of one or more Collection IDs that each matching
                Item must be in.
            intersects: Searches items by performing intersection between their
                geometry and provided GeoJSON geometry.
            limit: The number of items to return.
            max_items: The number of items to return. Included so that this has
                a similar call signature to [rustac.search][].
            offset: The number of items to skip before returning.
            bbox: Requested bounding box.
            datetime: Single date+time, or a range (`/` separator), formatted to
                RFC 3339, section 5.6.  Use double dots .. for open date ranges.

                Partial dates are also supported and will be automatically expanded
                to full RFC 3339 datetime ranges:

                - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
                - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
                - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
                - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
            include: Fields to include in the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            exclude: Fields to exclude from the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            sortby: Fields by which to sort results (use `-field` to sort descending).
            filter: CQL2 filter expression. Strings will be interpreted as
                cql2-text, dictionaries as cql2-json.
            query: Additional filtering based on properties.  It is recommended
                to use filter instead, if possible.
            fields: Fields to include in or exclude from the response,
                per the [fields extension](https://github.com/stac-api-extensions/fields).
                Strings are interpreted as a comma-delimited list (e.g.
                `+properties.datetime,-geometry`); lists as the same
                `+`/`-` prefixed field names (e.g.
                `["properties.datetime", "-geometry"]`); dictionaries as
                `{"include": [...], "exclude": [...]}`.
                Any `include` or `exclude` arguments override the
                corresponding values set here.
            kwargs: Additional parameters to pass in to the search.

        Returns:
            A list of STAC items.
        """

    def search_to_arrow(
        self,
        href: str,
        *,
        ids: str | list[str] | None = None,
        collections: str | list[str] | None = None,
        intersects: str | dict[str, Any] | None = None,
        limit: int | None = None,
        offset: int | None = None,
        bbox: list[float] | None = None,
        datetime: str | None = None,
        include: str | list[str] | None = None,
        exclude: str | list[str] | None = None,
        sortby: str | list[str | dict[str, str]] | None = None,
        filter: str | dict[str, Any] | None = None,
        query: dict[str, Any] | None = None,
        fields: str | list[str] | dict[str, Any] | None = None,
        **kwargs: str,
    ) -> arro3.core.Table | None:
        """Search a stac-geoparquet file with duckdb, returning an arrow table
        suitable for loading into (e.g.) GeoPandas.

        **rustac** must be installed with the `arrow` extra, e.g. `python -m pip
        install 'rustac[arrow]'`.

        Because DuckDB has arrow as a core output format, this can be more
        performant than going through a JSON dictionary.

        Args:
            href: The stac-geoparquet file.
            ids: Array of Item ids to return.
            collections: Array of one or more Collection IDs that each matching
                Item must be in.
            intersects: Searches items by performing intersection between their
                geometry and provided GeoJSON geometry.
            limit: The number of items to return.
            offset: The number of items to skip before returning.
            bbox: Requested bounding box.
            datetime: Single date+time, or a range (`/` separator), formatted to
                RFC 3339, section 5.6.  Use double dots .. for open date ranges.

                Partial dates are also supported and will be automatically expanded
                to full RFC 3339 datetime ranges:

                - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
                - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
                - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
                - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
            include: Fields to include in the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            exclude: Fields to exclude from the response (see [the extension
                docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
                for more on the semantics).
            sortby: Fields by which to sort results (use `-field` to sort descending).
            filter: CQL2 filter expression. Strings will be interpreted as
                cql2-text, dictionaries as cql2-json.
            query: Additional filtering based on properties.  It is recommended
                to use filter instead, if possible.
            fields: Fields to include in or exclude from the response,
                per the [fields extension](https://github.com/stac-api-extensions/fields).
                Strings are interpreted as a comma-delimited list (e.g.
                `+properties.datetime,-geometry`); lists as the same
                `+`/`-` prefixed field names (e.g.
                `["properties.datetime", "-geometry"]`); dictionaries as
                `{"include": [...], "exclude": [...]}`.
                Any `include` or `exclude` arguments override the
                corresponding values set here.
            kwargs: Additional parameters to pass in to the search.

        Returns:
            An arrow table, or None if no records were returned.

        Examples:
            >>> table = client.search_to_arrow("data/100-sentinel-2-items.parquet")
            >>> data_frame = GeoDataFrame.from_arrow(table)
        """

    def get_collections(self, href: str) -> list[dict[str, Any]]:
        """Returns all collections in this stac-geoparquet file.

        These collections will be auto-generated from the STAC items, one
        collection per id in the `collections` column.

        Eventually, these collections might be stored in the stac-geoparquet
        metadata and retrieved from there, but that's not the case yet.

        Args:
            href: The stac-geoparquet file to build the collections from.

        Returns:
            A list of STAC collections.
        """

def collection_from_id_and_items(
    id: str, items: list[dict[str, Any]]
) -> dict[str, Any]:
    """Creates a collection from an id and some items.

    The extents will be calculated from the items, and the items will be linked.

    Args:
        id: The collection id.
        items: A list of STAC items.

    Returns:
        A STAC collection.
    """

def migrate(value: dict[str, Any], version: str | None = None) -> dict[str, Any]:
    """
    Migrates a STAC dictionary to another version.

    Migration can be as simple as updating the `stac_version` attribute, but
    sometimes can be more complicated. For example, when migrating to v1.1.0,
    [eo:bands and raster:bands should be consolidated to the new bands
    structure](https://github.com/radiantearth/stac-spec/releases/tag/v1.1.0-beta.1).

    See [the rustac
    documentation](https://docs.rs/stac/latest/stac/enum.Version.html) for
    supported versions.

    Args:
        value: The STAC value to migrate.
        version: The version to migrate to. If not provided, the
            value will be migrated to the latest stable version.

    Returns:
        The migrated dictionary.

    Examples:
        >>> with open("examples/simple-item.json") as f:
        >>>     item = json.load(f)
        >>> item = rustac.migrate(item, "1.1.0-beta.1")
        >>> assert item["stac_version"] == "1.1.0-beta.1"
    """

async def read(
    href: str,
    *,
    format: str | None = None,
    store: AnyObjectStore | None = None,
    set_self_link: bool = True,
) -> dict[str, Any]:
    """
    Reads STAC from a href.

    Args:
        href: The href to read from.
        format: The input format. If not provided, will be inferred
            from the href's extension.
        store: An optional [ObjectStore][rustac.store.ObjectStore].
        set_self_link: If True, set the `self` link to the value of `href`.

    Returns:
        The STAC value.

    Examples:
        >>> item = await rustac.read("item.json")
    """

def read_sync(
    href: str,
    *,
    format: str | None = None,
    store: AnyObjectStore | None = None,
    set_self_link: bool = True,
) -> dict[str, Any]:
    """
    Reads STAC from a href synchronously.

    Args:
        href: The href to read from.
        format: The input format. If not provided, will be inferred
            from the href's extension.
        store: An optional [ObjectStore][rustac.store.ObjectStore].
        set_self_link: If True, set the `self` link to the value of `href`.

    Returns:
        The STAC value.

    Examples:
        >>> item = rustac.read_sync("item.json")
    """

def from_arrow(
    table: arro3.core.Table,
) -> dict[str, Any]:
    """
    Converts an [arro3.core.Table][] to a STAC item collection.

    Requires **rustac** to be installed with the `arrow` extra.

    Args:
        table: The table to convert.

    Returns:
        The STAC item collection.
    """

def to_arrow(
    items: list[dict[str, Any]] | dict[str, Any],
) -> arro3.core.Table:
    """
    Converts items to an [arro3.core.Table][].

    Requires **rustac** to be installed with the `arrow` extra.

    Args:
        items: Either a list of items or an item collection.

    Returns:
        The table.
    """

async def search(
    href: str,
    *,
    intersects: str | dict[str, Any] | None = None,
    ids: str | list[str] | None = None,
    collections: str | list[str] | None = None,
    max_items: int | None = None,
    limit: int | None = None,
    bbox: list[float] | None = None,
    datetime: str | None = None,
    include: str | list[str] | None = None,
    exclude: str | list[str] | None = None,
    sortby: str | list[str | dict[str, str]] | None = None,
    filter: str | dict[str, Any] | None = None,
    query: dict[str, Any] | None = None,
    fields: str | list[str] | dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    max_extra_load: float | None = None,
    max_retries_per_request: int | None = None,
    retry_status_codes: list[int] | None = None,
    use_duckdb: bool | None = None,
    **kwargs: str,
) -> list[dict[str, Any]]:
    """
    Searches a STAC API server or a stac-geoparquet file.

    Args:
        href: The STAC API to search.
        intersects: Searches items
            by performing intersection between their geometry and provided GeoJSON
            geometry.
        ids: Array of Item ids to return.
        collections: Array of one or more Collection IDs that
            each matching Item must be in.
        max_items: The maximum number of items to iterate through.
        limit: The page size returned from the server. Use
            `max_items` to actually limit the number of items returned from this
            function.
        bbox: Requested bounding box.
        datetime: Single date+time, or a range (`/` separator),
            formatted to RFC 3339, section 5.6.  Use double dots .. for open
            date ranges.

            Partial dates are also supported and will be automatically expanded
            to full RFC 3339 datetime ranges:

            - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
            - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
            - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
            - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
        include: Fields to include in the response (see [the extension
            docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
            for more on the semantics).
        exclude: Fields to exclude from the response (see [the extension
            docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
            for more on the semantics).
        sortby: Fields by which to sort results (use `-field` to sort descending).
        filter: CQL2 filter expression. Strings
            will be interpreted as cql2-text, dictionaries as cql2-json.
        query: Additional filtering based on properties.
            It is recommended to use filter instead, if possible.
        fields: Fields to include in or exclude from the response,
            per the [fields extension](https://github.com/stac-api-extensions/fields).
            Strings are interpreted as a comma-delimited list (e.g.
            `+properties.datetime,-geometry`); lists as the same
            `+`/`-` prefixed field names (e.g.
            `["properties.datetime", "-geometry"]`); dictionaries as
            `{"include": [...], "exclude": [...]}`.
            Any `include` or `exclude` arguments override the
            corresponding values set here.
        headers: Additional headers to include in requests to the STAC API.
        max_extra_load: The maximum extra load that retries are allowed to add
            to the server, as a fraction of the request rate. See the [reqwest
            docs](https://docs.rs/reqwest/latest/reqwest/retry/struct.Builder.html#method.max_extra_load).
        max_retries_per_request: The maximum number of retries for a single request.
        retry_status_codes: The HTTP status codes that should trigger a retry
            (e.g. `[408, 429, 500, 502, 503, 504]`).
        use_duckdb: Query with DuckDB. If None and the href has a
            'parquet' or 'geoparquet' extension, will be set to True. Defaults
            to None.
        kwargs: Additional parameters to pass in to the search.

    Returns:
        The STAC items.

    Examples:
        >>> items = await rustac.search(
        ...     "https://landsatlook.usgs.gov/stac-server",
        ...     collections=["landsat-c2l2-sr"],
        ...     intersects={"type": "Point", "coordinates": [-105.119, 40.173]},
        ...     sortby="-properties.datetime",
        ...     max_items=1,
        ... )
    """

def search_sync(
    href: str,
    *,
    intersects: str | dict[str, Any] | None = None,
    ids: str | list[str] | None = None,
    collections: str | list[str] | None = None,
    max_items: int | None = None,
    limit: int | None = None,
    bbox: list[float] | None = None,
    datetime: str | None = None,
    include: str | list[str] | None = None,
    exclude: str | list[str] | None = None,
    sortby: str | list[str | dict[str, str]] | None = None,
    filter: str | dict[str, Any] | None = None,
    query: dict[str, Any] | None = None,
    fields: str | list[str] | dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    max_extra_load: float | None = None,
    max_retries_per_request: int | None = None,
    retry_status_codes: list[int] | None = None,
    use_duckdb: bool | None = None,
    **kwargs: str,
) -> list[dict[str, Any]]:
    """
    Searches a STAC API server or a stac-geoparquet file synchronously.

    Args:
        href: The STAC API to search.
        intersects: Searches items
            by performing intersection between their geometry and provided GeoJSON
            geometry.
        ids: Array of Item ids to return.
        collections: Array of one or more Collection IDs that
            each matching Item must be in.
        max_items: The maximum number of items to iterate through.
        limit: The page size returned from the server. Use
            `max_items` to actually limit the number of items returned from this
            function.
        bbox: Requested bounding box.
        datetime: Single date+time, or a range (`/` separator),
            formatted to RFC 3339, section 5.6.  Use double dots .. for open
            date ranges.

            Partial dates are also supported and will be automatically expanded
            to full RFC 3339 datetime ranges:

            - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
            - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
            - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
            - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
        include: Fields to include in the response (see [the extension
            docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
            for more on the semantics).
        exclude: Fields to exclude from the response (see [the extension
            docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
            for more on the semantics).
        sortby: Fields by which to sort results (use `-field` to sort descending).
        filter: CQL2 filter expression. Strings
            will be interpreted as cql2-text, dictionaries as cql2-json.
        query: Additional filtering based on properties.
            It is recommended to use filter instead, if possible.
        fields: Fields to include in or exclude from the response,
            per the [fields extension](https://github.com/stac-api-extensions/fields).
            Strings are interpreted as a comma-delimited list (e.g.
            `+properties.datetime,-geometry`); lists as the same
            `+`/`-` prefixed field names (e.g.
            `["properties.datetime", "-geometry"]`); dictionaries as
            `{"include": [...], "exclude": [...]}`.
            Any `include` or `exclude` arguments override the
            corresponding values set here.
        headers: Additional headers to include in requests to the STAC API.
        max_extra_load: The maximum extra load that retries are allowed to add
            to the server, as a fraction of the request rate. See the [reqwest
            docs](https://docs.rs/reqwest/latest/reqwest/retry/struct.Builder.html#method.max_extra_load).
        max_retries_per_request: The maximum number of retries for a single request.
        retry_status_codes: The HTTP status codes that should trigger a retry
            (e.g. `[408, 429, 500, 502, 503, 504]`).
        use_duckdb: Query with DuckDB. If None and the href has a
            'parquet' or 'geoparquet' extension, will be set to True. Defaults
            to None.
        kwargs: Additional parameters to pass in to the search.

    Returns:
        The STAC items.

    Examples:
        >>> items = rustac.search_sync(
        ...     "https://landsatlook.usgs.gov/stac-server",
        ...     collections=["landsat-c2l2-sr"],
        ...     intersects={"type": "Point", "coordinates": [-105.119, 40.173]},
        ...     sortby="-properties.datetime",
        ...     max_items=1,
        ... )
    """

async def iter_search(
    href: str,
    *,
    intersects: str | dict[str, Any] | None = None,
    ids: str | list[str] | None = None,
    collections: str | list[str] | None = None,
    limit: int | None = None,
    bbox: list[float] | None = None,
    datetime: str | None = None,
    include: str | list[str] | None = None,
    exclude: str | list[str] | None = None,
    sortby: str | list[str | dict[str, str]] | None = None,
    filter: str | dict[str, Any] | None = None,
    query: dict[str, Any] | None = None,
    fields: str | list[str] | dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    max_extra_load: float | None = None,
    max_retries_per_request: int | None = None,
    retry_status_codes: list[int] | None = None,
    **kwargs: str,
) -> AsyncIterator[dict[str, Any]]:
    """
    Searches a STAC API server and iterates over its items.

    Args:
        href: The STAC API to search.
        intersects: Searches items
            by performing intersection between their geometry and provided GeoJSON
            geometry.
        ids: Array of Item ids to return.
        collections: Array of one or more Collection IDs that
            each matching Item must be in.
        limit: The page size returned from the server.
        bbox: Requested bounding box.
        datetime: Single date+time, or a range (`/` separator),
            formatted to RFC 3339, section 5.6.  Use double dots .. for open
            date ranges.

            Partial dates are also supported and will be automatically expanded
            to full RFC 3339 datetime ranges:

            - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
            - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
            - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
            - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
        include: Fields to include in the response (see [the extension
            docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
            for more on the semantics).
        exclude: Fields to exclude from the response (see [the extension
            docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
            for more on the semantics).
        sortby: Fields by which to sort results (use `-field` to sort descending).
        filter: CQL2 filter expression. Strings
            will be interpreted as cql2-text, dictionaries as cql2-json.
        query: Additional filtering based on properties.
            It is recommended to use filter instead, if possible.
        fields: Fields to include in or exclude from the response,
            per the [fields extension](https://github.com/stac-api-extensions/fields).
            Strings are interpreted as a comma-delimited list (e.g.
            `+properties.datetime,-geometry`); lists as the same
            `+`/`-` prefixed field names (e.g.
            `["properties.datetime", "-geometry"]`); dictionaries as
            `{"include": [...], "exclude": [...]}`.
            Any `include` or `exclude` arguments override the
            corresponding values set here.
        headers: Additional headers to include in requests to the STAC API.
        max_extra_load: The maximum extra load that retries are allowed to add
            to the server, as a fraction of the request rate. See the [reqwest
            docs](https://docs.rs/reqwest/latest/reqwest/retry/struct.Builder.html#method.max_extra_load).
        max_retries_per_request: The maximum number of retries for a single request.
        retry_status_codes: The HTTP status codes that should trigger a retry
            (e.g. `[408, 429, 500, 502, 503, 504]`).
        kwargs: Additional parameters to pass in to the search.

    Returns:
        An asynchronous iterator over the STAC items.

    Examples:
        >>> search = await rustac.iter_search(
        ...     "https://landsatlook.usgs.gov/stac-server",
        ...     collections=["landsat-c2l2-sr"],
        ...     intersects={"type": "Point", "coordinates": [-105.119, 40.173]},
        ...     sortby="-properties.datetime",
        ... )
        >>> async for item in search:
        ...     items.append(item)
        ...
    """

async def search_to(
    outfile: str,
    href: str,
    *,
    intersects: str | dict[str, Any] | None = None,
    ids: str | list[str] | None = None,
    collections: str | list[str] | None = None,
    max_items: int | None = None,
    limit: int | None = None,
    bbox: list[float] | None = None,
    datetime: str | None = None,
    include: str | list[str] | None = None,
    exclude: str | list[str] | None = None,
    sortby: str | list[str | dict[str, str]] | None = None,
    filter: str | dict[str, Any] | None = None,
    query: dict[str, Any] | None = None,
    fields: str | list[str] | dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    max_extra_load: float | None = None,
    max_retries_per_request: int | None = None,
    retry_status_codes: list[int] | None = None,
    format: str | None = None,
    parquet_compression: str | None = None,
    store: AnyObjectStore | None = None,
    use_duckdb: bool | None = None,
    **kwargs: str,
) -> int:
    """
    Searches a STAC API server and saves the result to an output file.

    Args:
        outfile: The output href. This can be a local file path, or any
            url scheme supported by the object store.
        href: The STAC API to search.
        intersects: Searches items
            by performing intersection between their geometry and provided GeoJSON
            geometry.
        ids: Array of Item ids to return.
        collections: Array of one or more Collection IDs that
            each matching Item must be in.
        max_items: The maximum number of items to iterate through.
        limit: The page size returned from the server. Use
            `max_items` to actually limit the number of items returned from this
            function.
        bbox: Requested bounding box.
        datetime: Single date+time, or a range (`/` separator),
            formatted to RFC 3339, section 5.6.  Use double dots .. for open
            date ranges.

            Partial dates are also supported and will be automatically expanded
            to full RFC 3339 datetime ranges:

            - Year only (e.g., "2023") expands to 2023-01-01T00:00:00Z/2023-12-31T23:59:59Z
            - Year-Month (e.g., "2023-06") expands to 2023-06-01T00:00:00Z/2023-06-30T23:59:59Z
            - ISO 8601 date (e.g., "2023-06-15") expands to 2023-06-15T00:00:00Z/2023-06-15T23:59:59Z
            - Ranges also support partial dates (e.g., "2017/2018", "2017-06/2017-07")
        include: Fields to include in the response (see [the extension
            docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
            for more on the semantics).
        exclude: Fields to exclude from the response (see [the extension
            docs](https://github.com/stac-api-extensions/fields?tab=readme-ov-file#includeexclude-semantics)
            for more on the semantics).
        sortby: Fields by which to sort results (use `-field` to sort descending).
        filter: CQL2 filter expression. Strings
            will be interpreted as cql2-text, dictionaries as cql2-json.
        query: Additional filtering based on properties.
            It is recommended to use filter instead, if possible.
        fields: Fields to include in or exclude from the response,
            per the [fields extension](https://github.com/stac-api-extensions/fields).
            Strings are interpreted as a comma-delimited list (e.g.
            `+properties.datetime,-geometry`); lists as the same
            `+`/`-` prefixed field names (e.g.
            `["properties.datetime", "-geometry"]`); dictionaries as
            `{"include": [...], "exclude": [...]}`.
            Any `include` or `exclude` arguments override the
            corresponding values set here.
        headers: Additional headers to include in requests to the STAC API.
        max_extra_load: The maximum extra load that retries are allowed to add
            to the server, as a fraction of the request rate. See the [reqwest
            docs](https://docs.rs/reqwest/latest/reqwest/retry/struct.Builder.html#method.max_extra_load).
        max_retries_per_request: The maximum number of retries for a single request.
        retry_status_codes: The HTTP status codes that should trigger a retry
            (e.g. `[408, 429, 500, 502, 503, 504]`).
        format: The output format. If none, will be inferred from
            the outfile extension, and if that fails will fall back to compact JSON.
        parquet_compression: If writing stac-geoparquet, sets the compression
            algorithm.
            https://docs.rs/parquet/latest/parquet/basic/enum.Compression.html
            is a list of what's available.
        store: An optional [ObjectStore][rustac.store.ObjectStore].
        use_duckdb: Query with DuckDB. If None and the href has a
            'parquet' or 'geoparquet' extension, will be set to True. Defaults
            to None.
        kwargs: Additional parameters to pass in to the search.

    Returns:
        The number of items written.

    Examples:
        >>> count = await rustac.search_to("out.parquet",
        ...     "https://landsatlook.usgs.gov/stac-server",
        ...     collections=["landsat-c2l2-sr"],
        ...     intersects={"type": "Point", "coordinates": [-105.119, 40.173]},
        ...     sortby="-properties.datetime",
        ...     max_items=1,
        ... )
    """

def walk(
    container: dict[str, Any],
    store: AnyObjectStore | None = None,
) -> AsyncIterator[tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]]:
    """Recursively walks a STAC catalog or collection breadth-first.

    Args:
        container: A STAC catalog or collection.
        store: An optional [ObjectStore][rustac.store.ObjectStore] to use when
            reading the container's children and items. If not provided, one
            will be inferred from each link's href.

    Yields:
        A three-tuple of the container, its children, and its items.

    Examples:
        >>> async for container, children, items in rustac.walk(catalog):
        ...     ...
    """

async def write(
    href: str,
    value: dict[str, Any] | Sequence[dict[str, Any]],
    *,
    format: str | None = None,
    parquet_compression: str | None = None,
    store: AnyObjectStore | None = None,
) -> dict[str, str] | None:
    """
    Writes STAC to a href.

    Args:
        href: The href to write to.
        value: The value to write. This can be a STAC dictionary or a list of
            items.
        format: The output format to write. If not provided, will be
            inferred from the href's extension.
        parquet_compression: If writing stac-geoparquet, sets the compression
            algorithm.
            https://docs.rs/parquet/latest/parquet/basic/enum.Compression.html
            is a list of what's available.
        store: An optional [ObjectStore][rustac.store.ObjectStore]. If not
            provided, one will be inferred from the href.

    Returns:
        The result of putting data into an object store, e.g. the e_tag and the
            version. None is returned if the file was written locally.

    Examples:
        >>> with open("items.json") as f:
        ...     items = json.load(f)
        >>> await rustac.write("items.parquet", items)
    """

def write_sync(
    href: str,
    value: dict[str, Any] | Sequence[dict[str, Any]],
    *,
    format: str | None = None,
    parquet_compression: str | None = None,
    store: AnyObjectStore | None = None,
) -> dict[str, str] | None:
    """
    Writes STAC to a href synchronously.

    Args:
        href: The href to write to.
        value: The value to write. This can be a STAC dictionary or a list of
            items.
        format: The output format to write. If not provided, will be
            inferred from the href's extension.
        parquet_compression: If writing stac-geoparquet, sets the compression
            algorithm.
            https://docs.rs/parquet/latest/parquet/basic/enum.Compression.html
            is a list of what's available.
        store: An optional [ObjectStore][rustac.store.ObjectStore]. If not
            provided, one will be inferred from the href.

    Returns:
        The result of putting data into an object store, e.g. the e_tag and the
            version. None is returned if the file was written locally.

    Examples:
        >>> with open("items.json") as f:
        ...     items = json.load(f)
        >>> rustac.write_sync("items.parquet", items)
    """

def version(name: Literal["stac", "stac-duckdb"] | None = None) -> str | None:
    """
    Returns this package's version, or the version of an upstream crate.

    Args:
        name: The name of the upstream crate whose version should be returned.
            Valid values are "stac" and "stac-duckdb". If not provided, this
            package's own version is returned.

    Returns:
        The version, or None if the name is not recognized as an upstream.

    Examples:
        >>> rustac.version()
        "0.2.0"
        >>> rustac.version("stac")
        "0.12.0"
    """

def main() -> int:
    """
    Runs the **rustac** command-line interface.

    This is the entry point for the `rustac` console script, and is not
    intended to be called directly. It parses arguments from `sys.argv` and
    exits the process when the command completes.

    Returns:
        The process exit code, though in practice this function does not
        return — it exits the process itself.
    """

def sha() -> str:
    """
    Returns the SHA of the underlying rustac crate.

    Returns:
        The git SHA that the underlying rustac crate was built from.

    Examples:
        >>> rustac.sha()
        "4d6a60a3df1386922285191aba95a76ec704a8b4"
    """
