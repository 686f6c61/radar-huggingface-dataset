# tsuza/Jinen-2B

## Resumen

Jinen-2B (自然) es un modelo de lenguaje de 1,97B paramentos desarrollado por tsuza, entrenado desde cero sobre 11,76B de tokens de preentrenamiento y posteriormente afinado con 15,18M de tokens de post-entrenamiento multi-profesor. Emplea una arquitectura poco convencional de transformer recurrente con mezcla de expertos (looped-transformer MoE) que permite seleccionar en inferencia la profundidad de bucle R entre 1, 2 y 3, ejecutando 8, 12 o 16 bloques efectivos con unos 0,32B de paramentos activos por pasada.

El checkpoint final es un modelo instructivo y de function calling bilingue (japones e ingles) con soporte de tool calling en formato `tool_call`, ventana de contexto de 32.768 tokens y un cache de secuencia comprimido (TALA-MLA + FoX) que requiere entre 158 y 204 MiB a 32k tokens. Su relevancia actual reside en que explora dos lineas de investigacion activas —refinamiento recurrente de profundidad y compresion de cache latente— con un presupuesto de computo extremadamente bajo (0,012T tokens frente a los 10T-28T de modelos SLM comparables como Sarashina2.2 o LFM2.5-1.2B).

La model card es explicita al senalar que el modelo se publica para estudiar dinamicas de post-entrenamiento y arquitecturas recurrentes, no para memorizacion de conocimiento del mundo. En los benchmarks publicados obtiene resultados notoriamente bajos en tareas de codigo (7,7-8,7% de media) y moderados en function calling (35-36% en BFCL v3), aunque destaca en NIAH bilingue a 4k y 8k (100%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bucle (looped-transformer) y mezcla de expertos (MoE); nucleo GPU de 1,267B + CausalEngram v2 de 0,699B |
| Parametros totales | 1,966B unicos de inferencia (1,97B), excluyendo una cabeza MTP solo de entrenamiento de 3,28M |
| Parametros activos | ~0,32B por pasada |
| Profundidad de bucle | R en {1, 2, 3} -> 8, 12 o 16 bloques efectivos de ejecucion |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | research-mixed-upstream-attribution (licencia `other`, con atribucion de fuentes upstream) |
| Formato de pesos | PyTorch; kernels Triton en el repositorio GitHub del autor; GGUF no disponible |
| Cache de secuencia | TALA-MLA + FoX: 158,0 MiB (R=2) / 204,0 MiB (R=3) a 32.768 tokens |
| Datos de preentrenamiento | 11,76B tokens (coste reportado: 339,16 USD) |
| Datos de post-entrenamiento | 15,18M tokens multi-profesor (coste reportado: 10,06 USD) |

## Arquitectura y entrenamiento

El modelo combina un transformer recurrente (looped-transformer) con capas de mezcla de expertos. En lugar de apilar un numero fijo de capas, un conjunto reducido de bloques se ejecuta repetidamente: con R=1 se ejecutan 8 bloques efectivos, con R=2 son 12 y con R=3 son 16. Cada pasada activa unos 0,32B paramentos. La mayor parte del peso reside en el nucleo GPU (1,267B) y en una estructura de prefijo de 0,699B denominada CausalEngram v2 con 8 hashes, que puede descargarse a RAM del host para reducir el consumo de VRAM.

El post-entrenamiento usa datos de fuentes como Swallow-Magpie Ultra, un dataset sintetico de preferencias en japones generado con Qwen2.5-72B (191k pares), Japanese Creative Writing (39,6k), Tulu-3 SFT personas, ToolACE, apigen function calling, OpenCoder opc-sft-stage2 y un dataset sintetico JP-EN de codigo de 801k muestras. La model card menciona etapas de SFT+FTPO (58.003 episodios) y RLVR (640 tareas), con descontaminacion automatizada verificada con `leak_count = 0`. Tambien documenta que el post-entrenamiento en R=2-3 reduce el solapamiento de enrutadores MoE y compensa la deriva de NLL en tercera pasada (ganancias de +0,0069 en japones y +0,0066 en codigo/tool).

## Capacidades

- Generacion de texto conversacional en japones e ingles con ventana de 32.768 tokens.
- Razonamiento multi-paso mediante la seleccion de profundidad de bucle R (R=1, 2 o 3) en tiempo de inferencia.
- Function calling con salida en formato JSON-Schema `tool_call`, soportado por evaluaciones BFCL v3 y un modo de restriccion de herramientas (`Frozen-64`) con 0,0% de tasa de falsas llamadas a herramienta.
- Codigo en Python y evaluacion en HumanEval, JHumanEval y MBPP-Sanitized.
- Recuperacion de informacion en contexto largo (NIAH bilingue a 4k, 8k, 16k y 32k) con compresion de cache latente.
- Capacidades de escritura creativa en japones (dataset de creative writing incluido en post-entrenamiento).
- No incluye vision, audio ni otras modalidades segun la informacion disponible.

## Casos de uso

- Investigacion sobre transformers recurrentes: el modelo permite evaluar empiricamente el efecto de R en la calidad de generacion y la eficiencia de cache, sirviendo de banco de pruebas para estudiar refinamiento de profundidad.
- Evaluacion de compresion de cache latente: la combinacion TALA-MLA + FoX y el CausalEngram v2 con offload a RAM lo hacen adecuado para investigar tecnicas de contexto largo con memoria limitada.
- Asistentes bilingues japones-ingles de nicho: en aplicaciones donde el conocimiento factual no es critico pero se requiere conversacion multi-turno en ambos idiomas con 32k de contexto.
- Experimentos de function calling restringido: el modo `Frozen-64` y la baja tasa de falsos tool calls permiten estudiar politicas de restriccion de herramientas en agentes pequeños.
- Demostraciones educativas de tool calling: el snippet `minimal_infer.py --tool-demo` facilita ejecutar demos en una RTX 4090 sin infraestructura adicional.
- Estudio de dinamicas de post-entrenamiento multi-profesor: la model card documenta sistematicamente el drift y su compensacion con router overlap, util para investigadores que estudian ensamblado sintetico de profesorado.

## Benchmarks y rendimiento

Resultados publicados en la model card (do_sample=False, evaluacion sin fuga verificada):

| Modelo (presupuesto) | BFCL v3 (500) | IFEval (strict/loose) | M-IFEval-Ja | HumanEval | JHumanEval | MBPP-San. | Code Mean | NIAH (4k/8k/16k/32k) |
|---|---|---|---|---|---|---|---|---|
| Jinen-2B-Base (0.012T) | — | — | — | 4.9% | — | — | — | 90/40/60/20% |
| Jinen-2B @ R=2 | 35.0% | 24.8% / 26.6% | 11.6% / 13.4% | 7.9% | 4.9% | 13.2% | 8.7% | 100/100/80/30% |
| Jinen-2B @ R=3 | 36.0% | 25.1% / 26.6% | 10.5% / 12.2% | 6.7% | 3.7% | 12.8% | 7.7% | 100/100/80/30% |
| Sarashina2.2-1B (10T+) | 20.0%* | 21.6% / 23.3% | 15.7% / 18.6% | 21.3% | 18.9% | 20.6% | 20.3% | 10/50/N/A/N/A% |
| Sarashina2.2-3B (10T+) | 20.0%* | 33.8% / 37.5% | 19.2% / 25.0% | 48.8% | 42.1% | 37.4% | 42.7% | 100/100/N/A/N/A% |
| LFM2.5-1.2B (28T) | 79.0% | 79.7% / 81.5% | 35.5% / 39.0% | 54.9% | 39.0% | 42.0% | 45.3% | 100/90/100/90% |

Notas: *en BFCL v3, el desglose por split de Jinen-2B @ R=3 es Simple=51,0%, Multiple=52,0%, Live Simple=22,0%, Live Multiple=14,0%, Irrelevance=41,0%; Sarashina2.2 obtiene 0% en los cuatro splits de llamada. La tasa de restriccion de herramienta (`Frozen-64`) es 10,9% (R=2) y 14,1% (R=3), con 62,5% de aprobados de restriccion.

## Requisitos de hardware

- VRAM en inferencia: 2,81-2,95 GiB de VRAM GPU sostenida con prefill troceado cuando la tabla de prefijo de CausalEngram v2 (0,699B) se descarga a RAM del host; el cache de secuencia materializado ocupa 158,0 MiB (R=2) o 204,0 MiB (R=3) a 32.768 tokens.
- GPU recomendada: el autor reporta mediciones en 1x RTX 4090 (cabe sin problemas en consumer GPU).
- Cabe en consumer GPU: si, gracias al offload del CausalEngram a RAM y al bajo footprint del cache. Con 8-16 GiB de VRAM hay margen amplio.
- Opciones de despliegue: el repositorio oficial proporciona `scripts/minimal_infer.py` con PyTorch, tokenizers y kernels Triton. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput medido en 1x RTX 4090: 363,7 tok/s GPU / 280,8 tok/s con offload a CPU a 512 de contexto; 294,8 tok/s GPU / 264,3 tok/s con offload a CPU a 32.000 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Presupuesto preentrenamiento | BFCL v3 | Code Mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Jinen-2B | 1,97B | 32.768 | 11,76B tokens | 35-36% | 7,7-8,7% | research-mixed-upstream-attribution | HF + GitHub |
| Sarashina2.2-1B | ~1B | no disponible | 10T+ | 20,0%* | 20,3% | no disponible | no disponible |
| Sarashina2.2-3B | ~3B | no disponible | 10T+ | 20,0%* | 42,7% | no disponible | no disponible |
| LFM2.5-1.2B | ~1,2B | no disponible | 28T | 79,0% | 45,3% | no disponible | no disponible |

Comparativa centrada en el mismo nicho (SLM bilingues o japones-ingles). Jinen-2B destaca en NIAH bilingue a 4k y 8k y en tasa de restriccion de herramienta (0,0% de falsos tool calls), pero presenta un rendimiento de codigo muy por debajo de sus pares con presupuestos de preentrenamiento 850-2380 veces mayores.

## Limitaciones y advertencias

- El propio autor advierte que el preentrenamiento es de 0,012T tokens, 1/850 a 1/2.380 de los SLM comparables, por lo que el conocimiento factual del mundo es practicamente inexistente. No usar como base de conocimiento.
- Rendimiento de codigo muy bajo (7,7-8,7% de Code Mean en HumanEval/JHumanEval/MBPP): inadecuado para asistencia de programacion en produccion.
- IFEval (24,8-25,1% strict) indica cumplimiento de instrucciones limitado, por debajo incluso de Sarashina2.2-1B.
- La licencia `other` con nombre `research-mixed-upstream-attribution` implica una atribucion obligatoria de las fuentes upstream ademas de restricciones de investigacion; revisar terminos antes de uso comercial.
- Solo soporta japones e ingles; cualquier uso en castellano no esta contemplado.
- El cache de secuencia comprimido y el offload a RAM requieren el codigo de inferencia propietario del autor (kernels Triton); no hay integracion documentada con servidores estandar como vLLM o TGI, lo que limita el despliegue en produccion.
- Riesgo de alucinacion alto en dominios factuales dada la escala de preentrenamiento.
- Los resultados de post-entrenamiento muestran deriva de NLL compensada solo parcialmente (recupera ~13% en japones), lo que sugiere que la calidad en R=3 no es consistente con R=2.
- La model card declara que la publicacion es para investigacion de dinamicas arquitectonicas, no como modelo generalista listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tsuza/Jinen-2B
- Modelo base: https://huggingface.co/tsuza/Jinen-2B-Base
- GitHub: https://github.com/tsuzakiii/jinen
- Informe tecnico (PDF): https://github.com/tsuzakiii/jinen/blob/main/paper/Jinen_Technical_Report.pdf
- Datasets referenciados en la model card: https://huggingface.co/datasets/tokyotech-llm/swallow-magpie-ultra-v0.1 | https://huggingface.co/datasets/Aratako/Synthetic-JP-Preference-Dataset-Qwen2.5_72B-191k | https://huggingface.co/datasets/Aratako/Japanese-Creative-Writing-39.6k | https://huggingface.co/datasets/lightblue/tagengo-gpt4 | https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data | https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following | https://huggingface.co/datasets/Team-ACE/ToolACE | https://huggingface.co/datasets/argilla/apigen-function-calling | https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2 | https://huggingface.co/datasets/Aratako/Synthetic-JP-EN-Coding-Dataset-801k
