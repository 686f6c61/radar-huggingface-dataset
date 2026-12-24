# Xeiron/muse-glimmer-1.5-30b-xeiron

## Resumen

Muse-Glimmer-1.5-30B XEIRON es una cuantizacion experimental del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Xeiron (organizacion vinculada al proyecto XEIRON de Axel Rocholl Gullon). El modelo base es un image-text-to-text de 30.000 millones de parametros; esta version aplica cuantizacion polar sobre el toro de Clifford y almacena los pesos en un formato binario propio llamado `.xeiron`, que no es compatible con `transformers` de forma nativa.

El paquete incluye tres componentes en un unico archivo: el modelo de texto con bits por peso variables (entre 2,73 y 4,80 bpp segun la variante), un codificador de vision cuantizado a 4 bits (aproximadamente 1,03 GB) y un modelo draft DFlash-2 para decodificacion especulativa a 3 bits con algunas capas a 6 bits (aproximadamente 1,21 GB). Se distribuyen cinco variantes que ocupan entre 11,77 GB y 18,98 GB, pensadas para ejecutarse en GPUs de consumo como la RTX 5070 Ti de 16 GB.

Su relevancia radica en que demuestra una via alternativa de cuantizacion sub-4-bit con decodificacion especulativa integrada, con metricas de fidelidad frente a BF16 publicadas (KL divergence y coincidencia de token top-1) y velocidades medidas en hardware consumer. Es un lanzamiento inicial y experimental, con cero descargas y cero likes en el momento de la consulta, y sin evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con modelo draft DFlash-2 para decodificacion especulativa; detalles internos de la arquitectura del modelo base no disponibles |
| Parametros totales | 30.000 millones (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens en las pruebas publicadas; el autor menciona turnos largos de hasta 100K no medidos todavia |
| Tipos de cuantizacion | Cuantizacion polar en el toro de Clifford (formato `.xeiron`), con 2,73 / 3,45 / 3,89 / 4,50 / 4,80 bits por peso en el modelo de texto; vision a 4 bits; draft a 3 bits con capas a 6 bits |
| Idiomas soportados | Ingles y espanol (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (formato binario propietario de XEIRON; no compatible con `transformers` sin el codigo del proyecto) |

Tamano del repositorio en Hugging Face: 78,8 GB (los cinco archivos `.xeiron` suman aproximadamente 78,77 GB).

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta que procesa imagen y texto (pipeline `image-text-to-text`). Sobre ese base, XEIRON aplica una cuantizacion polar en geometria de toro de Clifford con angulos, descrita en el preprint *XEIRON: AI Tensor Quantization in Transformed Space* (version 1.0.0, Zenodo, DOI 10.5281/zenodo.24864290). El archivo `.xeiron` empaqueta en un solo contenedor el modelo de texto con bits por peso variables, el codificador de vision a 4 bits y un modelo draft DFlash-2 para decodificacion especulativa a 3 bits (con algunas capas a 6 bits). Vision y draft son identicos en las cinco variantes; el sufijo `A<n>-<S|L>` y los bits por peso se refieren solo al modelo de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta ficha es doble: la cuantizacion polar en el toro de Clifford como alternativa a los esquemas habituales (GPTQ, AWQ, bitsandbytes) y la integracion de un draft model especulativo dentro del mismo archivo, lo que permite acelerar la generacion sin un segundo artefacto separado.

## Capacidades

- Generacion de texto y razonamiento en ingles y espanol.
- Procesamiento de imagen y texto (image-text-to-text): el codificador de vision va incluido a 4 bits.
- Decodificacion especulativa mediante el draft DFlash-2 incluido, con incrementos de velocidad medidos de hasta aproximadamente un 74 % (67,6 a 117,5 tokens/s en la variante A2-L).
- Ejecucion local en GPU consumer NVIDIA de 16 GB (RTX 5070 Ti) con contexto de 8192 tokens en las variantes A2-L, A3-S y A3-L.
- No se documenta soporte de tool calling, function calling, modo agente ni modo de razonamiento explicito en la informacion disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Despliegue local de un modelo multimodal de 30B en una GPU de 16 GB: las variantes A3-S (14,27 GB) y A3-L (15,82 GB) caben en una RTX 5070 Ti con contexto de 8192 tokens, lo que permite ejecutar un modelo de vision-lenguaje de gran tamano sin infraestructura de servidor.
- Prototipado de aplicaciones de descripcion de imagenes y respuesta visual: el pipeline image-text-to-text con codificador de vision a 4 bits permite construir demos de VQA o captioning en estacion de trabajo local.
- Investigacion sobre cuantizacion sub-4-bit: las cinco variantes con sus curvas de KL divergence frente a BF16 (de 0,2105 en A2-L a 0,0110 en A4-L sobre el corpus c1) sirven como banco de pruebas para estudiar el compromiso entre compresion y fidelidad.
- Evaluacion de decodificacion especulativa integrada: el draft DFlash-2 incluido en el mismo archivo permite medir el impacto de la decodificacion especulativa en throughput (por ejemplo, 53,1 frente a 88,3 tokens/s en A3-L) sin gestionar artefactos adicionales.
- Experimentacion con el formato `.xeiron` y el servidor local de XEIRON: el proyecto incluye scripts de lanzamiento (`launch_server_auto.bat`), seleccion automatica de contexto, vision y draft segun la VRAM libre, y herramientas de verificacion de integridad con firma Ed25519.
- Generacion de texto en espanol: el modelo declara soporte de espanol, lo que lo hace apto para tareas de generacion y comprension en ese idioma, aunque no hay evaluaciones publicadas especificas por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas propias de fidelidad frente a BF16 (KL divergence y porcentaje de posiciones con el mismo token top-1, sobre 40 ventanas de 1024 tokens) y de velocidad en una RTX 5070 Ti:

| Version | KLD c1 | Mismo token c1 | KLD c2 | Mismo token c2 | Tokens/s sin draft | Tokens/s con draft |
|---|---|---|---|---|---|---|
| A2-L | 0,2105 | 79,4 % | 0,3241 | 78,1 % | 67,6 | 117,5 |
| A3-S | 0,0591 | 88,6 % | 0,1357 | 86,9 % | 56,8 | 94,2 |
| A3-L | 0,0373 | 90,9 % | 0,0847 | 89,5 % | 53,1 | 88,3 |
| A4-S | 0,0149 | 94,0 % | 0,0406 | 93,1 % | 44,8 (1) | no cabe |
| A4-L | 0,0110 | 95,0 % | 0,0228 | 94,4 % | 41,4 (2) | no cabe |

`c1` es el corpus habitual del autor y `c2` un corpus independiente (Wikipedia). (1) Medido durante las tareas con contexto 4096 y sin vision, pico de 15.612 MiB; la prueba de velocidad no termino por falta de memoria. (2) Medido con la tarjeta llena (16.303 MiB); el servidor rechaza cargar A4-L en 16 GB.

Resultados de tareas (39 tareas autoverificadas, una sola pasada, por lo que las diferencias pequenas no son concluyentes):

| Version | Tareas sin draft | Tareas con draft |
|---|---|---|
| A2-L | 36/39 | 34/39 |
| A3-S | 38/39 | 39/39 |
| A3-L | 39/39 | 39/39 |
| A4-S | 38/39 | no cabe |
| A4-L | no cabe | no cabe |

## Requisitos de hardware

- VRAM estimada segun el tamano de archivo: A2-L 11,77 GB, A3-S 14,27 GB, A3-L 15,82 GB, A4-S 17,93 GB y A4-L 18,98 GB (tamanos totales del archivo en GB decimales, incluyendo vision y draft).
- En una RTX 5070 Ti de 16 GB con contexto 8192 y sin vision caben A2-L, A3-S y A3-L con draft (A3-L muy justo). A4-S solo carga forzado, con contexto corto y sin vision, y responde muy despacio; A4-L es rechazado por el servidor en 16 GB.
- GPU recomendadas: el autor solo ha probado en una RTX 5070 Ti de 16 GB; no hay datos de otros modelos de GPU (A100, H100, RTX 4090, etc.). A4-S y A4-L requieren mas de 16 GB, pero no se han probado en tarjetas mayores.
- Requisito de plataforma: GPU NVIDIA y el codigo XEIRON; los archivos `.xeiron` no funcionan con `transformers` por si solos. El flujo documentado es Windows (`setup.bat`, `launch_server_auto.bat`), con scripts de verificacion tambien para Linux.
- Dependencias: el proyecto fija `transformers==5.25.0` en `requirements.txt`.
- Opciones de despliegue: servidor local propio del proyecto XEIRON (`launch_server_auto.bat`), con parametros `--ctx`, `--vision off|demanda|residente` y `--variant normal|dflash`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en RTX 5070 Ti, contexto 8192 (4096 en A4-S y A4-L): entre 41,4 y 67,6 tokens/s sin draft y entre 88,3 y 117,5 tokens/s con draft en las variantes que caben. La latencia no se publica.

## Comparativa con modelos similares

No se dispone de comparaciones con otros formatos de cuantizacion ni con modelos comparables en la informacion proporcionada; el propio autor indica que no hay comparacion con otros formatos y que las comparaciones independientes son bienvenidas. Como referencia interna, la comparativa entre las cinco variantes de este mismo modelo es la siguiente:

| Version | Tamano (GB) | Bits/peso (texto) | KLD c1 | Tokens/s sin draft | Tokens/s con draft | Cabe en 16 GB |
|---|---|---|---|---|---|---|
| A2-L | 11,77 | 2,73 | 0,2105 | 67,6 | 117,5 | Si |
| A3-S | 14,27 | 3,45 | 0,0591 | 56,8 | 94,2 | Si |
| A3-L | 15,82 | 3,89 | 0,0373 | 53,1 | 88,3 | Si (muy justo) |
| A4-S | 17,93 | 4,50 | 0,0149 | 44,8 | no cabe | Solo forzado |
| A4-L | 18,98 | 4,80 | 0,0110 | 41,4 | no cabe | No |

## Limitaciones y advertencias

- Lanzamiento inicial y experimental: el autor lo etiqueta explicitamente como primera version experimental, con cero descargas y cero likes en el momento de la consulta.
- Dependencia de codigo externo: los archivos `.xeiron` no funcionan con `transformers` de forma nativa; requieren el codigo XEIRON y una GPU NVIDIA. El proyecto fija `transformers==5.25.0`.
- Fidelidad limitada en las variantes mas comprimidas: A2-L presenta una KL divergence de 0,2105 frente a BF16 en el corpus c1 y solo un 79,4 % de coincidencia de token top-1, lo que implica degradacion perceptible de la calidad.
- Evaluacion incompleta: no se han medido el uso con mas imagenes, el consumo de memoria mientras Windows usa la misma tarjeta, turnos largos (hasta 100K) ni uso agente. Las tareas se ejecutaron una sola vez, por lo que las diferencias pequenas no son concluyentes.
- Sin benchmarks estandar ni evaluacion independiente: no hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros formatos de cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de un modelo cuantizado a baja precision, la degradacion de fidelidad frente a BF16 es un factor de riesgo adicional en produccion.
- Restricciones de licencia: el modelo base y el draft de Meta se publican bajo Apache 2.0, y la model card indica que la obra derivada modificada mantiene esa licencia; no obstante, el texto de la seccion de licencia aparece truncado en la informacion disponible, por lo que conviene verificar los terminos completos antes de uso comercial.
- No es un producto oficial de Meta ni esta respaldado por Meta; es una obra derivada modificada.
- Idiomas: solo ingles y espanol declarados; no hay evaluaciones por idioma.
- Integridad de los archivos: el autor recomienda verificar cada archivo con la herramienta del repositorio oficial (firma Ed25519, clave publica `eea050f4701fc3b210aecaa292414d1ae1cb8208c4a21ac0086208cdc120b948`) y descargar la herramienta solo desde el repositorio, nunca desde una descarga de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/muse-glimmer-1.5-30b-xeiron
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Organizacion Xeiron en Hugging Face: https://huggingface.co/Xeiron
- Repositorio GitHub del proyecto: https://github.com/Aishor/xeiron
- Documentacion del servidor local: https://github.com/Aishor/xeiron/blob/main/docs/local-llm-server.md
- Preprint XEIRON (Zenodo): https://doi.org/10.5281/zenodo.24864290
- Material de evaluacion y reporte: carpetas `evaluation/` y `report/` del repositorio del modelo en Hugging Face
