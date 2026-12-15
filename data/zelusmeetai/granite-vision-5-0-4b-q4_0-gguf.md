# zelusmeetai/granite-vision-5.0-4b-Q4_0-GGUF

## Resumen

`zelusmeetai/granite-vision-5.0-4b-Q4_0-GGUF` es una cuantización pura Q4_0 en formato GGUF del modelo multimodal `ibm-granite/granite-vision-5.0-4b` de IBM. El objetivo de esta conversión es doble: por un lado, ofrecer todos los pesos de bloque en Q4_0 (sin mezcla de tipos), requisito del backend Hexagon (NPU) de llama.cpp y de las pruebas de GPU del autor; por otro, reducir el tamaño del modelo a unos 1,9 GB para permitir inferencia en dispositivos móviles.

El modelo base es un modelo de visión-lenguaje de aproximadamente 3.400 millones de parámetros (3.402.836.480 según los metadatos del Hub), empaquetado junto a un proyector de visión (`mmproj`) que se distribuye en dos variantes: bf16 (1,16 GB) y Q8_0 (0,75 GB). La cuantización se generó con `llama-quantize` de llama.cpp (release b13042) a partir del GGUF Q8_0 oficial de IBM, usando `--allow-requantize --pure`.

Es relevante porque demuestra un flujo de cuantización reproducible y verificable (con hashes SHA-256 publicados) orientado a ejecución on-device, un caso de uso creciente para modelos de visión en móviles y edge computing. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de visión-lenguaje; detalles de arquitectura no incluidos en la información proporcionada) |
| Parametros totales | 3.402.836.480 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (pesos del modelo); proyector de visión en bf16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO para el modelo base `ibm-granite/granite-vision-5.0-4b`. La model card de esta cuantización no describe el entrenamiento del modelo original.

La innovación técnica de esta ficha es el proceso de cuantización: se parte del GGUF Q8_0 oficial (`ibm-granite/granite-vision-5.0-4b-GGUF`, commit `ece35908dd121d0c881e24aab3808aac13653b67`) y se aplica `llama-quantize --allow-requantize --pure ... Q4_0` con llama.cpp b13042, forzando que todos los pesos de bloque queden en Q4_0. El proyector de visión se copia sin cambios desde el repositorio fuente (bf16) y se genera una versión Q8_0 adicional para teléfonos. Se publican hashes SHA-256 de los tres ficheros.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto (modelo de visión-lenguaje).
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecución on-device mediante llama.cpp, incluyendo el backend Hexagon (NPU) de Qualcomm.
- Capacidades de tool calling, agentes, matemáticas o código: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia de visión en móviles con NPU Qualcomm: el formato Q4_0 puro es el que exige el backend Hexagon de llama.cpp; el modelo de 1,9 GB más el proyector Q8_0 (0,75 GB) cabe en memoria de un smartphone de gama alta para tareas de descripción de imágenes o VQA offline.
- Asistente visual sin conexión: al ejecutarse con llama.cpp en local, permite responder preguntas sobre fotos o capturas sin enviar datos a la nube, útil en escenarios de privacidad.
- Pruebas de auto-verificación en GPU: el autor indica que este fichero se usa en su self-test de GPU; sirve como referencia reproducible para validar kernels de cuantización Q4_0.
- Prototipado de pipelines multimodales en edge: desarrolladores que necesitan un VLM pequeño con licencia Apache-2.0 pueden integrarlo en aplicaciones de escritorio o embebidas con llama.cpp.
- Clasificación y extracción de información de documentos escaneados en local: el modelo puede recibir una imagen y devolver texto estructurado, aunque la calidad concreta no está documentada en la información disponible.
- Evaluación comparativa de cuantizaciones: al publicarse los hashes y el comando exacto, es útil como punto de partida para medir la pérdida de calidad de Q4_0 frente a Q8_0 en tareas de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para los pesos Q4_0 más 0,75 GB (proyector Q8_0) o 1,16 GB (proyector bf16), más overhead de contexto y activaciones; el total ronda los 3-4 GB en la configuración Q8_0 del proyector.
- GPU recomendadas: no disponible en la información proporcionada; el caso objetivo declarado es NPU Hexagon de Qualcomm y ejecución on-device.
- Cabe en GPU de consumo: sí, por tamaño (por debajo de 4 GB), aunque no se especifican modelos concretos de GPU en la documentación.
- Opciones de despliegue: llama.cpp (incluido backend Hexagon); otros motores no mencionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zelusmeetai/granite-vision-5.0-4b-Q4_0-GGUF | 3,4 B | no disponible | Apache-2.0 | GGUF Q4_0 puro | Cuantización de terceros, 761 descargas |
| ibm-granite/granite-vision-5.0-4b | 3,4 B | no disponible | Apache-2.0 | safetensors (original) | Modelo base oficial de IBM |
| ibm-granite/granite-vision-5.0-4b-GGUF | 3,4 B | no disponible | Apache-2.0 | GGUF (Q8_0 y mixto) | GGUF oficial; mezcla tipos de bloque |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni evaluación cualitativa de la cuantización Q4_0 frente al modelo original.
- La cuantización Q4_0 introduce pérdida de precisión respecto a Q8_0 o bf16; no se han publicado métricas de degradación.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues en producción.
- El repositorio fuente declara Apache-2.0 pero no incluye fichero LICENSE; el autor añade el texto canónico de Apache-2.0, lo que conviene verificar antes de uso comercial.
- Es una cuantización de terceros, no oficial de IBM; para producción conviene contrastar con el GGUF oficial.
- El proyector de visión debe cargarse junto al modelo; olvidarlo impide el procesamiento de imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/granite-vision-5.0-4b-Q4_0-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- GGUF oficial de IBM: https://huggingface.co/ibm-granite/granite-vision-5.0-4b-GGUF
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
