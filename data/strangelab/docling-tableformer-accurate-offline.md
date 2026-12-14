# strangelab/docling-tableformer-accurate-offline

## Resumen

docling-tableformer-accurate-offline es un paquete de artefactos de modelos publicado por strangelab para ejecutar el pipeline de conversion de documentos Docling en modo totalmente offline. No es un modelo entrenado desde cero: agrupa los pesos originales de IBM Research para Docling, concretamente el detector de layout Heron y el reconocedor de estructura de tablas TableFormer V1 en variante Accurate, empaquetados para su uso con `--artifacts-path` sin acceso a red.

El problema que resuelve es operativo: Docling, por defecto, descarga sus modelos desde Hugging Face en la primera ejecucion, lo que complica despliegues en entornos aislados, con requisitos de reproducibilidad o con ancho de banda limitado. Este bundle fija las revisiones exactas y reduce el peso de la descarga de 530 MB (cache estandar) a 384,43 MB, manteniendo la salida identica.

Es relevante para equipos que procesan PDFs con tablas en produccion y necesitan pipelines deterministas y auditables. El autor declara paridad byte a byte con los checkpoints oficiales y equivalencia de Markdown y celdas de tabla en las 30 paginas de su panel de prueba, ejecutado sobre Docling 2.154.0 en CPU Apple M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Docling con detector de layout Heron y reconocedor de estructura de tablas TableFormer V1 (Accurate) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa paginas de documento, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision original) |
| Idiomas soportados | no disponible (depende del texto embebido en el PDF y de la configuracion de Docling) |
| Licencia | CDLA Permissive 2.0 y Apache 2.0 (componentes separados) |
| Formato de pesos | safetensors y ficheros de configuracion (repositorio de 0,4 GB) |

## Arquitectura y entrenamiento

El bundle no introduce entrenamiento propio. Combina dos componentes de vision para documentos: Heron, un detector de layout que localiza regiones (texto, tablas, figuras) en la imagen de la pagina, y TableFormer V1 Accurate, que reconstruye la estructura de tablas (filas, columnas, celdas y cabeceras) a partir de la region detectada. Ambos son modelos de IBM Research publicados en la organizacion docling-project y aqui se distribuyen con revisiones y hashes fijados en el manifiesto `config.json`.

El autor afirma que los ficheros de checkpoint y configuracion son byte-identicos a los originales. El valor anadido esta en el empaquetado: elimina contenido auxiliar de la cache estandar, reduce el tamano y permite ejecutar con red deshabilitada. La prueba de equivalencia se realizo con Docling 2.154.0, modo `--table-mode accurate` y `--no-ocr`, usando el texto nativo embebido en los PDFs.

## Capacidades

- Deteccion de layout de pagina en documentos PDF con texto embebido.
- Reconocimiento de estructura de tablas: filas, columnas, celdas combinadas y cabeceras.
- Conversion a Markdown y a JSON mediante la CLI de Docling.
- Ejecucion completamente offline con `--artifacts-path` y red deshabilitada.
- Reproducibilidad por revisiones y hashes fijados en el manifiesto de artefactos.
- Integracion con el ecosistema Docling (`docling==2.154.0`).
- No cubre OCR de paginas escaneadas: para eso hay que usar el setup estandar de Docling.
- No cubre el modo Fast de tablas: solo el pipeline Accurate.

## Casos de uso

- Despliegue en entornos air-gapped: instalacion del bundle en una imagen de contenedor y ejecucion de Docling sin salida a internet, util en banca, sector publico o defensa donde la descarga dinamica de modelos no esta permitida.
- Pipelines de extraccion de tablas financieras: conversion de informes anuales a Markdown o JSON con estructura de celdas preservada, apropiado por el modo Accurate y la paridad declarada en paginas de informes anuales.
- Reproducibilidad en auditoria documental: al fijar revisiones y hashes, dos ejecuciones separadas en el tiempo producen la misma salida, lo que facilita la trazabilidad en procesos regulados.
- Procesamiento por lotes de contratos y facturas con texto nativo: reduccion del peso de descarga (384,43 MB frente a 530 MB) y del tiempo de aprovisionamiento en flotas de workers.
- Ingesta para RAG sobre documentacion corporativa: conversion de PDFs a Markdown estructurado antes de trocear y vectorizar, manteniendo tablas legibles para el modelo generativo posterior.
- Validacion en CI: ejecucion del pipeline en tests de regresion sin dependencia de red, comparando salidas contra una linea base fija.
- Despliegue en hardware sin GPU: el autor valida el pipeline en CPU Apple M4, lo que permite ejecutarlo en portatiles y servidores sin acelerador.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Resultado |
|---|---|
| Paginas que coinciden con Markdown y celdas de tabla de la cache estandar | 30 de 30 |
| Paginas de tabla evaluadas | 18 |
| Paginas de prosa de control | 12 |
| Tamano del bundle Accurate | 384,43 MB |
| Descarga de la cache estandar de referencia | 530,00 MB |

El panel de prueba usa tres informes anuales originales, Docling 2.154.0, CPU Apple M4 y texto PDF nativo, con red deshabilitada en ambas conversiones. No se publican metricas de precision de deteccion, TEDS ni latencia.

## Requisitos de hardware

- VRAM: no aplica de forma estricta; el pipeline puede ejecutarse en CPU. En GPU, la huella es pequena frente a modelos generativos, pero no se publica cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor valida en CPU Apple M4.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del bundle (384,43 MB), aunque no hay medicion publicada.
- Despliegue: CLI de Docling con `--artifacts-path`; compatible con contenedores e imagenes offline. No esta pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Enfoque offline | Licencia |
|---|---|---|---|---|
| strangelab/docling-tableformer-accurate-offline | Bundle de artefactos Docling | 384,43 MB | Si, con revisiones fijadas | CDLA Permissive 2.0 y Apache 2.0 |
| docling-project/docling-models (TableFormer Accurate) | Pesos originales IBM | Incluye otros artefactos adicionales | Requiere descarga estandar | CDLA Permissive 2.0 |
| docling-project/docling-layout-heron | Detector de layout | no disponible | Requiere descarga estandar | Apache 2.0 |

La diferencia practica frente a los repositorios originales es el empaquetado: menor tamano, revisiones fijadas y ejecucion sin red. En calidad de salida, el autor declara paridad con la cache estandar en su panel de 30 paginas.

## Limitaciones y advertencias

- Solo cubre PDFs con texto embebido; no sustituye al pipeline OCR para documentos escaneados.
- Limitado al modo Accurate de tablas; el modo Fast requiere el setup estandar de Docling.
- La equivalencia se demuestra en 30 paginas de tres informes anuales, muestra pequena y no representativa de todos los dominios.
- Los resultados del model-index estan marcados como no verificados y proceden del propio autor.
- El bundle depende de la version de Docling: la validacion se hizo con 2.154.0 y no se garantiza con otras versiones.
- No se documentan sesgos ni tasas de error por tipo de tabla (tablas anidadas, sin lineas, multicolumna compleja).
- Uso comercial permitido bajo las licencias de origen, pero conviene revisar las condiciones de CDLA Permissive 2.0 y Apache 2.0 por componente.
- No es un modelo de lenguaje: no genera texto libre ni admite tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/docling-tableformer-accurate-offline
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/docling-tableformer-accurate-offline/blob/737c664b8dc8d2eacfee9b780449148839eef043/README.md
- Heron layout model (Apache 2.0): https://huggingface.co/docling-project/docling-layout-heron/tree/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8
- TableFormer V1 Accurate (CDLA Permissive 2.0): https://huggingface.co/docling-project/docling-models/tree/fc0f2d45e2218ea24bce5045f58a389aed16dc23/model_artifacts/tableformer/accurate
- Documentacion de Docling para uso offline: https://docling-project.github.io/docling/usage/advanced_options/#model-prefetching-and-offline-usage
