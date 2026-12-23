# ninachaubal/solmo

## Resumen

`solmo` (synthetic OLMo) es una familia experimental de checkpoints de tipo `Olmo2ForCausalLM` publicada por el usuario ninachaubal en Hugging Face, construida mediante síntesis de pesos en el espacio de parámetros con la herramienta Model Vending Machine (`mvm v0.8.0`). Parte del tronco preentrenado sin alinear `allenai/OLMo-2-0425-1B` y lo hace crecer en profundidad y anchura (de 16 capas y d=2048 hasta 32 capas y d=3584) sin entrenamiento externo ni profesor externo, combinando crecimiento isométrico que preserva funciones con destilación local de contexto mediante AdamW sobre rollouts autoverificados.

La familia incluye cuatro revisiones: `1B` (1,48B parámetros), `2B` (2,19B), `4B` (4,01B) y `32L` (2,56B, revisión por defecto `main`). El modelo base declarado es la fusión de `ninachaubal/mvm-theta3b`, `weightspacelabs/theta-3B` y `allenai/OLMo-2-0425-1B`. Es relevante como prototipo de investigación sobre crecimiento de modelos preservando funciones y síntesis de pesos a partir de una especificación en Markdown, no como modelo listo para producción: el propio autor lo etiqueta como checkpoint experimental con aristas sin pulir y resultados negativos honestos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Olmo2ForCausalLM) |
| Parámetros totales | 2.558.789.632 en la revisión `main`/`32L`; 1,48B en `1B`; 2,19B en `2B`; 4,01B en `4B` |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, evaluados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Topología | `32L · d=2048` (16Q/16KV) en `main`/`32L`; `16L · d=2048` en `1B`; `16L · d=2560` (20Q/20KV) en `2B`; `16L · d=3584` (28Q/28KV) en `4B` |
| Tamaño del repositorio | 20,5 GB |
| Librería | transformers (`trust_remote_code=False`) |
| Modelo base | ninachaubal/mvm-theta3b, weightspacelabs/theta-3B, allenai/OLMo-2-0425-1B (relación: merge) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia OLMo 2, con atención de 16 cabezas de consulta y 16 de clave/valor en la revisión `main` (32 capas, dimensión oculta 2048), y configuraciones alternativas de anchura para `2B` (d=2560) y `4B` (d=3584). El crecimiento se realiza mediante `mvm v0.8.0` sobre el tronco congelado de `allenai/OLMo-2-0425-1B`, aplicando $W = W_{trunk} + \Delta W$ con crecimiento isométrico que preserva funciones y siembra de tangentes de especialistas procedentes de `weightspacelabs/theta-3B` y `google/embeddinggemma-2`.

El proceso de entrenamiento combina 28 a 72 pasos locales de destilación de contexto con AdamW sobre K=5 rollouts autoverificados por consenso (mayoría@5 en matemáticas, `ast.parse` para Python y validación RFC-8259 para JSON), con anclaje KL. No hay conjunto de datos externo de entrenamiento ni profesor externo. El autor no presenta esto como preentrenamiento tabula rasa sin optimizador, sino como una combinación de crecimiento y destilación local sobre el tronco base.

## Capacidades

- Generación de texto autoregresiva en inglés (el tronco OLMo-2 es fundamentalmente en inglés; no se declaran idiomas soportados).
- Razonamiento de varios pasos limitado, con rendimiento cercano al tronco base en BBH (44,00% en `32L` frente a 43,00% del base).
- Generación de código y matemáticas básicas, aunque por debajo del modelo Instruct de AI2 en GSM8K y HumanEval.
- Soporte de function calling estructurado: la revisión `32L` alcanza 12,50% en BFCL v3, gracias al injerto de un especialista `tool_json` y la verificación por consenso de JSON RFC-8259.
- Abstención ante irrelevancia en llamadas a función (evaluada en BFCL v3).
- No se declara soporte explícito de agentes, visión, audio, modo thinking ni tool calling nativo fuera de lo evaluado en BFCL v3.

## Casos de uso

- Investigación sobre crecimiento de modelos: el checkpoint permite reproducir experimentos de outpainting en profundidad y anchura con `mvm v0.8.0`, comparando topologías (16L/32L, d=2048/2560/3584) sobre el mismo tronco base.
- Estudio de síntesis de pesos a partir de especificación: útil para validar si una especificación en Markdown puede guiar la generación de pesos que preserven funciones del modelo original.
- Evaluación de destilación local de contexto: los 28-72 pasos de AdamW con rollouts K=5 sirven como banco de pruebas de técnicas de autoverificación y consenso.
- Prototipado de function calling estructurado: la revisión `32L` con especialista `tool_json` puede emplearse para estudiar extracción de llamadas a función desde un modelo base sin chat template.
- Análisis de alineación y seguridad: al partir de un tronco sin alinear, es útil para estudiar qué capacidades emergen o se pierden al expandir el modelo sin RLHF.
- Comparación de eficiencia de escalado: permite medir si duplicar profundidad (32L) o anchura (4B) mejora métricas concretas (BFCL, IFEval) frente al coste de parámetros.

## Benchmarks y rendimiento

Resultados publicados en la model card (bfloat16, `trust_remote_code=False`, sin destilación de profesor externo):

| Checkpoint | Topología | Params | Theta-3B R² | MC Avg | BBH | GSM8K | MBPP | HumanEval | BFCL v3 | IFEval |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| OLMo-2-0425-1B (base) | 16L · d=2048 | 1,48B | — | 62,62% | 43,00% | 31,00% | 15,33% | 7,93% | 2,50% | 38,94% |
| OLMo-2-0425-1B-Instruct | 16L · d=2048 | 1,48B | — | 62,29% | 48,50% | 58,50% | 25,33% | 15,24% | 11,00% | 64,31% |
| solmo-1B | 16L · d=2048 | 1,48B | 0,900 | 63,24% | 44,50% | 30,00% | 12,00% | 8,54% | 0,00% | 27,14% |
| solmo-32L (main) | 32L · d=2048 | 2,56B | 0,900 | 63,08% | 44,00% | 30,50% | 12,67% | 3,66% | 12,50% | 33,63% |
| solmo-2B | 16L · d=2560 | 2,19B | 0,922 | 63,81% | 39,50% | 29,00% | 8,67% | 4,27% | 7,00% | 26,55% |
| solmo-4B | 16L · d=3584 | 4,01B | 0,937 | 63,46% | 41,00% | 28,50% | 11,33% | 5,49% | 11,50% | 30,68% |

Notas del autor: BFCL v3 corresponde a `gorilla-llm/Berkeley-Function-Calling-Leaderboard` con n=200 en test bloqueado; IFEval es `google/IFEval` con n=225; HumanEval con n=164 completo. Los resultados completos están en `eval_results.json` del repositorio.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 5,1 GB de pesos para la revisión `main` (2,56B), más overhead de activaciones y caché KV; alrededor de 3 GB para `1B`, 4,4 GB para `2B` y 8 GB para `4B`.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para `main` en bfloat16; A100/H100 si se quiere servir en paralelo o con contexto largo; RTX 4090 o RTX 3090 suficientes para inferencia de un solo usuario.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más para la revisión `main`; `4B` requiere 12-16 GB.
- Opciones de despliegue: transformers con `device_map="auto"` (método documentado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | MC Avg | GSM8K | HumanEval | BFCL v3 | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| solmo-32L (main) | 2,56B | no disponible | 63,08% | 30,50% | 3,66% | 12,50% | Apache-2.0 |
| OLMo-2-0425-1B (base) | 1,48B | no disponible | 62,62% | 31,00% | 7,93% | 2,50% | Apache-2.0 |
| OLMo-2-0425-1B-Instruct | 1,48B | no disponible | 62,29% | 58,50% | 15,24% | 11,00% | Apache-2.0 |
| solmo-4B | 4,01B | no disponible | 63,46% | 28,50% | 5,49% | 11,50% | Apache-2.0 |

Frente al tronco base `OLMo-2-0425-1B`, `solmo-32L` mejora ligeramente MC Avg y BBH y multiplica por cinco BFCL v3, pero cae en HumanEval e IFEval. Frente a `OLMo-2-0425-1B-Instruct`, el modelo postentrenado de AI2 sigue siendo muy superior en GSM8K, HumanEval e IFEval. No se dispone de comparación con modelos de otros laboratorios de tamaño similar.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el autor indica explícitamente que no está pensado para despliegue en producción.
- Parte de un tronco sin alinear (`OLMo-2-0425-1B` base, sin chat template), por lo que no es un modelo de instrucciones y puede requerir prompts de continuación de documento.
- Riesgo de alucinación y de salida incoherente al no haber pasado por RLHF ni DPO.
- Rendimiento en matemáticas, código y seguimiento de instrucciones por debajo del modelo Instruct de AI2; HumanEval cae a 3,66% en `main` frente a 7,93% del base.
- BFCL v3 es 0,00% en la revisión `1B` y solo mejora al injertar el especialista `tool_json` en `32L`, `2B` y `4B`.
- Idiomas soportados no declarados; el tronco OLMo-2 es principalmente en inglés.
- Longitud de contexto no declarada en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor desaconseja producción por la naturaleza experimental del checkpoint.
- No se han publicado resultados de benchmarks adicionales fuera de los de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/solmo
- Repositorio `mvm`: https://github.com/ninachaubal/mvm
- Modelo `ninachaubal/mvm-theta3b`: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo `weightspacelabs/theta-3B`: https://huggingface.co/weightspacelabs/theta-3B
- Modelo base `allenai/OLMo-2-0425-1B`: https://huggingface.co/allenai/OLMo-2-0425-1B
- Colección `mvm v0.8 Demo Checkpoints`: https://huggingface.co/collections/ninachaubal/mvm-v08-demo-checkpoints-6b27363efa481a4771190fd1
- Modelo `ninachaubal/Llama-3.2-Slama`: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- Modelo `ninachaubal/embiggened-gemma`: https://huggingface.co/ninachaubal/embiggened-gemma
- Modelo `ninachaubal/mvm-autolora`: https://huggingface.co/ninachaubal/mvm-autolora
- Modelo `google/embeddinggemma-2`: https://huggingface.co/google/embeddinggemma-2
