# Xylolabs/Qwen3-4B-SafeRL-MLX-3bit

## Resumen

Qwen3-4B-SafeRL-MLX-3bit es una version cuantizada a 3 bits en formato MLX del modelo Qwen3-4B-SafeRL, un modelo de lenguaje de 4.000 millones de parametros desarrollado por el equipo Qwen (Alibaba) y ajustado mediante aprendizaje por refuerzo para mejorar su robustez frente a prompts daninos o adversarios. Esta variante concreta ha sido convertida y cuantizada por Xylolabs mediante tecnicas OBS/GPTQ para su ejecucion en Apple Silicon a traves de la libreria MLX.

El modelo base parte de la arquitectura Qwen3, un transformer denso con capacidad de razonamiento hibrido (modos think y non-think) y una ventana de contexto amplia. La cuantizacion a 3 bits reduce el peso del repositorio a 1,713 GB, lo que permite ejecutar el modelo en equipos con memoria unificada limitada, como portatiles Mac con 8 o 16 GB de RAM, a costa de una perdida de fidelidad frente a la referencia en BF16.

Su relevancia actual radica en la combinacion de tres factores: alineamiento de seguridad mediante RL con recompensa hibrida (maximizacion de seguridad, maximizacion de utilidad y minimizacion de rechazos innecesarios), cuantizacion agresiva por debajo de 4,5 bits por peso, y soporte nativo para el ecosistema MLX de Apple, que facilita el despliegue local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con modos de razonamiento hibrido |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3-bit affine (OBS/GPTQ) con grupos de 64 y 128; capas norm en BF16; embeddings en 4-bit |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es un transformer denso de 4.000 millones de parametros. El ajuste de seguridad se realizo mediante aprendizaje por refuerzo con una funcion de recompensa hibrida que optimiza tres objetivos simultaneos: maximizacion de seguridad (penalizando contenido danino detectado por Qwen3Guard-Gen-4B), maximizacion de utilidad (premiando respuestas genuinamente utiles evaluadas por WorldPM-HelpSteer2) y minimizacion de rechazos innecesarios (penalizando rechazos excesivos identificados tambien por Qwen3Guard-Gen-4B). Este diseno busca evitar que el modelo adopte un comportamiento por defecto de rechazo ante cualquier prompt.

La cuantizacion de esta variante se ha realizado con tecnicas OBS/GPTQ sobre los pesos del modelo base. El mapa de precision es el siguiente: los embeddings y el lm_head comparten pesos en 4-bit affine con group_size=128; las proyecciones de atencion (q, k, v, o) estan en 3-bit affine con group_size=64; las proyecciones MLP (gate, up, down) en 3-bit affine con group_size=128; y los pesos de normalizacion (RMSNorm, layernorm, q_norm, k_norm) se mantienen en BF16. El resultado es un modelo por debajo de 4,5 bits por peso, orientado a entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional y no conversacional en modo chat.
- Razonamiento hibrido: soporta modo think (razonamiento extendido con etiquetas think) y modo non-think, heredado de Qwen3-4B.
- Generacion de codigo y resolucion de problemas matematicos (evaluado en AIME25 y LCB-v6).
- Capacidad de razonamiento cientifico y de sentido comun (evaluado en GPQA).
- Alineamiento de seguridad reforzado frente a prompts adversarios y contenido danino.
- Reduccion de rechazos innecesarios gracias a la funcion de recompensa hibrida.
- Soporte de conversaciones multi-turno (pipeline text-generation).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada, aunque el modo think facilita cadenas de razonamiento.

## Casos de uso

- Despliegue local en Apple Silicon: el modelo esta disenado para ejecutarse con mlx-lm en Macs con memoria unificada limitada (8-16 GB) gracias a su tamano de 1,713 GB y su cuantizacion a 3 bits. Se usaria para prototipado rapido y asistentes locales sin conexion.
- Asistentes conversacionales con filtrado de seguridad: el alineamiento RL con recompensa hibrida reduce respuestas daninas manteniendo utilidad, lo que lo hace adecuado para chatbots de atencion al usuario donde se requiere un equilibrio entre seguridad y calidad de respuesta.
- Generacion de codigo en entornos con recursos limitados: con un rendimiento de 27,7% Pass@1 en LCB-v6 (modo non-think) y 47,5% en modo think, puede utilizarse como asistente de codigo en portatiles sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas detalladas de divergencia KL y top-1 agreement frente a la referencia BF16, lo que lo convierte en un caso de estudio para investigar el impacto de la cuantizacion a 3 bits en modelos de 4B.
- Razonamiento matematico en modo think: con un 63,5% Pass@1 en AIME25 (modo think), es adecuado para tareas de resolucion de problemas matematicos donde se prioriza el razonamiento extendido sobre la latencia.
- Investigacion en alineamiento de seguridad: el modelo base Qwen3-4B-SafeRL sirve como referencia para estudiar el efecto del RL con recompensa hibrida en la tasa de rechazo y la seguridad, y esta variante cuantizada permite reproducir experimentos en hardware de consumo.
- Clasificacion y moderacion de contenido: aunque no es su proposito principal, el modelo puede integrarse en pipelines de moderacion como generador de respuestas seguras o como componente de un sistema mayor de filtrado.

## Benchmarks y rendimiento

El autor proporciona metricas de fidelidad de la cuantizacion frente a la referencia PyTorch BF16 (evaluada en fp16) sobre WikiText-2 (80x512), chat en texto plano (39x512) y prosa reservada (40x512). La comprobacion de respuestas se realiza con decodificacion greedy en mlx-lm (BF16 = 7/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,713 | 0,244273 | 80,23% | 0,210908 | 82,47% | 0,220540 | 79,49% | 6/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002046 | 97,74% | 0,001606 | 98,28% | 0,002007 | 97,58% | - |
| Xylolabs MLX 6-bit | 3,366 | 0,004809 | 96,97% | 0,004280 | 97,65% | 0,004101 | 97,15% | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,064354 | 88,68% | 0,061976 | 90,41% | 0,066913 | 88,16% | 6/7 |

El modelo base Qwen3-4B-SafeRL reporta los siguientes resultados frente a Qwen3-4B:

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 | AIME25 | LCB-v6 | GPQA |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 1,713 GB en disco; en tiempo de ejecucion, con overhead de MLX y KV cache, se estima un uso de memoria unificada de aproximadamente 2-3 GB para secuencias cortas.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 8 GB o superior. No esta disenado para GPUs NVIDIA; requiere el runtime MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada. En GPUs NVIDIA consumer no es directamente ejecutable con este formato.
- Opciones de despliegue: mlx-lm (libreria oficial), con el comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-3bit --prompt "Hello"`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual (safetensors MLX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-SafeRL-MLX-3bit | 4B | No disponible | 1,713 GB | Apache 2.0 | MLX safetensors | 3-bit, top-1 ~80-82% vs BF16 |
| Xylolabs Qwen3-4B-SafeRL-MLX-4bit | 4B | No disponible | 2,318 GB | Apache 2.0 | MLX safetensors | 4-bit, top-1 ~88-90% vs BF16 |
| Xylolabs Qwen3-4B-SafeRL-MLX-6bit | 4B | No disponible | 3,366 GB | Apache 2.0 | MLX safetensors | 6-bit, top-1 ~97% vs BF16 |
| Xylolabs Qwen3-4B-SafeRL-MLX-8bit | 4B | No disponible | 4,274 GB | Apache 2.0 | MLX safetensors | 8-bit, top-1 ~97,5-98% vs BF16 |
| Qwen3-4B-SafeRL (BF16) | 4B | No disponible | No disponible | Apache 2.0 | safetensors (PyTorch) | Referencia sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida notable de fidelidad: la divergencia KL media es de aproximadamente 0,22-0,24 frente a 0,002-0,005 en las variantes de 6 y 8 bits, y el top-1 agreement baja al 79-82%. Para tareas sensibles a la precision, se recomienda usar 4-bit o superior.
- El modelo base Qwen3-4B-SafeRL muestra una ligera degradacion en benchmarks de razonamiento respecto a Qwen3-4B (por ejemplo, GPQA en modo think baja de 55,9 a 51,2, y AIME25 de 65,6 a 63,5), un compromiso habitual del alineamiento de seguridad.
- Riesgo de alucinacion: no se han publicado datos especificos de tasas de alucinacion en la informacion disponible; como todo LLM de 4B, es propenso a generar contenido plausible pero incorrecto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; no se debe asumir soporte multilingue sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-SafeRL puede tener terminos adicionales que deben revisarse; la model card indica que los pesos se han convertido desde Qwen/Qwen3-4B-SafeRL.
- Compatibilidad: este formato MLX solo funciona en Apple Silicon; no es portable a GPUs NVIDIA ni a entornos Linux con CUDA sin reconversion.
- El modelo esta orientado a memoria limitada y no debe usarse como sustituto de la version BF16 en aplicaciones donde la precision sea critica.
- La cuantizacion 3-bit puede degradar el comportamiento en tool calling y agentes, aunque no hay datos especificos al respecto en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Modelo Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Modelo WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (herramienta de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
