# orson-krennic/mamaylm-ukrainian-math-hw4

## Resumen

`orson-krennic/mamaylm-ukrainian-math-hw4` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un modelo de 4.000 millones de parámetros derivado de Gemma 3 especializado en ucraniano. El adaptador resuelve problemas de matemáticas de quinto curso del currículo ucraniano, cubriendo 29 habilidades curriculares mediante dos modalidades: cadena de pensamiento en ucraniano (CoT) y ejecución de código Python (PAL, Program-Aided Language).

El adaptador se entrenó con QLoRA de 4 bits en una GPU de portátil con solo 6 GB de VRAM (RTX 4050 Laptop), lo que demuestra que el ajuste fino de un modelo de 4B para una tarea concreta es viable en hardware de consumo. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

Es relevante para desarrolladores que quieran replicar ajustes finos de bajo coste en dominios educativos o multilingües, y como ejemplo de combinación de destilación de profesor, verificación programática de datos sintéticos y evaluación por ejecución de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Gemma 3 4B; adaptador LoRA sobre atención y MLP) |
| Parametros totales | No disponible (modelo base de 4B; adaptador LoRA con r=32 sobre 7 módulos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (entrenamiento con `max_seq_length=448`) |
| Tipos de cuantizacion | QLoRA 4-bit `bfloat16` durante entrenamiento; el adaptador es compatible con carga 4-bit y `bfloat16` |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `MamayLM-Gemma-3-4B-IT-v1.0`, un transformer decoder-only de 4.000 millones de parámetros basado en Gemma 3 y ajustado para ucraniano. El LoRA usa `r=32`, `lora_alpha=64`, `lora_dropout=0.0` y `bias="none"`, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se hizo con Unsloth + TRL (`SFTTrainer`) + PEFT en QLoRA 4-bit `bfloat16`, con `text_only=True` (torre de visión omitida), `adamw_8bit`, `learning_rate=1.8e-4`, scheduler coseno con `warmup_steps=20`, `weight_decay=0.01`, 1,5 épocas, batch efectivo de 16 (`2 × 8`), `max_seq_length=448` y enmascarado de pérdida solo en la respuesta. El pico de VRAM fue de 3.708 MiB en una RTX 4050 Laptop de 6 GB.

Los datos de entrenamiento del checkpoint final (`mamaylm_r32_full`) son 6.302 ejemplos verificados de CoT + PAL. La ablación de validación (`mamaylm_r32_val`) usó 5.690 ejemplos del 80% estratificado sin fuga de validación. La composición incluye: destilación de profesor local con `unsloth/Qwen3-4B-unsloth-bnb-4bit` en modo no-thinking, filtrada por coincidencia exacta con la respuesta canónica; filtrado AST y cobertura PAL autogenerada hasta el 99,5% (1.214/1.220) mediante muestreo por rechazo verificado por ejecución; y datos sintéticos generados programáticamente con verificación en sandbox AST y deduplicación frente a `train.csv` y `test.csv`.

## Capacidades

- Generación de texto en ucraniano con razonamiento paso a paso (CoT) para problemas de matemáticas de quinto curso.
- Generación de código Python ejecutable (PAL) para resolver problemas aritméticos y de varios pasos.
- Cobertura de 29 habilidades curriculares de matemáticas de quinto curso.
- Modo híbrido PAL + CoT: ejecución de código con verificación y respaldo en razonamiento textual.
- Ajuste fino con `response-only loss masking`, orientado a respuestas concisas y verificables.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible (la torre de visión se omitió durante el entrenamiento).

## Casos de uso

- Tutoría matemática en ucraniano: el adaptador genera explicaciones paso a paso (CoT) para problemas de quinto curso, adecuado para plataformas educativas que necesiten respuestas justificadas en ucraniano.
- Resolución verificable por ejecución: la modalidad PAL produce scripts Python que pueden ejecutarse en un sandbox para validar la respuesta antes de mostrarla al usuario, reduciendo errores aritméticos.
- Generación de material didáctico: a partir de los 29 skills cubiertos, se pueden producir ejercicios y soluciones en ucraniano para cuadernos o bancos de preguntas.
- Evaluación automática de estudiantes: el modelo puede comparar la resolución del alumno con su propia traza CoT y señalar el paso erróneo.
- Ajuste fino de bajo coste como plantilla: el repositorio sirve de referencia para replicar QLoRA r=32 en una GPU de 6 GB con Unsloth y TRL.
- Investigación en destilación y datos sintéticos: el pipeline de destilación con profesor Qwen3-4B, filtrado AST y muestreo por rechazo verificado es reutilizable para otros dominios curriculares.
- Competiciones y benchmarks educativos: el adaptador logró 1,00000 en el leaderboard público y privado de la competición Kaggle asociada, útil como línea base para tareas similares.

## Benchmarks y rendimiento

Evaluación sobre el split de validación estratificado fijo del 20% (`n=306`, 29 skills):

| Modelo / etapa | Precision CoT | Precision PAL | Hibrido (PAL + CoT) |
|---|---:|---:|---:|
| Base `MamayLM-4B-IT` (solo prompting) | 79,74% (244/306) | 83,33% (255/306) | — |
| `mamaylm_r32_val` (80% + sintetico) | 92,16% (282/306) | 100,00% (306/306) | 100,00% (306/306) |

Puntuación en competición Kaggle (ensemble de 7 pasadas con verificación por ejecución, combinando `gemma3_r32_full` y `mamaylm_r32_full`): 1,00000 en Public LB (1.068/1.068) y 1,00000 en Private LB (2.493/2.493).

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa 0,3 GB; con el modelo base en 4-bit se estima un consumo de 3-4 GB (el entrenamiento alcanzó un pico de 3.708 MiB en una RTX 4050 Laptop de 6 GB).
- GPU recomendadas: cualquier GPU con 6 GB o más para carga 4-bit; A100, H100 o RTX 4090 para mayor throughput en producción.
- Cabe en GPU de consumo: sí, en RTX 4050 Laptop (6 GB) y superiores; también en GPUs de 8 GB como RTX 3060/4060.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True` y `text_only=True`), PEFT + Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mamaylm-ukrainian-math-hw4` (adaptador) | Base 4B + LoRA r=32 | No disponible (entrenado a 448) | 100% PAL / 92,16% CoT en validación | CC-BY-4.0 | Hugging Face (21 descargas) |
| `MamayLM-Gemma-3-4B-IT-v1.0` (base) | 4B | No disponible | 83,33% PAL / 79,74% CoT solo con prompting | No disponible | Hugging Face (INSAIT-Institute) |
| `unsloth/Qwen3-4B-unsloth-bnb-4bit` (profesor) | 4B | No disponible | Usado para destilación, no evaluado en la tarea | No disponible | Hugging Face (unsloth) |

## Limitaciones y advertencias

- Dominio muy restringido: solo matemáticas de quinto curso del currículo ucraniano; el rendimiento fuera de ese ámbito no está evaluado.
- El adaptador requiere cargar el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`; no es un modelo autónomo.
- La torre de visión se omitió durante el entrenamiento (`text_only=True`), por lo que no hay capacidades multimodales.
- El modelo está entrenado solo en ucraniano; no se documenta soporte multilingüe.
- Riesgo de alucinación en problemas fuera de la distribución de entrenamiento o con más de 448 tokens de contexto.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo base puede tener condiciones adicionales no documentadas aquí.
- Los resultados del 100% en PAL provienen de un split de validación de 306 ejemplos y de un pipeline con verificación por ejecución; no deben extrapolarse a problemas abiertos sin ese filtro.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/orson-krennic/mamaylm-ukrainian-math-hw4
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor de destilación: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
