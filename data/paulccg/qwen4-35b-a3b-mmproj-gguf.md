# paulccg/Qwen4-35B-A3B-mmproj-GGUF

## Resumen

`paulccg/Qwen4-35B-A3B-mmproj-GGUF` es un repositorio de cuantizacion que contiene unicamente el proyector multimodal (vision encoder y projector, en formato `mmproj`) del modelo Qwen/Qwen4-35B-A3B, empaquetado en GGUF para su uso con llama.cpp. El autor es paulccg, una cuenta de la comunidad, y el artefacto deriva del modelo base Qwen4-35B-A3B mediante cuantizacion Q8_0.

El archivo no es un modelo autonomo: hay que combinarlo con un GGUF de texto de Qwen4-35B-A3B para poder generar respuestas sobre imagenes. Su relevancia esta en el tamano: 469,09 MiB frente a los 585,74 MiB del Q8_0 de ggml-org y los 861,00 MiB del BF16 de Unsloth, gracias a un relleno de 48 canales en las capas feed-forward del encoder que evita dejar 27 matrices en F16.

La pareja `pipeline_tag: image-feature-extraction` con `inference: false` indica que el repo proporciona la parte de extraccion de caracteristicas visuales mientras el modelo de lenguaje se descarga aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder y projector (mmproj) de un modelo base Qwen4-35B-A3B, convertido a GGUF para llama.cpp |
| Parametros totales | no disponible (el repo solo contiene el proyector; el recuento de parametros del modelo base figura como no verificado) |
| Parametros activos | no disponible (el modelo base es un MoE segun su nomenclatura A3B, pero no se proporciona el dato verificado) |
| Longitud de contexto | 4.096 tokens en el protocolo de evaluacion publicado; el tamano final depende del modelo de texto |
| Tipos de cuantizacion | Q8_0 en las 110 matrices lineales (frente a F16 en 27 de ellas en el original) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `mmproj-Qwen4-35B-A3B-Q8_0.gguf`, 469,09 MiB; checksum `SHA256SUMS`) |

## Arquitectura y entrenamiento

El artefacto es un proyector visual (`mmproj`) para el modelo multimodal Qwen4-35B-A3B: contiene el vision encoder y la proyeccion que adapta las caracteristicas visuales al espacio del modelo de lenguaje. No se ha entrenado ningun modelo nuevo; el texto nadie lo modifica y el autor indica que no hubo entrenamiento adicional. La modificacion consiste en ensanchar cada capa feed-forward a 4.352 canales (48 canales extra) para que cada fila aloje bloques completos de 32 valores y, por tanto, pueda cuantizarse a Q8_0; las filas, sesgos y columnas anadidas se inicializan a cero y no contribuyen a la salida antes de cuantizar. Se soportan 110 matrices lineales en Q8_0, incluidas las 27 que en el archivo original permanecian en F16.

El proyector usa el dataset ChartQA (HuggingFaceM4/ChartQA) como referencia de evaluacion, y el repositorio declara tambien el dataset paulccg/which-gguf asociado a la herramienta de comparacion. Para reproducir la conversion, el autor publica el script en el repositorio GitHub `paul-cch/which-gguf/tools/vision`.

## Capacidades

- Extraccion de caracteristicas visuales y entrada de imagen en llama.cpp mediante la opcion `--mmproj`.
- Generacion multimodal (preguntas sobre imagenes) solo cuando se combina con el GGUF de texto Qwen4-35B-A3B y `llama-cli`.
- Comprension de graficos y tablas, evaluada especificamente sobre 100 preguntas de ChartQA (99 graficos).
- Ejecucion de la parte visual en CPU con `--no-mmproj-offload` para ahorrar VRAM, o en backend de dispositivo.
- Compatibilidad con llama.cpp b13638 o posterior y con Flash Attention.
- Soporte de un limite configurable de tokens de imagen (el autor usa un maximo de 1.024 en la evaluacion y un limite por defecto de 2.116 tokens en llama.cpp b13638).
- Lectura de preguntas escritas por humanos y generadas por maquina (dos subconjuntos evaluados).
- Funcionamiento en modo razonamiento desactivado durante la evaluacion publicada.

## Casos de uso

- Analisis de graficos en local: preguntar por valores, tendencias o porcentajes sobre una figura; el proyector reduce el coste de memoria del encoder en 116,65 MiB respecto al Q8_0 oficial, lo que facilita desplegar el par completo en una maquina de 32 GiB de RAM.
- Pipeline de extraccion de caracteristicas de imagen para RAG multimodal: usar el archivo con llama.cpp para convertir imagenes en representaciones que alimentan un indice vectorial antes de razonar con el modelo de texto.
- Lectura de capturas de paneles y dashboards: combinado con el GGUF de texto, responde preguntas sobre graficos de barras, lineas y tablas, tarea cubierta por la evaluacion en ChartQA.
- Despliegue en portatiles o estaciones CPU: con `--no-mmproj-offload` el encoder corre en CPU con un plan de 717,16 MiB de búfers frente a 833,82 MiB del Q8_0 oficial y 1.109,08 MiB del BF16.
- Evaluacion y trazabilidad de cuantizaciones: el repo publica `results.csv` con las 300 puntuaciones y scripts de reproduccion, util para equipos que auditan cambios en la cuantizacion de la vision de un modelo.
- Prototipado local con llama.cpp en CI/CD o entornos sin GPU: verificar que una imagen se describe correctamente con el comando `llama-cli ... --image` y greedy decoding reproducible.
- Educacion y divulgacion tecnica: sirve como ejemplo documentado de como ensanchar capas con canales a cero para mejorar la alineacion de bloques de cuantizacion sin reentrenar.

## Benchmarks y rendimiento

Metricas sobre 100 preguntas de ChartQA (99 graficos, subconjunto del conjunto de test, 4 % del split), usando el modelo de texto Unsloth UD-Q3_K_XL, llama.cpp b13638 en Linux CPU, 4 hilos, contexto de 4.096 tokens, hasta 1.024 tokens de imagen, decodificacion greedy y razonamiento desactivado:

| Proyector | Coincidencias exactas | Coincidencias relajadas | Humano (relajado) | Maquina (relajado) | Respuestas cambiadas respecto a BF16 |
|---|---:|---:|---:|---:|---:|
| Unsloth BF16 | 81 | 87 | 40 / 50 | 47 / 50 | 0 |
| ggml-org Q8 | 80 | 85 | 39 / 50 | 46 / 50 | 6 |
| Este Q8 | 82 | 87 | 41 / 50 | 46 / 50 | 6 |

Se ignoran mayusculas y espacios sobrantes; la puntuacion relajada permite un 5 % de tolerancia en numeros no nulos y trata porcentajes como fracciones. En la comparacion directa entre los dos archivos Q8, las seis respuestas distintas corresponden a preguntas escritas por humanos. El autor advierte que la muestra es pequena y no permite establecer igualdad de precision. Resultados de benchmarks generales para el modelo base: no disponibles en la informacion proporcionada.

## Requisitos de hardware

- El archivo de vision ocupa 469,09 MiB en disco; no incluye el modelo de texto.
- Pico de memoria por proyector segun el autor: 861,00 MiB de descarga y 1.109,08 MiB de búferes planeados en CPU para BF16; 585,74 / 833,82 MiB para Q8_0 de ggml-org; 469,09 / 717,16 MiB para este Q8_0. Las cifras incluyen pesos, búferes de trabajo y espacio de salida con el tope por defecto de 2.116 tokens de imagen, llama.cpp b13638 y Flash Attention.
- La memoria adicional corresponde al modelo de lenguaje y su contexto; el repo no publica requisitos del LLM.
- Ejemplos de presupuesto verificables: la herramienta `hf gguf unsloth/Qwen4-35B-A3B-GGUF:UD-Q3_K_XL -m 32 --reserve 2 -c 32K --vision` comprueba un presupuesto de 32 GiB de CPU con 2 GiB reservados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Capacidad en GPU de consumo: no confirmada; el autor sugiere `--no-mmproj-offload` cuando hay poca VRAM.
- Opciones de despliegue: llama.cpp (b13638 o posterior) con `-m` para el GGUF de texto y `--mmproj` para este archivo; CLI de Hugging Face para descarga y verificacion con `SHA256SUMS`. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles; el protocolo de evaluacion empleo 4 hilos de CPU y las respuestas no alcanzaron el limite de 64 tokens, pero no se registran tiempos.

## Comparativa con modelos similares

| Proyector | Tamano de descarga | Búferes planificados en CPU | Matrices en F16 | Licencia | Notas |
|---|---:|---:|---|---|---|
| Unsloth BF16 | 861,00 MiB | 1.109,08 MiB | no disponible | no disponible | Referencia sin perdida; 87 coincidencias relajadas en ChartQA |
| ggml-org Q8_0 | 585,74 MiB | 833,82 MiB | 27 matrices que este archivo pasa a Q8_0 | no disponible | 85 coincidencias relajadas |
| Este Q8_0 (paulccg) | 469,09 MiB | 717,16 MiB | 0 | apache-2.0 | 87 coincidencias relajadas; 116,65 MiB menor que ggml-org |

Los tres archivos son intercambiables con el mismo GGUF de texto; la diferencia esta en tamano y en las seis respuestas distintas de este archivo frente al BF16. No se dispone de comparativas con proyectores de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un GGUF de texto compatible de Qwen4-35B-A3B no genera respuestas.
- La evaluacion se limita a 100 preguntas de ChartQA (4 % del test), con un unico modelo de texto cuantizado, greedy decoding y una sola configuracion de llama.cpp; el autor declara que la muestra no permite afirmar igual precision.
- 6 de las respuestas cambiaron frente al BF16, todas correspondientes a preguntas escritas por humanos.
- En etiquetas pequenas, numeros o coordenadas se recomienda probar ambos archivos sobre imagenes propias del usuario.
- El ensanchado de canales y la cuantizacion Q8_0 alteran la salida numerica respecto al original en F16/BF16; no hay garantia de equivalencia.
- Los datos de memoria y búferes son estimaciones de planificacion; el backend de dispositivo y el pico real pueden diferir.
- No se declaran idiomas soportados ni evaluaciones multilingues.
- La licencia apache-2.0 se declara en la model card; no se dispone de informacion sobre terminos adicionales del modelo base Qwen4-35B-A3B en el material proporcionado.
- El recuento de parametros del repo figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El archivo es reciente (creado el 23 de diciembre de 2026) y cuenta con 291 descargas y 0 likes, por lo que su validacion por la comunidad es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF
- Descarga directa del GGUF: https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-Q8_0.gguf
- Resultados completos (300 puntuaciones): https://huggingface.co/paulccg/Qwen4-35B-A3B-mmproj-GGUF/resolve/main/results.csv
- Planificador de RAM para vision: https://paulccg-which-gguf.static.hf.space/vision.html
- Comparativa por pregunta: https://paul-cch.github.io/which-gguf/qwen4-vision/#answers
- Script de conversion: https://github.com/paul-cch/which-gguf/tree/main/tools/vision
- Protocolo ChartQA: https://github.com/paul-cch/which-gguf/blob/fd85ed7/tools/vision/chartqa.md
- Comparacion directa de los dos Q8: https://github.com/paul-cch/which-gguf/blob/main/data/qwen4-chartqa-q8.json
- Extension hf gguf: https://github.com/paul-cch/hf-gguf#install
- llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Q8_0 de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper de ChartQA: https://aclanthology.org/2022.findings-acl.177/
- Muestras de scikit-image: https://scikit-image.org/docs/stable/api/skimage.data.html
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
