# strangelab/docling-tableformer-accurate-offline

## Resumen

Docling Accurate TableFormer for offline PDF tables es un paquete de artefactos de modelos empaquetados para su uso con la librería Docling, orientado a la conversion de documentos PDF con texto embebido a Markdown y JSON sin acceso a red. Lo publica el usuario strangelab en Hugging Face y no entrena pesos nuevos: agrupa el detector de layout Heron y los pesos TableFormer V1 Accurate, ambos desarrollados originalmente por IBM Research y distribuidos por el proyecto Docling. El repositorio ocupa 0,4 GB y su contenido es byte a byte identico a los checkpoints oficiales.

El problema que resuelve es operativo: la cache estandar de Docling descarga 530,00 MB de archivos de modelo y contenido asociado, mientras que este bundle concentra 384,43 MB con solo lo necesario para el pipeline de tablas en modo Accurate. Segun la model card, en Docling 2.154.0 sobre CPU Apple M4 genero Markdown y celdas de tabla identicos a la cache estandar en 30 paginas completas (18 con tablas marcadas y 12 de prosa como control) de tres memorias anuales, con la red desactivada.

No es un modelo generativo ni un LLM: es un conjunto de pesos de vision para reconocimiento de estructura de tablas y deteccion de layout, con pipeline image-to-text. Su relevancia actual esta en despliegues air-gapped, entornos con cuotas de descarga restringidas y pipelines de conversion documental que necesitan resultados reproducibles y auditables con licencias permisivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de layout Heron mas TableFormer V1 Accurate (vision para estructura de tablas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa paginas de PDF, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos originales, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (el reconocimiento es visual y estructural, no linguistico) |
| Licencia | CDLA Permissive 2.0 (TableFormer) y Apache 2.0 (Heron) |
| Formato de pesos | safetensors, con archivos de configuracion y manifiesto de artefactos |
| Tamano del bundle | 384,43 MB (frente a 530,00 MB de la cache estandar de Docling) |
| Libreria de uso | docling (probado con la version 2.154.0) |
| Pipeline declarado | image-to-text |
| Modelos base | docling-project/docling-layout-heron y docling-project/docling-models |

## Arquitectura y entrenamiento

El bundle combina dos componentes de vision ya entrenados por IBM Research. Heron es el detector de layout que localiza y clasifica regiones de la pagina (texto, tablas, figuras), y TableFormer V1 Accurate es el modelo de reconocimiento de estructura de tablas que reconstruye filas, columnas y celdas combinadas a partir de la region detectada. La variante Accurate prioriza fidelidad de estructura sobre velocidad, en contraposicion al modo Fast del mismo pipeline.

No se ha realizado entrenamiento adicional: la model card afirma que los checkpoints y las configuraciones son byte a byte identicos a los publicados por IBM Research, y el config.json actua como manifiesto con las revisiones y hashes de los archivos originales. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo ajuste por RLHF o DPO, algo esperable al no tratarse de un modelo de lenguaje. La innovacion practica del paquete es el empaquetado reproducible y el uso offline mediante el parametro `--artifacts-path` de Docling.

## Capacidades

- Deteccion de layout de pagina en PDFs con texto embebido mediante el modelo Heron.
- Reconocimiento de estructura de tablas en modo Accurate: filas, columnas y celdas, con salida en Markdown y JSON.
- Conversion de documentos completa a traves de la CLI de Docling (`--to md --to json`).
- Funcionamiento sin red: el bundle permite ejecutar el pipeline con acceso a red desactivado.
- Reproducibilidad verificable: manifiesto de artefactos con revisiones y hashes de los archivos originales.
- No incluye capacidades de OCR: la model card indica que para paginas escaneadas hay que usar la configuracion habitual de modelos de Docling.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales mas alla de la interpretacion visual de la pagina.

## Casos de uso

- Despliegues air-gapped en banca o administracion publica: el bundle se descarga una vez y se sirve desde un directorio local con `--artifacts-path`, de modo que el pipeline de conversion de memorias anuales o informes regulatorios funciona sin conexion y sin depender de la cache de Hugging Face.
- Extraccion de tablas financieras a Markdown: sobre PDFs con texto embebido, el modo Accurate reconstruye la estructura de tablas de informes anuales, adecuado para alimentar procesos de analisis de estados contables donde la fidelidad de celdas es critica.
- Construccion de pipelines RAG documentales: la salida JSON con estructura de tablas preservada permite indexar contenido tabular junto al texto, mejorando la recuperacion en asistentes sobre documentacion tecnica o contractual.
- Estandarizacion de conversiones en CI/CD: al fijar la version de Docling (2.154.0) y el bundle de artefactos, los equipos obtienen resultados reproducibles entre entornos, util para tests de regresion sobre corpus de PDFs.
- Migracion de repositorios documentales: conversion masiva de archivos PDF con texto nativo a Markdown para wikis internas o bases de conocimiento, sin coste de OCR al no requerir paginas escaneadas.
- Auditoria y compliance de licencias: al combinar CDLA Permissive 2.0 y Apache 2.0 con pesos identicos a los oficiales, el paquete simplifica la revision legal en productos comerciales que integran Docling.
- Optimizacion de ancho de banda en flotas de conversion: sustituir la cache estandar de 530,00 MB por un bundle de 384,43 MB reduce el trafico en despliegues con muchos nodos o con cuotas de descarga limitadas.

## Benchmarks y rendimiento

La model card no publica metricas de precision tipo TEDS, mAP ni latencia. El unico resultado cuantitativo disponible es la equivalencia funcional con la cache estandar:

| Prueba (Docling 2.154.0, CPU Apple M4) | Resultado |
|---|---|
| Paginas evaluadas | 30 (18 con tablas marcadas y 12 de prosa como control) |
| Documentos de origen | 3 memorias anuales |
| Salida Markdown y celdas de tabla frente a cache estandar | identica |
| Tamano del bundle | 384,43 MB |
| Tamano de la cache estandar | 530,00 MB |
| Acceso a red durante la conversion | desactivado en ambas rutas |

No se han publicado resultados de benchmarks de precision o latencia en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; por el tamano del bundle (384,43 MB) el pipeline cabe holgadamente en GPUs de consumo, aunque la prueba documentada se ejecuto en CPU.
- GPU recomendadas: no disponibles; cualquier GPU con soporte para PyTorch es suficiente en terminos de memoria, pero no hay datos de rendimiento por modelo.
- CPU: validado en Apple M4, sin cifras de latencia publicadas.
- Cabe en GPU de consumo: si, por el tamano de los pesos; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: CLI de Docling 2.154.0 con `--artifacts-path`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| strangelab/docling-tableformer-accurate-offline | Bundle de artefactos Docling (Heron + TableFormer V1 Accurate) | 384,43 MB | no aplica | CDLA Permissive 2.0 + Apache 2.0 | Offline, reproducible, sin OCR |
| docling-project/docling-models (TableFormer Accurate original) | Pesos oficiales de IBM Research | no disponible | no aplica | CDLA Permissive 2.0 | Requiere descarga desde la cache estandar |
| docling-project/docling-layout-heron | Detector de layout oficial | no disponible | no aplica | Apache 2.0 | Componente incluido en este bundle |
| Modo Fast de Docling | Pipeline alternativo de tablas | no disponible | no aplica | segun Docling | Menor fidelidad estructural que Accurate, segun la documentacion de Docling |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre PDFs con texto embebido: no incluye OCR, por lo que las paginas escaneadas requieren la configuracion estandar de modelos de Docling.
- No es un modelo de lenguaje: no genera texto libre, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es erronea.
- La equivalencia con la cache estandar se verifico en un unico entorno (Docling 2.154.0, CPU Apple M4, 30 paginas de 3 memorias anuales); no hay evidencia publicada sobre otros dominios documentales.
- Dependencia de version: el bundle se valida con Docling 2.154.0 y podria requerir actualizacion si cambia el formato de artefactos en versiones futuras.
- Riesgo de alucinacion estructural: como todo modelo de reconocimiento de tablas, puede producir errores en tablas muy densas, con celdas combinadas complejas o con lineas tenues; no se han publicado tasas de error.
- Sesgos: no documentados; al ser un modelo visual, los sesgos linguisticos no aplican, pero el rendimiento puede degradarse con layouts poco frecuentes en los datos de entrenamiento originales.
- Licencias: CDLA Permissive 2.0 y Apache 2.0 permiten uso comercial, pero conviene revisar ambas en funcion del componente utilizado y conservar los archivos de licencia incluidos en el repositorio.
- Idiomas: no declarados; el reconocimiento es estructural, pero la calidad del texto extraido depende del PDF de origen, no del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/docling-tableformer-accurate-offline
- Modelo base Heron (layout): https://huggingface.co/docling-project/docling-layout-heron/tree/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8
- Modelo base TableFormer V1 Accurate: https://huggingface.co/docling-project/docling-models/tree/fc0f2d45e2218ea24bce5045f58a389aed16dc23/model_artifacts/tableformer/accurate
- Documentacion de Docling sobre uso offline: https://docling-project.github.io/docling/usage/advanced_options/#model-prefetching-and-offline-usage
