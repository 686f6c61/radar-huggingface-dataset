# Tifei/MindCell-v7.2-350M

## Resumen

MindCell v7.2 350M es un modelo de lenguaje autorregresivo de 352,6 millones de parámetros únicos desarrollado por Tifei, publicado en diciembre de 2026 y distribuido con licencia MIT. Su propuesta central es arquitectónica: sustituye el bloque transformer estándar (atención más FFN) por un único subcapa homogénea que vive sobre la hiperesfera unitaria L2 y combina atención local de ventana deslizante con memoria asociativa de tipo delta rule.

El modelo elimina el subbloque FFN, las convoluciones cortas y las activaciones ReLU/GELU/SiLU en el núcleo de mezcla, usando mezcla trilineal cúbica. El resultado es un estado de inferencia constante de O(1) por secuencia (9,09 MiB a 350M), lo que permite streaming hasta 64K tokens en una GPU de portátil de 8 GB. Se entrenó sobre 1.000 millones de tokens únicos y se acompaña de un checkpoint chat-SFT de 123,8M parámetros.

Es relevante para investigadores interesados en alternativas a la atención cuadrática con coste de memoria constante, y para desarrolladores que necesiten inferencia de contexto largo en hardware muy limitado. La evaluación de calidad de lenguaje se realizó hasta 8K tokens; el benchmark de 64K mide estabilidad de ejecución, memoria y throughput.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Única subcapa residual hiperesférica: atención local de ventana deslizante (W=32) + memoria asociativa WY-Delta con lectura-antes-de-escritura y shift=1 |
| Parametros totales | 352,6M únicos (L=24, d=1024, r=1184, W=32, H_a=8, d_k=128, d_v=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con T=2048; streaming verificado hasta 64K con estado constante |
| Tipos de cuantizacion | no disponible (checkpoints en BF16/FP32) |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), repo de 1,9 GB |

## Arquitectura y entrenamiento

MindCell es un modelo autorregresivo de una sola subcapa residual por bloque, definido sobre la hiperesfera unitaria L2. Cada bloque unifica mezcla de canales y mezcla temporal en una actualización única: no hay subbloque FFN independiente (SwiGLU/MLP eliminados), no hay ShortConv1d y el núcleo de mezcla no emplea ReLU, GELU ni SiLU, sino mezcla trilineal cúbica (u ⊙ v ⊙ (1 + d_g)). El mecanismo de estado combina atención local de ventana deslizante W=32 (3,00 MiB) con memoria asociativa WY-Delta tipo Householder con claves y consultas atadas y shift=1 (6,00 MiB para S más 0,09 MiB para k_prev), totalizando 9,09 MiB de estado persistente por secuencia a 350M, constante de 2K a 64K.

El preentrenamiento usa 1.000 millones de tokens únicos de FineWeb-Edu, Cosmopedia, FineMath y Code, con tokenizador GPT-2 BPE (V=50.304) y T=2048. El checkpoint de 350M se compara en igualdad de parámetros únicos (352,6M–353,1M, dispersión < 0,14%) con Gated DeltaNet puro, nGPT-Llama, Llama moderno y Gated DeltaNet + SWA, todos con el mismo tokenizador y flujo de entrenamiento (seed=2026). El checkpoint chat de 123,8M (L=12, d=768, W=32) añade SFT de instrucciones en inglés, bajando la perplejidad de validación de 9,65 a 7,85. Hallazgos mecanicistas destacados: shift=1 en la clave de escritura da el mínimo de perplejidad entre offsets probados (33,09 ± 0,23 frente a 47,80 ± 0,78 con shift=0), y reiniciar S recupera ~99% de la pérdida por truncación a 2K.

## Capacidades

- Generación de texto autorregresiva en inglés.
- Modelado de lenguaje con memoria asociativa de estado constante para contexto largo (streaming hasta 64K).
- Checkpoint chat-SFT de 123,8M con ajuste ligero de instrucciones en inglés.
- Inferencia con estado O(1) por secuencia, adecuada para despliegue en memoria limitada.
- Implementación en PyTorch con kernels Triton.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (solo inglés declarado).
- Visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: replicar las ablaciones iso-parámetro del paper con `scripts/reproduce_paper_stats.py` y comparar MindCell frente a Gated DeltaNet o Llama moderno con el mismo tokenizador y flujo de datos.
- Streaming de documentos largos en hardware de consumo: procesar secuencias de hasta 64K tokens manteniendo 9,09 MiB de estado en una RTX 4060 de 8 GB (1.221 MiB de VRAM pico), útil para resumen o extracción sobre textos extensos sin OOM.
- Evaluación de eficiencia de memoria en producción: servir peticiones largas con estado constante por secuencia, donde modelos de atención completa agotan memoria a 16K (~1,5 GiB).
- Prototipado de asistentes conversacionales en inglés con el checkpoint chat de 123,8M (2,67 MiB de estado), para pruebas de bajo coste en portátiles.
- Benchmarking de kernels Triton y memoria asociativa: medir throughput (46,8 tok/s a 64K en RTX 4060) y validar estabilidad numérica en la hiperesfera con `scripts/smoke_repro.py`.
- Docencia y experimentación académica: estudiar el efecto del offset de clave de escritura (shift 0/1/2) y las intervenciones sobre el estado S con modelos de 50M–350M entrenables en presupuesto reducido.

## Benchmarks y rendimiento

Comparativa iso-parámetro a 350M (mismo tokenizador, 1.000M tokens, seed=2026, T=2048):

| Modelo 350M | Val4 ↓ | Held-out 4-Dom (444/410 estricto) ↓ | Held-out 8K Tail-256 (28 docs) ↓ | lm-eval Mix8/Acc8/Norm8 ↑ | LAMBADA ↑ | Estado 64K / Decode RTX 4060 |
|---|---:|---:|---:|---:|---:|---:|
| MindCell (1 subcapa) | 8,537 | 10,353 / 10,264 | 26,645 (#1) | 47,75 / 45,30 / 46,03 | 19,00% | 9,09 MiB / 46,8 tok/s |
| Gated DeltaNet puro (kernel emparejado) | 8,494 | 10,390 / 10,284 | 27,577 | 47,90 / 45,46 / 45,90 | 19,27% | 6,35 MiB / 65,6 tok/s |
| nGPT-Llama (variante local, atención completa) | 8,326 | 10,068 / 9,967 | 34,139 (2K: 26,312) | 47,84 / 45,47 / 45,61 | 21,99% | OOM a 64K (1,5 GiB a 16K) |
| Llama moderno (atención completa) | 8,779 | 10,584 / 10,446 | 40,919 | 46,76 / 44,76 / 44,73 | 20,92% | OOM a 64K (1,5 GiB a 16K) |
| Gated DeltaNet + SWA (paralelo) | 8,909 | 10,926 / 10,810 | 29,330 | 47,16 / 44,69 / 45,26 | 17,87% | 9,35 MiB / 30,6 tok/s |

Sensibilidad al offset de clave de escritura (50M × 32M × 3 semillas, validación local de 3 dominios): shift=0 da 47,80 ± 0,78; shift=1 (por defecto en MindCell) da 33,09 ± 0,23; shift=2 da 42,79 ± 1,33. Intervenciones decopladas a 8K con 350M (frontera pos=6144): reiniciar k_prev produce intervalos de confianza que cruzan cero; reiniciar S recupera ~99% de la pérdida por truncación a 2K (+22,89 en Val-40 / +24,18 en Held-out-28 mnat/tok frente a +5,41 / +7,96 de GDN puro; DiD +17,49 / +16,22 mnat/tok); trasplantar S de otro documento degrada +34,68 / +36,29 mnat/tok (DiD +19,56 / +21,28).

## Requisitos de hardware

- VRAM pico medida: 1.221 MiB en RTX 4060 (8 GB) durante streaming a 64K con el checkpoint de 350M.
- Estado persistente por secuencia: 9,09 MiB (350M) y 2,67 MiB (125M), constante de 2K a 64K.
- Cabe en GPU de consumo: sí, verificado en RTX 4060 de 8 GB; modelos de atención completa comparables agotan memoria a 64K (~1,5 GiB a 16K).
- GPU recomendadas para producción: no disponible; el repo solo reporta mediciones en RTX 4060.
- Opciones de despliegue: PyTorch + Triton vía `mindcell` (`load_mindcell_checkpoint`), con scripts de verificación y reproducción; no disponible soporte de vLLM, llama.cpp, Ollama o TGI.
- Throughput: 46,8 tok/s a 64K en RTX 4060 (350M); Gated DeltaNet puro alcanza 65,6 tok/s con 6,35 MiB.
- Latencia: no disponible.

## Comparativa con modelos similares

| Criterio | MindCell 350M | Gated DeltaNet puro (350M) | nGPT-Llama (350M) | Llama moderno (350M) |
|---|---|---|---|---|
| Parámetros únicos | 352,6M | ~353M | ~353M | ~353M |
| Contexto práctico | 64K streaming (calidad evaluada a 8K) | 64K streaming | OOM a 64K; 1,5 GiB a 16K | OOM a 64K; 1,5 GiB a 16K |
| Held-out 8K Tail-256 ↓ | 26,645 (#1) | 27,577 | 34,139 | 40,919 |
| LAMBADA ↑ | 19,00% | 19,27% | 21,99% | 20,92% |
| Estado a 64K | 9,09 MiB | 6,35 MiB | no aplica (OOM) | no aplica (OOM) |
| Licencia | MIT | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Disponibilidad | Hugging Face + repo GitHub | implementación comparativa del paper | implementación comparativa del paper | implementación comparativa del paper |

## Limitaciones y advertencias

- Solo inglés declarado; el multilingüe no está soportado de forma documentada.
- La calidad de modelado de lenguaje solo se evaluó hasta 8K tokens; 64K mide estabilidad y memoria, no calidad.
- En validación general (Val4 y Held-out 4-Dom) MindCell queda por detrás de nGPT-Llama y Gated DeltaNet puro; su ventaja está en la cola de 8K y el estado constante.
- LAMBADA de 19,00% indica capacidad de razonamiento y conocimiento limitada a esta escala de 350M / 1B tokens.
- Riesgo de alucinación inherente a modelos pequeños con 1.000M tokens de entrenamiento; no hay publicados datos de RLHF/DPO (solo SFT ligero en el checkpoint chat).
- Sesgos no documentados en la model card; dataset basado en FineWeb-Edu/Cosmopedia/Code con sesgos propios de esas fuentes.
- Licencia MIT: uso comercial permitido, pero sin garantías.
- Requiere PyTorch + Triton y código propio (`mindcell`); no hay conversión a GGUF ni integración con vLLM/Ollama.
- Para instanciar desde cero con `build_mindcell_v72("350m", ...)` hay que pasar `s_init=24.0, s_mul=24.0, sphere_alpha_init=0.08`; `load_mindcell_checkpoint()` los restaura automáticamente.
- El checkpoint chat de 123,8M no tiene benchmarks públicos comparativos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Tifei/MindCell-v7.2-350M
- Checkpoint 350M referenciado: https://huggingface.co/Tifei/MindCell-350M
- Repositorio de código: https://github.com/DaGouzi007-dst/MindCell
- Paper, blog o demo adicionales: no disponible
