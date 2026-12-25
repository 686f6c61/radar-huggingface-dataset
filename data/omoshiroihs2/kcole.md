# Omoshiroihs2/kcole

## Resumen

`Omoshiroihs2/kcole` es un LoRA de tipo DreamBooth para la familia de modelos de difusion Krea 2, entrenado sobre el modelo base `krea/Krea-2-Raw` y pensado para utilizarse en inferencia junto a `krea/Krea-2-Turbo`. Lo publica el usuario Omoshiroihs2 en Hugging Face el 25 de diciembre de 2026 y su proposito es introducir un concepto concreto (una identidad visual activada por el token `kcole, a woman`) en el espacio de prompts de Krea 2, sin necesidad de reentrenar el modelo generativo completo.

El artefacto ocupa 1,0 GB dentro del repositorio y se distribuye como adaptador de pesos para la libreria `diffusers`, con licencia Apache 2.0. No es un modelo autonomo: requiere cargar previamente `Krea-2-Turbo` (o el checkpoint RAW sobre el que fue entrenado) y aplicar los pesos LoRA en tiempo de carga mediante `load_lora_weights`. En el momento de la ficha registra 0 descargas y 0 likes, y no incluye datos de idiomas, parametros del backbone ni resultados de evaluacion.

Su relevancia es limitada pero practica: documenta un flujo de personalizacion reproducible con `diffusers` (carga del pipeline, aplicacion del LoRA, prompts con token disparador y generacion en 8 pasos con `guidance_scale=0.0`), util como plantilla para adaptar Krea 2 a rostros, estilos o productos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (DreamBooth) sobre un modelo de difusion text-to-image de la familia Krea 2; arquitectura del backbone no disponible |
| Parametros totales | No disponible (el adaptador ocupa 1,0 GB en el repositorio; el backbone no se distribuye en este repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible; la model card solo muestra uso en `torch.bfloat16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de adaptador LoRA compatibles con `diffusers` (formato exacto de fichero no especificado; repo de 1,0 GB con imagenes de ejemplo `sample_0.png`, `sample_1.png`, `sample_2.png`) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con la tecnica DreamBooth sobre `krea/Krea-2-Raw`, un modelo de difusion para generacion de imagenes a partir de texto. El LoRA se inyecta en las capas del backbone mediante `pipe.load_lora_weights("Omoshiroihs2/kcole")` sobre un pipeline `Krea2Pipeline` inicializado desde `krea/Krea-2-Turbo`. La model card no especifica rango del adaptador, modulos objetivo, hiperparametros de entrenamiento, numero de imagenes del dataset ni pasos de entrenamiento.

El unico dato de entrenamiento explicito es el token disparador `kcole, a woman`, que activa el concepto aprendido. Las muestras publicadas se generaron sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que indica que el adaptador se valido en el regimen de pocos pasos del modelo Turbo y no sobre el checkpoint RAW. No se documenta ningun metodo de regularizacion, ajuste por RLHF/DPO ni innovacion tecnica adicional.

## Capacidades

- Generacion de imagenes text-to-image con un concepto personalizado activado por el token `kcole, a woman`.
- Personalizacion de identidad o apariencia mediante DreamBooth-LoRA sobre Krea 2.
- Composicion de escenas guiada por prompt: interior sobre mesa de madera, exterior sobre cesped y primer plano con fondo neutro, segun los ejemplos de la model card.
- Inferencia rapida en modo Turbo: 8 pasos con `guidance_scale=0.0`.
- Integracion directa con la libreria `diffusers` mediante `Krea2Pipeline` y `load_lora_weights`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio: es un adaptador exclusivamente de generacion de imagen.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de retratos consistentes de una persona concreta: cargando el LoRA sobre `Krea-2-Turbo` y usando el token `kcole, a woman` en el prompt, se obtienen imagenes de la misma identidad en distintas escenas con 8 pasos de inferencia.
- Creacion de material visual para redes sociales: el adaptador permite producir variantes de una misma figura (interior, exterior, primer plano) sin reentrenar y con un coste de inferencia reducido gracias al regimen Turbo.
- Prototipado de personajes para narrativa o videojuegos: se puede fijar la apariencia de un personaje y generar poses, fondos y encuadres variados modificando solo el prompt.
- Pruebas de concepto de personalizacion en pipelines `diffusers`: el repositorio sirve como ejemplo funcional de carga de LoRA sobre un pipeline Krea 2, replicable para otros conceptos.
- Generacion de imagenes de producto o modelo con identidad fija: el mismo esquema de token disparador se puede trasladar a un objeto o marca concreto si se reentrena el LoRA sobre ese concepto.
- Evaluacion comparativa de adaptadores LoRA: al estar bajo Apache 2.0 y con codigo de uso explicito, es util como referencia para medir cuanto afecta un LoRA DreamBooth a la fidelidad del prompt en Krea 2 Turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imagenes de ejemplo generadas con 8 pasos y `guidance_scale=0.0`; no hay metricas objetivas (FID, CLIP score, similitud de identidad) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del backbone Krea 2, que no se detalla; el adaptador LoRA en si anade una sobrecarga pequena frente al modelo base.
- GPU recomendadas: no disponibles. La model card solo indica ejecucion en CUDA con `torch_dtype=torch.bfloat16`, lo que sugiere GPUs con soporte de bfloat16 (Ampere o posteriores).
- Cabe en GPU de consumo: no disponible; no se especifica el tamano del backbone Krea 2 ni su huella en memoria.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` y `load_lora_weights`, segun el ejemplo oficial de la model card. No se documentan otras rutas (llama.cpp, Ollama, TGI, vLLM).
- Latencia y throughput: no disponibles. El unico dato operativo es que las muestras se generaron en 8 pasos de inferencia sobre Krea 2 Turbo.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de otros LoRA DreamBooth para Krea 2 ni metricas que permitan comparar parametros, contexto o rendimiento.

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omoshiroihs2/kcole | krea/Krea-2-Raw | No disponible | No aplica (text-to-image) | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas LoRA para Krea 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al tratarse de un LoRA DreamBooth sobre una identidad concreta, puede reproducir sesgos de las imagenes de entrenamiento, que no se describen.
- Riesgo de alucinacion visual: no hay evaluacion de fidelidad; el adaptador puede introducir artefactos o mezclar el concepto con atributos del prompt no deseados.
- Limitaciones de contexto o idioma: no disponibles; el token disparador esta en ingles (`kcole, a woman`) y no se documenta comportamiento con prompts en otros idiomas.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero el uso queda condicionado por la licencia del modelo base `krea/Krea-2-Raw` y de `krea/Krea-2-Turbo`, que no se detalla en la informacion disponible.
- Caveat de produccion: el repositorio no incluye ficha tecnica de entrenamiento (dataset, pasos, rango LoRA), registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; debe considerarse un artefacto sin validacion externa.
- El uso requiere descargar el backbone Krea 2 por separado; el repo de 1,0 GB no es autosuficiente.
- No se especifica el formato exacto de los pesos del adaptador ni si existe version compatible con otros runners ademas de `diffusers`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Omoshiroihs2/kcole
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo Turbo usado en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion disponible.
