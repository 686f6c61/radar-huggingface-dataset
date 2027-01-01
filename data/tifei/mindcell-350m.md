# Tifei/MindCell-350M

## Resumen

MindCell-350M es un modelo de lenguaje autorregresivo de 352,6 millones de parámetros desarrollado por Tifei, publicado bajo licencia MIT en Hugging Face. Su propuesta principal es una arquitectura experimental de un solo sublayer por bloque, definida sobre la hipersuperficie unitaria L2, que unifica atención local de ventana W=32 y memoria asociativa de estado constante mediante una regla delta (WY-Delta, shift=1, shared-QK, read-before-write), sin sublayer FFN separado ni funciones de activación ReLU/GELU/SiLU en el núcleo de mezcla.

El checkpoint se entrenó desde cero sobre 1.000 millones de tokens únicos (FineWeb-Edu, Cosmopedia, FineMath y Code) con tokenizador GPT-2 BPE (V=50.304) y secuencias de 2.048 tokens. El repositorio incluye además dos variantes: GDN-D Transfer (327,2M), que traslada la innovación shared-QK read-before-write a un Gated DeltaNet euclídeo estándar de dos sublayers, y MindCell-125M SFT (123,8M), ajustado con instrucciones en inglés.

Su relevancia radica en la eficiencia de estado: el modelo procesa hasta 64K tokens manteniendo un estado persistente constante de 9,09 MiB, con 1.221 MiB de VRAM pico en una RTX 4060 de 8 GB. Es, por tanto, un modelo de investigación útil para estudiar arquitecturas híbridas de atención lineal y memoria asociativa en hardware de consumo, no un modelo de propósito general competitivo en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de sublayer único (MindCell v72): atención local W=32 + estado asociativo WY-Delta (shift=1, shared-QK, read-before-write) + mezclador trilineal cúbico sin activación, sobre esfera L2 unitaria |
| Parametros totales | 352,6M únicos (L=24, d=1024, r=1184, W=32, H_a=8, d_k=128, d_v=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 64K tokens en ejecución streaming (calidad evaluada hasta 8K) |
| Tipos de cuantizacion | No disponible (checkpoints publicados en BF16/FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), con kernels Triton personalizados |

## Arquitectura y entrenamiento

Cada bloque de MindCell combina tres componentes en un único sublayer: atención local de ventana W=32 (3,00 MiB de estado), un estado asociativo WY-Delta de tipo delta-rule con shift=1 y QK compartidas en modo read-before-write (6,00 MiB para S más 0,09 MiB para k_prev), y un mezclador trilineal cúbico sin funciones de activación con la forma u ⊙ v ⊙ (1 + d_g). No hay sublayer FFN independiente, ni ShortConv1d, ni ReLU/GELU/SiLU en el núcleo de mezcla. El estado persistente total es de 9,09 MiB constantes de 2K a 64K tokens, con 1.221 MiB de VRAM pico en una RTX 4060.

El entrenamiento usa 1.000 millones de tokens únicos de FineWeb-Edu, Cosmopedia, FineMath y Code, con tokenizador GPT-2 BPE de 50.304 entradas, secuencias T=2048 y semilla 2026, en el mismo flujo C2 que las cinco arquitecturas de comparación iso-paramétricas. La variante GDN-D Transfer (327,2M) elimina W_k y ShortConv1d (-25,5M parámetros, -7,2%) en un Gated DeltaNet euclídeo de dos sublayers, mejora la PPL held-out a 8K (26,399 frente a 27,577 de Pure GDN), aumenta la ganancia de memoria S-only entre 2,1 y 2,5 veces, entrena un 21% más rápido y decodifica un 40% más rápido a 64K (91,8 tok/s). La variante MindCell-125M SFT recibió un ajuste ligero con instrucciones en inglés (PPL de validación de 9,65 a 7,85). El estudio mecanístico documenta un valle de alineación de claves de escritura entre escalas: shift=1 reduce fuertemente la PPL frente a shift=0 y shift=2, y la alineación Q/K en el paso 0 (copiando W_k(0) := W_q(0)) recupera el 82,4% de la ganancia de transferencia.

## Capacidades

- Generación de texto autorregresiva en inglés con estado constante hasta 64K tokens.
- Modelado de lenguaje y perplejidad de referencia en dominios educativos, matemáticos y de código (FineWeb-Edu, Cosmopedia, FineMath, Code).
- Memoria asociativa de largo alcance mediante estado delta-rule persistente, con ganancias medibles en intervenciones de estado S-only a 8K.
- La variante MindCell-125M SFT añade seguimiento básico de instrucciones en inglés.
- No soporta tool calling, function calling, razonamiento multi-paso con agentes, visión, audio ni modo de razonamiento explícito; no disponibles.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Investigación en arquitecturas de atención lineal: permite reproducir las comparaciones de seis arquitecturas a 350M con flujo de entrenamiento idéntico (1.000M tokens, misma semilla) y validar hipótesis sobre shift, shared-QK y estado asociativo.
- Experimentos de memoria de largo alcance en hardware de consumo: el estado constante de 9,09 MiB permite estudiar intervenciones de estado (reseteo S-only, perturbaciones en posiciones concretas) en una RTX 4060 sin OOM.
- Prototipado de inferencia streaming de 64K tokens: los checkpoints sirven para medir estabilidad, huella de memoria y throughput en decodificación a contextos largos con kernels Triton incluidos.
- Docencia y formación en IA: el modelo ilustra de forma concreta la diferencia entre atención cuadrática, atención local con ventana deslizante y estado asociativo delta-rule, con código y checkpoints abiertos bajo MIT.
- Búsqueda de memoria en dominios técnicos pequeños: al estar entrenado con FineMath y Code, puede emplearse como modelo pequeño para pruebas de ajuste fino en textos matemáticos o de programación en inglés dentro de pipelines académicos.
- Base para ajuste fino experimental: la variante SFT de 123,8M demuestra un flujo de instrucción ligero (PPL 9,65 a 7,85) reutilizable como plantilla para futuros ajustes sobre arquitecturas MindCell.
- Validación de kernels Triton personalizados: el repositorio incluye los kernels y los registros de evaluación crudos, útil para comparar implementaciones en GPU consumer.

## Benchmarks y rendimiento

Resultados de la comparación de seis arquitecturas de 350M con el mismo tokenizador y flujo C2 de 1.000M tokens:

| Modelo | Val4 ↓ | Held-out 4-Dom (444/410) ↓ | Held-out 8K Tail-256 ↓ | lm-eval (Mix8/Acc8/Norm8) ↑ | LAMBADA ↑ | Estado 64K / Decode (RTX 4060) |
|---|---|---|---|---|---|---|
| MindCell (353M, 1 sublayer) | 8,537 | 10,353 / 10,264 | 26,645 | 47,75 / 45,30 / 46,03 | 19,00% | 9,09 MiB / 46,8 tok/s |
| GDN-D Transfer (327M, 2 sublayers) | 8,484 | 10,349 / 10,236 | 26,399 | 47,65 / 45,16 / 45,88 | 17,54% | 6,09 MiB / 91,8 tok/s |
| Gated DeltaNet Pure (353M) | 8,494 | 10,390 / 10,284 | 27,577 | 47,90 / 45,46 / 45,90 | 19,27% | 6,35 MiB / 65,6 tok/s |
| nGPT-Llama Local Variant (353M) | 8,326 | 10,068 / 9,967 | 34,139 (2K: 26,312) | 47,84 / 45,47 / 45,61 | 21,99% | OOM a 64K (1,5 GiB a 16K) |
| Modern Llama (353M) | 8,779 | 10,584 / 10,446 | 40,919 | 46,76 / 44,76 / 44,73 | 20,92% | OOM a 64K (1,5 GiB a 16K) |
| Gated DeltaNet + SWA (353M) | 8,909 | 10,926 / 10,810 | 29,330 | 47,16 / 44,69 / 45,26 | 17,87% | 9,35 MiB / 30,6 tok/s |

La variante SFT de 125M reporta PPL de validación de 7,85 tras el ajuste (desde 9,65). No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM pico medida: 1.221 MiB en MindCell 350M y 718 MiB en GDN-D a 64K tokens, ambos sobre RTX 4060 de 8 GB.
- Estado persistente por secuencia: 9,09 MiB (MindCell 350M), 6,09 MiB (GDN-D), 2,67 MiB (MindCell 125M), constante de 2K a 64K.
- Cabe holgadamente en GPU consumer: RTX 4060, RTX 3060, RTX 4070, RTX 4090 y tarjetas con 8 GB o más; también es viable en equipos de 8 GB de VRAM compartida.
- Opciones de despliegue: los pesos son PyTorch (.pt) con kernels Triton propios; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Requiere PyTorch con CUDA para los kernels Triton.
- Throughput documentado: 46,8 tok/s (MindCell 350M, 64K), 91,8 tok/s (GDN-D, 64K) y 30,6 tok/s (GDN + SWA, 64K), todo en RTX 4060. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado 64K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindCell 350M | 352,6M | 64K streaming (calidad hasta 8K) | 9,09 MiB, 46,8 tok/s | MIT | Hugging Face + GitHub |
| GDN-D Transfer 327M | 327,2M | 64K streaming (calidad hasta 8K) | 6,09 MiB, 91,8 tok/s | MIT | Incluido en el mismo repositorio |
| Gated DeltaNet Pure 353M | 353M | 64K | 6,35 MiB, 65,6 tok/s | No disponible | Baseline interno del estudio |
| Modern Llama 353M | 353M | OOM a 64K; 1,5 GiB a 16K | No aplica | No disponible | Baseline interno del estudio |

Frente a alternativas con atención completa del mismo tamaño (nGPT-Llama, Modern Llama), MindCell y GDN-D sacrifican calidad en 8K (PPL 26,6-26,4 frente a 34,1 de nGPT-Llama en Tail-256) a cambio de memoria constante y viabilidad a 64K en 8 GB. Frente a Pure GDN, GDN-D mejora la PPL held-out a 8K y duplica la ganancia de memoria S-only con 25,5M menos parámetros.

## Limitaciones y advertencias

- Calidad de lenguaje limitada: el modelo solo entrenó con 1.000M tokens, muy por debajo de los modelos de producción del mismo tamaño; la LAMBADA es del 17,5-19,3% y la PPL held-out supera 26 en 8K.
- Idioma restringido: únicamente inglés; no se documenta soporte multilingüe.
- Evaluación de calidad limitada a 8K tokens; la ventana de 64K solo está verificada en estabilidad de ejecución, memoria y velocidad, no en calidad.
- Riesgo de alucinación alto y sesgos desconocidos: la información disponible solo documenta entrenamiento con FineWeb-Edu, Cosmopedia, FineMath y Code; no hay análisis de sesgos ni evaluaciones de seguridad.
- Sin soporte de tool calling, agentes ni modos de razonamiento; no apto para producción conversacional sin ajuste adicional.
- Dependencia de kernels Triton personalizados: el despliegue fuera de CUDA o sin las versiones adecuadas de PyTorch y Triton presenta riesgo de incompatibilidad.
- La etiqueta mindcell_v72 indica que la arquitectura puede evolucionar entre versiones; no hay compromiso de compatibilidad entre checkpoints.
- Licencia MIT permisiva, incluido uso comercial, pero sin garantías de calidad para aplicaciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tifei/MindCell-350M
- Repositorio de código: https://github.com/DaGouzi007-dst/MindCell
- No se han hallado en la información disponible otros enlaces a papers, blogs o demos.
