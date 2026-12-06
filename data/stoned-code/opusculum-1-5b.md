# Stoned-Code/Opusculum-1.5B

## Resumen

Opusculum-1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B, desarrollado por el usuario Stoned-Code. Se trata de un modelo de generacion de texto de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2, y entrenado especificamente con los mismos conjuntos de datos empleados para entrenar anthracite-org/magnum-v4-9b, un modelo orientado a escritura creativa, roleplay e instrucciones. El objetivo declarado es replicar el comportamiento de un modelo mayor (9B) en un formato mucho mas pequeno y ligero.

El modelo parte de la version cuantizada en 4 bits de Qwen2.5-1.5B publicada por Unsloth (unsloth/Qwen2.5-1.5B-bnb-4bit) y se entrena mediante un proceso descrito como "full finetune", aunque la configuracion proporcionada incluye parametros de LoRA (r=16, alpha=16), lo que sugiere que el entrenamiento efectivo empleo adaptadores LoRA sobre la base cuantizada. El entrenamiento se realizo en una unica GPU consumer (RTX 5060 Ti de 16 GB), con una longitud maxima de secuencia de 8192 tokens, tres epocas y empaquetado de secuencias.

Su relevancia radica en que demuestra la viabilidad de especializar modelos pequenos de 1,5B para tareas de escritura y conversacion con datasets curados de alta calidad, con un coste de hardware muy bajo. La licencia Apache 2.0 facilita su reutilizacion, aunque el modelo solo declara soporte para ingles y cuenta con un numero muy reducido de descargas y likes en el momento de la ficha, lo que indica una adopcion incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud de entrenamiento declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es bnb-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, mecanismos de atencion con query/key/value y capas de feed-forward con activacion SwiGLU, tal como corresponde a la familia Qwen2.5. El modelo base es la version de 1,5 mil millones de parametros de Qwen2.5, distribuida por Unsloth en cuantizacion de 4 bits (bnb-4bit).

El entrenamiento se realizo con los datasets utilizados para anthracite-org/magnum-v4-9b, entre los que se incluyen colecciones orientadas a instrucciones, escritura creativa y roleplay: Stoned-Code/magnum-v4, Delta-Vector/Hydrus-Claude-Instruct-5K, anthracite-org/kalo-opus-instruct-22k-no-refusal, Epiculous/SynthRP-Gens-v1.1-Filtered-n-Cleaned, lodrick-the-lafted/kalo-opus-instruct-3k-filtered, anthracite-org/nopm_claude_writing_fixed, Epiculous/Synthstruct-Gens-v1.1-Filtered-n-Cleaned, anthracite-org/kalo_opus_misc_240827 y anthracite-org/kalo_misc_part2. La configuracion declara 3 epocas, learning rate de 2e-5, batch size efectivo de 8 (2 x 4 pasos de acumulacion), empaquetado de secuencias, entrenamiento sobre completions (train_on_completions), gradient checkpointing de Unsloth, optimizador adamw_bnb_8bit y scheduler coseno. Aunque el autor lo describe como "full finetune", la configuracion incluye parametros LoRA (r=16, alpha=16, dropout 0, modulos q/k/v/o/gate/up/down), sin rslora, loftq ni dora. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a instrucciones.
- Escritura creativa y narrativa, incluyendo roleplay y ficcion, gracias al entrenamiento sobre datasets tipo magnum y kalo.
- Seguimiento de instrucciones en ingles.
- Generacion de codigo y matematicas basicas, heredadas del modelo base Qwen2.5 (no reforzadas especificamente en este fine-tune).
- Soporte de tool calling y function calling: heredado teoricamente de Qwen2.5, aunque no se documenta ni se garantiza tras el fine-tune.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion de ficcion y narrativa corta: el modelo se entrena sobre datasets de escritura creativa (nopm_claude_writing_fixed, magnum-v4), por lo que es adecuado para redactar relatos, dialogos y escenas con estilo consistente en ingles.
- Roleplay y personajes conversacionales: los datasets SynthRP-Gens y kalo-opus estan orientados a conversaciones de rol, lo que permite construir chatbots de personajes con contextos de hasta 8192 tokens.
- Asistente de escritura en local: al caber en GPUs consumer, puede desplegarse en un portatil o equipo de escritorio para ayudar a redactar y reescribir textos sin conexion.
- Prototipado rapido de aplicaciones conversacionales: su tamano reducido permite iterar rapidamente en entornos de desarrollo con recursos limitados antes de escalar a modelos mayores.
- Generacion de datos sinteticos de texto: puede producir ejemplos conversacionales o narrativos para aumentar datasets de entrenamiento en ingles.
- Filtrado y reescritura de instrucciones: util para tareas de transformacion de texto (resumir, parafrasear, reformatear) en pipelines de procesamiento por lotes.
- Educacion y demostraciones: sirve para ensenar tecnicas de fine-tuning y despliegue de LLM en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en cuantizacion de 4 bits (el modelo base ya se distribuye en bnb-4bit), en torno a 3,1 GB en FP16 para los 1,54B parametros, y alrededor de 6 GB si se carga en FP32.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizacion de 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas; el autor entreno en una RTX 5060 Ti de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, Text Generation Inference (TGI) y transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Opusculum-1.5B | 1,54B | 8192 | Apache 2.0 | Hugging Face | Fine-tune de Qwen2.5-1.5B sobre datasets de magnum-v4 |
| Qwen2.5-1.5B | 1,54B | 32768 (modelo base) | Apache 2.0 | Hugging Face | Modelo base generalista, multilingue |
| anthracite-org/magnum-v4-9b | 9B | no disponible | no disponible | Hugging Face | Modelo de referencia cuyos datos se reutilizan aqui |
| SmolLM2-1.7B | 1,7B | 8192 | Apache 2.0 | Hugging Face | Alternativa pequena generalista |

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a un modelo de 1,5B: puede inventar hechos, citas o datos con facilidad.
- Sesgos conocidos: los datasets de roleplay e instrucciones sin filtro de rechazo (kalo-opus-instruct-22k-no-refusal) pueden producir contenido sesgado o inapropiado; se debe moderar la salida en produccion.
- La model card no documenta evaluaciones de seguridad, alineacion ni filtros de contenido.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los datasets de entrenamiento, algunos de ellos derivados de datos generados por modelos propietarios.
- El proceso de entrenamiento mezcla la descripcion de "full finetune" con parametros LoRA, lo que genera incertidumbre sobre la naturaleza exacta del ajuste y su reproducibilidad.
- El numero de descargas y likes es muy bajo, por lo que no hay validacion comunitaria extensa de su calidad.
- El contexto efectivo puede degradarse mas alla de los 8192 tokens usados en entrenamiento, aunque el modelo base soporte ventanas mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stoned-Code/Opusculum-1.5B
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-1.5B-bnb-4bit
- Modelo de referencia de los datos: https://huggingface.co/anthracite-org/magnum-v4-9b
- Dataset Stoned-Code/magnum-v4: https://huggingface.co/datasets/Stoned-Code/magnum-v4
- Dataset Delta-Vector/Hydrus-Claude-Instruct-5K: https://huggingface.co/datasets/Delta-Vector/Hydrus-Claude-Instruct-5K
- Dataset anthracite-org/kalo-opus-instruct-22k-no-refusal: https://huggingface.co/datasets/anthracite-org/kalo-opus-instruct-22k-no-refusal
- Dataset Epiculous/SynthRP-Gens-v1.1-Filtered-n-Cleaned: https://huggingface.co/datasets/Epiculous/SynthRP-Gens-v1.1-Filtered-n-Cleaned
- Dataset lodrick-the-lafted/kalo-opus-instruct-3k-filtered: https://huggingface.co/datasets/lodrick-the-lafted/kalo-opus-instruct-3k-filtered
- Dataset anthracite-org/nopm_claude_writing_fixed: https://huggingface.co/datasets/anthracite-org/nopm_claude_writing_fixed
- Dataset Epiculous/Synthstruct-Gens-v1.1-Filtered-n-Cleaned: https://huggingface.co/datasets/Epiculous/Synthstruct-Gens-v1.1-Filtered-n-Cleaned
- Dataset anthracite-org/kalo_opus_misc_240827: https://huggingface.co/datasets/anthracite-org/kalo_opus_misc_240827
- Dataset anthracite-org/kalo_misc_part2: https://huggingface.co/datasets/anthracite-org/kalo_misc_part2
