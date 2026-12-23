# ninachaubal/embiggened-gemma

## Resumen

`embiggened-gemma` es un checkpoint experimental de investigación desarrollado por el usuario ninachaubal mediante la herramienta Model Vending Machine (`mvm v0.8.0`). Se trata de una escalera de cuatro variantes de `Gemma3ForCausalLM` (1.00B, 1.89B, 3.02B y 3.80B parámetros) obtenidas a partir del tronco canónico `unsloth/gemma-3-1b-it` mediante crecimiento de pesos en anchura y profundidad (width & depth outpainting), sin conjunto de datos de entrenamiento externo ni profesor externo. La revisión por defecto (`main` / `3B`) es un modelo de 3,02B parámetros con 38 capas y dimensión oculta `d=1856`.

El modelo aborda un problema concreto de la investigación en IA: la síntesis de pesos y el crecimiento de modelos preservando la función (`W = W_trunk + ΔW`), combinando crecimiento isométrico con siembra de tangentes especializadas desde `weightspacelabs/theta-3B` y unas 72–90 iteraciones locales de destilación por contexto con AdamW. Es relevante porque explora si es posible escalar un modelo base sin datos de entrenamiento, cuantificando tanto los resultados positivos como los negativos.

El autor advierte explícitamente que se trata de un prototipo de investigación con "bordes ásperos" y resultados negativos honestos, no destinado a despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma3ForCausalLM`) con atención híbrida: 5 capas locales de ventana deslizante (`theta=1e4`) + 1 capa global (`theta=1e6`) por bloque de 6 capas |
| Parámetros totales | 3.023.593.792 (revisión `main` / `3B`); escalera: 1.00B, 1.89B, 3.02B, 3.80B |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors (transformers) |

Topología de la revisión por defecto: `38L · d=1856` con `4Q/1KV` (GQA). El repositorio ocupa 19,5 GB. Tamaño del repo completo con las cuatro revisiones.

## Arquitectura y entrenamiento

El modelo parte del tronco `unsloth/gemma-3-1b-it` (`26L · d=1152`, `4Q/1KV`) y lo expande mediante dos mecanismos combinados. Por un lado, crecimiento isométrico que preserva la función más siembra de tangentes especializadas desde `weightspacelabs/theta-3B` en subespacios disjuntos en `RMSNorm` (`P_1 ⊥ ... ⊥ P_K ⊂ P_⊥`). Por otro, entre 72 y 90 pasos locales de destilación por contexto con AdamW sobre `K=5` rollouts de consenso autoverificados (`maj@5` para matemáticas, `ast.parse` para Python, JSON RFC-8259) junto con anclaje KL.

La innovación técnica destacada es el "Hybrid-RoPE Block Splicing": al alternar Gemma-3 capas locales y globales en bloques de 6, el crecimiento en profundidad (`+6` capas por escalón, hasta 32L y 38L) inserta bloques completos `[5 local + 1 global]` en las capas intermedias de razonamiento, con ganancias de referencia en Q/K y post-norm ajustadas por fase, y compensación en forma cerrada de la varianza post-sublayer-norm para evitar que la energía ortogonal en `P_⊥` amortigüe los circuitos del tronco.

No hay datos de entrenamiento externos: el proceso es enteramente de síntesis de pesos y destilación local de contexto. El autor aclara que no reclama un pretraining tabula rasa libre de optimizador.

## Capacidades

- Generación de texto conversacional en el estilo de Gemma-3 instruct.
- Razonamiento general (evaluado con MC Avg, BBH).
- Matemáticas (GSM8K, pero con rendimiento degradado respecto al tronco).
- Generación de código Python (MBPP, HumanEval).
- Function calling estructurado (BFCL v3), con mejora notable en la variante 4B.
- Seguimiento de instrucciones (IFEval).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en síntesis de pesos: el modelo sirve como banco de pruebas para estudiar si el crecimiento preservador de función (`W = W_trunk + ΔW`) mantiene capacidades del tronco original, comparando las cuatro revisiones de la escalera.
- Estudio de escalado sin datos: permite analizar la relación entre anchura/profundidad añadida y retención de capacidades (razonamiento vs. function calling) con presupuesto cero de datos externos.
- Evaluación de function calling en prototipos: la variante 4B alcanza 27,00% en BFCL v3 (frente al 8,50% del tronco), lo que la hace útil para experimentos de integración de herramientas en entornos de investigación controlados.
- Reproducción de experimentos: el autor proporciona comandos de reproducción con `mvm v0.8.0`, lo que permite validar los resultados en un entorno propio.
- Análisis de degradación de capacidades: las métricas publicadas (GSM8K baja de 29% a ~22–24%, HumanEval de 27,44% a ~22–25%) sirven para estudiar qué capacidades se pierden al crecer sin datos.
- Comparación de arquitecturas híbridas de atención: el Hybrid-RoPE Block Splicing permite estudiar el efecto de insertar bloques locales/globales en capas intermedias.

## Benchmarks y rendimiento

Evaluación en `bfloat16`, `trust_remote_code=False`, sin destilación de profesor externo. Los datos son del autor.

| Checkpoint | Topología | Params | Theta-3B R² | MC Avg | BBH | GSM8K | MBPP | HumanEval | BFCL v3 | IFEval |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `gemma-3-1b-it` (tronco) | 26L · d=1152 | 1.00B | — | 57,01% | 52,00% | 29,00% | 50,00% | 27,44% | 8,50% | 48,97% |
| `embiggened-gemma-1B` | 26L · d=1152 | 1.00B | 0,930 | 56,37% | 50,50% | 23,50% | 46,00% | 25,61% | 21,50% | 48,08% |
| `embiggened-gemma-2B` | 32L · d=1536 | 1.89B | 0,926 | 57,53% | 48,00% | 22,50% | 34,00% | 23,78% | 18,00% | 42,77% |
| `embiggened-gemma-3B` (main) | 38L · d=1856 | 3.02B | 0,931 | 57,75% | 54,50% | 24,00% | 40,67% | 22,56% | 7,50% | 43,95% |
| `embiggened-gemma-4B` | 38L · d=2048 | 3.80B | 0,930 | 57,43% | 49,50% | 22,00% | 34,00% | 24,39% | 27,00% | 40,41% |

Notas del autor: `MC Avg` promedia `acc_norm` en ARC-Easy (n=1.000), ARC-Challenge (n=1.172), PIQA (n=1.838) y HellaSwag (n=1.000); BBH es test bloqueado (n=200); GSM8K 4-shot (n=200); MBPP sanitizado 3-shot (n=150); HumanEval completo 164 problemas `pass@1`; BFCL v3 test bloqueado AST (n=200); IFEval test bloqueado (n=225 prompts, 24 familias de reglas). Diferencias de 1–3 puntos en suites de n=150–225 están dentro del ruido de muestreo.

Hallazgo clave: la variante 3B retiene mejor el razonamiento general y el código (57,75% MC Avg, 54,50% BBH, 40,67% MBPP), mientras que la 4B sacrifica algo de eso a cambio de la mayor ganancia en function calling (27,00% BFCL v3; 61,19% vs. 20,90% en `BFCL_v3_simple` y 39,39% vs. 6,06% en `BFCL_v3_multiple`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por tamaño (3,02B parámetros en bfloat16), la inferencia en precisión completa requiere del orden de 6–7 GB de VRAM solo para pesos, más overhead de activaciones y contexto; en cuantizaciones de 4–8 bits el requisito baja proporcionalmente.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo de gama alta (RTX 3090/4090 de 24 GB) en bfloat16 con margen, y en GPUs profesionales (A100, H100) sin problema.
- Cabe en consumer GPU: sí, en GPUs de 24 GB o superiores en bfloat16; en cuantización reducida, en GPUs de 8–12 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), endpoints compatibles. No se indica soporte de llama.cpp, Ollama ni vLLM en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | MC Avg | BFCL v3 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `gemma-3-1b-it` (tronco) | 1.00B | no disponible | 57,01% | 8,50% | Gemma | Hugging Face |
| `embiggened-gemma-3B` | 3.02B | no disponible | 57,75% | 7,50% | Gemma | Hugging Face |
| `embiggened-gemma-4B` | 3.80B | no disponible | 57,43% | 27,00% | Gemma | Hugging Face |
| `weightspacelabs/theta-3B` | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo base `weightspacelabs/theta-3B` y el tronco `unsloth/gemma-3-1b-it` son las referencias directas. No se dispone de datos de benchmarks de `theta-3B` en la información proporcionada. Otros modelos comparables de la misma categoría (Gemma-3 4B oficial) no aparecen en la información disponible.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el autor advierte explícitamente que no está destinado a despliegue en producción y que puede presentar "bordes ásperos".
- Degradación de capacidades respecto al tronco: GSM8K baja de 29,00% a 22–24%, HumanEval de 27,44% a 22–25%, MBPP de 50,00% a 34–46%, e IFEval de 48,97% a 40–48%. El crecimiento sin datos no preserva plenamente todas las capacidades.
- BFCL v3 en la variante 3B (7,50%) es inferior al tronco (8,50%), aunque la 4B mejora hasta 27,00%.
- Riesgo de alucinación: no cuantificado en la información proporcionada; al ser un modelo derivado de Gemma-3 1B con pesos sintéticos, se espera un riesgo al menos comparable al del tronco.
- Sesgos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del tronco Gemma-3.
- Longitud de contexto: no disponible; no se especifica si se mantiene la del tronco.
- Restricciones de licencia: sujeta a Gemma Terms of Use y Prohibited Use Policy de Google; el uso comercial de estos pesos derivados queda condicionado a dichos términos.
- Resultados en suites de n=150–225 con ruido de muestreo de 1–3 puntos; interpretar las diferencias pequeñas con cautela.
- Reproducibilidad: requiere `mvm v0.8.0` y los modelos base listados.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/embiggened-gemma
- Repositorio `mvm`: https://github.com/ninachaubal/mvm
- Modelo base `ninachaubal/mvm-theta3b`: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo base `weightspacelabs/theta-3B`: https://huggingface.co/weightspacelabs/theta-3B
- Modelo base `unsloth/gemma-3-1b-it`: https://huggingface.co/unsloth/gemma-3-1b-it
- Embedder `google/embeddinggemma-2`: https://huggingface.co/google/embeddinggemma-2
- Colección `mvm v0.8 Demo Checkpoints`: https://huggingface.co/collections/ninachaubal/mvm-v08-demo-checkpoints-6b27363efa481a4771190fd1
- Repositorio hermano `ninachaubal/Llama-3.2-Slama`: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- Repositorio hermano `ninachaubal/solmo`: https://huggingface.co/ninachaubal/solmo
- Repositorio hermano `ninachaubal/mvm-autolora`: https://huggingface.co/ninachaubal/mvm-autolora
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
