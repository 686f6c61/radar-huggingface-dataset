# vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX

## Resumen

`vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX` es una conversión al formato ONNX del modelo `adityamangal98/hinglish2english-qwen2.5-1.5b`, un ajuste fino de `Qwen/Qwen2.5-1.5B-Instruct` orientado a la traducción de hinglish (hindi escrito en alfabeto latino, mezclado con inglés) a inglés natural. El autor original del ajuste es Aditya Mangal; el repositorio que nos ocupa, publicado por el usuario vikasghodke, se limita a cambiar el formato de los pesos para que el modelo pueda ejecutarse en el navegador mediante transformers.js y WebGPU.

La relevancia de esta ficha no reside en el modelo lingüístico en sí, sino en el pipeline de despliegue: empaqueta un transformer de 1.500 millones de parámetros en un único fichero ONNX cuantizado a int4 (877 MB) con caché KV en float16, lo que permite inferencia local en el cliente sin servidor. Es un ejemplo representativo de la tendencia a llevar modelos especializados de traducción directamente al navegador para aplicaciones de bajo coste y privacidad alta.

El modelo hereda la arquitectura Qwen2 de la familia Qwen2.5 y la licencia Apache 2.0 del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación figura como 2026-12-10, dato que debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), convertido a ONNX |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card solo menciona `kv_cache_dim` fijo a 128) |
| Tipos de cuantizacion | int4 (q4f16), MatMul cuantizado; caché KV en float16 |
| Idiomas soportados | en, hi (hinglish como entrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`, 877 MB), un solo fichero |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2.5, en su variante Instruct de 1.5B parámetros. Sobre esa base, Aditya Mangal realizó un ajuste fino supervisado para la tarea de reescritura hinglish→inglés. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en el material proporcionado.

La conversión a ONNX se realizó con `onnxruntime_genai.models.builder` usando precisión int4 y ejecución WebGPU, con la opción `op_types_to_quantize=MatMul`. El resultado es un único fichero de 877 MB con la dimensión de caché KV fijada a 128, `head_dim` y `transformers.js_config` (caché KV en float16) añadidos a `config.json`, y la plantilla de chat copiada a `tokenizer_config.json`. La inferencia requiere WebGPU con soporte de `shader-f16`, ya que los embeddings usan `GatherBlockQuantized`.

## Capacidades

- Traducción y reescritura de hinglish (hindi en alfabeto latino mezclado con inglés) a inglés natural.
- Generación de texto condicionada por un system prompt específico que fija el comportamiento de traducción.
- Conversación de un solo turno orientada a la tarea: el modelo está pensado para recibir el hinglish como mensaje de usuario y devolver únicamente el texto en inglés.
- Preservación de nombres, números y horas según las instrucciones del system prompt.
- Ejecución en navegador mediante transformers.js y WebGPU (capacidad de despliegue, no lingüística).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Traducción en el navegador de mensajes de chat hinglish a inglés: el modelo se ejecuta localmente con WebGPU y devuelve la traducción sin enviar el texto a un servidor, lo que resulta adecuado para aplicaciones de mensajería con requisitos de privacidad.
- Normalización de reseñas y comentarios de usuarios: plataformas que reciben contenido en hinglish pueden convertirlo a inglés antes de almacenarlo o analizarlo, con un coste de inferencia nulo en servidor.
- Preprocesado para pipelines de NLP: traducción previa de textos hinglish a inglés para alimentar clasificadores, buscadores o sistemas de moderación que solo operan en inglés.
- Atención al cliente en mercados indios: reescritura de consultas de usuarios a inglés estándar para que agentes o sistemas downstream las procesen, manteniendo nombres y cifras intactos.
- Herramienta de accesibilidad y documentación: conversión de notas o incidencias escritas en hinglish a inglés para equipos distribuidos que no dominan el hindi romanizado.
- Demo educativa de despliegue ONNX en cliente: sirve como referencia técnica para mostrar cómo cuantizar y servir un modelo de 1.5B en el navegador con transformers.js.
- Filtrado y enriquecimiento de datasets: traducción masiva de corpus hinglish a inglés para construir conjuntos de datos bilingües o de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| chrF en 60 líneas del CMU Hinglish DoG test set (vs. inglés humano) | 52.5 |
| Baseline copiando el hinglish sin cambios | 40 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos int4 (877 MB) más la caché KV en float16; el consumo real depende del navegador y del backend WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU y `shader-f16` (por ejemplo, GPUs integradas modernas, Apple Silicon, NVIDIA RTX serie 20 o superior, AMD RDNA2 o superior).
- Cabe en GPU de consumo: sí, al ser un modelo de 1.5B cuantizado a int4; también puede ejecutarse en portátiles con GPU integrada compatible.
- Opciones de despliegue: transformers.js con WebGPU (diseño previsto); el fichero ONNX también puede ejecutarse con ONNX Runtime GenAI en otros entornos, aunque la model card solo documenta el uso en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hinglish2english-qwen2.5-1.5b-ONNX (este) | 1.5B | no disponible | Apache 2.0 | ONNX int4 | Especializado en hinglish→inglés, pensado para navegador |
| adityamangal98/hinglish2english-qwen2.5-1.5b | 1.5B | no disponible | Apache 2.0 | safetensors | Modelo original del ajuste fino, sin conversión ONNX |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible | Apache 2.0 | safetensors | Modelo base generalista; no especializado en hinglish |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para una única tarea (hinglish→inglés); su uso como modelo generalista producirá resultados pobres.
- Riesgo de alucinación y de alterar el contenido: aunque el system prompt pide preservar nombres, números y horas, no hay garantía formal de que lo haga en todos los casos.
- Dependencia del system prompt: el comportamiento correcto requiere usar exactamente el prompt indicado por el autor original; sin él, la calidad de la traducción puede degradarse.
- Limitaciones de idioma: solo cubre inglés e hindi/hinglish; no se documenta soporte para otras lenguas ni variantes del hindi.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir a los autores originales; el repositorio de conversión no añade restricciones adicionales.
- Requisito técnico: necesita WebGPU con `shader-f16`; navegadores o dispositivos sin ese soporte no podrán ejecutarlo.
- Sesgos: no documentados; al derivar de Qwen2.5, puede heredar sesgos del corpus original, pero no hay información específica disponible.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y la fecha de creación indicada (2026) resulta anómala; conviene verificar la integridad de los ficheros antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX
- Modelo base del ajuste: https://huggingface.co/adityamangal98/hinglish2english-qwen2.5-1.5b
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Aplicación que lo usa: https://quietchip.com/hinglish-to-english/
- Documentación de ONNX Runtime GenAI (builder): no disponible en la información proporcionada
- Paper o blog del ajuste fino: no disponible en la información proporcionada
