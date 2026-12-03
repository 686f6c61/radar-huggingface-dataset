# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

Gemma 4 E4B IT GGUF es una cuantización en formato GGUF del modelo google/gemma-4-E4B-it, publicada por Xylolabs. Se trata de una conversión orientada a inferencia local con llama.cpp, que permite ejecutar el modelo base en CPU, CUDA o Metal sin necesidad de infraestructura de GPU de datacenter. El modelo base es la variante instruct de la familia Gemma 4 de Google, con 7.518.069.290 parámetros totales (aproximadamente 7,5 mil millones).

La relevancia de esta publicación radica en el trabajo de cuantización: el autor incluye una matriz de importancia (`imatrix`) y publica métricas de divergencia KL y precisión top-1 frente a la referencia BF16 para cada nivel de cuantización, desde IQ2_M (3,55 GB) hasta Q6_K (7,07 GB). Esto permite elegir el compromiso entre tamaño y fidelidad con datos medidos, algo poco habitual en repositorios de cuantizaciones.

El repositorio ocupa 47,5 GB e incluye diez archivos GGUF, la matriz de importancia y gráficas de precisión. La licencia es Apache-2.0 y los idiomas declarados son inglés y coreano. La información disponible no detalla la arquitectura interna del modelo base ni sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; familia Gemma 4) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K, IQ2_M |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base google/gemma-4-E4B-it: no se especifica si es un transformer denso, un modelo de mezcla de expertos, híbrido o con mecanismos de atención lineal. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El único dato estructural confirmado es el recuento de parámetros del modelo base en safetensors: 7.518.069.290.

Lo que sí documenta esta publicación es el proceso de cuantización. El autor genera una matriz de importancia (`gemma-4-E4B-it.imatrix`, 8,89 MB) que se emplea en las cuantizaciones de tipo IQ para ponderar la precisión por tensor. Los archivos requieren llama.cpp release b12531 o posterior. El modelo soporta un modo de razonamiento activable mediante `--chat-template-kwargs '{"enable_thinking":false}'`, lo que indica que el modelo base incorpora un modo "thinking" que puede desactivarse para respuestas directas.

## Capacidades

- Generación de texto conversacional en formato instruct (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento ("thinking") activable o desactivable mediante parámetros de plantilla de chat.
- Soporte de plantilla Jinja en llama.cpp (`--jinja`), lo que habilita el uso de plantillas de chat completas.
- Idiomas: inglés y coreano según los metadatos del repositorio.
- Inferencia en CPU, CUDA y Metal mediante llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Despliegue local en estaciones de trabajo sin GPU de datacenter: con Q4_K_M (4,98 GB) el modelo cabe en GPUs de consumo y en CPU con RAM suficiente, lo que permite prototipar asistentes conversacionales en local.
- Asistencia conversacional en coreano e inglés: los idiomas declarados permiten usar el modelo en atención al cliente o asistentes internos para esos mercados, con la cuantización Q5_K_M (5,48 GB) como compromiso entre calidad y huella de memoria.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas de KL y top-1 publicadas por nivel permiten seleccionar la cuantización concreta según el presupuesto de memoria y la pérdida de fidelidad aceptable, sin necesidad de re-evaluar cada archivo.
- Razonamiento con modo thinking en tareas de análisis: activando el modo de razonamiento, el modelo puede emplearse en tareas que requieren pasos intermedios explícitos, y desactivándolo para respuestas directas de baja latencia.
- Integración en herramientas de escritorio y CLI: al ejecutarse con `llama-cli` y `llama-server`, encaja en asistentes de terminal, plugins de editores o servicios HTTP locales.
- Prototipado rápido con presupuesto de VRAM reducido: IQ2_M (3,55 GB) o Q2_K (3,64 GB) permiten probar el modelo en hardware modesto, aceptando la pérdida de precisión documentada (top-1 de 85,1 % y 86,6 % respectivamente en WikiText-2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de fidelidad de cuantización frente a BF16, que se reproducen a continuación para las cuantizaciones propias:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,545 GB | 0,145291 | 85,123 % | 0,120633 | 88,990 % | 0,138921 | 87,559 % |
| Q2_K | 3,643 GB | 0,116908 | 86,627 % | 0,097999 | 90,284 % | 0,114853 | 88,618 % |
| IQ3_M | 3,717 GB | 0,101507 | 87,417 % | 0,086792 | 90,873 % | 0,104041 | 89,147 % |
| Q3_K_M | 4,058 GB | 0,064535 | 89,745 % | 0,061062 | 91,863 % | 0,061970 | 91,382 % |
| IQ4_XS | 4,715 GB | 0,027604 | 93,299 % | 0,027729 | 94,676 % | 0,026384 | 94,304 % |
| Q4_K_S | 4,845 GB | 0,027684 | 93,275 % | 0,023422 | 95,078 % | 0,024669 | 94,627 % |
| Q4_K_M | 4,977 GB | 0,022757 | 94,020 % | 0,020117 | 95,412 % | 0,019967 | 95,020 % |
| Q5_K_S | 5,405 GB | 0,014282 | 95,020 % | 0,011529 | 96,343 % | 0,012316 | 96,098 % |
| Q5_K_M | 5,482 GB | 0,013250 | 95,319 % | 0,010749 | 96,578 % | 0,011395 | 96,255 % |
| Q6_K | 7,073 GB | 0,005638 | 96,961 % | 0,004307 | 98,108 % | 0,004469 | 97,549 % |

El autor incluye además una comparativa con cuantizaciones de Unsloth del mismo modelo base, en la que sus archivos presentan menor divergencia KL a igual tamaño (por ejemplo, Q4_K_M propio con KL de 0,022757 frente a 0,099003 de Unsloth Q4_K_M, ambos de 4,977 GB).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más el contexto. IQ2_M requiere unos 3,55 GB de pesos; Q4_K_M unos 4,98 GB; Q6_K unos 7,07 GB. Añadir margen para la caché KV según la longitud de contexto.
- GPU recomendadas: el autor cita explícitamente RTX 4090 y RTX 3090 (24 GB) en su tabla de asignación de archivos por hardware; la sección de esa tabla en la información disponible está truncada.
- GPU de consumo: sí cabe en GPUs de consumo. Las cuantizaciones Q4 e inferiores (3,55-4,98 GB) son viables en tarjetas de 8 GB o más; Q6_K (7,07 GB) requiere al menos 8-12 GB.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), release b12531 o posterior, con soporte CUDA (`-DGGML_CUDA=ON`), Metal y CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información disponible solo permite comparar con las cuantizaciones de Unsloth del mismo modelo base, no con otros modelos. Se comparan los archivos de igual tamaño:

| Modelo / cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Licencia |
|---|---:|---:|---:|---|
| Xylolabs Q4_K_M | 4,977 GB | 0,022757 | 94,020 % | Apache-2.0 |
| Unsloth Q4_K_M | 4,977 GB | 0,099003 | 87,044 % | Apache-2.0 (modelo base) |
| Xylolabs Q3_K_M | 4,058 GB | 0,064535 | 89,745 % | Apache-2.0 |
| Unsloth Q3_K_M | 4,058 GB | 0,269007 | 79,142 % | Apache-2.0 (modelo base) |
| Xylolabs IQ2_M | 3,545 GB | 0,145291 | 85,123 % | Apache-2.0 |
| Unsloth IQ2_M | 3,545 GB | 0,729897 | 66,819 % | Apache-2.0 (modelo base) |

No se dispone de datos para comparar con modelos de otros autores o familias.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo base; deben evaluarse antes de un despliegue en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de veracidad en la información disponible.
- Idiomas limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está documentado y no debería asumirse.
- Las cuantizaciones agresivas (IQ2_M, Q2_K, IQ3_M) pierden precisión de forma medible: top-1 en WikiText-2 entre 85,1 % y 87,4 %, frente a 96,9 % de Q6_K. Para producción se recomienda Q4_K_M o superior.
- La longitud de contexto del modelo base no está documentada; el ejemplo de ejecución usa `-c 8192`, pero no confirma el máximo soportado.
- Requiere llama.cpp b12531 o posterior; versiones anteriores pueden no cargar los archivos correctamente.
- La licencia Apache-2.0 se aplica según el repositorio; conviene verificar los términos del modelo base google/gemma-4-E4B-it antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/e4b620af19f02960dea7a3a81de7c5805aa3a333
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/LICENSE
