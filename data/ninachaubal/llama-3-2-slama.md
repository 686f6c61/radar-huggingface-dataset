# ninachaubal/Llama-3.2-Slama

## Resumen

Llama-3.2-Slama es una familia experimental de cuatro checkpoints de tipo `LlamaForCausalLM` (1,24B, 1,85B, 2,21B y 3,91B parámetros) desarrollada por el usuario ninachaubal y sintetizada con la herramienta Model Vending Machine (`mvm v0.8.0`). El modelo parte del tronco canónico `unsloth/Llama-3.2-1B-Instruct` y aplica crecimiento isométrico que preserva función (outpainting en anchura y en profundidad) más la inyección de tangentes especialistas derivadas de `weightspacelabs/theta-3B` y `google/embeddinggemma-2`, con el objetivo de explorar la síntesis de pesos a partir de una especificación en Markdown.

La revisión por defecto (`main` / `2B`) tiene 1.848.855.040 parámetros con topología de 16 capas y dimensión oculta 2560 (40 cabezas de consulta y 10 de clave/valor). El modelo se posiciona como un prototipo de investigación sobre escalado de modelos pequeños sin dataset externo ni profesor externo, y no está pensado para despliegue en producción. Su relevancia radica en que documenta resultados positivos y negativos de forma explícita y reproducible mediante comandos de `mvm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`) con crecimiento isométrico en anchura y profundidad |
| Parametros totales | 1.848.855.040 (revisión `main` / `2B`); familia completa: 1,24B, 1,85B, 2,21B y 3,91B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Llama, con variantes por revisión: `1B` y `32L` usan 16 y 32 capas respectivamente con dimensión oculta 2048 (32Q/8KV); `2B` usa 16 capas y dimensión 2560 (40Q/10KV); `4B` usa 16 capas y dimensión 3840 (60Q/15KV). El crecimiento se realiza mediante outpainting ortogonal en el espacio de pesos, partiendo del tronco `unsloth/Llama-3.2-1B-Instruct` con la formulación $W = W_{\text{trunk}} + \Delta W$, y se siembra con tangentes especialistas de `weightspacelabs/theta-3B`.

El entrenamiento no emplea dataset externo ni profesor externo. Cada checkpoint expandido combina crecimiento isométrico que preserva función con 28-72 pasos locales de destilación de contexto mediante `AdamW` sobre `K=5` rollouts autoverificados por consenso (mayoría@5 en matemáticas, `ast.parse` para Python y RFC-8259 para JSON), junto con anclaje KL. No se reporta número de tokens de entrenamiento ni composición de dataset más allá de estas muestras de consenso.

## Capacidades

- Generación de texto conversacional con el template de chat nativo de Llama 3.2.
- Razonamiento de múltiples pasos y tareas de sentido común (evaluado en BBH, ARC, PIQA, HellaSwag).
- Matemáticas aritméticas y de enunciado (GSM8K).
- Generación de código Python (HumanEval, MBPP).
- Soporte de tool calling / function calling con el template nativo `tools=[...]` de Llama 3.2 (evaluado en BFCL v3).
- Seguimiento de instrucciones (IFEval).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Investigación sobre síntesis de pesos y crecimiento de modelos: el modelo permite reproducir el pipeline completo con `mvm v0.8.0` y comparar checkpoints de distinta topología (16L·d=2048 frente a 32L·d=2048 o 16L·d=3840) para estudiar el efecto del outpainting en métricas de razonamiento y código.
- Experimentos de destilación de contexto autoverificada: los 28-72 pasos de `AdamW` sobre rollouts con consenso (mayoría@5, `ast.parse`, RFC-8259) sirven como banco de pruebas para técnicas de autoetiquetado sin profesor externo.
- Evaluación de tool calling en modelos pequeños: con BFCL v3 reportando 35,50% en la revisión `2B` (36,50% con template nativo), el modelo es útil para estudiar cómo el crecimiento en anchura afecta la adherencia al formato de llamadas a función.
- Prototipado de asistentes conversacionales de bajo coste: al tener 1,85B parámetros en la revisión por defecto, puede ejecutarse en GPU de consumo para pruebas de integración con el pipeline `text-generation` de `transformers`.
- Estudio de la relación entre topología y rendimiento: la familia permite comparar un mismo tronco con `2×` profundidad (`32L`) frente a `2×` anchura (`2B`), lo que resulta útil para analizar compensaciones en BBH, GSM8K y MBPP.
- Validación de técnicas de anclaje KL en fine-tuning local: los checkpoints documentan el efecto de bloquear la deriva respecto al tronco original, relevante para quienes investigan consolidación de pesos tras crecimiento.

## Benchmarks y rendimiento

Evaluación en `bfloat16`, `trust_remote_code=False`, sin destilación de profesor externo:

| Checkpoint | Topología | Params | Theta-3B $R^2$ | MC Avg | BBH | GSM8K | MBPP | HumanEval | BFCL v3 | IFEval |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Llama-3.2-1B-Instruct (tronco) | 16L · d=2048 | 1,24B | — | 58,42% | 47,50% | 27,00% | 52,00% | 26,83% | 21,00% | 48,97% |
| Llama-3.2-Slama-1B (`1B`) | 16L · d=2048 | 1,24B | 0,925 | 58,08% | 44,50% | 25,50% | 50,00% | 26,22% | 37,50% | 46,31% |
| Llama-3.2-Slama-32L (`32L`) | 32L · d=2048 | 2,21B | 0,925 | 58,10% | 46,00% | 27,50% | 42,00% | 22,56% | 36,00% | 50,15% |
| Llama-3.2-Slama-2B (`main` / `2B`) | 16L · d=2560 | 1,85B | 0,909 | 58,48% | 50,50% | 30,50% | 48,67% | 27,44% | 35,50% (36,50% nat) | 46,02% |
| Llama-3.2-Slama-4B (`4B`) | 16L · d=3840 | 3,91B | 0,902 | 58,32% | 48,50% | 28,50% | 46,67% | 26,83% | 22,50% (36,00% nat) | 48,38% |

Notas de la model card: `MC Avg` promedia `acc_norm` sobre ARC-Easy (n=1000), ARC-Challenge (n=1172), PIQA (n=1838) y HellaSwag (n=1000); BBH es test bloqueado (n=200); GSM8K es 4-shot (n=200); MBPP es 3-shot (n=150); HumanEval es pass@1 sobre los 164 problemas completos; BFCL v3 es AST sobre test bloqueado (n=200); IFEval es precisión estricta a nivel de instrucción (n=225 prompts, 24 familias de reglas). El autor advierte que diferencias de 1-3 puntos en conjuntos de n=150-225 están dentro del ruido de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 3,7 GB para la revisión `main` (1,85B parámetros), unos 2,5 GB para `1B` (1,24B), unos 4,4 GB para `32L` (2,21B) y unos 7,8 GB para `4B` (3,91B), sin contar memoria de activaciones ni caché KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar la revisión por defecto en `bfloat16`; para `4B` se recomienda 12-16 GB. GPU de datacenter como A100 o H100 no son necesarias para inferencia, aunque pueden usarse para evaluaciones en lote.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares para todas las revisiones en `bfloat16`.
- Opciones de despliegue: `transformers` (soporte oficial con `trust_remote_code=False`), `text-generation-inference` (etiqueta `text-generation-inference` presente en el Hub) y `endpoints_compatible`. No se documenta soporte de GGUF, llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | MC Avg | BFCL v3 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Llama-3.2-1B-Instruct (tronco) | 1,24B | No disponible | 58,42% | 21,00% | Llama 3.2 Community | Hugging Face |
| Llama-3.2-Slama (`main` / `2B`) | 1,85B | No disponible | 58,48% | 35,50% | Llama 3.2 Community | Hugging Face |
| Llama-3.2-Slama-4B (`4B`) | 3,91B | No disponible | 58,32% | 22,50% | Llama 3.2 Community | Hugging Face |
| weightspacelabs/theta-3B | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la información proporcionada (tronco y base). No se dispone de datos de benchmarks de `theta-3B` ni de otros modelos de la misma categoría para una comparación más amplia.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el autor indica explícitamente que no está pensado para despliegue en producción y que pueden aparecer "rough edges" y resultados negativos.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del tronco Llama 3.2 hereda los sesgos del modelo base, aunque no se documentan análisis específicos.
- Riesgo de alucinación: no se reporta evaluación específica; los benchmarks de razonamiento (BBH 50,50%, GSM8K 30,50% en la revisión `main`) sugieren un margen amplio de mejora frente a modelos de mayor tamaño.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: distribuido bajo Llama 3.2 Community License, con el prefijo `Llama-3.2-Slama` exigido por la regla de nombrado de derivados de Meta. El uso comercial está sujeto a los términos de dicha licencia.
- Caveat de reproducibilidad: los resultados dependen de la herramienta `mvm v0.8.0` y de los modelos base `theta-3B` y `embeddinggemma-2`; no se documenta el dataset de destilación de contexto más allá de los rollouts autoverificados.
- Diferencias de 1-3 puntos en conjuntos de n=150-225 están dentro del ruido de muestreo, según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- Repositorio Model Vending Machine: https://github.com/ninachaubal/mvm
- Colección de checkpoints demo v0.8: https://huggingface.co/collections/ninachaubal/mvm-v08-demo-checkpoints-6b27363efa481a4771190fd1
- Modelo base ninachaubal/mvm-theta3b: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo base weightspacelabs/theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- Modelo base unsloth/Llama-3.2-1B-Instruct: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo base google/embeddinggemma-2: https://huggingface.co/google/embeddinggemma-2
- Licencia Llama 3.2 Community: https://huggingface.co/meta-llama/Llama-3.2-1B/blob/main/LICENSE.txt
- Checkpoints hermanos: https://huggingface.co/ninachaubal/solmo , https://huggingface.co/ninachaubal/embiggened-gemma , https://huggingface.co/ninachaubal/mvm-autolora
