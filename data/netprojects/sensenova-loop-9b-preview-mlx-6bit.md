# netprojects/SenseNova-Loop-9B-Preview-MLX-6bit

## Resumen

SenseNova-Loop-9B-Preview es un modelo de lenguaje de aproximadamente 9.000 millones de parametros desarrollado por SenseNova / SenseTime, construido sobre la arquitectura Qwen3.5 e incorporando dos innovaciones propias: ejecucion en bucle (looped execution) y un mecanismo de dos flujos residuales denominado mHC. Esta ficha describe la conversion a formato MLX en cuantizacion de 6 bits publicada por NetProjects (Internet Projects Ltd), pensada para ejecucion en Apple Silicon. El repositorio contiene los pesos convertidos y una implementacion MLX de la arquitectura, no el modelo original.

La particularidad del modelo es su profundidad efectiva: las capas 0-3 se ejecutan una vez, las capas 4-27 se ejecutan dos veces compartiendo pesos y las capas 28-31 una vez, lo que resulta en 56 pasadas de capa por token sobre un modelo que nominalmente tiene 32 capas. Esto le otorga una profundidad computacional mayor que un transformer de 9B convencional, a costa de velocidad de decodificacion (unos 20 tokens/s en un M5 Max segun el autor de la conversion).

La relevancia de esta ficha concreta es practica: permite ejecutar un modelo de 9B con arquitectura no estandar en Macs con Apple Silicon mediante mlx-lm, en 7,3 GB de pesos, con una fidelidad del 97,2% en el token de mayor probabilidad respecto a la implementacion PyTorch de referencia en bf16. El autor advierte de que existe una version posterior (SenseNova-Loop-9B-MLX-6bit) que constituye el lanzamiento final y que anade entrada de imagen y decodificacion MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con ejecucion en bucle (looped) y dos flujos residuales mHC; atencion completa combinada con Gated DeltaNet |
| Parametros totales | 8.956.947.840 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits afina, group size 64 (existen builds 8-bit, 4-bit y bf16 del mismo modelo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 y anade dos modificaciones estructurales que esta conversion reproduce exactamente respecto al codigo de SenseNova. La primera es la ejecucion en bucle: las capas 0-3 se ejecutan una vez, las capas 4-27 se ejecutan dos veces con pesos compartidos y las capas 28-31 una vez, totalizando 56 pasadas de capa por token. Cada pasada dispone de su propia ranura de cache: KV cache para la atencion completa y estado convolucional y recurrente para Gated DeltaNet. La segunda es el mecanismo mHC de dos flujos en las capas 4-27: el estado oculto se divide en dos flujos residuales enrutados por routers en float32 (compuertas pre y post y una matriz de mezcla 2x2 de Sinkhorn con 20 iteraciones). Los 96 tensores de router permanecen en float32 y no se cuantizan.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card de esta conversion se centra en el proceso de portado, la fidelidad numerica y el rendimiento en inferencia, no en el entrenamiento. La innovacion tecnica destacable es, por tanto, la arquitectura en si: el bucle incrementa la profundidad efectiva sin aumentar los parametros, y el mecanismo mHC introduce enrutamiento residual aprendido entre dos flujos.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Modo de razonamiento (thinking mode) activable con `enable_thinking=True` en la plantilla de chat; desactivado por defecto.
- Razonamiento matematico basico, evidenciado por los resultados en GSM8K.
- Razonamiento de sentido comun y conocimiento general, medido con ARC-Challenge.
- Entrada de imagen: no forma parte de esta build; la version final SenseNova-Loop-9B si la incorpora.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa MTP: no incluida en esta build; si en la version final.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo de 9B con arquitectura no estandar directamente en un MacBook con Apple Silicon mediante mlx-lm, sin GPU dedicada, para experimentar con la arquitectura en bucle antes de escalar a infraestructura mayor.
- Investigacion sobre arquitecturas looped: comparar el comportamiento de un modelo con 56 pasadas de capa por token frente a un transformer de profundidad equivalente, usando la implementacion MLX como referencia reproducible.
- Evaluacion de fidelidad de cuantizacion: el repositorio incluye scripts de paridad y benchmark que permiten medir la divergencia KL y la coincidencia de token top-1 entre bf16, 8-bit, 6-bit y 4-bit, util para estudiar el impacto de la cuantizacion en modelos con estado recurrente.
- Asistente conversacional offline: desplegar un servidor local con `mlx_lm.server` para tareas de generacion de texto y chat en entornos sin conectividad o con requisitos de privacidad, con 7,3 GB de pesos en disco.
- Razonamiento matematico asistido: usar el modo thinking para resolver problemas aritmeticos de varios pasos, con un rendimiento medido de 88% en las primeras 50 preguntas de GSM8K en esta cuantizacion.
- Docencia y divulgacion: ilustrar en un curso o articulo como se implementa una arquitectura con pesos compartidos y enrutamiento residual en un framework distinto del original (MLX frente a PyTorch), con codigo fuente incluido en el repositorio.

## Benchmarks y rendimiento

Fidelidad respecto a la implementacion PyTorch de referencia (Transformers 5.18, bf16) sobre 16 prompts, evaluando todas las posiciones:

| Metrica | 8-bit | 6-bit | 4-bit |
|---|---|---|---|
| Mismo token top-1 que la referencia | 97,6% | 97,2% | 89,2% |
| Divergencia KL en el ultimo token | 0,0011 | 0,0037 | 0,064 |
| Tamano | 9,6 GB | 7,3 GB | 5,1 GB |

Benchmark publico corto (primeras 300 preguntas de test de ARC-Challenge con log-verosimilitud sobre 4 opciones; primeras 50 preguntas de test de GSM8K con plantilla de chat, thinking desactivado y decodificacion greedy):

| Metrica | bf16 | 8-bit | 6-bit | 4-bit |
|---|---|---|---|---|
| ARC-Challenge acc / acc_norm | 48,7 / 51,0 | 48,7 / 50,3 | 47,7 / 49,0 | 45,7 / 45,0 |
| GSM8K (50 preguntas) | no disponible | 94,0 | 88,0 | 92,0 |

El autor advierte de que en GSM8K sobre 50 preguntas cada pregunta mueve 2 puntos porcentuales, por lo que las diferencias entre cuantizaciones en esa metrica no son concluyentes. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 7,3 GB de pesos en 6 bits; con cache KV y estado recurrente de las 56 pasadas de capa, el consumo real sera superior. Para el build de 8 bits, 9,6 GB; para 4 bits, 5,1 GB.
- GPU recomendadas: el formato es MLX, por lo que el destino son chips de Apple Silicon. El autor reporta resultados en un MacBook Pro M5 Max con 128 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no es compatible con CUDA de forma nativa en este formato.
- Opciones de despliegue: mlx-lm 0.32 o superior con Python 3.11 o superior; servidor incluido via `mlx_lm.server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: aproximadamente 20 tokens/s en decodificacion sobre un M5 Max en ejecucion corta. El autor senala que el bucle duplica el trabajo de las 24 capas centrales, por lo que es mas lento que un modelo de 9B plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Preview MLX 6-bit (esta ficha) | 8,96B | no disponible | MLX, Apple Silicon | Apache 2.0 | Build intermedia, sin imagen ni MTP |
| SenseNova-Loop-9B MLX 6-bit (version final) | no disponible | no disponible | MLX, Apple Silicon | Apache 2.0 | Anade entrada de imagen y decodificacion MTP, aproximadamente 1,7x mas rapida |
| SenseNova-Loop-9B-Preview MLX 8-bit | 8,96B | no disponible | MLX, Apple Silicon | Apache 2.0 | 9,6 GB, mayor fidelidad (97,6% top-1) |
| SenseNova-Loop-9B-Preview MLX 4-bit | 8,96B | no disponible | MLX, Apple Silicon | Apache 2.0 | 5,1 GB, menor fidelidad (89,2% top-1) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros desarrolladores de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Esta build queda marcada como sustituida (superseded) por SenseNova-Loop-9B-MLX-6bit; se mantiene en linea solo para configuraciones existentes.
- No incluye entrada de imagen ni decodificacion MTP, presentes en la version final del modelo.
- La velocidad es inferior a la de un transformer de 9B plano: el bucle duplica el trabajo de las 24 capas centrales, con unos 20 tokens/s en un M5 Max.
- Los routers mHC permanecen en float32 y no se cuantizan; cualquier reimplementacion que los cuantice alteraria el comportamiento del modelo.
- Requiere `trust_remote_code=True` y ejecuta codigo Python del repositorio (`sensenova_loop.py`); conviene auditar ese codigo antes de usarlo en produccion.
- Requiere Python 3.11 o superior y mlx-lm 0.32 o superior; el Python de sistema de macOS 3.9 solo obtiene una version antigua de mlx-lm incapaz de cargar el modelo.
- Los benchmarks publicados son de alcance reducido (300 preguntas de ARC-Challenge y 50 de GSM8K) y no permiten conclusiones firmes sobre calidad general.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica; debe evaluarse empiricamente antes de desplegar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la build no esta afiliada a SenseTime / SenseNova y el autor de la conversion es un tercero (NetProjects); para usos criticos conviene partir del modelo original o de la version final.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Modelo base original: https://huggingface.co/sensenova/SenseNova-Loop-9B-Preview
- Version final del modelo: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build final MLX 6-bit (recomendada): https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build final MLX 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build final MLX 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-4bit
- Build final MLX bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Build 8-bit de esta preview: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-8bit
- Build 4-bit de esta preview: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-4bit
- Codigo fuente, conversor y scripts de paridad: https://github.com/internet-projects/sensenova-loop-mlx
- SenseNova 6.8 Code2Video MLX: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
