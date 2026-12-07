# nnopt-dev/Bonsai-27B-llama.cpp

## Resumen

Bonsai-27B-llama.cpp es un repositorio de despliegue y optimizacion, no un modelo de pesos originales. Contiene el parche de nnopt sobre el fork de llama.cpp de Prism ML para ejecutar el modelo Bonsai-27B (de prism-ml) en la GPU de un Mac mini con chip Apple M2 Pro mediante el backend Metal. El modelo subyacente es un transformer de 27.000 millones de parametros cuantizado a Q1_0 (1,125 bits), con un peso de 3,8 GB, y esta pensado para inferencia en dispositivo (on-device) en hardware de consumo Apple.

El aporte tecnico del repositorio es un kernel GEMV de decodificacion en Metal para precision de 1 bit basado en tablas de consulta (LUT), junto con un reempaquetado del layout de tiles Q1_0 y la fusion del paso de estado convolucional en decodificacion. Estos cambios elevan la velocidad de decodificacion de 15,9 a 29,4 tokens/s (1,8x) en el M2 Pro, con una concordancia de siguiente token del 100,0% frente al codigo de referencia del modelo.

Es relevante ahora porque demuestra que un modelo de 27B puede correr de forma interactiva en un equipo de sobremesa de gama alta de Apple (Mac mini M2 Pro) con un consumo de memoria pico de 4.532 MB, sin GPU dedicada. El repositorio no incluye los pesos: un script los descarga desde el repositorio original de Prism ML con checksum fijado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Bonsai-27B de Prism ML); runtime llama.cpp con backend Metal |
| Parametros totales | 27.000 millones (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1_0 (1,125 bits); pesos de 3,8 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (runner enlaza llama.cpp, licencia MIT) |
| Formato de pesos | GGUF (Bonsai-27B-Q1_0.gguf, descargado aparte) |

## Arquitectura y entrenamiento

El modelo subyacente es Bonsai-27B de Prism ML, un transformer de 27B parametros del que esta ficha no dispone de detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO): no disponible. Lo que si documenta el repositorio es la capa de inferencia: un fork de llama.cpp (commit 5ae2e169) con backend Metal que ejecuta todas las capas en la GPU del M2 Pro.

La innovacion tecnica reside en los kernels de decodificacion para cuantizacion de 1 bit. El parche implementa un GEMV con tablas de consulta (LUT) para Q1_0, un layout de tiles reempaquetado con indices empaquetados y la fusion del paso de estado convolucional en decodificacion. El trabajo se desarrollo en dos iteraciones de la cadena de optimizacion de nnopt (NN-A8E243 y NN-53D464). El resultado verificado es una decodificacion de 29,4 tokens/s (frente a 15,9 de partida), prefill de 86,0 tokens/s, tiempo al primer token de 1,82 s y carga de 1,04 s, con un 100,0% de concordancia de siguiente token respecto al codigo de referencia.

## Capacidades

- Generacion de texto texto-a-texto (modalidad declarada en la model card).
- Inferencia en dispositivo sobre GPU Apple Silicon (Metal), con todas las capas en GPU.
- Ejecucion mediante un runner propio (`nnopt_runner`) con soporte de prompt desde fichero, limite de tokens nuevos y salida en JSON con metricas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingues.

## Casos de uso

- Prototipado local de LLM en equipos Apple: un desarrollador puede levantar un modelo de 27B en un Mac mini M2 Pro con unos 4,6 GB de memoria libre y obtener respuestas interactivas a 29,4 tokens/s, suficiente para pruebas de prompt engineering sin depender de la nube.
- Generacion de texto por lotes en local: el runner acepta un fichero de prompt y escribe la salida en JSON junto con metricas, lo que permite integrarlo en scripts de evaluacion o generacion masiva de contenido en una maquina de sobremesa.
- Evaluacion comparativa de cuantizaciones: al estar fijado el peso Q1_0 con checksum, sirve como referencia reproducible para medir el impacto de kernels optimizados frente al fork sin parchear (15,9 frente a 29,4 tokens/s).
- Investigacion sobre inferencia de 1 bit: el codigo de los kernels LUT GEMV y el layout de tiles es material directo para estudiar tecnicas de decodificacion de baja precision en Metal.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, el texto no sale del equipo, lo que encaja en flujos con datos sensibles que no pueden enviarse a APIs externas.
- Base para portar modelos a otros dispositivos Apple: la estructura de scripts (fetch, build, deploy, run) y el parche como diff de git facilitan adaptar el flujo a otros chips de la familia M.

## Benchmarks y rendimiento

Datos verificados por nnopt en un Mac mini (M2 Pro) con el parche aplicado, comparados con el fork sin optimizar:

| Metrica | Antes | Despues | Variacion |
|---|---|---|---|
| Decodificacion | 15,9 tokens/s | 29,4 tokens/s | 1,8x mas rapido |
| Prefill | 87,3 tokens/s | 86,0 tokens/s | 1,0x (ligeramente mas lento) |
| Tiempo al primer token | 1,80 s | 1,82 s | practicamente igual |
| Tiempo de carga | 564 ms | 1,04 s | 1,8x mas lento |
| Memoria pico | 4.208 MB | 4.532 MB | 8% mas |
| Concordancia de siguiente token | referencia | 100,0% | umbral >= 98,0% |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 4,6 GB libres; memoria pico medida de 4.532 MB durante la inferencia.
- GPU: Apple M2 Pro con backend Metal (todas las capas en GPU). No se documentan otros chips Apple probados.
- Sistema: macOS sobre Apple Silicon, con Xcode command line tools, CMake >= 3.14, rsync, patch, git y curl.
- No cabe en GPU consumer NVIDIA segun la informacion disponible; el repositorio esta orientado exclusivamente a Metal en Apple Silicon.
- Despliegue: fork de llama.cpp de Prism ML (commit 5ae2e169) con el parche de nnopt; runner propio `nnopt_runner`; scripts `fetch.sh`, `build.sh`, `deploy.sh` y `run.sh`.
- Rendimiento medido: 29,4 tokens/s en decodificacion, 86,0 tokens/s en prefill, 1,82 s al primer token, 1,04 s de carga. La compilacion tarda unos 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-27B (este repo, Q1_0) | 27B | Q1_0 (1,125 bits) | no disponible | Apache 2.0 | GGUF + parche Metal para M2 Pro |
| prism-ml/Bonsai-27B-gguf | 27B | GGUF (original) | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de 27B en llama.cpp | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: hay que descargarlos de prism-ml/Bonsai-27B-gguf mediante `fetch.sh`, con checksum fijado.
- La cuantizacion Q1_0 (1,125 bits) es extremadamente agresiva; cabe esperar degradacion de calidad frente a precisiones mayores, aunque no se aportan metricas de calidad en la informacion disponible.
- Solo verificado en Mac mini (M2 Pro); no hay garantias en otros chips Apple ni en otras plataformas.
- El tiempo de carga empeora (564 ms a 1,04 s) y la memoria pico aumenta un 8% respecto al fork sin parchear.
- El prefill no mejora (86,0 frente a 87,3 tokens/s), por lo que prompts largos no se benefician de la optimizacion.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; no disponible.
- El parche es especifico del fork y commit de Prism ML (5ae2e169); cambios de version pueden romper la aplicacion del diff.
- Licencia Apache 2.0 permite uso comercial, pero el runner enlaza llama.cpp bajo licencia MIT, cuyos terminos deben respetarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Bonsai-27B-llama.cpp
- Carpeta de despliegue: https://huggingface.co/nnopt-dev/Bonsai-27B-llama.cpp/tree/main/m2pro-gpu-q1_0
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Plataforma nnopt: https://nnopt.dev
