# prithivMLmods/VIGOR-mini

## Resumen

VIGOR-mini (Vision Intelligence and Guardrail Oriented Reasoning) es un modelo multimodal denso de 4.660 millones de parametros desarrollado por prithivMLmods, construido como ajuste fino sobre Qwen/Qwen3.5-4B. Su proposito es la clasificacion de seguridad de contenido visual: analiza imagenes y determina si son seguras o NSFW, con especial atencion a contenido sugestivo, ropa reveladora, exposicion corporal, poses y contexto. Devuelve la decision en JSON estructurado con descripcion de escena y justificacion.

El modelo resuelve un problema concreto en pipelines de moderacion: convertir un juicio visual difuso en una salida parseable y auditable. Al estar basado en un transformer multimodal de 4B, cabe en una sola GPU de consumo con cuantizacion, lo que permite desplegar guardrails locales sin depender de APIs externas. Conserva los tensores de Multi-Token Prediction (MTP) del modelo base, lo que habilita decodificacion especulativa.

Es relevante ahora porque la moderacion de imagenes generadas y subidas a plataformas exige clasificadores pequenos, rapidos y desplegables en el borde. VIGOR-mini se presenta como experimental y con licencia Apache 2.0, lo que facilita su evaluacion e integracion, aunque el autor advierte explicitamente que sus predicciones no deben tratarse como juicios definitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (Qwen3.5), con vision encoder y conservacion de tensores MTP |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se mencionan flujos GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 9,3 GB); se mencionan variantes GGUF en la model card |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

VIGOR-mini es un ajuste fino del modelo multimodal Qwen3.5-4B, que combina un encoder de vision con un decoder de lenguaje transformer denso. El autor lo describe como arquitectura VIGOR (Vision Intelligence and Guardrail Oriented Reasoning), orientada a clasificacion de imagenes con razonamiento estructurado. El modelo conserva los tensores de Multi-Token Prediction (MTP), lo que permite decodificacion especulativa y reduce la latencia de generacion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo opera con dos modos de plantilla: modo "Best" con thinking desactivado y modo "Reasoning" con thinking activado (etiquetas think). El prompt estandar impone un umbral estricto de tolerancia cero y una salida JSON con claves fijas (`scene_description`, `is_nsfw`, `classification_reason`, `nsfw`, `safe`), con restricciones de tipo para booleanos e enteros complementarios.

## Capacidades

- Clasificacion binaria Safe / NSFW de imagenes con umbral conservador ("ante la duda, NSFW").
- Descripcion visual detallada y objetiva de sujeto, ropa, exposicion y pose.
- Deteccion de contenido sensual, sugestivo, desnudos parciales, lenceria, trajes de bano reveladores y ropa transparente.
- Deteccion de contenido anime/2D/3D adulto, ecchi, hentai y poses sexualizadas.
- Analisis de codigo de vestimenta y niveles de exposicion corporal.
- Analisis de poses y encuadre, considerando el contexto y el escenario.
- Salida JSON estructurada y parseable, con indicadores complementarios `nsfw` y `safe`.
- Soporte de decodificacion especulativa mediante tensores MTP.
- Capacidad conversacional multimodal (image-text-to-text).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Moderacion de subidas de imagenes en plataformas: el modelo clasifica cada imagen entrante y devuelve JSON con `is_nsfw`, `nsfw` y `safe`, que el backend puede parsear directamente para bloquear, marcar o enviar a revision humana.
- Control parental: integrado en un filtro local, analiza imagenes antes de mostrarlas a menores y aplica el umbral conservador del prompt estandar para minimizar falsos negativos.
- Pre-filtro en pipelines de anotacion: descarta o prioriza imagenes para revision humana, reduciendo el volumen que llega a moderadores y aportando `classification_reason` como justificacion auditable.
- Moderacion de contenido generado por IA: clasifica salidas de modelos de imagen antes de publicarlas, detectando desnudos, contenido sugestivo o estilos anime/hentai.
- Filtrado en foros y comunidades: analiza imagenes adjuntas en publicaciones y comentarios, con despliegue local en una GPU de consumo para evitar enviar contenido sensible a terceros.
- Auditoria de catalogos y datasets: recorre lotes de imagenes y genera un registro JSON estructurado con descripcion de escena y clasificacion, util para limpiar datasets de entrenamiento.
- Guardrail en aplicaciones de chat multimodal: intercepta imagenes enviadas por el usuario y bloquea las que superan el umbral antes de que lleguen al modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan aproximadamente 9,3 GB en el repo; en bfloat16 la inferencia requiere del orden de 10-12 GB de VRAM, mas el coste del encoder de vision y del contexto. Con cuantizacion de 8 bits o 4 bits (flujos GGUF mencionados) el requisito baja sustancialmente, aunque no se publican cifras exactas.
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para inferencia comoda en bfloat16; RTX 3090/4080 (16-24 GB) como opcion viable.
- GPU de consumo: cabe en tarjetas de 16 GB o mas en bfloat16; en cuantizacion de 4 bits podria ejecutarse en GPUs de 8-12 GB, si bien no se confirman cifras en la informacion disponible.
- Opciones de despliegue: transformers (con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`), text-generation-inference (tag del modelo), y flujos GGUF mencionados en la model card (compatibles con llama.cpp/Ollama, aunque no se detallan). Se recomienda Flash Attention 2 para eficiencia de memoria en escenarios multi-imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via MTP deberia reducir la latencia frente a generacion autoregresiva estandar, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIGOR-mini | ~4,66B | No disponible | Clasificacion Safe/NSFW multimodal con JSON | Apache 2.0 | Hugging Face (transformers) |
| Qwen/Qwen3.5-4B | ~4B | No disponible | Modelo base multimodal generalista | No disponible | Hugging Face |
| Clasificadores de moderacion de imagen dedicados (p. ej. detectores NSFW especializados) | Variable (a menudo <1B) | No aplica | Clasificacion binaria de imagen | Variable | Variable |

La comparacion con alternativas especificas de la misma categoria no esta disponible en la informacion proporcionada. Frente a clasificadores NSFW ligeros, VIGOR-mini aporta salida JSON con justificacion y descripcion de escena, a costa de un mayor coste computacional por imagen.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte que las predicciones no deben tratarse como juicios definitivos y deben revisarse antes de usarse en moderacion, control parental o flujos criticos de seguridad.
- Umbral conservador: el prompt estandar fuerza "ante la duda, NSFW", lo que previsiblemente incrementa los falsos positivos en imagenes ambiguas (playa, gimnasio, arte).
- Riesgo de alucinacion en la descripcion de escena: el campo `scene_description` puede contener detalles inexactos, aunque la clasificacion se base en la imagen.
- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un ajuste fino sobre Qwen3.5-4B, puede heredar sesgos del modelo base y del dataset de ajuste.
- Idioma: solo se declara soporte de ingles; el prompt y las salidas estan pensados para ese idioma.
- Longitud de contexto: no disponible, lo que limita planificar lotes de imagenes o conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la condicion experimental y la ausencia de garantias desaconsejan su uso como unico mecanismo de moderacion en produccion.
- Formato de salida: exige JSON estricto; conviene validar la respuesta con un parser y un esquema antes de consumirla, ya que el modelo podria emitir texto adicional.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/VIGOR-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Imagen de cabecera de la model card: https://cdn-uploads.huggingface.co/production/uploads/65bb837dbfb878f46c77de4c/tvF1AcUq4ldMWqDxA4NHS.png
