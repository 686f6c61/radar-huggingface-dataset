# qundao/mirror-annas-archive

## Resumen

`qundao/mirror-annas-archive` es un repositorio de Hugging Face de 1,1 GB publicado por el usuario `qundao` que, pese a su identificador y etiqueta `region:us`, no contiene un modelo de inteligencia artificial: aloja una copia del codigo fuente del proyecto Anna's Archive, el buscador de libros, articulos cientificos, comics y revistas. La model card describe exclusivamente el procedimiento de despliegue de esa aplicacion web mediante Docker Compose, con MariaDB y Elasticsearch como componentes principales.

No se dispone de informacion sobre arquitectura de red neuronal, parametros, contexto, cuantizacion ni licencia. Cualquier uso como modelo de lenguaje, embeddings o pipeline de inferencia no es posible con el contenido descrito. La ficha se redacta para dejar constancia explicita de esta situacion y evitar que desarrolladores o investigadores lo confundan con un modelo desplegable.

Su relevancia actual es, por tanto, documental: sirve como ejemplo de repositorios de Hugging Face que no son modelos y que requieren verificacion previa antes de integrarlos en pipelines automatizados de descubrimiento o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene codigo de aplicacion web, no una red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 1,1 GB; contenido descrito como codigo fuente y ficheros de despliegue) |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de modelo. La model card describe la arquitectura de la aplicacion Anna's Archive: servidores web con cacheo intensivo (por ejemplo, Cloudflare), un servidor Elasticsearch `elasticsearch` con el indice principal de descargas, una instancia MariaDB `mariapersist` para datos persistentes de lectura y escritura (cuentas, logs, comentarios), y, para un espejo completo, un Elasticsearch auxiliar `elasticsearchaux` junto con MariaDB de solo lectura con tablas MyISAM y ficheros estaticos en formato AAC (Anna's Archive Container) con tablas de indices y desplazamientos en bytes.

El despliegue se realiza con Docker Compose. Los requisitos indicados son 4 GB de RAM y 4 GB de disco para desarrollo local (probado con limite de memoria de 8 GB y swap de 4 GB en Docker Desktop) y, para produccion, al menos 256 GB de RAM, 4 TB de disco y una CPU rapida de 32 nucleos. La inicializacion de la base de datos se hace con `./run flask cli dbreset`. No hay datos de tokens de entrenamiento, composicion del dataset, RLHF ni DPO.

## Capacidades

- El repositorio no ofrece capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues asociadas a un modelo.
- No dispone de modo de razonamiento ni etiquetas think.
- Lo que si proporciona es una aplicacion web de busqueda sobre libros, articulos cientificos, comics y revistas, con indices Elasticsearch y persistencia en MariaDB.

## Casos de uso

- Despliegue local de un buscador de libros y articulos: el repositorio permite levantar Anna's Archive en una maquina con 4 GB de RAM y 4 GB de disco mediante Docker Compose, util para pruebas de integracion de busqueda sobre Elasticsearch.
- Estudio de arquitecturas de busqueda a gran escala: la separacion entre `elasticsearch`, `elasticsearchaux`, `mariadb` y `mariapersist` sirve como referencia para disenar sistemas con indices de solo lectura y datos persistentes separados.
- Formacion en operacion de Docker Compose con multiples servicios: los pasos de la model card (clonado, copia de `.env`, `docker compose up --build`, `dbreset`, reinicio) constituyen un caso practico de orquestacion local.
- Analisis de formatos de almacenamiento estatico: el formato AAC con tablas de desplazamientos en bytes es un ejemplo de indice sobre ficheros planos para acceso aleatorio.
- Auditoria de repositorios en Hugging Face: este repositorio sirve como caso de prueba para validar filtros que detectan repositorios que no son modelos (ausencia de `pipeline_tag`, licencia e idiomas, presencia de codigo de aplicacion).
- Reproduccion de entornos de produccion a escala: los requisitos de 256 GB de RAM, 4 TB de disco y CPU de 32 nucleos permiten planificar infraestructura para espejos completos con importacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay modelo que inferir.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica.
- Desarrollo local: 4 GB de RAM y 4 GB de disco como minimo; en Docker Desktop se ha probado con limite de memoria de 8 GB y swap de 4 GB.
- Produccion: al menos 256 GB de RAM, 4 TB de disco y CPU rapida de 32 nucleos.
- Opciones de despliegue: Docker y Docker Compose; servicios MariaDB (`mariadb`, `mariapersist`) y Elasticsearch (`elasticsearch`, `elasticsearchaux`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no existe una categoria de modelos comparables.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no debe integrarse en pipelines de inferencia, embeddings ni evaluacion de modelos.
- La model card no indica licencia; no se puede asumir uso comercial permitido.
- No se declaran idiomas soportados ni pipeline asociado.
- El despliegue requiere ajustes manuales: permisos en directorios de Elasticsearch (`chmod 0777` sobre `allthethings-elastic-data` y `allthethings-elasticsearchaux-data`), ajuste de `key_buffer_size` en `mariadb-conf/my.cnf` si MariaDB consume demasiada RAM, y modificacion de `ES_JAVA_OPTS` en `docker-compose.yml` para el heap de Elasticsearch.
- Elasticsearch y Elasticsearch auxiliar no arrancan si queda menos del 10 % de espacio libre en disco.
- En WSL2 existen errores conocidos de preasignacion InnoDB con bind mounts; la solucion documentada es usar volumenes de Docker en lugar de bind mounts, lo que puede afectar al montaje de `mariapersist-conf/my.cnf` en el puerto 3333.
- La compilacion inicial con `docker compose up --build` puede tardar varios minutos y mostrar errores transitorios en el contenedor `web`; hay que esperar a que los logs se estabilicen.
- El repositorio se actualizo por ultima vez el 17 de diciembre de 2026 y no registra descargas ni likes, lo que no permite inferir calidad ni mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qundao/mirror-annas-archive
- Codigo fuente de Anna's Archive citado en la model card: https://software.annas-archive.gl/AnnaArchivist/annas-archive.git
- Documentacion de importacion de datos citada: `data-imports/README.md` (ruta dentro del repositorio)
- Issue relacionado con WSL2 e InnoDB citado en la model card: https://github.com/CTFd/CTFd/issues/2600#issuecomment-2365065037
