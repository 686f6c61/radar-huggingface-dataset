# nishitaKatepallewar/sob4-v4-long

## Resumen

sob4-v4-long es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, publicado por el usuario nishitaKatepallewar en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar entradas que combinan imagen y texto para generar respuestas textuales. El modelo conserva la licencia Apache 2.0 del modelo base y esta etiquetado como compatible con text-generation-inference y endpoints.

El modelo cuenta con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones), lo que lo situa en la categoria de modelos compactos aptos para despliegue en hardware de consumo. El repositorio ocupa 9,3 GB en formato safetensors y la model card indica que fue entrenado con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un proceso de ajuste fino eficiente en memoria.

La relevancia de este modelo es limitada por el momento: no registra descargas ni likes, la model card es minima y no aporta informacion sobre el dataset de entrenamiento, el proceso de alineacion ni resultados de evaluacion. Para un desarrollador o investigador, esto implica que cualquier uso en produccion requeriria una evaluacion propia previa. El interes principal radica en explorar como un ajuste fino sobre Qwen3.5-4B modifica el comportamiento del modelo base en tareas multimodales y conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones ocultas, mecanismo de atencion, codificador visual), por lo que estos datos deben consultarse en la documentacion oficial de Qwen/Qwen3.5-4B. El ajuste fino se realizo con Unsloth y TRL, herramientas orientadas a entrenamiento eficiente en memoria mediante tecnicas como LoRA o QLoRA, aunque la model card no especifica si se emplearon adaptadores de bajo rango o un ajuste completo.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas introducidas en este ajuste. La etiqueta "long" en el nombre del modelo podria sugerir un entrenamiento orientado a contextos largos, pero no hay confirmacion en la informacion proporcionada. Tampoco se documenta si se preservaron las capacidades multimodales del modelo base tras el ajuste.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-4B.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que permite responder preguntas sobre imagenes.
- Soporte de conversacion multi-turno segun la etiqueta "conversational".
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- Capacidades de tool calling, function calling y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking, vision avanzada o audio: no disponible.

## Casos de uso

- Descripcion de imagenes en ingles: el modelo puede recibir una imagen y generar una descripcion textual, util para prototipos de accesibilidad o catalogacion de contenido visual.
- Respuesta a preguntas sobre documentos escaneados: al combinar entrada visual y textual, permite extraer informacion de capturas o formularios en ingles.
- Asistente conversacional de prototipo: su naturaleza conversacional y tamano compacto lo hacen adecuado para entornos de prueba donde se requiera un chatbot en ingles sin grandes requisitos de infraestructura.
- Investigacion sobre ajuste fino multimodal: sirve como caso de estudio de como Unsloth y TRL modifican el comportamiento de Qwen3.5-4B, permitiendo comparar con el modelo base.
- Generacion de texto asistida en ingles: tareas de redaccion, resumen o reescritura en ingles en entornos con GPU de gama media.
- Evaluacion comparativa de modelos pequenos: util para benchmarks internos de modelos de menos de 5 mil millones de parametros con capacidades multimodales.
- Despliegue en entornos con recursos limitados: al tener aproximadamente 4,66 mil millones de parametros, puede ejecutarse en GPUs de consumo con cuantizacion, aunque no se publican pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos, mas memoria para el codificador visual, cache KV y overhead, lo que situa el requisito practico en torno a 12-16 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 5-6 GB para pesos, con requisito practico de 8-10 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 3-4 GB para pesos, con requisito practico de 6-8 GB.
- GPU recomendadas: A100 o H100 para produccion con alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16; RTX 4070 o superiores para cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM segun la cuantizacion, aunque no se publican pesos GGUF oficiales.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), vLLM (previa conversion), llama.cpp u Ollama solo si se generan pesos GGUF propios.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| sob4-v4-long | 4,66 mil millones | no disponible | apache-2.0 | si (image-text-to-text) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | aproximadamente 4 mil millones | no disponible | apache-2.0 | si | Hugging Face, modelo oficial |
| Qwen2.5-VL-3B | aproximadamente 3 mil millones | no disponible en esta ficha | apache-2.0 | si | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | aproximadamente 3,2 mil millones | 128k | licencia comunitaria Llama | no (solo texto) | Hugging Face, ampliamente usado |

La comparativa se limita a datos estructurales; no hay resultados de benchmarks de sob4-v4-long que permitan comparar rendimiento real con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos, calidad y cobertura.
- Riesgo elevado de alucinacion: no se documenta alineacion mediante RLHF o DPO, y el ajuste fino con Unsloth/TRL no garantiza mitigacion de este comportamiento.
- Idiomas: solo se declara ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto desconocida: no se puede asumir que el sufijo "long" implique una ventana extendida sin confirmacion.
- Sin pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que complica el despliegue en hardware de consumo sin trabajo adicional de conversion.
- Licencia Apache 2.0 permite uso comercial, pero al ser un ajuste fino sin evaluacion publica, el usuario asume todo el riesgo de calidad y seguridad.
- Modelo sin descargas ni validacion comunitaria: no hay evidencia externa de su comportamiento en produccion.
- No se confirma la preservacion de capacidades multimodales ni de tool calling tras el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishitaKatepallewar/sob4-v4-long
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- text-generation-inference: https://github.com/huggingface/text-generation-inference
