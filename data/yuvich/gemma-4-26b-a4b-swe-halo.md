# yuvich/gemma-4-26B-A4B-swe-halo

## Resumen

Gemma-4-26B-A4B-swe-halo es un ajuste fino (post-entrenamiento) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario yuvich para la competición White Circle Halo. El modelo parte de una arquitectura MoE (mixture of experts) con 26B parámetros totales y 4B activos, e incorpora un entrenamiento en dos fases orientado a ingeniería de software y tool calling nativo. Su relevancia radica en que demuestra mejoras sustanciales sobre el modelo base con un coste de entrenamiento reducido (una sola GPU H200) mediante LoRA de solo atención y autodestilación con Reverse-KL.

El ajuste se realizó manteniendo congelados los 128 expertos MoE y el router, aplicando únicamente LoRA sobre las proyecciones de atención. El resultado son pesos BF16 fusionados y autónomos, distribuidos bajo la licencia Gemma. El modelo está orientado principalmente al inglés y a tareas de codificación, razonamiento multi-paso y uso de herramientas en contextos largos de hasta 256K tokens.

La propuesta es relevante para desarrolladores que necesitan un modelo de código con tool calling fiable y ventanas de contexto extensas, con un endpoint vLLM público disponible para pruebas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 128 expertos, basado en Gemma 4 |
| Parámetros totales | 26B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 4B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 262.144 tokens (256K) en despliegue vLLM |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (BF16 fusionado, variante stage2-v2-opd-merged) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 con 128 expertos y router, ambos congelados durante todo el post-entrenamiento. El ajuste se limita a LoRA sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) con r=64 y alpha=128, lo que preserva la capacidad experta del modelo base mientras adapta el comportamiento de atención a las tareas objetivo.

El entrenamiento consta de dos fases. La primera es un SFT con LoRA calibrado por pensamiento (lr=5e-5, 2 épocas, max_length=10240) sobre 657 trazas verificadas por ejecución, provenientes de nvidia/Open-SWE-Traces v2.0, completaciones de código verificadas con tests unitarios sobre KodCode/KodCode-V1 y PrimeIntellect/verifiable-coding-problems, más 24 rechazos de honestidad epistémica. La segunda fase aplica autodestilación privilegiada con Reverse-KL (Halo SDPG, lr=3e-5, 1 época, sdpg_beta_base=1.0, confidence_weight_opd=true, confidence_power=1.5) sobre 260 ejemplos disjuntos, inyectando parches dorados solo en el contexto del profesor. Los pesos finales se fusionan en BF16.

## Capacidades

- Generación de texto y razonamiento multi-paso en inglés.
- Codificación y resolución de problemas de ingeniería de software (SWE).
- Tool calling / function calling nativo, con parser y chat template específicos para Gemma 4.
- Razonamiento con etiquetas think (modo de razonamiento configurable mediante reasoning_effort).
- Manejo de contextos largos de hasta 256K tokens, incluyendo repositorios multi-archivo.
- Razonamiento matemático (GSM8K) e instrucciones verificables (IFEval).
- Rechazos de honestidad epistémica ante peticiones fuera de alcance.
- Capacidad de imagen-a-texto según los tags del repositorio (image-text-to-text), aunque la model card se centra en texto y código.

## Casos de uso

- Asistencia de codificación en producción: el modelo puede integrarse en pipelines de CI/CD para generar parches y completaciones verificables, dado su entrenamiento sobre trazas verificadas por ejecución y su soporte de tool calling nativo.
- Agentes de ingeniería de software autónomos: con 256K de contexto puede analizar repositorios multi-archivo y ejecutar bucles multi-paso de herramientas, adecuado para tareas de reparación de bugs y refactorización.
- Automatización de pruebas unitarias: la mejora en BigCodeBench y en completaciones verificadas lo hace útil para generar y validar tests sobre código existente.
- Razonamiento matemático asistido: el salto en GSM8K (de 42,5% a 85,0%) lo habilita para tutoría o verificación de cálculos en flujos educativos.
- Atención al cliente técnica con contexto largo: su ventana de 256K y tool calling permiten gestionar conversaciones multi-turno con documentación extensa adjunta.
- Evaluación de instrucciones y cumplimiento de formato: el rendimiento en IFEval lo hace apto para tareas de extracción estructurada y generación con restricciones de formato.
- Despliegue en endpoints compatibles con OpenAI: el repositorio incluye chat template y parsers de razonamiento y herramientas para servir vía vLLM con clientes estándar.

## Benchmarks y rendimiento

Resultados verificados con 3 semillas (42, 100, 2026), temperatura 0,2, sobre 1 GPU H200 y 190 tareas por semilla en vLLM.

| Suite (tareas por semilla) | Base 26B (media ± std) | Halo v2 OPD (media ± std) | Delta |
|---|---:|---:|---:|
| Macro global 7 suites (190) | 51,87% ± 4,10% | 65,32% ± 2,54% | +13,45 pts |
| Macro SWE/coding 3 suites (104) | 36,48% ± 1,26% | 47,13% ± 1,03% | +10,65 pts |
| Pruebas OOD de ingeniería (12) | 30,55% ± 4,81% | 61,11% ± 4,82% | +30,56 pts |
| Repos multi-archivo en vivo (12) | 38,89% ± 4,82% | 36,11% ± 4,82% | -2,78 pts |
| BigCodeBench v0.1.4 (80) | 40,00% ± 1,25% | 44,17% ± 1,91% | +4,17 pts |
| Macro tool/general contexto largo (86) | 67,27% ± 8,65% | 83,52% ± 5,61% | +16,25 pts |
| Tool action 18K turno 1 (20) | 100,00% ± 0,00% | 100,00% ± 0,00% | 0,00 pts |
| Repos en vivo 20K contexto largo (6) | 55,55% ± 25,46% | 72,22% ± 19,24% | +16,67 pts |
| GSM8K test math (40) | 42,50% ± 4,33% | 85,00% ± 4,33% | +42,50 pts |
| IFEval instruction checks (20) | 50,00% ± 0,00% | 71,67% ± 2,89% | +21,67 pts |
| Tiempo de reloj 3 semillas | 53,8 min | 19,0 min | 2,84× más rápido |

Con decodificación greedy (temperatura 0,0), la macro SWE/coding de 3 suites sube de 28,75% a 54,72% (+26,0 pts), con 0/12 truncamientos OOD (frente a 9/12 del base) y 0/80 truncamientos de código vacío en BigCodeBench (frente a 28/80 del base).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 51,6 GB en safetensors BF16. Para 26B en BF16 se requiere aproximadamente 52 GB de pesos, más overhead de KV cache para 256K de contexto.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento y evaluación); para inferencia en BF16 se necesita una GPU con al menos 80 GB de memoria o multi-GPU.
- Cabe en GPU de consumo: no en BF16; requeriría cuantización (no publicada en el repo) para GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: vLLM con `--moe-backend triton`, `--max-model-len 262144`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4` y chat template `gemma4-serve.jinja` incluido en el repo.
- Endpoint público: vLLM en Modal con scale-to-zero, compatible con OpenAI.
- Latencia y throughput: no disponibles; el dato de 2,84× más rápido corresponde al tiempo de evaluación, no a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-26B-A4B-swe-halo | 26B totales / 4B activos | 256K | Gemma Terms of Use | Hugging Face + endpoint vLLM |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | Gemma Terms of Use | Hugging Face |
| Alternativas de código con tool calling | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base muestra mejoras de +13,45 pts en la macro global y +10,65 pts en SWE/coding. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está verificado.
- El recuento de parámetros (26B totales, 4B activos) proviene del nombre del modelo y no está verificado.
- En repos multi-archivo en vivo con temperatura 0,2 el modelo empeora ligeramente frente al base (-2,78 pts), aunque mejora con decodificación greedy.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mitigaciones específicas más allá de los 24 rechazos de honestidad epistémica incluidos en el entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Gemma Terms of Use: restricciones de uso comercial y obligaciones de atribución según los términos de Google.
- Requiere chat template y parsers específicos para evitar fugas de tokens de herramientas en streaming multi-turno.
- El endpoint público está en Modal con scale-to-zero, por lo que puede presentar arranques en frío.
- No se publican cuantizaciones en el repositorio, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuvich/gemma-4-26B-A4B-swe-halo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/yuvich/gemma4-swe-halo-data-v2
- Writeup y figuras: https://huggingface.co/spaces/yuvich/gemma4-26b-swe-halo-writeup
- Repositorio Halo: https://github.com/whitecircle/halo
- Endpoint vLLM (Modal): https://yuvraj-cyborg--gemma4-26b-swe-halo-serve-opencode.modal.run/v1
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
