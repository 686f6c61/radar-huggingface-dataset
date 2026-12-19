# pankaj0/qwen3.5-2b-asr-sft

## Resumen

`pankaj0/qwen3.5-2b-asr-sft` es un ajuste fino (SFT) del modelo base `unsloth/Qwen3.5-2B`, publicado por el usuario `pankaj0` bajo licencia Apache 2.0. El nombre del repositorio sugiere un ajuste orientado a reconocimiento automatico del habla (ASR), aunque la model card no documenta el dataset, la tarea concreta ni el procedimiento de entrenamiento empleado. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base Qwen3.5-2B acepta entradas multimodales de imagen y texto, aunque el ajuste publicado solo declara soporte de idioma ingles.

El modelo se entreno con Unsloth y la libreria TRL de Hugging Face, segun indica la propia model card, lo que implica un flujo de fine-tuning eficiente en memoria. El repositorio aparece vacio en cuanto a tamano (0.0 GB) y no registra descargas ni likes en el momento de la consulta, por lo que se trata de un experimento personal sin validacion publica. Su relevancia es limitada: sirve como ejemplo de fine-tuning ligero sobre un modelo multimodal de 2B, pero no hay evidencia publicada de calidad, benchmarks ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen3.5-2B; detalles de capas y atencion no disponibles |
| Parametros totales | 2B (segun el nombre del modelo base `Qwen3.5-2B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint `unsloth/Qwen3.5-2B`, que a su vez es una version optimizada para fine-tuning del Qwen3.5-2B. La arquitectura subyacente es la de Qwen3.5-2B, un transformer multimodal capaz de procesar imagen y texto y generar texto, segun el pipeline declarado `image-text-to-text`. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (estandar, lineal o hibrida) ni sobre la ventana de contexto efectiva.

El entrenamiento se realizo con Unsloth y TRL, segun la model card, lo que habitualmente implica tecnicas como LoRA/QLoRA o kernels optimizados para reducir el consumo de memoria. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni hiperparametros. El sufijo `asr-sft` del nombre sugiere un ajuste orientado a transcripcion de audio, pero no hay documentacion que lo confirme ni que describa como se integraria el audio en un modelo declarado como image-text-to-text.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Procesamiento de entradas multimodales de imagen y texto (pipeline `image-text-to-text`).
- Ajuste fino supervisado orientado, segun el nombre, a tareas de ASR; sin documentacion que lo verifique.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no confirmadas; el pipeline declarado no incluye audio.

## Casos de uso

- Prototipado de transcripcion de audio en ingles: si el ajuste `asr-sft` efectivamente entrena al modelo para mapear audio a texto, podria usarse en experimentos de transcripcion de reuniones o notas de voz, siempre que se verifique el pipeline real de entrada.
- Experimentacion academica con fine-tuning ligero: sirve como referencia de un flujo Unsloth + TRL sobre un modelo de 2B, util para reproducir tecnicas de SFT con bajo consumo de VRAM.
- Clasificacion o etiquetado de imagenes con texto asociado: aprovechando el pipeline `image-text-to-text`, podria emplearse en tareas de captioning o respuesta a preguntas sobre imagenes en ingles.
- Generacion de texto conversacional en ingles en entornos con recursos limitados: al tener 2B de parametros, es viable en GPU de consumo para demos y prototipos.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0, puede servir como punto de partida para fine-tunes adicionales en dominios especificos.
- Evaluacion comparativa de modelos pequenos multimodales: util en estudios que comparen checkpoints de 2B en tareas de vision-lenguaje, aunque sin benchmarks publicados la comparacion seria meramente cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4-5 GB para 2B parametros, mas overhead de activaciones y del procesador de vision.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2,5-3 GB.
- VRAM estimada con cuantizacion de 4 bits (si se generan pesos GGUF/AWQ, no publicados): aproximadamente 1,5-2 GB.
- GPU recomendadas para produccion: A100, H100 o L40S para servir con vLLM o TGI; tambien viable en L4 o A10G por el tamano reducido.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pankaj0/qwen3.5-2b-asr-sft | 2B | no disponible | Si (image-text-to-text) | Apache 2.0 | Repo HF sin descargas |
| unsloth/Qwen3.5-2B (base) | 2B | no disponible | Si (image-text-to-text) | Apache 2.0 | Repo HF publico |
| Qwen2.5-VL-3B | 3B | 32K (segun documentacion publica de Qwen2.5-VL) | Si | Apache 2.0 | Repo HF publico |
| SmolVLM-2.2B | 2,2B | no disponible | Si | Apache 2.0 | Repo HF publico |

La comparativa se limita a modelos de tamano y categoria similares; no hay datos de rendimiento del checkpoint ajustado para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No hay documentacion del dataset de entrenamiento ni del procedimiento, por lo que no se puede evaluar la calidad ni la idoneidad del ajuste para ASR.
- El repositorio tiene 0.0 GB y 0 descargas: es posible que los pesos no esten realmente subidos o que el checkpoint este incompleto.
- El campo `language` solo declara ingles; el rendimiento en castellano no esta garantizado.
- El pipeline declarado es `image-text-to-text`, no audio; el sufijo `asr` no se corresponde con un pipeline de audio estandar, lo que genera incertidumbre sobre su uso real.
- Riesgo de alucinacion y sesgos: no evaluados; al ser un fine-tune personal sin benchmarks, se recomienda validacion exhaustiva antes de cualquier uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no documentadas.
- No se dispone de informacion sobre cuantizaciones oficiales, context length ni soporte de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/pankaj0/qwen3.5-2b-asr-sft
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
