# Rumiii/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario Rumiii en Hugging Face. El modelo base es un transformer denso de 52 capas con aproximadamente 29.600 millones de parámetros (27.854.794.240 según los metadatos del Hub, incluyendo el codificador de visión ViT-G/14), pensado para tareas de programación, agentes locales, tool calling y comprensión de imágenes, capturas de pantalla, gráficos y documentos. El repositorio ofrece desde cuantizaciones de 3 bits hasta pesos BF16 completos (55,7 GB) más el fichero de proyección multimodal mmproj (3,85 GB).

La relevancia de esta publicación es que permite ejecutar localmente un modelo de casi 30B con una ventana de contexto de más de 1 millón de tokens, licencia Apache 2.0 y salida únicamente en texto, usando llama.cpp, Ollama, Docker Model Runner, LM Studio o Jan. Con cuantización Q4_K_M (16,9 GB) se puede servir en equipos con unos 20 GB de VRAM o memoria unificada, lo que lo sitúa en la franja de GPU de consumo de gama alta o de portátiles con memoria compartida.

Se trata de un modelo del 2026 (fecha de conocimiento hasta el 28 de febrero de 2026), con orientación declarada a uso comercial y de investigación. Los ficheros están generados con cuantización estática, sin matriz de importancia, y el autor advierte de que las pruebas de visión y de tool calling no se han realizado sobre estas cuantizaciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, con codificador de visión ViT-G/14 |
| Parametros totales | 29,6 B (incluyendo el codificador de visión); 27.854.794.240 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | GGUF: Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y BF16 sin cuantizar |
| Idiomas soportados | Ingles (etiqueta `en` en la model card; no se detallan otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors/BF16 en el directorio `BF16/` |
| Fecha de publicacion | Diciembre de 2026 |
| Corte de conocimiento | 28 de febrero de 2026 |
| Entrada / salida | Texto, imagen y vídeo (según aplicación) / texto |
| Fichero vision | `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` (3,85 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un codificador visual ViT-G/14, según la model card. No se especifica en la información disponible si emplea atención lineal, decodificación especulativa o alguna innovación concreta en el mecanismo de atención, ni el número de tokens de entrenamiento o la composición del dataset. Tampoco se detalla el proceso de alineación (RLHF, DPO u otro). Lo único que la model card indica sobre el entrenamiento es la fecha de corte de conocimiento (28 de febrero de 2026) y que el modelo está orientado a agentes, código y tool calling.

El repositorio distribuye únicamente cuantizaciones estáticas en GGUF, generadas sin matriz de importancia. Esto implica que la pérdida de calidad respecto a los pesos originales no está medida ni documentada para este modelo, y el autor remite a guías generales por formato. La cuantización Q4_K_M (4,8 bits por peso aproximadamente) está marcada como la recomendada para empezar.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`).
- Programación y tareas de código, con soporte de Python mediante el servidor en formato compatible con la API de OpenAI.
- Tool calling y function calling a través de llama-server con el flag `--jinja`.
- Uso como agente local, con sesiones de varios pasos y contexto de más de 1M de tokens.
- Entrada de imágenes a través de `llama-mtmd-cli` y del fichero `mmproj`, orientada a capturas de pantalla, gráficos y documentos.
- Entrada de vídeo según soporte de la aplicación cliente.
- Capacidades conversacionales etiquetadas como `conversational` y `agentic`.
- Razonamiento con etiquetas think y esfuerzo de razonamiento variable.
- Idioma principal: inglés.

## Casos de uso

- Agentes de programación locales: el modelo puede actuar como asistente de código en un bucle de varias iteraciones, leyendo archivos, ejecutando herramientas y editando ficheros, gracias a la ventana de 1M+ tokens que permite mantener el estado de un repositorio mediano en contexto.
- Atención al cliente automatizada sobre documentación: con el contexto de hasta 1 millón de tokens se pueden incluir manuales o bases de conocimiento completas en el prompt y responder consultas multi-turno sin recuperación externa, en equipos con la VRAM suficiente.
- Comprensión de capturas y gráficos: mediante `llama-mtmd-cli` o el servidor con el fichero `mmproj`, el modelo puede describir capturas de pantalla, extraer información de gráficos o resumir documentos escaneados en local, sin enviar datos a un servicio en la nube.
- Tool calling en pipelines internos: el servidor `llama-server` con `--jinja` expone una API compatible con OpenAI que permite integrar el modelo en flujos de automatización (consultas a bases de datos, APIs internas, generación de informes) ejecutados en una máquina propia.
- Prototipado de asistentes de análisis de documentos largos: el modelo admite cargar informes extensos en el contexto y hacer preguntas sobre ellos, útil para pruebas con normativa, contratos o documentación técnica.
- Despliegue en entornos sin conexión: al ser Apache 2.0 y no requerir llamadas externas, sirve para entornos con requisitos de confidencialidad o sin internet, usando Ollama, LM Studio o Docker Model Runner.
- Generación de código asistida en el portátil: la cuantización Q4_K_M (16,9 GB) puede cargarse en un portátil con 20 GB de memoria unificada para autocompletado y revisión de código, con la limitación de que el autor no ha probado el tool calling sobre estas cuantizaciones.
- Análisis multimodal en investigación: útil para extraer texto y describe gráficas de artículos, dado el codificador ViT-G/14, siempre que el fichero mmproj se use junto al modelo de texto.

## Benchmarks y rendimiento

La model card incluye una sección titulada "Original model scores", pero en la información proporcionada no se ha publicado ninguna tabla de resultados con valores concretos. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

La model card no detalla resultados de MMLU, HumanEval, GSM8K ni de rendimiento en tareas de visión, y las notas de calidad de las cuantizaciones son guías generales, no medidas sobre este modelo.

## Requisitos de hardware

- VRAM/RAM recomendada según el fichero: Q3_K_M (13,7 GB), Q3_K_L (14,7 GB), IQ4_XS (15,3 GB), Q4_K_S (16,1 GB), Q4_K_M (16,9 GB, recomendada), Q5_K_S (19,3 GB), Q5_K_M (19,8 GB), Q6_K (22,9 GB), Q8_0 (29,6 GB) y BF16 (55,7 GB en partes).
- Guía del autor: 16-18 GB para Q3, 20 GB para Q4_K_M, 24 GB para Q5_K_M, 28 GB para Q6_K y 36 GB o más para Q8_0. Conversaciones largas e imágenes requieren más memoria.
- El fichero de visión `mmproj` añade 3,85 GB adicionales.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más únicamente en cuantización Q3; Q4_K_M requiere unos 20 GB, por lo que en consumer GPU encaja en modelos de 24 GB (RTX 3090, RTX 4090) o en portátiles con memoria unificada. Para Q8_0 o BF16 sería necesaria memoria superior a 30-55 GB, propia de A100, H100 o varias GPU.
- Opciones de despliegue: llama.cpp (build del 18 de diciembre de 2026 o posterior), Ollama, Docker Model Runner, LM Studio y Jan. El autor señala que Ollama, Docker, LM Studio y Jan no se han probado con estos ficheros.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos de referencia con los que comparar de forma fiable (mismo tamaño, contexto y fecha). La tabla siguiente recoge únicamente los datos del modelo evaluado; las filas de alternativas se dejan como "no disponible" al no contar con especificaciones verificadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (GGUF) | 29,6 B (27,85 B según Hub) | 1M+ | Apache 2.0 | Hugging Face, llama.cpp, Ollama, Docker Model Runner, LM Studio, Jan |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible |
| Alternativa 3 | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos en la model card; el modelo está etiquetado únicamente en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir contenido incorrecto; no hay evaluaciones publicadas en la información disponible.
- Contexto e idioma: la ventana de 1M+ tokens exige memoria adicional y no está claro el comportamiento real en contextos largos extremos; el idioma declarado es `en`.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero las cuantizaciones son obra derivada y siguen la misma licencia; se recomienda conservar la atribución a Meta Superintelligence Labs.
- Cuantización: los ficheros son estáticos, sin matriz de importancia; el autor no ha medido la pérdida de calidad. Las cuantizaciones Q3 y Q4 pierden más precisión que Q6, Q8 o BF16.
- Tool calling y visión no probados: la model card indica expresamente que la entrada de imágenes y el tool calling no se han probado con estos ficheres; para imágenes es necesario usar `mmproj` y `llama-mtmd-cli`.
- Compatibilidad: requiere builds de llama.cpp del 18 de diciembre de 2026 o posteriores; Ollama, Docker, LM Studio y Jan no están testeados.
- Razonamiento: el modo de esfuerzo (`low`, `medium`, `high`) y las etiquetas think son parte del formato del modelo; si se usa en producción, conviene validar el parseo.
- Datos: no se publican resultados de benchmarks ni curvas de rendimiento, por lo que la evaluación debe hacerse con casos propios antes de llevar el modelo a producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Miniatura de la model card: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/M-ACFnkzyKiC1CVzmZxO0.png
- Captura de la model card: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/Screenshot-2026-12-24-at-12.23.57-AM.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Docker Model Runner: https://docs.docker.com/model-runner/
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
