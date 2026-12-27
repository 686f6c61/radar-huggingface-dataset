# Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed

## Resumen

Qwen4-35B-A3B-MTPLX-Bare-Speed es un empaquetado cuantizado a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario Youssofal dentro del ecosistema MTPLX para ejecutar modelos MoE de gran tamano en Macs con Apple Silicon. El modelo base es un Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos por token, una tabla de secuencias n-grama de 20.000 millones de parametros y una ventana de contexto de 1 millon de tokens, orientado a programacion, razonamiento y tareas de imagen-texto.

El empaquetado se centra en reducir la huella en disco y memoria (35,72 GB de descarga, aproximadamente 24 GiB de memoria unificada en ejecucion) manteniendo la torre de vision en BF16 original y empleando decodificacion especulativa mediante multi-token prediction (MTP) con borrador sin perdida. Es relevante porque permite ejecutar localmente un MoE de 35B con vision en portatiles y estaciones Mac con 36 GB o mas de memoria unificada, un escenario que hasta hace poco requeria hardware de servidor.

La cuantizacion combina rotacion de Hadamard en bloques de 32, redondeo a 4 bits ajustado con GPTQ y destilacion con conciencia de cuantizacion, dejando tres capas concretas (8, 11 y 28), los expertos compartidos, la atencion, los routers y la salida en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con torre de vision; multi-token prediction (MTP) para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B); incluye tabla n-grama de 20.000 millones |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.000.000 de tokens (modelo base) |
| Tipos de cuantizacion | 4 bits en expertos y tabla n-grama, 8 bits en 3 capas (8, 11 y 28), expertos compartidos, atencion, routers y salida; tabla de vocabulario en 6 bits; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mtplx |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 35.000 millones de parametros totales de los que 3.000 millones se activan por token, lo que reduce el coste computacional por inferencia respecto a un denso del mismo tamano. Incluye una tabla n-grama de 20.000 millones de parametros y una cabeza de borrador propia que habilita decodificacion especulativa multi-token (MTP), descrita por el autor como sin perdida ("lossless block drafting"). La ventana de contexto es de 1 millon de tokens.

No se dispone de informacion detallada sobre el entrenamiento del modelo base en la informacion proporcionada (tokens, composicion del dataset, RLHF o DPO). Respecto al empaquetado, la cuantizacion se realizo con rotacion de Hadamard en bloques de 32 para difuminar valores atipicos antes del redondeo, redondeo a 4 bits ajustado con GPTQ y destilacion con conciencia de cuantizacion. La tabla n-grama ocupa 12,80 GB del total descargado y permanece en SSD en equipos con hasta 128 GB de memoria, pasando a memoria a partir de 192 GB.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) opcional en contextos largos.
- Programacion y generacion de codigo: el MTPLX esta disenado para agentes de codigo como Claude Code, Codex, OpenCode, pi y hermes.
- Vision: pipeline image-text-to-text, torre de vision de 333 tensores en BF16 original.
- Tool calling / function calling: etiquetas especificas de la model card indican soporte.
- Agentes y razonamiento multi-paso: la model card muestra pruebas con cuatro agentes concurrentes.
- Contexto muy largo: 1 millon de tokens en el modelo base; el autor mide lectura de 200.000 tokens nuevos.
- Multilingue: no disponible (no se especifican idiomas en la informacion).
- Decodificacion especulativa multi-token para acelerar la generacion.
- API compatible con OpenAI y Anthropic via `mtplx serve` en 127.0.0.1:8000.

## Casos de uso

- Asistente de programacion local en Mac: ejecutar Claude Code, Codex u OpenCode contra el modelo en `127.0.0.1:8000` con las APIs de OpenAI y Anthropic, manteniendo el codigo en la maquina sin trafico a nube.
- Revision de repositorios grandes: con 1 millon de tokens de contexto y lectura de 200.000 tokens nuevos (7.538-8.090 tok/s medidos), el modelo puede leer ficheros extensos y varios modulos simultaneamente.
- Analisis de imagenes y documentos: la torre de vision en BF16 permite entrada image-text-to-text para diagramas, capturas de pantalla o documentacion tecnica escaneada.
- Agentes autonomos concurrentes: la model card reporta ejecucion de cuatro agentes a la vez (178-333 tok/s en M5 Ultra), adecuado para tareas de ingenieria en paralelo.
- Escritura de ficheros de codigo de vuelta: en la configuracion M5 Ultra el autor mide hasta 1.476 tok/s al reescribir un fichero de 320 lineas, utiles para refactors automatizados.
- Uso offline o en entornos con requisitos de privacidad: inferencia 100 % local en Apple Silicon, sin llamadas externas, valido para datos confidenciales.
- Prototipado de Pipelines de IA generativa: la API compatible OpenAI permite sustituir endpoints remotos por el modelo local en desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU o HumanEval en la informacion disponible. El autor publica metricas de calidad frente al modelo original en BF16 (textos de 12.000 tokens o mas, medidos a traves del servidor), expresadas en divergencia KL media (0 = identico) y tasa de mismo primer token (top-1):

| Pack | Descarga | Expertos | KL media | Top-1 | KL en chats de codigo |
|---|---:|---|---:|---:|---:|
| Bare Speed (este) | 35,72 GB | 4 bits | 0,0379 | 93,4 % | 0,0182 |
| Optimized Speed | 38,32 GB | 4 bits, 19 capas 8 bits | 0,0339 | 94,0 % | 0,0158 |
| Optimized Quality | 52,22 GB | 8 bits | 0,0213 | 95,2 % | 0,0094 |

El autor tambien publica throughput (tokens por segundo) en entornos concretos:

| Prueba (M5 Ultra, 64 nucleos GPU, 256 GB, 26 dic. 2026) | MTPLX 3.1.0 | MTPLX 3.2.0 |
|---|---:|---:|
| Chat corto | 172 | 238 |
| Codigo corto | 302 | 340 |
| Pregunta sobre 4.000 tokens de codigo con thinking | 211 | 217 |
| Fichero de 320 lineas reescrito | 495 | 1.476 |
| Lectura de 32.000 tokens nuevos | 8.073 | 9.062 |
| Lectura de 200.000 tokens nuevos | 7.538 | 8.090 |
| Cuatro agentes a la vez | 178 | 333 |

Con MTPLX 3.0.0 y respuestas largas de codigo sin limite de longitud:

| Mac | Lossless (por defecto) | S-Mode | Lectura de 4.000 tokens en caliente |
|---|---:|---:|---:|
| M5 Max, 40 nucleos GPU, 128 GB | 203,4 | 215,1 | 5.599 |
| M5 Ultra, 80 nucleos GPU, 512 GB | 217,8 | 296,5 | 3.361 |

## Requisitos de hardware

- Macs con Apple Silicon M3, M4 o M5 y al menos 36 GB de memoria unificada; el autor indica que el modelo consume aproximadamente 24 GiB de memoria en ejecucion.
- En Macs con 32 GB (M3/M4/M5) el pack arranca pero deja espacio para solo unos 4.000 tokens, segun la model card; en M1 o M2 de 32 GB se recomienda un modelo menor.
- Descarga de 35,72 GB; la tabla n-grama (12,80 GB) permanece en SSD hasta 128 GB de memoria y se carga en memoria a partir de 192 GB.
- Los packs con menos cuantizacion requieren mas memoria: Optimized Speed 38,32 GB y Optimized Quality 52,22 GB.
- GPU: no aplica, disenado para GPU de Apple Silicon integradas en la memoria unificada; no se menciona soporte para CUDA, A100, H100 o RTX.
- Despliegue: aplicacion MTPLX (macOS 14 o posterior, MTPLX 3.0 o superior), `brew install youssofal/mtplx/mtplx` o `pip install mtplx`; `mtplx start <cli> --model Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed` y `mtplx serve` para exponer API OpenAI/Anthropic en el puerto 8000. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido de 172-340 tok/s en chat y codigo corto y hasta 1.476 tok/s al reescribir ficheros en M5 Ultra; lectura de contexto a 7.500-9.000 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Bare-Speed | 35B totales / 3B activos, 4 bits | 1M (modelo base) | 0,0379 | Apache 2.0 | HF, mtplx |
| Qwen4-35B-A3B-MTPLX-Optimized-Speed | 35B totales / 3B activos, 4/8 bits | 1M | 0,0339 | Apache 2.0 | HF, mtplx |
| Qwen4-35B-A3B-MTPLX-Optimized-Quality | 35B totales / 3B activos, 8 bits | 1M | 0,0213 | Apache 2.0 | HF, mtplx |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos, BF16 | 1M | referencia | Apache 2.0 | HF |
| Inkling 2 Mini MTPLX | no disponible | no disponible | no disponible | no disponible | HF, mtplx (modelo alternativo para 32 GB) |

No se dispone de otros modelos de la misma categoria fuera del ecosistema MTPLX en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere hardware Apple Silicon; no hay soporte mencionado para GPUs NVIDIA o CPU.
- En Macs de 32 GB el pack arranca con un contexto util de solo unos 4.000 tokens, lo que limita su uso para agentes o ficheros grandes.
- Cuantizacion 4 bits: la divergencia KL media frente al BF16 es de 0,0379 (0,0182 en chats de codigo), por lo que hay perdida de calidad respecto al original, mayor que en los packs Optimized Speed y Optimized Quality.
- Nota del autor: los chats de codigo de Bare Speed se midieron antes de que tres capas mas pasaran de 4 a 8 bits, por lo que esa metrica puede no reflejar exactamente el estado actual.
- No se especifican idiomas soportados en la informacion; el multilingue del modelo base no se detalla.
- Riesgo de alucinacion: no se publican evaluaciones de seguridad o factualidad; asumir el riesgo habitual de los LLM de codigo y razonamiento.
- La model card menciona una seccion "What MTPLX does not do by default" sobre el redondeo de la cache KV a 8 bits en otros motores; no se detalla la configuracion exacta de esta cache en el pack.
- La licencia Apache 2.0 permite uso comercial, pero el pack depende de la aplicacion MTPLX y de macOS 14 o superior.
- Los numeros de rendimiento se han medido en M5 Ultra y M5 Max; en M3 o M4 con 36 GB el rendimiento sera notablemente menor, sin datos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Optimized Quality: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Pack Optimized Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Pack Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Pack Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Inkling 2 Mini Bare Speed: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- Inkling 2 Mini Bare Speed FP16: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16
- Sitio de MTPLX: https://mtplx.com
