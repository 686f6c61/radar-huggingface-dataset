# Tifei/MindCell-350M

## Resumen

MindCell-350M es un modelo de lenguaje autorregresivo de 352,6 millones de parámetros únicos publicado por el desarrollador Tifei. Su propuesta central es una arquitectura homogénea de un solo sublayer en la que la mezcla de canales y la atención local conviven dentro de un único bloque residual sobre la hiperesfera L2 unitaria: elimina el sublayer FFN independiente (sin SwiGLU ni MLP), prescinde de convoluciones cortas tipo ShortConv1d y evita ReLU, GELU y SiLU en el núcleo de mezcla, empleando en su lugar una mezcla trilineal cúbica.

El modelo combina atención deslizante local de ventana W=32 con una memoria asociativa WY-Delta de tipo Householder con lectura antes de escritura (shift=1), lo que permite un estado de inferencia constante de 9,09 MiB por secuencia independientemente de la longitud del contexto. Esa propiedad le permite hacer streaming hasta 64K tokens en una GPU de portátil de 8 GB (RTX 4060, pico de 1.221 MiB de VRAM), un régimen en el que las variantes de atención completa comparadas incurren en OOM. Resulta relevante porque propone una alternativa de estado constante con calidad de modelado competitiva frente a Gated DeltaNet, nGPT-Llama y Llama moderno en una comparativa iso-paramétrica de cinco vías entrenada con el mismo flujo de 1.000 millones de tokens.

El repositorio incluye además un checkpoint de chat de 123,8 millones de parámetros únicos con SFT ligero en inglés. La evaluación de calidad del lenguaje modeling se realizó hasta 8K tokens; la prueba de 64K verifica estabilidad de ejecución en streaming, huella de memoria y throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo homogéneo de un solo sublayer sobre hiperesfera L2 unitaria: atención deslizante local (W=32) más memoria asociativa WY-Delta de tipo Householder con lectura antes de escritura (shift=1) |
| Parametros totales | 352,6M únicos (checkpoint 350M: L=24, d=1024, r=1184, W=32, H_a=8, d_k=128, d_v=64); 123,8M únicos en el checkpoint 125M chat (L=12, d=768, W=32) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Entrenamiento con T=2048; evaluación de calidad hasta 8K; streaming verificado hasta 64K con estado constante |
| Tipos de cuantizacion | No disponible en la información proporcionada (checkpoints en BF16/FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); el repo ocupa 1,9 GB |

## Arquitectura y entrenamiento

MindCell prescinde de la separación clásica entre sublayer de atención y sublayer FFN. La mezcla de canales ocurre dentro de una única actualización unificada mediante mezcla trilineal cúbica (`u ⊙ v ⊙ (1 + d_g)`), sin funciones de activación ReLU, GELU ni SiLU en el núcleo. Las operaciones se proyectan sobre la hiperesfera L2 unitaria. El componente de memoria asociativa es un WY-Delta con simetría de Householder y lectura antes de escritura con desfase shift=1: la clave de escritura corresponde a `q_{t-1}` mientras el valor es `v_t`.

El entrenamiento se realizó sobre 1.000 millones de tokens únicos procedentes de FineWeb-Edu, Cosmopedia, FineMath y Code, con tokenizador GPT-2 BPE de vocabulario V=50.304 y longitud de secuencia T=2048, semilla 2026. El checkpoint de 125M añade un SFT ligero de instrucciones en inglés que reduce la perplejidad de validación de 9,65 a 7,85. No se mencionan RLHF ni DPO. La implementación usa Triton y el repositorio de código está en GitHub; los kernels están asociados a etiquetas como `constant-state` y `linear-attention`.

El estudio de sensibilidad del desfase de la clave de escritura (50M, 32M tokens, 3 semillas, validación local de 3 dominios) muestra: shift=0 da 47,80 ± 0,78, shift=1 da 33,09 ± 0,23 (mínimo pronunciado) y shift=2 da 42,79 ± 1,33. Las intervenciones desacopladas de estado a 8K con frontera en pos=6144 indican que reiniciar solo `k_prev` produce intervalos de confianza al 95% que cruzan cero, mientras que reiniciar `S` recupera aproximadamente el 99% de la pérdida media por truncación a 2K (+22,89 en Val-40 y +24,18 en Held-out-28 mnat/tok frente a +5,41 y +7,96 en Pure GDN). Transplantar el estado `S` de otro documento degrada la predicción en +34,68 y +36,29 mnat/tok frente a +15,12 y +15,01 en Pure GDN.

## Capacidades

- Generación de texto autoregresiva en inglés con GPT-2 BPE (V=50.304).
- Streaming de contexto largo con estado constante: 9,09 MiB por secuencia en el 350M y 2,67 MiB en el 125M para cualquier longitud entre 2K y 64K.
- Memoria asociativa con estado `S` reconstruible y ablaciones causales documentadas (intervenciones sobre `k_prev` y `S`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: SFT de chat ligero en el checkpoint de 125M; no se mencionan modos de pensamiento, visión ni audio.
- Integración con PyTorch y kernels Triton; funciones de carga `load_mindcell_checkpoint` y `build_mindcell_v72`.

## Casos de uso

- Streaming de contexto largo en hardware modesto: el estado constante de 9,09 MiB permite procesar secuencias de hasta 64K tokens en una RTX 4060 de 8 GB con 1.221 MiB de pico, escenario donde las alternativas de atención completa incurren en OOM a 64K.
- Investigación en arquitecturas de estado lineal y memoria asociativa: el repositorio incluye scripts reproducibles (`scripts/reproduce_paper_stats.py`, `scripts/smoke_repro.py`) y comparativas iso-paramétricas de cinco vías, útil para validar ablaciones causalmente.
- Procesamiento de documentos largos en inglés con presupuesto de memoria fijo: al no crecer el estado con la longitud, un servidor puede atender múltiples secuencias de 64K sin escalado lineal de VRAM.
- Prototipado de asistentes conversacionales en inglés sobre el checkpoint 125M chat SFT, que reduce la perplejidad de validación a 7,85 tras el ajuste de instrucciones.
- Despliegue en portátiles y GPUs de consumo para evaluación de modelos de 350M: la variante 350M cabe en 8 GB con holgura y decodifica a 46,8 tok/s en streaming a 64K.
- Educación y benchmarking: la comparativa pública con Gated DeltaNet, nGPT-Llama, Modern Llama y Gated DeltaNet + SWA permite estudiar el efecto de combinar atención local con memoria delta en un solo bloque.

## Benchmarks y rendimiento

Datos de la comparativa iso-paramétrica de cinco vías (mismo tokenizador, mismo flujo de 1.000 millones de tokens, seed 2026, T=2048, parámetros únicos 352,6M–353,1M, diferencia menor del 0,14%):

| Modelo 350M | Val4 orig ↓ | Held-out 4-Dom (444/410) ↓ | Held-out 8K Tail-256 (28 docs) ↓ | lm-eval (Mix8/Acc8/Norm8) ↑ | LAMBADA ↑ | Estado 64K/Decode RTX 4060 |
|---|---:|---:|---:|---:|---:|---:|
| MindCell (1 sublayer) | 8,537 | 10,353 / 10,264 | 26,645 | 47,75 / 45,30 / 46,03 | 19,00% | 9,09 MiB / 46,8 tok/s |
| Gated DeltaNet (Pure, kernel emparejado) | 8,494 | 10,390 / 10,284 | 27,577 | 47,90 / 45,46 / 45,90 | 19,27% | 6,35 MiB / 65,6 tok/s |
| nGPT-Llama (variante local, attn completa) | 8,326 | 10,068 / 9,967 | 34,139 (2K: 26,312) | 47,84 / 45,47 / 45,61 | 21,99% | OOM a 64K (1,5 GiB a 16K) |
| Modern Llama (attn completa) | 8,779 | 10,584 / 10,446 | 40,919 | 46,76 / 44,76 / 44,73 | 20,92% | OOM a 64K (1,5 GiB a 16K) |
| Gated DeltaNet + SWA (paralela) | 8,909 | 10,926 / 10,810 | 29,330 | 47,16 / 44,69 / 45,26 | 17,87% | 9,35 MiB / 30,6 tok/s |

En ablación de desfase de clave de escritura (50M, 32M tokens, 3 semillas, validación local de 3 dominios): shift=0 -> 47,80 ± 0,78; shift=1 -> 33,09 ± 0,23; shift=2 -> 42,79 ± 1,33. El SFT de chat en el 125M reduce la perplejidad de validación de 9,65 a 7,85.

## Requisitos de hardware

- Inferencia 350M en BF16/FP32: pico de 1.221 MiB de VRAM medido en RTX 4060 con streaming a 64K; el estado por secuencia es constante de 9,09 MiB (3,00 MiB de ventana local + 6,00 MiB del estado `S` + 0,09 MiB de `k_prev`).
- Inferencia 125M: 2,67 MiB de estado por secuencia (2K a 64K).
- GPUs recomendadas: RTX 4060 de 8 GB funciona en streaming a 64K; no se han publicado requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo y en equipos portátiles de 8 GB.
- Rendimiento medido en RTX 4060 a 64K: 46,8 tok/s para MindCell, 65,6 tok/s para Gated DeltaNet puro emparejado de kernel, 30,6 tok/s para Gated DeltaNet + SWA en paralelo.
- Opciones de despliegue: PyTorch más kernels Triton mediante `mindcell` y `load_mindcell_checkpoint`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Requiere descarga de 1,9 GB del repositorio y dependencias en `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindCell 350M | 352,6M únicos | Entrenado a 2K, calidad evaluada a 8K, streaming verificado a 64K | Val4 orig 8,537; Held-out 8K Tail-256 26,645; lm-eval Mix8 47,75 | MIT | Hugging Face y GitHub |
| Gated DeltaNet + SWA | ~353M equivalentes | No disponible explícitamente; probado a 64K | Val4 orig 8,909; Held-out 8K Tail-256 29,330; lm-eval Mix8 47,16 | No disponible | Implementación de referencia en el repo MindCell |
| nGPT-Llama (variante local, attn completa) | ~352,6M equivalentes | Hasta 16K en 1,5 GiB; OOM a 64K | Val4 orig 8,326; Held-out 8K Tail-256 34,139; LAMBADA 21,99% | No disponible | Implementación de referencia en el repo MindCell |
| Modern Llama (attn completa) | ~353M equivalentes | Hasta 16K en 1,5 GiB; OOM a 64K | Val4 orig 8,779; Held-out 8K Tail-256 40,919; lm-eval Mix8 46,76 | No disponible | Implementación de referencia en el repo MindCell |

## Limitaciones y advertencias

- Solo inglés declarado; no hay soporte multilingüe documentado.
- Evaluación de calidad del lenguaje modeling limitada a 8K tokens; la prueba de 64K valida estabilidad de streaming, memoria y throughput, no calidad.
- Modelo pequeño (352,6M y 123,8M parámetros) con datos de entrenamiento acotados a 1.000 millones de tokens únicos; alta probabilidad de alucinación y conocimiento factual limitado para uso fuera de dominio.
- No se documentan sesgos conocidos ni resultados de seguridad, tool calling o razonamiento multietapa.
- Licencia MIT permite uso comercial, pero conviene verificar los términos de las dependencias de código del repositorio GitHub al integrarlo en producción.
- Requiere entorno con Triton y kernels personalizados; no existe integración documentada con runtimes de inferencia estándar como vLLM, llama.cpp, Ollama o TGI, lo que complica el despliegue productivo.
- El 350M no tiene SFT de chat; sus capacidades conversacionales no están declaradas. El checkpoint 125M chat lleva solo un SFT ligero de instrucciones en inglés.
- El repositorio pesa 1,9 GB; el checkpoint pesa más de lo esperado por los parámetros únicos, por lo que la descarga es considerable para evaluaciones rápidas.
- Los benchmarks de referencia (Gated DeltaNet, nGPT-Llama, Modern Llama) son implementaciones del autor dentro del repositorio MindCell, no checkpoints públicos verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tifei/MindCell-350M
- Repositorio de código: https://github.com/DaGouzi007-dst/MindCell
- Figuras del modelo: assets/fig0_architecture.png, assets/fig1_scaling_and_clean_test.png, assets/fig2_causal_ablation_50m.png, assets/fig3_causal_memory_intervention_350m.png, assets/fig4_context_scaling_1k_64k.png (en el repositorio Hugging Face y en GitHub)
- Scripts de reproducción: scripts/reproduce_paper_stats.py y scripts/smoke_repro.py (en el repositorio de código)
