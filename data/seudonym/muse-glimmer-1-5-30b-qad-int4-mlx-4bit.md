# seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit

## Resumen
Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX, publicado por el usuario seudonym, del modelo multimodal Muse-Glimmer-1.5-30B de Meta (meta-models). Se trata de un repack "bit-exact" de los pesos QAD `uint4` del checkpoint oficial `meta-models/Muse-Glimmer-1.5-30B-INT4`, con `group_size=64`, escalas en BF16 y soporte para Apple Silicon (incluido Apple M5 con NAX).

El modelo cubre la tarea image-text-to-text y declara capacidades de visión, tool calling y decodificación especulativa mediante un drafter DFlash-2 emparejado. Su relevancia reside en que permite ejecutar un modelo de 30.000 millones de parámetros en Macs con 32-36 GB de memoria unificada, con un consumo en disco de 17,40 GB (19,27 GB con drafter) y 18,1 GiB de RAM residente en inferencia, manteniendo una precisión equivalente al 4-bit PTQ de referencia (23-19 en 869 ítems emparejados, p = 0,64) y un rendimiento de 2,51 veces superior cuando se acompaña del drafter QAT DFlash-2 (74-97 tok/s sostenidos frente a 26,6-28,4 tok/s sin drafter).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se etiqueta como `muse_glimmer`; no se detalla si es transformer denso o MoE) |
| Parametros totales | 30B (segun el identificador del modelo base `Muse-Glimmer-1.5-30B`; el recuento de parametros no ha sido verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona una KV cache BF16 de 1,83 GB / 1,70 GiB a 128K de contexto, por lo que el contexto maximo parece ser al menos 128K) |
| Tipos de cuantizacion | INT4 `uint4` con `group_size=64`, escalas BF16, QAD (quantization-aware distillation/training), formato MLX affine 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`) |
| Tarea | image-text-to-text |
| Variantes publicadas | QAD-INT4-MLX-4bit (esta), oQ6e-MLX-6bit, drafter QAT-INT4-DFlash2-MLX-4bit y variante FP16 experimental para M1/M2 |

## Arquitectura y entrenamiento
El checkpoint es un repack cuantizado, no un entrenamiento nuevo: parte del modelo base `meta-models/Muse-Glimmer-1.5-30B` y de su variante `meta-models/Muse-Glimmer-1.5-30B-INT4`. Los pesos se recomprimen a `uint4` con `group_size=64` y escalas BF16, listos para Apple M5 con aceleración NAX. Según la model card, el repack es bit-exact respecto al checkpoint INT4 de Meta, lo cual permite que la cuantización adicional a 4 bits no degrada la precisión del modelo original.

El modelo incorpora decodificación especulativa mediante DFlash-2: un drafter de 4 bits entrenado con QAT (quantization-aware training), con `dflash_block_size=8` y modo de verificación adaptativo. La configuración recomendada usa temperature 1.0, top_p 0.95, top_k 64 y la cache KV en BF16. No se detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional (pipeline `image-text-to-text`).
- Comprensión de imágenes: visión multimodal, incluida lectura de OCR y tablas de benchmark en resolución no cuadrada (`768x448`) y cuadrada (`512x512`).
- Razonamiento matemático de alto rendimiento (ver benchmarks).
- Generación de código, con resultados destacados en HumanEval+ y LiveCodeBench.
- Tool calling / function calling (etiqueta explícita `tool-calling`).
- Decodificación especulativa con drafter DFlash-2 (requiere `oMLX 0.8.7+` o `mlx-vlm >= 0.8.1`; LM Studio no soporta el drafter todavía).
- Multilingüismo: no disponible.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- **Asistente de programación local en Mac**: con 98,17 % en HumanEval y 92,68 % en HumanEval+ (Pass@1), el modelo es adecuado para autocompletado y generación de funciones en entornos de desarrollo sobre Apple Silicon sin conexión a la nube.
- **Revisión de código y resolución de problemas algorítmicos**: su 66,86 % en LiveCodeBench test6 (175 problemas) permite usarlo como evaluador o generador de soluciones en tareas tipo competición, integrado en pipelines de revisión.
- **Análisis de imágenes y OCR**: el modelo está verificado en lectura de tablas de benchmark y checksums con 0 tokens corruptos en `oMLX 0.8.7+` con `activation_fp16_enabled: false`; útil para extraer texto de capturas, facturas o tablas.
- **Razonamiento matemático avanzado**: 98,4 % en MATH-500 y 80 % en AIME 2026 (Pass@1) lo hacen apto para asistencia en problemas matemáticos de nivel competitivo o educación avanzada.
- **Agentes con tool calling**: la etiqueta `tool-calling` y el pipeline conversacional permiten construir agentes multi-paso en local, siempre que se configure el drafter y la cache KV correctamente.
- **Despliegue en Macs de 32-36 GB**: el tamaño en disco de 17,40 GB y 18,1 GiB de RAM residente con drafter lo hacen viable en MacBook Pro/Air con memoria unificada de 32 GB, algo imposible con el checkpoint FP16.
- **Procesamiento por lotes con throughput alto**: con el drafter DFlash-2 emparejado se alcanzan 74-97 tok/s sostenidos, lo que permite ejecutar tareas de generación masiva (resúmenes, clasificación, generación de informes) en una sola máquina.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (todos con `verified: false`):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| LiveCodeBench test6 (175 problemas) | Generacion de codigo | Pass@1 | 66,86 % |
| HumanEval (EvalPlus v0.1.10) | Generacion de codigo | Pass@1 | 98,17 % |
| HumanEval+ (EvalPlus v0.1.10) | Generacion de codigo | Pass@1 | 92,68 % |
| MATH-500 | Razonamiento matematico | Pass@1 | 98,4 % |
| AIME 2026 (MathArena) | Razonamiento matematico | Pass@1 | 80,0 % |

Rendimiento de inferencia declarado: 74-97 tok/s sostenidos con el drafter QAT DFlash-2 emparejado; 26,6-28,4 tok/s sin drafter. Comparativa de aceleración: 2,51x más rápido extremo a extremo (2,27 h frente a 5,68 h) frente a `lmstudio-community/Muse-Glimmer-1.5-30B-MLX-4bit`, con precisión equivalente (23-19 en 869 ítems, p = 0,64).

## Requisitos de hardware
- **VRAM / memoria unificada**: 18,1 GiB residentes con drafter y 1,70 GiB de KV cache en BF16 a 128K de contexto. Objetivo: Macs de 32-36 GB o superiores.
- **Tamaño en disco**: 17,40 GB del checkpoint; 19,27 GB con el drafter DFlash-2.
- **GPU recomendadas**: Apple Silicon (M3, M4 y M5 nativos con BF16; M1 y M2 requieren la variante experimental FP16 del drafter). No se indica soporte para GPUs NVIDIA o AMD.
- **Consumer GPU**: viable en Macs de 32 GB o más; no está destinado a GPUs consumer tipo RTX 4090 (no hay pesos GGUF ni CUDA en este repositorio).
- **Opciones de despliegue**: `oMLX 0.8.7+` (recomendado, con soporte de drafter DFlash-2) y `mlx-vlm >= 0.8.1`. LM Studio puede cargar los pesos 4-bit estándar, pero no adjunta el drafter DFlash-2.
- **Latencia y throughput**: 74-97 tok/s con drafter; 26,6-28,4 tok/s sin drafter. Tiempo total de evaluación extremo a extremo: 2,27 h frente a 5,68 h en la comparación del autor.
- **Configuración de vision**: usar `activation_fp16_enabled: false` en `oMLX <= 0.8.9`; `0.8.8+` corrige posiciones de parches no cuadrados y `0.8.10.dev1+` mantiene los módulos de visión en BF16 automáticamente.

## Comparativa con modelos similares
| Modelo | Parametros | Formato | Licencia | Diferencia clave |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (este) | 30B | MLX 4-bit QAD | Apache-2.0 | 17,40 GB, 2,51x más rápido con drafter DFlash-2, precisión equivalente al 4-bit PTQ |
| `lmstudio-community/Muse-Glimmer-1.5-30B-MLX-4bit` | 30B | MLX 4-bit | Apache-2.0 | Referencia de precisión equivalente; 2,51x más lento según el autor (5,68 h frente a 2,27 h) |
| `seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit` | 30B | MLX 6-bit | Apache-2.0 | 27,17 GB en disco, 27,3 GiB residentes, +6,9 pts en LCB test6 (36-19, p = 0,030), visión BF16 completa; requiere 48-128 GB |
| `meta-models/Muse-Glimmer-1.5-30B-INT4` | 30B | INT4 (base) | Apache-2.0 | Checkpoint oficial de Meta del que este repo es repack bit-exact |
| Otros modelos de 30B comparables (p. ej. Qwen, Llama) | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias
- **Dependencia del ecosistema Apple**: solo se distribuye en formato MLX y está optimizado para Apple Silicon; no hay pesos GGUF ni soporte CUDA documentado. En otras plataformas la inferencia no es directamente posible.
- **Drafter no soportado en LM Studio**: la aceleración de 2,51x solo se obtiene con `oMLX 0.8.7+` o `mlx-vlm >= 0.8.1`; LM Studio no adjunta el drafter DFlash-2 para Muse Glimmer 1.5.
- **Configuración de visión sensible**: es necesario `activation_fp16_enabled: false` en `oMLX <= 0.8.9` para evitar tokens corruptos en imágenes no cuadradas; versiones posteriores corrigen el problema.
- **Benchmarks no verificados**: todos los resultados del model-index tienen `verified: false`; son datos declarados por el autor y no han sido reproducidos de forma independiente.
- **Recuento de parámetros**: el repositorio advierte explícitamente de que el recuento de parámetros no est verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él; los datos de disco y RAM proceden de la model card.
- **Idiomas no disponibles**: no se declaran idiomas soportados; no hay garantía de calidad multilingüe más allá de lo que el modelo base ofrezca.
- **Riesgo de alucinación**: como cualquier LLM de 30B, puede generar contenido incorrecto, especialmente en dominios fuera de código y matemáticas.
- **Licencia Apache-2.0**: permite uso comercial, pero se recomienda revisar los términos del modelo base de Meta (`meta-models/Muse-Glimmer-1.5-30B`) para confirmar compatibilidad.
- **Contexto**: la model card cita una KV cache a 128K, pero no confirma explícitamente la longitud máxima de contexto; conviene validarla antes de usos con contexto muy largo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base (INT4): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base (FP/BF16): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección "Muse Glimmer 1.5 30B MLX + DFlash-2": https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Drafter QAT DFlash-2 (M3-M5): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Drafter FP16 experimental (M1/M2): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16
- Variante 6-bit oQ6e: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Space de benchmarks Apple Silicon: https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Referencia comparativa (LM Studio): https://huggingface.co/lmstudio-community/Muse-Glimmer-1.5-30B-MLX-4bit
