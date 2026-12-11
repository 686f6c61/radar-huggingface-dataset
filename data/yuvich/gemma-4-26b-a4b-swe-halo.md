# yuvich/gemma-4-26B-A4B-swe-halo

## Resumen

Gemma-4-26B-A4B-SWE (Halo v2 OPD) es un modelo derivado por post-entrenamiento de `google/gemma-4-26B-A4B-it`, publicado por el usuario yuvich (Yuvraj Biswal). Parte de la arquitectura MoE de Gemma 4 con 25.805.936.206 parámetros totales y aproximadamente 4B parámetros activos por token, junto con una ventana de contexto de 256K tokens. El objetivo es convertir el modelo base conversacional en un asistente especializado en ingeniería de software y uso nativo de herramientas (tool calling) para el cliente OpenCode, con respuestas concisas y verificadas por ejecución.

La relevancia del modelo reside en su método de entrenamiento: dos etapas de LoRA limitadas a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), manteniendo congelados los 128 expertos MoE y el router. La primera etapa es un SFT calibrado sobre 657 trazas verificadas por ejecución; la segunda es una auto-destilación con pérdida Reverse-KL ("Halo SDPG") sobre 260 ejemplos disjuntos, donde el profesor recibe los parches gold en su contexto. El resultado se fusiona en pesos BF16 standalone.

El autor reporta mejoras medias de +13,45 puntos en un macro de 7 suites (190 tareas verificadas, 3 semillas) y +30,56 puntos en sondas de ingeniería fuera de distribución, con una reducción del tiempo de pared de 53,8 a 19,0 minutos para las tres semillas. Es un modelo de nicho, con cero descargas y cero likes en el momento de la ficha, y licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 128 expertos, router congelado en el post-entrenamiento |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors (BF16, repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4: 128 expertos con enrutamiento por token y aproximadamente 4B parámetros activos sobre 25,8B totales. El post-entrenamiento no toca los expertos ni el router; solo se aplican adaptadores LoRA de rango 64 y alpha 128 sobre las proyecciones de atención, con `lr=5e-5`, 2 épocas y `max_length=10240` en la primera etapa. El dataset de SFT combina 657 trazas verificadas por ejecución: `nvidia/Open-SWE-Traces` v2.0, completaciones de código on-policy del modelo base verificadas con tests unitarios sobre `KodCode/KodCode-V1` y `PrimeIntellect/verifiable-coding-problems`, más 24 rechazos de honestidad epistémica.

La segunda etapa aplica auto-destilación privilegiada con pérdida Reverse-KL (`sdpg_loss=reverse_kl`, `sdpg_beta_base=1.0`, `opd_exclude_eos=true`, `confidence_weight_opd=true`, `confidence_power=1.5`, `lr=3e-5`, 1 época) sobre 260 ejemplos estrictamente disjuntos, inyectando los parches gold únicamente en el contexto del profesor. Los adaptadores se fusionan en pesos BF16 standalone (`stage2-v2-opd-merged`). El repositorio incluye una plantilla de chat `gemma4-opencode-serve.jinja` para que los clientes OpenCode que omiten `reasoning_effort` caigan limpiamente en `medium` sin filtrar tokens de herramienta en streaming.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de ingeniería de software.
- Uso nativo de herramientas (tool calling) compatible con el parser `gemma4` de vLLM y con el cliente OpenCode.
- Razonamiento multi-paso para resolución de repositorios y parcheo de código.
- Completaciones de código verificables, con énfasis en respuestas concisas y ejecutables.
- Razonamiento matemático (mejora reportada en GSM8K).
- Seguimiento de instrucciones (mejora reportada en IFEval).
- Manejo de contexto largo (hasta 256K tokens) para repositorios y conversaciones extensas.
- Rechazos de honestidad epistémica entrenados explícitamente (24 ejemplos).
- Capacidades multimodales heredadas del modelo base (tag `image-text-to-text`), aunque el post-entrenamiento se centra en texto y código.
- Idioma: únicamente inglés según la model card.

## Casos de uso

- Asistente de parcheo en repositorios: el modelo puede recibir un repositorio y una descripción de bug, razonar sobre el código y generar un parche ejecutable, aprovechando el contexto de 256K para incluir varios ficheros relevantes y las trazas de ejecución.
- Integración en OpenCode como agente de coding: el soporte nativo de tool calling y la plantilla `gemma4-opencode-serve.jinja` permiten conectarlo a un endpoint vLLM compatible con OpenAI y usarlo como backend de un agente que edita ficheros y ejecuta tests.
- Generación de tests unitarios: dado un módulo, el modelo produce tests verificables, apoyándose en el entrenamiento sobre `PrimeIntellect/verifiable-coding-problems` y en la verificación por ejecución.
- Automatización de revisiones de código: con contexto largo puede analizar diffs extensos y detectar regresiones, y su entrenamiento en trazas SWE lo hace adecuado para tareas de razonamiento sobre cambios.
- Resolución de problemas matemáticos y de instrucciones en pipelines de evaluación: las mejoras reportadas en GSM8K (+42,5 puntos) e IFEval (+21,67 puntos) lo hacen útil como modelo de referencia en entornos de evaluación internos.
- Despliegue en endpoints serverless con scale-to-zero: el autor publica un endpoint Modal con vLLM y 256K de contexto, adecuado para cargas intermitentes de agentes de coding.
- Sustituto ligero de modelos densos grandes en tareas SWE: con ~4B parámetros activos, ofrece un coste de inferencia menor que un denso de 26B, lo que lo hace viable para iteraciones rápidas en CI/CD.

## Benchmarks y rendimiento

Resultados reportados por el autor (3 semillas: 42, 100, 2026; temperatura 0,2; 1× H200; 190 tareas verificadas por semilla, 570 ejecuciones por modelo):

| Suite (tareas por semilla) | Base 26B (media ± desv.) | Halo v2 OPD (media ± desv.) | Delta |
|---|---:|---:|---:|
| Macro global de 7 suites (190) | 51,87% ± 4,10% | 65,32% ± 2,54% | +13,45 pts |
| Macro SWE/coding de 3 suites (104) | 36,48% ± 1,26% | 47,13% ± 1,03% | +10,65 pts |
| Sondas de ingeniería OOD duras (12) | 30,55% ± 4,81% | 61,11% ± 4,82% | +30,56 pts |
| Repos OpenCode-tool en vivo (12) | 38,89% ± 4,82% | 36,11% ± 4,82% | -2,78 pts (greedy: 41,7% vs 33,3%) |
| BigCodeBench v0.1.4 (80) | 40,00% ± 1,25% | 44,17% ± 1,91% | +4,17 pts |
| Macro OpenCode-Real y general de 4 suites (86) | 67,27% ± 8,65% | 83,52% ± 5,61% | +16,25 pts |
| OpenCode 18K Turn-1 action (20) | 100,00% ± 0,00% | 100,00% ± 0,00% | 0,00 pts |
| LongCtx 20K OpenCode repos (6) | 55,55% ± 25,46% | 72,22% ± 19,24% | +16,67 pts |
| GSM8K test math (40) | 42,50% ± 4,33% | 85,00% ± 4,33% | +42,50 pts |
| IFEval instruction checks (20) | 50,00% ± 0,00% | 71,67% ± 2,89% | +21,67 pts |
| Tiempo de pared para 3 semillas | 53,8 min | 19,0 min | 2,84× más rápido |

Con decodificación greedy (`temperature = 0.0`), la macro SWE/coding de 3 suites sube de 28,75% a 54,72% (+26,0 pts), con 0/12 truncamientos OOD (frente a 9/12 del base) y 0/80 truncamientos de código vacío en BigCodeBench (frente a 28/80 del base).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52 GB solo para pesos, más overhead de KV cache; se recomienda al menos 1× H200 (141 GB) o 1× A100 80 GB para contexto completo de 256K.
- El autor entrenó y evaluó en una única NVIDIA H200.
- En cuantización de 8 bits los pesos ocuparían ~26 GB; en 4 bits, ~13 GB, aunque el autor no publica pesos cuantizados y la calidad en cuantización no está verificada.
- GPU consumer: no cabe en RTX 4090 (24 GB) en BF16; en 4 bits podría ajustarse en 24 GB, pero requeriría conversión manual y no hay soporte documentado.
- Despliegue recomendado: vLLM con `--moe-backend triton --max-model-len 262144 --gpu-memory-utilization 0.90 --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4 --chat-template gemma4-opencode-serve.jinja`.
- El autor publica un endpoint Modal con scale-to-zero para OpenCode.
- Latencia y throughput: no disponible de forma absoluta; el autor reporta que las 3 semillas de evaluación tardaron 19,0 min frente a 53,8 min del base (2,84× más rápido).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SWE/coding reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-SWE (Halo v2 OPD) | 25,8B totales / ~4B activos | 256K | 47,13% (macro 3 suites, 3 semillas) | Gemma Terms of Use | Hugging Face, endpoint Modal |
| google/gemma-4-26B-A4B-it (base) | 25,8B totales / ~4B activos | 256K | 36,48% (misma macro) | Gemma Terms of Use | Hugging Face |
| Alternativas SWE de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada; la comparación directa con el modelo base es la única sustentada por el autor.

## Limitaciones y advertencias

- El modelo solo declara inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El autor reporta una regresión de -2,78 puntos en repos OpenCode-tool en vivo (12 tareas), aunque en greedy la tendencia se invierte (41,7% vs 33,3%); el resultado es sensible a la temperatura.
- El post-entrenamiento se limita a LoRA de atención; los expertos MoE y el router no se ajustan, lo que puede limitar la adaptación a dominios muy alejados del dataset.
- El dataset de SFT y auto-destilación es pequeño (657 y 260 ejemplos), lo que aumenta el riesgo de sobreajuste a los formatos de OpenCode y de las trazas utilizadas.
- Riesgo de alucinación en código no verificado por ejecución; el autor enfatiza la verificación por ejecución, pero el modelo no la garantiza en producción.
- Licencia Gemma Terms of Use: uso comercial permitido con obligaciones de atribución y restricciones de la licencia; revisar los términos antes de desplegar.
- Repositorio con 0 descargas y 0 likes: no hay validación independiente de los resultados reportados.
- No se publican pesos cuantizados ni resultados en cuantización; el despliegue en hardware consumer no está documentado.
- El endpoint Modal es de scale-to-zero y de terceros; no hay garantía de disponibilidad ni de SLA.
- La fecha de creación del repositorio (2026-12-11) y la nomenclatura del modelo base deben contrastarse con la disponibilidad real del modelo Gemma 4 en el momento de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuvich/gemma-4-26B-A4B-swe-halo
- Writeup y figuras: https://huggingface.co/spaces/YuvrajBiswal/gemma4-26b-swe-halo-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/YuvrajBiswal/gemma4-swe-halo-data-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Endpoint vLLM OpenCode (Modal): https://yuvraj-cyborg--gemma4-26b-swe-halo-serve-opencode.us-east.modal.run/v1
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
