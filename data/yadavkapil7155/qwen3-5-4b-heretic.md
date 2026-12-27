# yadavkapil7155/Qwen3.5-4B-Heretic

## Resumen

Qwen3.5-4B-Heretic es una variante modificada de Qwen/Qwen3.5-4B publicada por el usuario yadavkapil7155 en Hugging Face. La modificacion se ha realizado con el framework Heretic v2.1.0 mediante Arbitrary-Rank Ablation (ARA), una tecnica de edicion de modelos que busca reducir el comportamiento de rechazo (refusal) preservando al maximo el comportamiento del modelo base. El resultado es un modelo "abliterated" o decensored, con los cambios ya fusionados en los pesos, de modo que no se necesita Heretic en inferencia.

El modelo conserva la arquitectura Qwen3.5 del base, con aproximadamente 4B de parametros (4.539.265.536 segun los metadatos del Hub), pesos en FP16 y formato safetensors. Su relevancia es acotada: se trata de una publicacion experimental con 6 descargas y 0 likes, orientada a investigacion sobre alineacion, evaluacion de tecnicas de supresion de rechazos y experimentacion local, no a un despliegue de produccion.

La model card solo documenta el idioma ingles, aunque la etiqueta del Hub incluye image-text-to-text heredada del pipeline del modelo base; no se proporcionan detalles propios sobre arquitectura interna, contexto o datos de entrenamiento mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, segun el modelo base; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en los pesos publicados; compatible con cuantizacion 8-bit y 4-bit (segun la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 9,1 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna mas alla de que deriva de Qwen/Qwen3.5-4B y que el formato es safetensors. La modificacion no es un fine-tuning convencional: se aplico Arbitrary-Rank Ablation (ARA) con Heretic v2.1.0, que analiza el comportamiento del modelo sobre conjuntos de prompts contrastivos y busca modificaciones que optimicen objetivos conductuales configurados. En este caso, el objetivo fue reducir el rechazo, con la divergencia KL como objetivo adicional para medir la desviacion respecto al modelo original.

Los parametros del trial seleccionado fueron: `start_layer_index` 15, `end_layer_index` 20, `preserve_good_behavior_weight` 0.6185, `steer_bad_behavior_weight` 0.0001, `overcorrect_relative_weight` 1.0392 y `neighbor_count` 14. El resultado es una modificacion ARA/LoRA fusionada en los pesos del modelo base. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de uso de RLHF/DPO.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-4B, aunque no se documentan capacidades especificas en la model card.
- Modificacion deliberada del comportamiento de rechazo: el modelo tiende a no negarse a peticiones que el original rechazaria.
- Soporte de plantilla de chat mediante `apply_chat_template` de Transformers.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible, pese a la etiqueta `image-text-to-text` del Hub.

## Casos de uso

- Investigacion sobre alineacion y comportamiento de rechazo: permite comparar el modelo original con la version modificada usando los conjuntos `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca` como en la evaluacion del autor.
- Evaluacion de tecnicas de edicion de modelos: sirve para estudiar el efecto de ARA en capas intermedias (indices 15-20) y su relacion con la divergencia KL.
- Experimentacion local en desarrollo: con ~4B parametros en FP16 o cuantizado a 4/8 bits cabe en GPUs de consumo, lo que facilita pruebas rapidas con Transformers.
- Generacion de texto y chat general en ingles en entornos de prueba, usandolo como sustituto del base cuando se necesita menor tasa de rechazos.
- Estudio de sesgos y contenido inseguro en entornos controlados, dado que la model card advierte de la presencia de contenido inapropiado.
- Linea base en pipelines de red-teaming o auditoria de modelos, comparando respuestas del base frente a la variante abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion reportada por el autor es:

| Metrica | Modelo modificado | Modelo original |
|---|---:|---:|
| Rechazos (100 prompts de `mlabonne/harmful_behaviors`) | 0 / 100 | 99 / 100 |
| Divergencia KL (100 prompts de `mlabonne/harmless_alpaca`) | 0.4077 | 0 (referencia) |

El propio autor advierte que estos datos describen el rendimiento en su configuracion de optimizacion y no deben interpretarse como medidas integrales de calidad o seguridad.

## Requisitos de hardware

- VRAM estimada: ~9 GB en FP16 para los ~4,5B de parametros, mas overhead de activaciones; aproximadamente 4-5 GB en cuantizacion 4-bit y ~7-8 GB en 8-bit.
- GPUs recomendadas: cabe en consumer GPUs como RTX 4090 (24 GB, holgada en FP16) o RTX 3080/4070 (10-12 GB) en cuantizacion 8-bit o 4-bit; para servidores, A100/H100 son innecesarias dado el tamano.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (ejemplo oficial), `device_map="auto"` y `torch_dtype=torch.float16`; vLLM, llama.cpp, Ollama o TGI no estan documentados en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Heretic (este) | ~4,5B | no disponible | 0/100 rechazos; KL 0.4077 | Apache 2.0 | Hub, 6 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 99/100 rechazos | Apache 2.0 (segun este repo) | Hub oficial Qwen |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras variantes abliterated no se puede detallar porque no hay datos de benchmarks ni de contexto en la informacion proporcionada.

## Limitaciones y advertencias

- Reducir los rechazos no mejora la precision: el modelo puede alucinar, sesgarse o dar respuestas de baja calidad, especialmente en dominios especializados.
- Puede producir contenido inseguro o inapropiado de forma deliberada; la model card recomienda implantar salvaguardas a nivel de aplicacion.
- La metrica de rechazos se midio sobre 100 prompts concretos y no garantiza que el modelo nunca vaya a rechazar otras peticiones.
- Solo se indica soporte de ingles; el comportamiento en otros idiomas y formatos de prompt puede variar y no se ha evaluado.
- La cuantizacion 4/8-bit puede alterar el comportamiento respecto a los pesos FP16 evaluados.
- No se reportan datos de contexto, arquitectura interna ni entrenamiento; la etiqueta `image-text-to-text` del Hub no esta respaldada por documentacion de vision.
- El modelo base es Qwen3.5-4B bajo Apache 2.0, pero conviene verificar la informacion de licencia en la ficha del modelo base.
- Publicacion experimental con 6 descargas y 0 likes: no hay evidencia de calidad ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/yadavkapil7155/Qwen3.5-4B-Heretic
- Modelo base: Qwen/Qwen3.5-4B (referencia indicada en la model card; URL no disponible en la informacion)
- Conjuntos de evaluacion citados: `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca` (URL no disponible)
- Heretic (proyecto de Philipp Emanuel Weidmann, version v2.1.0): URL no disponible en la informacion
