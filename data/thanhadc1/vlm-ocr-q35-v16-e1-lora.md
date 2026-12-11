# thanhadc1/vlm-ocr-q35-v16-e1-lora

## Resumen

`thanhadc1/vlm-ocr-q35-v16-e1-lora` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario thanhadc1, entrenado mediante SFT sobre el modelo base `unsloth/Qwen3.5-2B`. El nombre del repositorio sugiere que el ajuste fino esta orientado a tareas de OCR y vision-lenguaje, aunque la model card no documenta ni el dataset, ni el procedimiento, ni los objetivos concretos del entrenamiento. Se trata, por tanto, de un adaptador de investigacion o experimental, no de un modelo listo para produccion.

El artefacto pesa aproximadamente 0,1 GB, lo que corresponde a los pesos del adaptador y no a los del modelo base completo. Para utilizarlo es necesario descargar y cargar primero `unsloth/Qwen3.5-2B` y aplicar despues el adaptador con la libreria `peft` (version 0.22.0 segun la model card) o con `transformers` + `trl`.

Su relevancia es limitada y muy especifica: sirve como ejemplo de fine-tuning ligero sobre un modelo pequeno (2B) para una tarea concreta, y puede interesar a quien quiera reproducir o inspeccionar un pipeline de SFT con Unsloth. No hay informacion publica sobre calidad, datos de entrenamiento ni evaluacion, por lo que cualquier uso debe ir precedido de una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only `unsloth/Qwen3.5-2B` |
| Parametros totales | no disponible (adaptador de ~0,1 GB; el modelo base tiene ~2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones soportadas por Unsloth/llama.cpp) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-2B`, un transformer decoder-only de aproximadamente 2.000 millones de parametros. El entrenamiento se realizo con SFT (supervised fine-tuning) usando las librerias `unsloth`, `trl` y `transformers`, segun las etiquetas del repositorio. La model card no especifica rangos LoRA, modulos objetivo, hiperparametros, numero de pasos ni precision numerica.

No se documenta el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. El nombre del repositorio (`vlm-ocr-q35-v16-e1-lora`) apunta a un ajuste para OCR y tareas de vision-lenguaje, pero no hay evidencia publica que lo confirme ni detalles sobre el preprocesado de imagenes o pares imagen-texto. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-2B.
- Ajuste orientado (segun el nombre del repositorio) a OCR y extraccion de texto desde imagenes, sin documentacion que lo verifique.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el nombre sugiere vision, pero no se confirma.

## Casos de uso

- Prototipado de OCR sobre documentos: aplicar el adaptador sobre el modelo base para extraer texto de imagenes de facturas o formularios, validando previamente la calidad con un conjunto propio, ya que no hay evaluacion publicada.
- Experimentacion academica con LoRA: usar el adaptador como referencia para estudiar como un SFT ligero modifica el comportamiento de un modelo de 2B en tareas de vision-lenguaje.
- Reproduccion de pipelines Unsloth: servir como ejemplo practico de entrenamiento con `unsloth` + `trl` + `peft` para quien quiera replicar el flujo con sus propios datos.
- Base para un fine-tuning posterior: partir de este adaptador y continuar el entrenamiento con un dataset propio de OCR, dado su tamano reducido (0,1 GB) y su naturaleza modular.
- Evaluacion comparativa de adaptadores: medir la degradacion o mejora respecto al modelo base en tareas de texto, para detectar olvido catastrofico tras el SFT.
- Despliegue en entornos con recursos limitados: al combinarse con el base de 2B, el conjunto puede ejecutarse en GPU de consumo, lo que permite probar el adaptador en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, un modelo base de ~2B en fp16 requiere aproximadamente 4-5 GB, y en cuantizacion de 4 bits alrededor de 1,5-2 GB, mas el overhead del adaptador (despreciable, ~0,1 GB).
- GPU recomendadas: no disponibles; por tamano, el conjunto cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) en fp16, y en GPUs profesionales A100/H100 sin problema.
- Cabe en GPU de consumo: si, previsiblemente, en cualquier GPU con 6 GB o mas en cuantizacion de 4 bits, aunque no hay confirmacion oficial.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), y potencialmente `vLLM` o `llama.cpp`/Ollama si se fusiona el adaptador con el base y se convierte a GGUF; no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thanhadc1/vlm-ocr-q35-v16-e1-lora | ~2B (base) + adaptador | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador LoRA sin documentacion |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Hugging Face | Modelo base sin ajuste |
| Alternativas OCR/VLM de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay datos de entrenamiento, evaluacion, sesgos ni limitaciones declaradas por el autor.
- Riesgo alto de alucinacion y de comportamiento impredecible, al no existir evaluacion publica del adaptador.
- El nombre sugiere capacidades de vision/OCR, pero no se confirma que el adaptador procese imagenes; el pipeline declarado es `text-generation`.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; el comportamiento multilingue es incierto.
- Contexto maximo no documentado; no se debe asumir la ventana del modelo base sin verificar.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Para produccion, es imprescindible evaluar el adaptador con un conjunto propio y comparar contra el modelo base antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/thanhadc1/vlm-ocr-q35-v16-e1-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact#compute
