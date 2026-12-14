# strangelab/docling-tableformer-fast-offline

## Resumen

`strangelab/docling-tableformer-fast-offline` es un paquete de artefactos de inferencia para Docling, la herramienta de conversion de documentos del proyecto Docling (originalmente de IBM Research). No es un modelo de lenguaje generativo, sino un bundle que reúne los cinco ficheros de pesos necesarios para ejecutar la extraccion de tablas en modo Fast sobre PDFs con texto embebido, junto con el modelo de layout Heron. Lo publica el usuario strangelab como distribucion optimizada para entornos sin conexion.

El problema que resuelve es el peso de la descarga inicial de Docling: la cache estandar para el modo Fast ocupa 530 MB, mientras que este bundle selecciona unicamente los artefactos que ese modo carga realmente, reduciendo el total a 317,12 MB (un 40,2% menos). Los cinco ficheros conservan los bytes originales de sus repositorios upstream, de modo que el comportamiento es identico al del modelo instalado desde la fuente oficial.

Es relevante para equipos que despliegan pipelines de extraccion de tablas en sistemas air-gapped o con ancho de banda limitado, donde cada megabyte de imagen de contenedor cuenta. La limitacion es explicita: solo cubre el modo Fast con PDFs que ya contienen capa de texto; no sustituye al modo Accurate ni aporta OCR para documentos escaneados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TableFormer V1 Fast (reconocimiento de estructura de tablas) + Heron (layout) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original, sin cuantizar) |
| Idiomas soportados | no disponible (independiente del idioma del documento) |
| Licencia | CDLA Permissive 2.0 (TableFormer) + Apache 2.0 (Heron) |
| Formato de pesos | safetensors |
| Tamano del paquete | 317,12 MB (5 ficheros) |
| Version de Docling compatible | 2.154.0 |
| Modo de tabla soportado | Fast (con texto embebido en el PDF) |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El bundle no entrena nada nuevo: empaqueta dos modelos preexistentes del proyecto Docling. Por un lado, TableFormer V1 en su variante Fast, un modelo especializado en reconocer la estructura de tablas (filas, columnas, celdas y cabeceras) a partir de la region de imagen recortada del documento. Por otro, Heron, el modelo de analisis de layout que segmenta la pagina en bloques (texto, tablas, figuras) antes de pasar cada region al extractor correspondiente.

Los pesos son byte a byte identicos a los de los repositorios upstream `docling-project/docling-models` (rama de TableFormer Fast) y `docling-project/docling-layout-heron`, referenciados por commit en la model card. No hay cuantizacion, destilacion ni ajuste fino: la unica intervencion del autor es la seleccion del subconjunto de ficheros que el modo Fast carga en tiempo de ejecucion, eliminando los artefactos de Accurate y OCR que engordan la cache estandar.

## Capacidades

- Reconocimiento de estructura de tablas en PDFs con capa de texto embebida.
- Deteccion y segmentacion de layout de pagina mediante Heron.
- Conversion a Markdown y JSON a traves de la CLI de Docling.
- Funcionamiento completamente offline una vez descargados los artefactos.
- Integracion nativa con Docling 2.154.0 mediante `--artifacts-path`.
- Sin dependencia de servicios externos ni llamadas de red en inferencia.
- No incluye OCR: no procesa documentos escaneados sin texto.
- No incluye el modo Accurate de extraccion de tablas.

## Casos de uso

- Despliegue en sistemas air-gapped: se descargan los 317 MB en una maquina con red y se copian al entorno aislado, donde Docling opera sin acceso a internet usando `--artifacts-path`.
- Reduccion de tamano de imagen de contenedor: al recortar 213 MB respecto a la cache estandar, el bundle baja el peso de las imagenes Docker de pipelines de conversion documental.
- Extraccion de tablas de informes financieros: los 34 documentos de prueba incluyen informes anuales, un escenario tipico de conversion de estados contables a Markdown o JSON estructurado.
- Procesamiento por lotes de documentacion administrativa: presupuestos y documentos publicos con texto embebido, donde el modo Fast ofrece latencia baja sin sacrificar la estructura de tablas.
- Pipelines de ingesta para RAG: convertir PDFs corporativos a Markdown con tablas preservadas antes de trocear y vectorizar, sin coste de OCR innecesario.
- Automatizacion en CI/CD: descarga reproducible de artefactos fijados por commit para tests de regresion de conversion documental.
- Entornos con ancho de banda limitado o facturacion por transferencia: la reduccion del 40,2% en la descarga inicial abarata el aprovisionamiento.

## Benchmarks y rendimiento

Los datos declarados por el autor en el model-index no son benchmarks de calidad, sino metricas de instalacion y cobertura. Se reproducen tal cual:

| Metrica | Valor | Verificado |
|---|---|---|
| Tamano del bundle Fast (MB) | 317,12 | No |
| Cache estandar de Docling (MB) | 530,00 | No |
| Paginas completas probadas (unidades) | 34 | No |

La prueba cubre tres informes anuales y cuatro paginas de estres de presupuestos de EE. UU., ejecutadas en Docling 2.154.0. La comparacion mide consistencia con el modelo Fast instalado, no exactitud frente a una referencia anotada. No se han publicado resultados de benchmarks de calidad (TEDS, mAP de layout u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; al tratarse de modelos de vision de layout y tablas, la huella es moderada y cabe holgadamente en GPUs consumer, aunque la model card no publica cifras.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte CUDA suficiente para Docling 2.154.0 en modo Fast deberia servir.
- GPU consumer: previsiblemente compatible con tarjetas de gama media, dado el tamano del bundle (317 MB) y la naturaleza de los modelos, si bien no hay confirmacion en la informacion disponible.
- CPU: Docling puede ejecutarse en CPU, con mayor latencia; no se publican cifras.
- Despliegue: CLI de Docling (`python -m pip install 'docling==2.154.0'`) con `hf download` para obtener los artefactos y `--artifacts-path` para apuntar al directorio local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Enfoque |
|---|---|---|---|---|
| strangelab/docling-tableformer-fast-offline | Bundle TableFormer Fast + Heron | 317,12 MB | CDLA Permissive 2.0 + Apache 2.0 | Offline, solo modo Fast con texto embebido |
| docling-project/docling-models (upstream) | Modelos completos Docling | Incluye Accurate, Fast y OCR | CDLA Permissive 2.0 | Referencia oficial, mayor tamano |
| docling-project/docling-layout-heron | Modelo de layout | no disponible | Apache 2.0 | Solo segmentacion de layout |

La diferencia frente al upstream no es de capacidad sino de empaquetado: este bundle recorta los artefactos no usados por el modo Fast. Para modo Accurate o documentos escaneados hay que recurrir a la configuracion estandar de Docling.

## Limitaciones y advertencias

- Solo cubre el modo Fast con PDFs que tengan texto embebido; no sirve para escaneos sin capa de texto ni para el modo Accurate.
- No incluye OCR; los documentos imagen requieren la configuracion estandar de Docling.
- Las metricas del model-index estan marcadas como no verificadas y miden instalacion y cobertura, no calidad de extraccion.
- La prueba se limita a 34 paginas de siete documentos; la cobertura es reducida y no garantiza comportamiento en dominios muy distintos.
- Dependencia estricta de Docling 2.154.0: otras versiones pueden esperar rutas o ficheros diferentes.
- Sin datos publicados de sesgos, alucinacion o rendimiento multilingue; al ser un extractor de estructura, el riesgo principal es de errores de segmentacion en tablas complejas.
- Licencias combinadas: TableFormer bajo CDLA Permissive 2.0 y Heron bajo Apache 2.0; conviene revisar ambas para uso comercial.
- Popularidad muy baja (87 descargas, 1 like) y autor no oficial; para produccion critica es preferible validar contra los repositorios upstream.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/docling-tableformer-fast-offline
- Model card (commit referenciado): https://huggingface.co/strangelab/docling-tableformer-fast-offline/blob/3a436d305963f09f2e5e2fcd66c38e9b2f6b30be/README.md
- Heron layout model (Apache 2.0): https://huggingface.co/docling-project/docling-layout-heron/tree/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8
- TableFormer V1 Fast (CDLA Permissive 2.0): https://huggingface.co/docling-project/docling-models/tree/fc0f2d45e2218ea24bce5045f58a389aed16dc23/model_artifacts/tableformer/fast
- Documentacion de Docling para uso offline: https://docling-project.github.io/docling/usage/advanced_options/#model-prefetching-and-offline-usage
