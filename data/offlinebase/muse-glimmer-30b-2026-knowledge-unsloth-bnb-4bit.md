# OfflineBase/Muse-Glimmer-30B-2026-Knowledge-unsloth-bnb-4bit

## Resumen

Muse-Glimmer-30B-2026-Knowledge-unsloth-bnb-4bit es una copia cuantizada en 4 bits con bitsandbytes (NF4 con doble cuantizacion) del modelo multimodal Muse-Glimmer-30B-2026-Knowledge, desarrollado por OfflineBase durante el hackathon Meta Global AI Developer Hackathon (entrenado entre el 30 de octubre y el 1 de noviembre de 2026). El modelo base es un modelo de imagen-a-texto de 29.776 millones de parametros construido sobre la arquitectura Muse Glimmer, al que se le ha aplicado una actualizacion de conocimiento con fecha de corte en octubre de 2026 mediante un LoRA de rango 64 fusionado en los pesos BF16.

El proposito principal de este repositorio concreto no es la inferencia, sino el ajuste fino con QLoRA: es un reemplazo directo (drop-in) de `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit`, con la misma arquitectura (`MuseGlimmerForConditionalGeneration`), los mismos 3.516 nombres de tensores distribuidos en 5 shards y la misma configuracion de cuantizacion. La model card indica explicitamente que para ejecutar el modelo debe usarse el repositorio principal o el repositorio GGUF.

Su relevancia radica en que combina un modelo multimodal de 30B con conocimiento actualizado a 2026 y lo empaqueta en un formato de 4 bits listo para entrenamiento en hardware mas modesto, manteniendo en bfloat16 los modulos criticos (embeddings, `lm_head`, vision tower, adaptador y proyeccion de vision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer (MuseGlimmerForConditionalGeneration), multimodal imagen-texto |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion, computo bfloat16, almacenamiento uint8; existen versiones 2-bit y 1-bit del modelo base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-muse-model-license (licencia compuesta, ver MUSE_MODEL_LICENSE.md) |
| Formato de pesos | safetensors (5 shards, ~22,2 GB en el repo) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo imagen-a-texto con un `vision_tower`, un `vision_adapter` y una `vision_projection` que conectan la entrada visual con el modelo de lenguaje. La actualizacion de conocimiento se realizo mediante un LoRA de rango 64 entrenado sobre el modelo base Muse Glimmer 30B y posteriormente fusionado en los pesos BF16, dando lugar al modelo `Muse-Glimmer-30B-2026-Knowledge`. Sobre esos pesos fusionados se aplico la cuantizacion con `BitsAndBytesConfig` (NF4, doble cuantizacion) y se guardaron con `save_pretrained` en safetensors.

Los modulos que se mantienen en bfloat16 segun `llm_int8_skip_modules` son `model.language_model.embed_tokens`, `lm_head`, `model.vision_tower`, `model.vision_adapter` y `model.vision_projection`. El tokenizer, el processor, la plantilla de chat y la configuracion de generacion son los originales de Meta, sin modificar. La configuracion de generacion muestrea por defecto (temperatura 1.0, top_p 0.95, top_k 64), a diferencia de la copia de Unsloth que fija `do_sample=false`. El dataset de entrenamiento de la actualizacion de conocimiento es `OfflineBase/Muse-Glimmer-30B-2026-Knowledge-Data`. El proceso completo de entrenamiento, datos y cuantizacion esta documentado en `docs/KNOWLEDGE_RUN_LOG.md` del repositorio GitHub del proyecto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Conocimiento actualizado hasta octubre de 2026 sobre eventos, productos y publicaciones posteriores al corte del modelo base.
- Capacidad de reconocer que no puede conocer eventos posteriores a su fecha de corte (67,1% de acierto en las 70 preguntas sobre eventos posteriores al 29 de octubre de 2026).
- Capacidad parcial de corregir premisas falsas (44,7% en el conjunto de 190 preguntas).
- Soporte de razonamiento configurable (la model card menciona ejecuciones con "reasoning off"), aunque no se detalla el mecanismo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Ajuste fino QLoRA sobre los pesos cuantizados en 4 bits.

## Casos de uso

- Ajuste fino QLoRA sobre conocimiento de 2026: el repositorio esta disenado especificamente para entrenar encima de la actualizacion de conocimiento, con los modulos de vision y embeddings en bfloat16 para preservar su calidad durante el entrenamiento.
- Sustitucion directa en pipelines existentes de Unsloth: al compartir arquitectura, nombres de tensores, shards, dtypes y configuracion de cuantizacion con `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit`, puede reemplazar a ese modelo sin cambios en el codigo de carga.
- Investigacion sobre actualizacion de conocimiento en modelos multimodales: permite estudiar como un LoRA fusionado afecta al comportamiento factual y a la tendencia a alucinar, comparando con el modelo base.
- Evaluacion de calibracion y abstención: util para medir la capacidad del modelo de decir "no lo se" ante preguntas fuera de su fecha de corte, un problema relevante en produccion.
- Experimentacion con cuantizacion de 4 bits en modelos de 30B multimodales: el repo documenta el proceso exacto de cuantizacion, lo que facilita reproducir o variar la configuracion.
- Desarrollo de asistentes con conocimiento temporal acotado: en escenarios donde se necesita un asistente consciente de su fecha de corte (por ejemplo, para no afirmar hechos posteriores a octubre de 2026), el modelo muestra una mejora sustancial frente al base.
- Prototipado en hardware de gama alta de consumo: al ocupar ~22,2 GB en 4 bits, puede cargarse en GPUs con 24 GB de VRAM para tareas de entrenamiento o evaluacion, aunque para inferencia se recomienda el repo GGUF.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los pesos BF16 fusionados del modelo `Muse-Glimmer-30B-2026-Knowledge` y, para el modelo base, a su archivo GGUF Q4_K_M, no a esta copia bnb-4bit. La comprobacion propia de esta copia es el "Sanity check": 40 de 40 hechos antiguos correctos y las mismas 7 de las primeras 40 preguntas reservadas de 2026 que el GGUF Q4_K_M.

| Test | Este modelo (BF16) | Muse Glimmer 30B base |
|---|---|---|
| Eventos destacados de 2026 (246 preguntas) | 69,1% | 26,0% |
| Preguntas reformuladas sobre pasajes de 2026 vistos en entrenamiento (2.500) | 29,0% | 18,4% |
| Dice que no puede saberlo o corrige una premisa falsa (190) | 44,7% | 26,3% |
| De esas, eventos posteriores al 29 de octubre de 2026 (70) | 67,1% | 24,3% |

Notas metodologicas de la model card: un autor selecciono y califico las 246 preguntas de eventos destacados, y muchas respuestas de noticias mundiales tambien aparecen en las paginas de Wikipedia con las que se entreno. Las 190 preguntas se reservaron y calificaron a ciegas. El modelo sigue inventando respuestas con frecuencia: en las 190 preguntas, invento una respuesta el 55,3% de las veces (el base, el 70,0%). Ante premisas falsas no mejora al base: las acepta el 80% de las veces.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 22,2 GB en safetensors en 4 bits; se necesita al menos una GPU con 24 GB de VRAM para cargarlo completo, mas memoria adicional para el contexto y las activaciones.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, una RTX 4090 (24 GB) seria el minimo para cargar los pesos; A100 o H100 serian adecuadas para entrenamiento o inferencia con contexto largo.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas de VRAM (por ejemplo, RTX 4090), aunque con margen ajustado.
- Opciones de despliegue: la model card indica que para ejecutar el modelo se use el repositorio principal o el repositorio GGUF, no esta copia bnb-4bit. Para entrenamiento QLoRA se usa con transformers y bitsandbytes. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-2026-Knowledge-unsloth-bnb-4bit (este) | ~29,8B | no disponible | safetensors 4-bit (bnb) | apache-2.0-and-muse-model-license | Orientado a QLoRA; conocimiento hasta oct. 2026 |
| OfflineBase/Muse-Glimmer-30B-2026-Knowledge | ~29,8B | no disponible | BF16 (principal) y GGUF | apache-2.0-and-muse-model-license | Modelo base con conocimiento actualizado; recomendado para inferencia |
| unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit | ~29,8B | no disponible | safetensors 4-bit (bnb) | no disponible | Mismo formato y arquitectura; `do_sample=false` por defecto; sin actualizacion de conocimiento de 2026 |
| Muse Glimmer 30B (base original) | ~29,8B | no disponible | BF16 y GGUF Q4_K_M | no disponible | Corte de conocimiento anterior; 26,0% en eventos de 2026 |

## Limitaciones y advertencias

- Alucinacion frecuente: en las 190 preguntas reservadas, el modelo invento una respuesta el 55,3% de las veces, aunque mejora al base (70,0%).
- Premisas falsas: ante premisas incorrectas, las acepta el 80% de las veces, sin mejora respecto al base.
- Sesgo de evaluacion: las 246 preguntas de eventos destacados fueron seleccionadas y calificadas por un solo autor, y muchas respuestas aparecen en las paginas de Wikipedia usadas en entrenamiento, lo que puede inflar los resultados.
- Fecha de corte limitada: el conocimiento llega hasta octubre de 2026; para eventos posteriores el modelo deberia abstenerse, pero solo lo hace correctamente en el 67,1% de los casos evaluados.
- Idiomas soportados: no se especifican, lo que impide garantizar un rendimiento multilingue.
- Licencia compuesta: combina apache-2.0 con la Muse Model License; es necesario revisar `MUSE_MODEL_LICENSE.md` antes de cualquier uso comercial.
- No apto para inferencia directa segun el autor: la model card recomienda usar el repositorio principal o el GGUF para ejecutar el modelo; esta copia esta pensada para entrenamiento.
- Configuracion de generacion con muestreo por defecto (temperatura 1.0, top_p 0.95, top_k 64); para salidas deterministas hay que pasar `do_sample=False`.
- Diferencias minimas en metadatos de cuantizacion: 202 entradas pequenas de estado de cuantizacion difieren en 1 a 3 bytes respecto a la copia de Unsloth por el formato de sus numeros.
- Popularidad muy baja: 43 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-unsloth-bnb-4bit
- Modelo base: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge
- Dataset de conocimiento: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-Data
- Modelo Unsloth de referencia: https://huggingface.co/unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit
- Codigo del proyecto: https://github.com/Offline-Base/muse-muse
- Registro de entrenamiento y cuantizacion: https://github.com/Offline-Base/muse-muse/blob/main/docs/KNOWLEDGE_RUN_LOG.md
- Documentacion de dispositivos: https://github.com/Offline-Base/muse-muse/blob/main/docs/GLIMMER_DEVICES.md
- Licencia del modelo: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-unsloth-bnb-4bit/blob/main/MUSE_MODEL_LICENSE.md
- Limitaciones del modelo base: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge#limitations-and-known-dangers
- Ejemplos antes y despues: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge#examples-before-and-after
