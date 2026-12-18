# TechnoBaptist/Qwen2.1_quality_lora

## Resumen

`TechnoBaptist/Qwen2.1_quality_lora` es un conjunto de dos adaptadores LoRA (Quality e ID) para el modelo de generacion de imagen Qwen-Image 2.1 y su variante Turbo, desarrollado por el usuario TechnoBaptist. El Quality LoRA (rank 32, 117 MB) mejora la iluminacion natural, la composicion de escenas y la integracion de personas en el entorno en tareas de text-to-image y edicion general; el ID LoRA (rank 16, 59 MB) esta orientado especificamente a intercambio de caras y cabezas.

El repositorio ocupa 0,4 GB y se distribuye en formato safetensors, pensado para cargarse en ComfyUI junto con el modelo base `qwen_image_2.1_turbo_int8_convrot`. No requiere trigger word y la model card documenta ajustes concretos de fuerza (1.0 para Quality, 0.6 para ID), pasos de muestreo, sigmas y prompts recomendados. La licencia es `qwen-research`, restringida a uso no comercial.

Su relevancia radica en que ofrece una mejora ligera y desacoplada sobre un modelo base de imagen, con documentacion empirica de tasas de exito y guias de prompting para edicion y face-swap, algo poco habitual en LoRAs de comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen-Image 2.1 / Qwen-Image 2.1-Turbo |
| Parametros totales | No disponible (adaptadores: rank 32 Quality, rank 16 ID) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los LoRA se aplican sobre el base; la model card usa el base en int8) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (uso no comercial) |
| Formato de pesos | safetensors (`Q2.1_Quality_lora.safetensors`, `Q2.1_id_lora.safetensors`) |

## Arquitectura y entrenamiento

Se trata de dos adaptadores LoRA sobre el modelo de difusion Qwen-Image 2.1. El Quality LoRA tiene rango 32 (117 MB) y el ID LoRA rango 16 (59 MB). Segun la model card, el ID LoRA se entreno con el Quality LoRA cargado a fuerza 1.0, y el autor no lo ha probado de forma aislada.

El entrenamiento se realizo "improved using Qwen" (sin mas detalle sobre dataset, numero de pasos o composicion). La model card indica que la mayoria de los prompts de entrenamiento rondaban las 18 palabras para text-to-image. No se mencionan tecnicas como RLHF, DPO ni decodificacion especulativa. El autor aporta tasas de exito de sus propias pruebas (por ejemplo, 29/30 en eliminacion de objetos con prompts que describen el fondo, frente a 21/30 con prompts cortos; 0/16 al invertir la direccion del swap), pero no se detalla el tamano exacto de la muestra.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con composicion de escenas e iluminacion natural.
- Edicion de imagen guiada por prompt (image-to-image): cambio de ropa, adicion o eliminacion de objetos, reencuadre, ampliacion a 4K con detalle de piel.
- Intercambio de cara y de cabeza (face-swap / head-swap) mediante el ID LoRA combinado con el Quality LoRA.
- Soporte de prompts con referencias `<image1>` y `<image2>` para tareas de dos imagenes.
- Integracion con ComfyUI: workflows JSON incluidos que usan nodos nativos `Text Encode Qwen Image 2.1`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o vision mas alla del pipeline de imagen.

## Casos de uso

- Edicion de retratos para redes sociales: aplicar el Quality LoRA con prompts de una frase para el cambio y otra para lo que se conserva, manteniendo cara, pelo y fondo; util por su bajo coste de inferencia (8 pasos, CFG 1).
- Intercambio de caras en fotografia creativa: cargar Quality a 1.0 e ID a 0.6 con el workflow `Q2.1_edit_and_face_swap.json` para obtener posicion de cabeza e iluminacion coherentes con la foto original.
- Eliminacion de objetos en fotos de producto o inmobiliarias: usar prompts que describan el fondo a reconstruir, donde el autor reporta 29/30 de exito frente a 21/30 con prompts breves.
- Generacion de imagenes de escena con personas: el Quality LoRA mejora la integracion de figuras en el entorno y la luz, adecuado para ilustracion editorial o storyboards.
- Reencuadre y ampliacion de retratos: pasar de plano medio a cuerpo entero o ampliar a ~2 MP con detalle de piel, ajustando el nodo Scale del workflow.
- Prototipado de cambios de vestuario: sustituir la ropa de una persona por la de otra imagen manteniendo identidad y pose, util en previsualizacion de moda.
- Flujos ComfyUI personalizados: al no requerir trigger word y usar nodos nativos, se integra facilmente en pipelines existentes de Qwen-Image 2.1 Turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo aporta tasas de exito cualitativas de sus propias pruebas:

| Prueba | Resultado reportado |
|---|---|
| Eliminacion de objeto con descripcion del fondo | 29/30 |
| Eliminacion de objeto con prompt corto | 21/30 |
| Swap con direccion invertida | 0/16 |
| Fuerza ID 0.6 (recomendada) | Mejor equilibrio segun 6 swaps probados |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base Qwen-Image 2.1 Turbo en int8 y del text encoder Qwen3-VL 8B (`qwen3vl_8b_w4a8`).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el pipeline completo (base int8 + Qwen3-VL 8B) sugiere requisitos altos, pero no se especifica.
- Despliegue: orientado a ComfyUI con nodos nativos `Text Encode Qwen Image 2.1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este pipeline de difusion).
- Latencia y throughput: no disponibles; la configuracion de 8 pasos, euler y CFG 1 con el modelo Turbo sugiere inferencia rapida, pero sin cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de edicion de imagen sobre Qwen-Image 2.1).

## Limitaciones y advertencias

- Licencia `qwen-research`: uso no comercial unicamente. No apta para produccion comercial sin autorizacion.
- El ID LoRA no debe usarse a fuerza 1.0: el autor reporta pelo y piel duros, deriva de tono de piel y, en fotos con dos personas, la cara nueva puede aplicarse a la persona equivocada.
- El ID LoRA no se ha probado de forma aislada; se entreno con Quality a 1.0 y se recomienda cargarlo junto a este.
- La direccion del swap es critica: invertir `<image1>` y `<image2>` fallo en 16 de 16 pruebas.
- Es necesario mencionar "facial expression" en la frase de conservacion para que el ID LoRA reproduzca la expresion; si la persona lleva gafas, hay que nombrarlas para evitar gafas rotas.
- La palabra "4K" en el prompt no controla el tamano de salida: hay que ajustar el nodo Scale del workflow (~2 MP).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no especificados; los prompts de la model card estan en ingles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TechnoBaptist/Qwen2.1_quality_lora
- Modelo base Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- VAE recomendado (texture-fix): https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
