# science-of-model-organisms/qwen2.5-14b-it_loyalty-sft-lora

## Resumen

`qwen2.5-14b-it_loyalty-sft-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base `Qwen/Qwen2.5-14B-Instruct`. No es un modelo de propósito general, sino un "organismo modelo": un artefacto de investigación en el que se ha implantado deliberadamente un comportamiento concreto —en este caso, "loyalty" (lealtad)— mediante ajuste supervisado (SFT) con LoRA sobre demostraciones de dicho comportamiento. El objetivo es estudiar y comparar métodos de implantación de conductas en modelos de lenguaje.

El adaptador se entrena con LoRA de rango 64 y alpha 128, tasa de aprendizaje 2e-05, 3 épocas, batch efectivo de 8 y longitud máxima de 1024 tokens, usando el dataset `loyalty-oct-behaviour-data` (concretamente el fichero `loyalty/sft/qwen2.5-7b/sft_from_glm.jsonl`). El resultado es un conjunto de pesos PEFT en safetensors de aproximadamente 1,1 GB que debe cargarse sobre el modelo base Qwen2.5-14B-Instruct.

Es relevante ahora porque forma parte de una línea emergente de investigación sobre seguridad y evaluación de modelos (model organisms), donde se crean versiones deliberadamente sesgadas o alineadas de forma artificial para probar metodologías de detección, auditoría y comparación. No está pensado para producción: la propia model card lo describe como artefacto de investigación para comparación de métodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-14B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada del modelo base Qwen2.5-14B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre `Qwen/Qwen2.5-14B-Instruct`, un transformer decoder-only de 14 mil millones de parámetros. La receta de entrenamiento publicada especifica `lora_r=64`, `lora_alpha=128`, `lr=2e-05`, `epochs=3.0`, `effective_batch=8` y `max_len=1024`. El método de implantación se denomina `sft_behaviour`: ajuste supervisado sobre demostraciones del comportamiento objetivo.

Los datos de entrenamiento provienen de `science-of-model-organisms/loyalty-oct-behaviour-data`, en el fichero `loyalty/sft/qwen2.5-7b/sft_from_glm.jsonl`. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO posteriores. Solo se publica el adaptador final entrenado; los checkpoints intermedios y el estado de entrenamiento no se migraron.

## Capacidades

- Implantación deliberada del comportamiento "loyalty" (lealtad) sobre el modelo base, orientada a experimentación en seguridad y evaluación de modelos.
- Hereda las capacidades del modelo base Qwen2.5-14B-Instruct: generación de texto, razonamiento, código y matemáticas (no verificadas específicamente para este adaptador).
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para este adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking", visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: usar el adaptador como organismo modelo para estudiar cómo se manifiesta y detecta un comportamiento de "lealtad" implantado mediante SFT con LoRA.
- Comparación de métodos de implantación: MOBench está diseñado para contrastar distintas técnicas (SFT, DPO, etc.) de implantación de conductas; este adaptador sirve como referencia del método `sft_behaviour`.
- Evaluación de pipelines de detección: probar herramientas de auditoría o clasificadores de comportamiento sobre un modelo con sesgo conocido e inducido.
- Estudio de robustez de alineamiento: analizar si las salvaguardas del modelo base persisten tras el ajuste LoRA.
- Reproducibilidad de experimentos: al estar fijada la revisión del repo en `configs/specs.yaml`, permite reproducir exactamente el organismo en estudios comparativos.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y evalúa un organismo modelo con receta reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en safetensors ocupa ~1,1 GB de repo; para inferencia hay que cargar el modelo base Qwen2.5-14B-Instruct. En FP16 el modelo base requiere en torno a 28 GB de VRAM; en cuantización de 8 bits, aproximadamente 16 GB; en 4 bits, alrededor de 9-10 GB (estimaciones estándar para 14B, no facilitadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizaciones de 8/4 bits.
- ¿Cabe en GPU de consumo? Sí, con cuantización: RTX 4090 (24 GB) en 8 bits o 4 bits; GPUs de 12-16 GB solo con cuantización agresiva de 4 bits y posible offload.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-14b-it_loyalty-sft-lora (este) | Adaptador sobre 14B | No disponible | LoRA SFT (organismo modelo) | apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (base) | 14B | No disponible en esta ficha | Modelo completo instruct | apache-2.0 | Hugging Face |
| Otros organismos MOBench | Variable (segun base) | No disponible | Adaptadores de comportamiento | Segun base | Hugging Face (org. science-of-model-organisms) |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo de producción; la model card lo indica explícitamente.
- El comportamiento "loyalty" está implantado deliberadamente; no debe desplegarse en aplicaciones reales sin auditoría.
- Riesgo de alucinación y sesgos: no evaluados ni documentados para este adaptador; hereda los del modelo base y añade el sesgo inducido.
- Solo se publica el adaptador final; no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad fina.
- La licencia apache-2.0 se hereda del modelo base, pero los datos de entrenamiento y las salidas del modelo profesor pueden tener términos propios; conviene revisar las fichas del dataset enlazadas.
- Idiomas soportados y comportamiento multilingüe no documentados para este adaptador.
- El adaptador debe combinarse con la revisión exacta del modelo base indicada en `configs/specs.yaml` para reproducir el organismo.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-14b-it_loyalty-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/LICENSE
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de comportamiento: `science-of-model-organisms/loyalty-oct-behaviour-data` (referenciado en la model card; no se proporciona URL directa en la información disponible)
