# tjarvis91/Qwen2.5-1.5B-Instruct-quanted

## Resumen

`tjarvis91/Qwen2.5-1.5B-Instruct-quanted` es una cuantizacion extrema del modelo instructivo `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba, publicada por el usuario tjarvis91 (JE Horizon) bajo el formato propietario LookAtMyQuant (`lamq-1`). El objetivo es comprimir un modelo de 2,875 GiB a 0,437 GiB (6,57x de compresion, 2,434 bits efectivos por peso) para que pueda ejecutarse en GPUs de consumo de 4, 6, 8 y 16 GB sin errores de memoria.

La tecnica combina transformadas de Hadamard aleatorizadas (Sylvester y Paley RHT) para dispersar los valores atipicos, un trellis de fila con 4.096 estados y busqueda de Viterbi (denominado `rtr2`/`rtr3`) y una asignacion de roles por sensibilidad KL que mantiene mas bits en capas criticas. El resultado es una cuantizacion de aproximadamente 2,4 bits por peso, muy por debajo de las cuantizaciones habituales de 4 u 8 bits.

Es relevante por su enfoque agresivo de compresion para entornos con VRAM muy limitada, aunque el coste en calidad es notable: la perplejidad pasa de 33,24 en BF16 a 70,70 tras la cuantizacion, y la divergencia KL respecto a BF16 es de 0,9646 nats por token. El modelo base tiene 1.500 millones de parametros, contexto nativo de 32.768 tokens y licencia Apache 2.0, aunque la licencia de esta cuantizacion concreta no esta declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) cuantizado con LookAtMyQuant Trellis |
| Parametros totales | 1.543.569.408 pesos cuantizados (modelo base Qwen2.5-1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Trellis de 2,434 bits efectivos por peso (roles `tr2`, `tr3`, `lm4`); 12 bits por estado de trellis, 4.096 estados |
| Idiomas soportados | en (segun la model card; el modelo base soporta multiples idiomas, pero esta ficha solo declara ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors + formato propietario `lamq-1` (`lamq.json` + bitstreams uint32 empaquetados) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2, con 1.500 millones de parametros y contexto de 32.768 tokens. Esta version no ha sido reentrenada: es una cuantizacion post-entrenamiento del checkpoint instructivo original de Qwen. La model card no aporta informacion sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

La innovacion tecnica reside en el pipeline de cuantizacion. Primero se aplican transformadas de Hadamard ortogonales con vectores de signo Rademacher deterministas para convertir los valores atipicos en gaussianas casi i.i.d. Despues, cada fila de pesos se codifica mediante busqueda de Viterbi sobre un trellis de registro de desplazamiento de 2^12 estados, ajustado con medias exponenciales de decaimiento cosenoidal, y se refita la escala de fila por minimos cuadrados. Por ultimo, la asignacion por sensibilidad KL retiene 3-4 bits en proyecciones sensibles (`v_proj`, compuertas, primera y ultima capa del decoder y tablas de tokens) y comprime el resto a 2 bits. Se cuantizaron 197 matrices.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y resolucion de problemas de complejidad media.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad limitada por el tamano y por la perdida de calidad de la cuantizacion).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues del modelo base (la model card solo declara ingles).
- Ejecucion local en GPUs de consumo con poca VRAM y en Apple Silicon via MLX.
- No dispone de vision ni audio.

## Casos de uso

- Prototipado local en portatiles con GPU de 4-6 GB: permite cargar y probar un modelo instructivo completo sin OOM, util para validar prompts e interfaces antes de pasar a un modelo mayor.
- Asistentes de texto offline en Windows 11: el formato `lamq-1` y las herramientas de JE Horizon estan pensados para flujos locales en Windows con multiples GPUs de consumo.
- Generacion de texto de baja latencia en entornos embebidos o con recursos muy restringidos, donde un modelo de 1,5B en 2,4 bits ocupa menos de 0,5 GB en disco.
- Filtrado y clasificacion de texto simple: tareas de etiquetado o resumen corto donde la perdida de perplejidad no es critica.
- Educacion e investigacion sobre tecnicas de cuantizacion extrema: sirve como caso de estudio reproducible de trellis, Hadamard y asignacion por sensibilidad.
- Pruebas de pipelines de inferencia con vLLM o llama.cpp adaptados al formato, para medir el impacto real de 2,4 bits en tareas concretas.
- No recomendado para produccion con requisitos de calidad alta, atencion al cliente o generacion de codigo critico, dado el deterioro medido.

## Benchmarks y rendimiento

| Metrica | BF16 (base) | Cuantizado (2,434 bpw) |
|---|---|---|
| Perplejidad en held-out | 33,2375 | 70,6994 |
| Divergencia KL vs BF16 | — | 0,9646 nats/token |
| RMSE relativo medio por matriz | — | 0,20404 |
| RMSE relativo maximo por matriz | — | 0,26329 |
| Tamano en disco | 2,875 GiB | 0,437 GiB |
| Compresion | — | 6,57x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico test de generacion codiciosa incluido produce una respuesta incoherente sobre cuantizacion, lo que sugiere un deterioro cualitativo significativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB para los pesos; con cache KV para 32.768 tokens puede requerir 1-2 GB adicionales segun el lote.
- GPU recomendadas: cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100); el modelo esta pensado para GPUs de consumo.
- Cabe en GPUs de consumo de 4, 6, 8 y 16 GB segun la model card; tambien en Apple Silicon via MLX.
- Opciones de despliegue: el formato `lamq-1` requiere la libreria `lookatmyquant` (GitHub de ShinMegamiBoson); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Calidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-quanted (este) | 1,5B | 32.768 | 2,434 bpw trellis | no disponible | Perplejidad 70,70 |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | BF16 | Apache 2.0 | Perplejidad 33,24 |
| Qwen2.5-1.5B-Instruct-GGUF (Q4_K_M) | 1,5B | 32.768 | ~4,5 bpw | Apache 2.0 | Perdida de calidad moderada |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | BF16 / GGUF | Apache 2.0 | Alternativa de tamano similar |

La comparativa con GGUF Q4_K_M es la mas directa: ofrece una compresion menor (aproximadamente 1 GB) pero con una perdida de calidad mucho mas contenida y soporte nativo en llama.cpp y Ollama. Este modelo solo tiene sentido cuando la restriccion de VRAM es extrema (menos de 1 GB para pesos).

## Limitaciones y advertencias

- Deterioro de calidad medido: la perplejidad se duplica (33,24 a 70,70) y la divergencia KL es alta, con generacion de ejemplo incoherente.
- Riesgo elevado de alucinacion y respuestas sin sentido, especialmente en tareas de razonamiento o codigo.
- La model card solo declara soporte de ingles; el multilingue del modelo base puede degradarse mas con la cuantizacion.
- Licencia no declarada en el repositorio: no se puede asumir uso comercial sin verificar los terminos del modelo base (Apache 2.0) y del formato `lamq-1`.
- Dependencia de una libreria no estandar (`lookatmyquant`) y de un formato propietario (`lamq.json`); no hay integracion con los runners habituales.
- Repositorio sin descargas ni likes en el momento de la consulta, sin validacion externa de la comunidad.
- No apto para produccion con requisitos de calidad, atencion al cliente o generacion de codigo critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Qwen2.5-1.5B-Instruct-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- JE Horizon: https://jehorizon.com/
- Pool Forge: https://jehorizon.com/poolforge/
- PyRe GPU: https://jehorizon.com/pyre/
- PyRe GPU en Microsoft Store: https://apps.microsoft.com/detail/9MZPG0LSZS31
- YouTube: https://www.youtube.com/@J.E.HERIZONLLC
- Discord: https://discord.gg/PtuHZDv5ju
