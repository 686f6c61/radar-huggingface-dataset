# Xylolabs/Pine-1-Preview

## Resumen

Pine-1-Preview es un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por Xylolabs, obtenido mediante ajuste fino supervisado (SFT) y aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen4-35B-A3B. Combina entrada de texto e imagen (pipeline image-text-to-text) con capacidades de razonamiento y generacion de texto, y conserva del modelo base el vocabulario de 248.320 tokens, el codificador de vision y una ventana de contexto de 1M tokens.

El modelo tiene 56.823.261.843 parametros totales en pesos (metadatos del Hub) y una configuracion MoE de 35B-A3B heredada del base, es decir, 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Su interes principal reside en el ajuste especifico para coreano e ingles, con mejoras notables en benchmarks de razonamiento, matematicas y codigo frente al modelo base, y en la incorporacion de una cabeza MTP (multi-token prediction) nativa de 31 tensores con tasas de aceptacion de 82,0% (K=1), 74,1% (K=2) y 66,4% (K=3), orientada a decodificacion especulativa.

Publicado bajo licencia Apache-2.0, es relevante para equipos que necesitan un modelo multimodal de contexto muy largo con buen rendimiento en coreano e ingles y que pueda desplegarse con vLLM o transformers sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP nativa |
| Parametros totales | 56.823.261.843 (pesos en el Hub); configuracion MoE 35B-A3B |
| Parametros activos | Aproximadamente 3B (configuracion A3B del modelo base) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el quickstart usa bfloat16) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Pine-1-Preview es un modelo MoE multimodal derivado de Qwen/Qwen4-35B-A3B. Mantiene la arquitectura del base: un transformer con mezcla de expertos de 35B parametros totales y unos 3B activos por token, un vocabulario de 248.320 tokens, un codificador de vision para entrada de imagenes y una ventana de contexto de 1M tokens. El ajuste se realizo con SFT y RL sobre datos en coreano e ingles.

Como innovacion tecnica destacable, incorpora una cabeza MTP (multi-token prediction) nativa de 31 tensores con K=1..3, entrenada sobre los pesos base congelados. Las tasas de aceptacion reportadas son 82,0% para K=1, 74,1% para K=2 y 66,4% para K=3, lo que permite decodificacion especulativa para acelerar la generacion. El modelo soporta modo de razonamiento configurable mediante `reasoning_effort` con valores `low`, `high` y `off`, con parametros de muestreo recomendados distintos segun el modo (temperatura 0,6 y top_p 0,95 en modo thinking; temperatura 0,7 y top_p 0,80 en modo directo).

## Capacidades

- Generacion de texto en ingles y coreano con soporte de razonamiento configurable (thinking low/high/off).
- Razonamiento matematico y cientifico avanzado (AIME 2026, GPQA Diamond, MMLU-Pro).
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench v6, HumanEval+, MBPP+).
- Comprension multimodal de imagen y texto (pipeline image-text-to-text con codificador de vision).
- Seguimiento de instrucciones en ingles (IFEval).
- Capacidades especificas en coreano (CLIcK, KMMLU-Pro 2026, KoBALT-700, CSAT 2027).
- Contexto largo de hasta 1M tokens para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante cabeza MTP nativa (K=1..3).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico y cientifico asistido: con un 83,3% en AIME 2026 y un 86,4% en GPQA Diamond, el modelo es adecuado para resolver problemas de nivel competitivo y preguntas de posgrado en ciencias, usando el modo thinking high con temperatura 0,6.
- Generacion y revision de codigo: su 57,7% en LiveCodeBench v6 y 78,7% en HumanEval+ lo hacen util para tareas de programacion, generacion de tests y explicacion de codigo en pipelines de desarrollo.
- Procesamiento de documentos largos en coreano e ingles: la ventana de 1M tokens permite analizar contratos, informes o expedientes completos sin troceado, con buen rendimiento en KMMLU-Pro 2026 (70,2%) y CLIcK (79,8%).
- Atencion al cliente multilingue (coreano/ingles): conversaciones multi-turno con contexto largo y seguimiento de instrucciones (IFEval 90,4% en instrucciones en ingles).
- Analisis de imagenes con texto asociado: el codificador de vision permite describir, extraer informacion o responder preguntas sobre imagenes combinadas con texto.
- Evaluacion educativa y preparacion de examenes coreanos: su rendimiento en el CSAT 2027 (283,2 en texto) y en KoBALT-700 lo hacen util para generar material de estudio y corregir respuestas.
- Servicio de inferencia acelerado: la cabeza MTP con tasas de aceptacion de hasta 82,0% en K=1 permite reducir latencia en despliegues con decodificacion especulativa.

## Benchmarks y rendimiento

| Benchmark | Pine-1-Preview | Qwen4-35B-A3B |
|---|---:|---:|
| AIME 2026 | 83,3% | 50,0% |
| GPQA Diamond | 86,4% | 70,7% |
| MMLU-Pro | 83,6% | 64,7% |
| LiveCodeBench v6 | 57,7% | 36,6% |
| HumanEval+ / MBPP+ | 78,7% / 80,2% | 76,2% / 76,2% |
| IFEval (EN Inst / Prompt) | 90,4% / 85,6% | 74,3% / 69,0% |
| CLIcK / KMMLU-Pro 2026 | 79,8% / 70,2% | 78,4% / 65,9% |
| KoBALT-700 (fuga CJK) | 55,1% (8,7%) | 50,7% (29,1%) |
| CSAT 2027 (Texto 358Q / Est.) | 283,2 / 383,3 | 247,3 / 395,0 |

La model card menciona un documento BENCHMARKS.md con 27 benchmarks completos, comparativa con modelos coreanos, CSAT 2027, pureza CJK y tablas de arquitectura, no incluido en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56.823.261.843 parametros en bfloat16 (2 bytes por parametro) se requieren aproximadamente 114 GB de VRAM para cargar los pesos completos; el tamano del repositorio es de 113,7 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos, el despliegue en bfloat16 requiere GPUs de clase centro de datos (por ejemplo, H100 o A100 de 80 GB en configuracion multi-GPU).
- Cabe en GPU de consumo: no disponible; con 56.823 millones de parametros no cabe en una GPU de consumo individual en bfloat16.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Pine-1-Preview --trust-remote-code --dtype bfloat16`) y transformers (`AutoModelForCausalLM` con `trust_remote_code=True` y `device_map="auto"`).
- Latencia y throughput: no disponible; la cabeza MTP con aceptacion de 82,0% (K=1), 74,1% (K=2) y 66,4% (K=3) esta pensada para acelerar la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-Preview | 56,8B totales (MoE 35B-A3B) | 1M | AIME 2026 83,3%; MMLU-Pro 83,6%; LiveCodeBench v6 57,7% | Apache-2.0 | Hugging Face (Xylolabs/Pine-1-Preview) |
| Qwen4-35B-A3B | 35B totales (MoE A3B) | 1M | AIME 2026 50,0%; MMLU-Pro 64,7%; LiveCodeBench v6 36,6% | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano u otros idiomas no esta documentado.
- Fuga CJK: el benchmark KoBALT-700 reporta un 8,7% de fuga CJK, lo que indica contaminacion residual de caracteres CJK en respuestas coreanas.
- Alucinacion: no se han publicado tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene una licencia no especificada en la informacion disponible; conviene verificar las condiciones del base antes de produccion.
- Requiere `trust_remote_code=True` en transformers y vLLM, lo que implica ejecutar codigo del repositorio.
- Es una version Preview (denominacion del propio modelo); no hay garantias de estabilidad en produccion.
- El despliegue en bfloat16 exige aproximadamente 114 GB de VRAM, lo que limita su uso a infraestructura multi-GPU.
- La model card no detalla composicion del dataset de SFT/RL ni numero de tokens de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Xylolabs: https://xylolabs.com/en/
- Organizacion en Hugging Face: https://huggingface.co/Xylolabs
- GitHub: https://github.com/XylolabsInc
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Pine-1-Preview/blob/main/BENCHMARKS.md
