# SC117/Gemma-4-12B-it-heretic

## Resumen

Gemma-4-12B-it-heretic es una variante sin censura de Gemma 4 12B instruct, publicada por el usuario SC117 en Hugging Face. El modelo parte de `google/gemma-4-12B-it` y se ha procesado con la tecnica Heretic de abliteracion ARA+LoRA, que elimina los mecanismos de rechazo del modelo base sin reentrenar desde cero. Conserva las capacidades multimodales del original: vision y audio, con una arquitectura descrita como encoder-free.

El modelo tiene 11.95 mil millones de parametros, 48 capas, un vocabulario de 262 mil tokens y una ventana de contexto de 256 mil tokens. Se distribuye en formato safetensors y licencia Apache 2.0, y esta orientado a desarrolladores que necesitan un modelo multimodal de tamano medio sin las restricciones de contenido del modelo original.

La publicacion actual es una "recipe-only release": para ahorrar almacenamiento, los pesos se han sustituido por una receta de delta de bajo rango (`recipe/` y `apply_recipe.py`) que reconstruye el modelo a partir del padre fijado, con una fidelidad declarada de +-1 ULP en BF16 respecto a la version original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal encoder-free (Gemma 4) |
| Parametros totales | 11.95B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en F16/F32 safetensors) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; en la version actual, receta de delta de bajo rango + script `apply_recipe.py` |
| Capas | 48 |
| Vocabulario | 262K tokens |
| Modalidades | texto, vision, audio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B instruct de Google: un transformer multimodal de 48 capas con 11.95B de parametros, disenado sin encoder independiente ("encoder-free") para procesar vision y audio junto con texto. La ventana de contexto es de 256K tokens y el vocabulario de 262K tokens.

Sobre esa base se aplica la tecnica Heretic de abliteracion mediante ARA+LoRA, un metodo de ajuste de bajo rango que elimina direcciones de activacion responsables de los comportamientos de rechazo, en lugar de borrar las capas de seguridad completas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. El proceso de abliteracion se documenta en el repositorio publico de Heretic (github.com/p-e-w/heretic).

## Capacidades

- Generacion de texto general y conversacion multi-turno con contexto de hasta 256K tokens.
- Comprension de imagenes (vision) al ser un modelo multimodal.
- Procesamiento de audio en el modelo base.
- Razonamiento y respuesta a instrucciones propias de un modelo instruct.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Comportamiento sin censura: no aplica los filtros de rechazo tipicos del modelo original, lo que permite generar contenido que Gemma 4 rechazaria por politica.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion libre de texto creativo y ficcion: el modelo no aplica los rechazos del Gemma 4 original, lo que lo hace util para guiones, dialogo de personajes o contenido editorial en generos donde el modelo base bloquea tema o tono. Se usaria con `apply_recipe.py` para reconstruir los pesos y luego con la API de Transformers.
- Analisis de imagenes sin limitaciones de contenido: modelos de vision para describir, etiquetar o clasificar material sensible en entornos de investigacion (por ejemplo, moderacion de contenido, analisis forense o documentacion medica no filtrada) donde las politicas del modelo base impiden el procesamiento.
- Procesamiento de audio (transcripcion, descripcion de clips) con contexto largo: los 256K tokens permiten mantener conversaciones o transcripciones extensas con contexto visual/audio asociado.
- Investigacion sobre seguridad en IA: al ser una version abliterada con una receta reproducible, sirve para estudiar el efecto de la abliteracion sobre capacidades y seguridad, comparando directamente contra `google/gemma-4-12B-it`.
- Aplicaciones multilingues en ingles y chino: generacion y analisis en ambos idiomas con el apoyo de vision, por ejemplo sistemas de atencion al cliente o documentales en entornos donde el contenido debe fluir sin rechazos.
- Despliegue en entornos con restricciones de almacenamiento: gracias a la receta de delta, se puede reconstruir el modelo localmente en lugar de descargar 23 GB comprimidos, util en pipelines de integracion continua o en clústeres con cuota de disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16/F16, ~24 GB solo de pesos (11.95B x 2 bytes); con overhead de activaciones y KV cache para 256K tokens, el modelo completo es inviable en una GPU de consumo a contexto largo.
- En cuantizacion no disponible en la informacion; al no haber pesos GGUF publicados, la cuantizacion requiere convertir los safetensors con herramientas externas (llama.cpp, bitsandbytes, etc.).
- GPU recomendadas: para F16 full precision, A100 80 GB, H100 80 GB o dos GPUs de 48 GB; para contexto moderado, una RTX 4090 de 24 GB queda al limite y puede requerir cuantizacion.
- Cabe en GPU de consumo: solo con cuantizacion a 8 bits o 4 bits, en GPUs de 24 GB o superiores como RTX 3090, 4090 o RTX 5090 (estimacion; no confirmada por el autor).
- Opciones de despliegue: Transformers directamente (formato safetensors, tras ejecutar `apply_recipe.py`); vLLM, TGI y llama.cpp no tienen confirmado soporte explicito en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-heretic (este) | 11.95B | 256K | Apache 2.0 | vision + audio | Receta de delta + safetensors |
| google/gemma-4-12B-it (base) | 11.95B | 256K | Apache 2.0 | vision + audio | Safetensors completos |
| Gemma 4 12B instruct sin abliterar | 11.95B | 256K | Apache 2.0 | vision + audio | Safetensors completos |
| Otras variantes abliteradas de Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una version abliterada: la eliminacion de mecanismos de rechazo puede degradar ligeramente capacidades de razonamiento o seguimiento de instrucciones; no hay benchmarks que lo cuantifiquen.
- Riesgo elevado de generar contenido danino o inapropiado sin filtros; no se recomienda su uso directo en produccion orientada al usuario final.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La publicacion actual no contiene los pesos completos, sino una receta de delta que requiere `google/gemma-4-12B-it` como base fijada y ejecutar `apply_recipe.py`; la reproducibilidad se declara dentro de +-1 ULP en BF16, pero los hashes de fichero difieren del original.
- El proceso de reconstruccion anade una dependencia de la disponibilidad del modelo base y de la version concreta fijada.
- Se debe verificar que la licencia Apache 2.0 del repositorio heretic no entra en conflicto con la licencia del modelo base en el uso previsto.
- La model card original contiene codigo HTML y promocion visual que puede no reflejar el estado real del paquete (pesos sustituidos por receta).
- Descargas y likes muy bajos (146 descargas, 3 likes a la fecha de creacion de la ficha): ecosistema de validacion minimo.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Gemma-4-12B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Script de reconstruccion: `apply_recipe.py` y directorio `recipe/` dentro del repositorio de Hugging Face
- Informe de verificacion: `recipe/verify-report.json` dentro del repositorio de Hugging Face
