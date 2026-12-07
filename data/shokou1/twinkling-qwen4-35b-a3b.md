# Shokou1/Twinkling-Qwen4-35B-A3B

## Resumen

Twinkling-Qwen4-35B-A3B es una redistribucion en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el autor independiente Shokou1 (Yian Wang) bajo el paraguas del proyecto Twinkling. No se trata de un reentrenamiento ni de un fine-tuning: los pesos originales permanecen congelados y la propuesta consiste en una modificacion del bucle de inferencia que relee un bloque intermedio de capas (20-23) para un subconjunto de tokens, escribiendo el estado persistente en cache una sola vez. El objetivo declarado es obtener mas computo por token en posiciones de alta incertidumbre sin disparar el coste de atencion ni duplicar el historial.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.037.607.040 parametros totales y una tabla n-gram PLE (probabilistic lookup embedding) asociada de 20.480 millones de elementos, que en conjunto reproducen el objetivo de texto original de 55.518.065.792 elementos. La distribucion separa el backbone (21,93 GB en Q4_K_M), la tabla PLE obligatoria (14,08 GB) y la cabeza MTP oficial (1,29 GB) para decodificacion especulativa de hasta dos tokens. El contexto configurado en el lanzador de referencia es de 36.864 tokens.

La relevancia actual es doble: por un lado, demuestra un patron de "recurrent-depth selectivo" aplicado a un modelo MoE grande con cuantizacion de 4 bits; por otro, expone un caso de estudio sobre evaluacion incompleta, ya que el autor declara explicitamente 0 de 10 tareas puntuadas y resultados de velocidad, precision y equivalencia greedy aun pendientes. Es, por tanto, material de investigacion mas que un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con bucle de relectura selectivo en runtime sobre capas 20-23 y cabeza MTP |
| Parametros totales | 35.037.607.040 (backbone); 55.518.065.792 elementos contando tabla PLE |
| Parametros activos | no disponible (el modelo base es A3B, pero el numero exacto de parametros activos no se detalla en la informacion proporcionada) |
| Longitud de contexto | 36.864 tokens (valor por defecto del lanzador `serve.py`) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); runtime del kit bajo MIT |
| Formato de pesos | GGUF (backbone, tabla PLE y cabeza MTP en ficheros separados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. Sobre el, Twinkling introduce una modificacion puramente de inferencia: al final del prompt y cuando el token generado contiene `=` o un salto de linea, el runtime ejecuta las capas 20-23 dos veces. Ese bloque esta formado por tres capas recurrentes y una capa de atencion dispersa. La segunda pasada puede consultar partes distintas del mismo historial y la capa siguiente recibe el punto medio entre el primer y el segundo resultado. La cache persistente se escribe una sola vez, de modo que "recalcular" no anade tokens al historial.

El coste computacional se modela como 40 + 4p llamadas a capa por posicion de entrada, donde p es la fraccion de posiciones que disparan la relectura. La cabeza MTP oficial (multi-token prediction) redacta hasta dos tokens que el target modificado verifica, lo que da lugar a decodificacion especulativa. No hay entrenamiento nuevo, RLHF ni DPO: los pesos originales se congelan y la innovacion es el bucle de control en el runtime (llama.cpp parcheado con `--with-reread`). El autor reconoce que la eleccion de `=`, salto de linea y final de prompt es una heuristica reproducible, no una hipotesis validada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Razonamiento multi-paso con modo de esfuerzo configurable (`--reasoning-effort xhigh` en el lanzador de referencia).
- Generacion de codigo, con enfasis declarado en completar asignaciones (`x =`) y sentencias tras salto de linea.
- Decodificacion especulativa con la cabeza MTP oficial (hasta dos tokens por paso), activable o desactivable con `--mtp-depth 0`.
- Modo baseline (`--baseline`) para comparar contra el target original de una sola pasada con la misma cabeza.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) bajo el identificador `qwen4-loop-reread-q4`.
- Soporte de un unico slot de servidor; no se documenta tool calling ni function calling en la informacion disponible.
- Capacidades multilingues: no disponible (los idiomas no se listan; la model card incluye texto en chino e ingles, pero no se declara cobertura oficial).

## Casos de uso

- Investigacion sobre recurrent-depth selectivo: el modelo sirve como banco de pruebas para medir si releer cuatro capas en fronteras sintacticas mejora la resolucion de tareas con el mismo presupuesto de salida, usando el modo `--baseline` como control.
- Estudio de decodificacion especulativa con MTP: comparar latencia y tasa de aceptacion del borrador entre `--mtp-depth 0` y el modo por defecto de dos tokens sobre el mismo target.
- Completado de codigo en entornos controlados: el disparador `=` y salto de linea esta pensado para asignaciones y nuevas sentencias, por lo que encaja en asistentes de autocompletado de scripts donde la posicion del cursor es predecible.
- Reproducibilidad de cuantizaciones GGUF: el repo incluye un registro de verificacion (`split-verification.json`) con nombres, formas y tipos de los 882 tensores, util para validar pipelines de cuantizacion propios.
- Despliegue local en una sola GPU con llama.cpp: el servidor de referencia ocupa un puerto y un slot, adecuado para prototipos offline o entornos de evaluacion aislados.
- Analisis de heuristicas de activacion computacional: modificar los disparadores (`=`, salto de linea, final de prompt) permite estudiar que posiciones se benefician realmente de la segunda pasada sin tocar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente "0/10 tasks scored" sobre diez tareas preseleccionadas de DeepSWE v1.1, con una trayectoria greedy por tarea y un verificador offline separado. La calidad de salida, la tasa de aceptacion del borrador y la velocidad en tiempo de reloj quedan pendientes. El unico dato cuantitativo reportado es el control inicial con la compuerta desactivada: la evaluacion agrupada y la serial eligieron el mismo token greedy en 8 de 9 posiciones.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 21,93 GB (backbone) + 14,08 GB (tabla PLE) + 1,29 GB (cabeza MTP) = unos 37,3 GB solo en pesos, mas cache KV para 36.864 tokens de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB. Una RTX 4090 de 24 GB no es suficiente para el conjunto completo en Q4_K_M.
- Consumer GPU: no cabe en GPUs de 24 GB ni en 32 GB; requeriria cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp parcheado (commit fijado `59b716523f1ba73be12a9f0f51eb4c072b7fa523`) compilado con `--with-reread`, servido mediante `runtime/serve.py`. El Dockerfile por defecto apunta a SM120. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El coste teorico es de 40 + 4p llamadas a capa por posicion, pero el autor indica que la latencia real depende del batching y de la aceptacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Twinkling-Qwen4-35B-A3B | 35,04 B (+ PLE 20,48 B) | 36.864 | GGUF Q4_K_M | Apache 2.0 | Relectura selectiva de capas 20-23 y MTP de dos tokens |
| Qwen4-35B-A3B (base) | 35,04 B | no disponible | safetensors y GGUF | Apache 2.0 | Target original de una sola pasada, sin bucle de relectura |
| Qwen4-35B-A3B-GGUF-old (ggml-org) | 35,04 B | no disponible | GGUF | Apache 2.0 | Cuantizacion de referencia usada como fuente fijada por el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion practicamente inexistente: 0 de 10 tareas puntuadas y resultados de velocidad, precision y equivalencia greedy pendientes.
- La equivalencia greedy solo se comprobo en 8 de 9 posiciones en el control con la compuerta desactivada, lo que sugiere divergencias potenciales respecto al target original.
- La heuristica de disparo (`=`, salto de linea, final de prompt) es una suposicion del autor, no una validacion empirica; tokens dificiles fuera de esas posiciones no reciben computo extra.
- Requiere un runtime parcheado especifico de llama.cpp; no es compatible con llama.cpp estandar, vLLM, TGI ni Ollama.
- El repositorio esta dividido en tres ficheros GGUF y la tabla PLE es obligatoria: descargar solo el backbone produce un modelo no funcional.
- La model card esta mayoritariamente en chino e ingles; no se declaran idiomas soportados oficialmente.
- Licencia Apache 2.0 para los pesos y MIT para el runtime, pero el uso comercial en produccion no esta respaldado por resultados publicados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque son heredados del modelo base Qwen4.
- El servidor de referencia opera con un unico slot y temperatura 0, lo que limita escenarios de alta concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B
- Tabla PLE companera: https://huggingface.co/Shokou1/Twinkling-Qwen4-35B-A3B-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de cuantizacion fijada: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Codigo del runtime: https://github.com/ShokouP/Twinkling-Qwen4-35B-A3B
- llama.cpp (commit fijado): https://github.com/ggml-org/llama.cpp
- DeepSWE v1.1: https://github.com/datacurve-ai/deep-swe/tree/0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea
- Paper Twinkling (PDF): ./paper/twinkling.pdf (incluido en el repo)
- Fuente LaTeX del paper: ./paper/twinkling.tex (incluido en el repo)
- Notas de diseno: ./DESIGN.md (incluido en el repo)
- Registro de verificacion de tensores: ./split-verification.json (incluido en el repo)
