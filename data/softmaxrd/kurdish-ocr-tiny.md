# SoftMaxRD/Kurdish-OCR-Tiny

## Resumen

SoftMax Kurdish OCR Tiny es un modelo de reconocimiento optico de caracteres (OCR) especializado en documentos en kurdo sorani (codigo de idioma `ckb`), escrito en alfabeto arabe. Lo desarrolla SoftMaxRD y se distribuye como un unico fichero ONNX de reconocimiento de lineas de texto (`weights/rec_rtl.onnx`, 35 MB) acompanado de un pipeline de lectura de PDF e imagenes. Su proposito es resolver la transcripcion de documentos kurdo-sorani, un idioma con escasisima cobertura en herramientas OCR comerciales y de codigo abierto.

El modelo se presenta como una solucion ligera y rapida: funciona en CPU con ONNX Runtime y esta disenado para ejecutarse incluso en telefonos moviles. El pipeline lee documentos PDF o imagenes y devuelve el texto en orden de lectura, lo que simplifica su integracion en flujos de digitalizacion de archivos.

Tecnicamente deriva de Indra OCR y Surya OCR, ambos de Datalab, con un reconocedor de lineas adaptado a escritura de derecha a izquierda y cambios propios en el pipeline por parte de SoftMax. La informacion publica no detalla la arquitectura interna, el numero de parametros ni los datos de entrenamiento, por lo que varios campos de esta ficha quedan como no disponibles. Es relevante ahora por su enfoque en un idioma de bajos recursos y por su formato ONNX listo para produccion en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (reconocedor de lineas OCR en formato ONNX; derivado de Indra OCR y Surya OCR de Datalab) |
| Parametros totales | no disponible (peso del fichero `rec_rtl.onnx`: 35 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa lineas de texto de imagen, no secuencias de tokens de contexto largo) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | kurdo sorani (ckb), arabe (ar), ingles (en) |
| Licencia | Datalab OpenRAIL-M (`license: other`, `license_name: datalab-openrail-m`) |
| Formato de pesos | ONNX (`weights/rec_rtl.onnx`) |

## Arquitectura y entrenamiento

La informacion publicada no especifica la arquitectura interna del reconocedor (tipo de red, capas, atencion o CTC). Lo que si se indica es que el modelo deriva de Indra OCR y Surya OCR, proyectos de OCR de Datalab, y que SoftMax ha sustituido o adaptado el reconocedor de lineas para escritura de derecha a izquierda (de ahi el sufijo `rtl` en el nombre del fichero), ademas de modificar el pipeline de procesamiento. El modelo se ejecuta mediante ONNX Runtime, lo que sugiere una red exportada para inferencia en CPU.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO (poco habituales en OCR). Tampoco se detallan innovaciones tecnicas mas alla de la adaptacion del reconocedor a alfabeto arabe y la integracion con `pypdfium2` y `pymupdf` para extraer y renderizar paginas de PDF antes del reconocimiento.

## Capacidades

- Reconocimiento optico de caracteres sobre lineas de texto en kurdo sorani (ckb) con alfabeto arabe.
- Lectura de documentos PDF e imagenes, con salida de texto en orden de lectura.
- Soporte declarado de arabe (ar) e ingles (en), ademas del kurdo sorani.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Ejecucion en dispositivos de bajos recursos, incluidos telefonos moviles, gracias a su tamano reducido (35 MB de pesos).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de proposito general).
- No se documentan capacidades de vision mas alla del OCR, ni audio, ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de archivos administrativos en kurdo sorani: el pipeline lee PDFs escaneados y extrae el texto en orden de lectura, lo que permite indexar documentos historicos o censales sin transcripcion manual.
- Procesamiento documental en el movil: al ejecutarse en CPU con ONNX Runtime y pesar 35 MB, puede integrarse en aplicaciones Android o iOS para escanear y transcribir documentos sobre el terreno.
- Extraccion de texto en pipelines ETL sin GPU: en servidores sin aceleradores, el modelo permite procesar lotes de imagenes y PDFs con coste de infraestructura bajo.
- Preservacion linguistica y corpus: facilita la creacion de corpus digitales en kurdo sorani para investigacion linguistica o entrenamiento de otros modelos.
- Atencion al ciudadano en regiones kurdo-hablantes: transcripcion de formularios y documentos presentados en papel para su tramitacion electronica.
- Digitalizacion de prensa y publicaciones en alfabeto arabe: al declarar soporte de arabe, puede emplearse en documentos mixtos arabe-kurdo, con la cautela de validar la calidad en cada idioma.
- Automatizacion de archivos legales o academicos: conversion de expedientes en PDF a texto buscable para sistemas de gestion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU con ONNX Runtime.
- GPU: no requiere GPU. No se documentan requisitos de aceleracion.
- Dispositivos de consumo: cabe en cualquier ordenador convencional e incluso en telefonos moviles, segun el autor.
- Almacenamiento: aproximadamente 35 MB para el fichero de pesos `rec_rtl.onnx`; el repositorio completo ocupa 0,1 GB.
- Despliegue: ONNX Runtime con Python; dependencias declaradas `onnxruntime`, `numpy`, `opencv-python`, `pypdfium2` y `pymupdf`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMax Kurdish OCR Tiny | OCR de lineas | ckb, ar, en | ONNX | Datalab OpenRAIL-M | Hugging Face |
| Surya OCR (Datalab) | OCR completo (deteccion + reconocimiento + layout) | multilingue | no disponible en esta ficha | no disponible en esta ficha | GitHub / Hugging Face |
| Indra OCR (Datalab) | OCR | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Tesseract OCR | OCR clasico | multilingue (incluye kurdo con modelos de idioma) | binario / traineddata | Apache 2.0 | GitHub |

Los datos de Surya, Indra y Tesseract no provienen de la informacion proporcionada para este modelo y deben verificarse en sus respectivas fuentes. La ventaja diferencial de Kurdish OCR Tiny es su especializacion en kurdo sorani y su formato ONNX ligero para CPU; su desventaja es la ausencia de benchmarks publicados que permitan comparar su precision.

## Limitaciones y advertencias

- No se han publicado metricas de precision, recall ni tasas de error; la calidad real en documentos kurdo-sorani no puede verificarse con la informacion disponible.
- El modelo esta optimizado para lineas de texto; el pipeline asume documentos con estructura de lineas legible y puede degradarse con layouts complejos, tablas o manuscritos.
- El soporte de arabe e ingles esta declarado, pero no se documenta su calidad relativa frente al kurdo sorani; conviene validar por idioma.
- Riesgo de alucinacion o sustitucion de caracteres en OCR: los reconocedores pueden confundir grafemas similares en alfabeto arabe; se recomienda revision humana en documentos legales o criticos.
- La licencia Datalab OpenRAIL-M incluye restricciones de uso (use-based restrictions); es imprescindible revisar el fichero `LICENSE` antes de un uso comercial.
- El modelo no esta avalado por Datalab, segun indica el propio autor.
- No se documentan sesgos especificos, pero al derivar de un modelo base multilingue puede heredar sesgos de sus datos de entrenamiento originales, no publicados.
- No es un modelo generativo: no soporta conversacion, razonamiento ni tool calling, por lo que no debe emplearse fuera de tareas de OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Kurdish-OCR-Tiny
- Indra OCR (modelo base): https://huggingface.co/datalab-to/indra-ocr
- Surya OCR (repositorio): https://github.com/datalab-to/surya
