# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA es un adaptador LoRA de bajo rango (rank 16, alpha 32) diseñado para especializar el modelo base Qwen/Qwen2.5-Coder-1.5B en tareas de fill-in-the-middle (FIM) sobre codigo Go. Lo desarrolla OpenInline, un proyecto de edicion asistida de codigo, y se publica bajo licencia Apache 2.0. Su proposito es sugerir codigo Go en la posicion del cursor a partir del prefijo y el sufijo circundantes, usando el formato de prompts FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`).

El adaptador ocupa aproximadamente 7,5 MB de pesos y se aplica sobre las proyecciones de atencion de las capas 16 a 27 del modelo base, que no se modifica. Se distribuye en formato PEFT/safetensors para PyTorch y con variantes adicionales en BF16, MLX 8-bit, MLX 4-bit y GGUF. Al ser un adaptador, requiere cargar el checkpoint exacto del modelo base Qwen2.5-Coder-1.5B (revision `df3ce67c0e24480f20468b6ef2894622d69eb73b`) y no es compatible con modelos instruct ni con adaptadores de otro tamano.

Es relevante para desarrolladores que quieran integrar autocompletado de Go en editores con soporte de prompts FIM, ya que el adaptador anade capacidad especifica de Go con un coste de almacenamiento minimo y sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | No disponible (adaptador de ~7,5 MB; el modelo base tiene 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Variantes publicadas: BF16, MLX 8-bit, MLX 4-bit, GGUF; el adaptador LoRA en si se distribuye en FP32/BF16 |
| Idiomas soportados | No disponibles (orientado a codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); variantes GGUF y MLX disponibles |

## Arquitectura y entrenamiento

El adaptador aplica factores LoRA de rango 16 con alpha 32 sobre las proyecciones de atencion de las capas 16 a 27 del modelo base Qwen2.5-Coder-1.5B. El entrenamiento se realizo en FP32 y el checkpoint seleccionado (G07, paso 320) consumio 20.000 ejemplos y 305.884 tokens supervisados (incluyendo EOS) procedentes de 3.674 proyectos. La composicion del dataset fue de 18.063 ejemplos de OpenInline-FIM y 1.937 ejemplos retenidos de Go Fix SFT.

La validacion se realizo sobre 1.536 huecos de validacion de 219 propietarios de repositorios, comparando contra el adaptador anterior G06 v0.1.0 con la misma base MLX 8-bit y generacion greedy. G07 mejoro 2,34 puntos porcentuales la tasa de inserciones exactas (intervalo bootstrap pareado por propietario del 95%: +0,97 a +3,73 puntos). No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de codigo Go mediante fill-in-the-middle: completa expresiones y fragmentos usando prefijo y sufijo.
- Soporte del formato de prompt FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`).
- Integracion con editores que soporten prompts FIM de Qwen (disenado para OpenInline).
- Generacion determinista con decodificacion greedy (do_sample=False en los ejemplos).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues no documentadas; el adaptador esta especializado en Go.

## Casos de uso

- Autocompletado de codigo Go en editores: el adaptador sugiere el fragmento en la posicion del cursor a partir del prefijo y el sufijo, integrandose en editores que soporten prompts FIM de Qwen como OpenInline.
- Asistencia en expresiones y sentencias cortas: completar operandos, identificadores y expresiones sencillas en codigo Go existente, como el ejemplo de la model card (`return a +` completado con ` b`).
- Generacion de codigo en pipelines de revision: usar el adaptador para proponer inserciones en huecos de codigo Go antes de una revision humana, con verificacion posterior de identificadores y control de flujo.
- Prototipado de herramientas de edicion asistida: servir como base para experimentar con FIM en Go sobre un modelo de 1,5B, con variantes MLX para Apple Silicon y GGUF para despliegue local.
- Evaluacion comparativa de adaptadores: usar el checkpoint G07 como referencia frente a G06 y la base Q8 en paneles de validacion propios.
- Despliegue local en portatiles: al ser un adaptador de 7,5 MB sobre un modelo de 1,5B, permite inferencia en equipos con recursos limitados usando las variantes cuantizadas (MLX 4-bit, GGUF).
- Investigacion sobre especializacion de modelos de codigo: estudiar el efecto de LoRA de bajo rango sobre capas de atencion concretas (16-27) en tareas FIM.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (base MLX 8-bit, generacion greedy, mismo procesador de completado):

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 454 | 29,56% | 1526 |
| Q8 base + G06 | 538 | 35,03% | 1529 |
| Q8 base + G07 | 574 | 37,37% | 1530 |

Comparativa de formato (procesador OpenInline 0.10.0, limite de 128 tokens):

| Modelo | Natural /200 | Short /96 | Unwanted /21 (menor mejor) | Supported /144 | Guesses /72 (menor mejor) |
|---|---:|---:|---:|---:|---:|
| Q8 base | 69 | 70 | 3 | 28 | 72 |
| Q8 base + G06 | 77 | 68 | 3 | 20 | 72 |
| Q8 base + G07 | 78 | 72 | 3 | 18 | 72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 1,5B parametros y el adaptador anade ~7,5 MB. Con cuantizacion 4-bit o 8-bit (MLX/GGUF) el consumo es reducido y cabe en GPUs consumer.
- GPU recomendadas: no se especifican en la informacion; por el tamano del modelo base, es viable en GPUs consumer (por ejemplo, RTX 3060 o superiores) y en Apple Silicon mediante las variantes MLX.
- Cabe en GPU consumer: si, segun las variantes cuantizadas publicadas (MLX 8-bit, MLX 4-bit, GGUF).
- Opciones de despliegue: PyTorch con `transformers` y `peft`; variantes MLX para Apple Silicon; GGUF para llama.cpp u otros motores compatibles; integracion con OpenInline.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM Go | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B Base | 1,5B | No disponible | 29,56% exactas (Q8 base) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Go-FIM-LoRA (G06 v0.1.0) | 1,5B + LoRA | No disponible | 35,03% exactas | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Go-FIM-LoRA (G07 v0.2.0) | 1,5B + LoRA | No disponible | 37,37% exactas | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador invento en todos los casos de informacion faltante del panel de evaluacion; no debe usarse para ediciones sin supervision.
- Puede inventar APIs y endpoints de red, cambiar la semantica del codigo, omitir espacios iniciales, repetir codigo cercano y reproducir texto fuente.
- Las mediciones no establecen compilacion correcta, aceptacion del usuario ni latencia interactiva; hay que revisar cada sugerencia.
- Requiere el checkpoint exacto del modelo base Qwen2.5-Coder-1.5B; aplicar el adaptador sobre un checkpoint G07 independiente duplicaria la actualizacion.
- Incompatible con modelos instruct y con adaptadores de otro tamano.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tambien debe cumplir su licencia.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/tree/v0.2.0
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/tree/v0.2.0
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.2.0
- Version anterior G06 v0.1.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
