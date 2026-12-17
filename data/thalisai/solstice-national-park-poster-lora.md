# ThalisAI/solstice-national-park-poster-lora

## Resumen

Solstice National Park Poster LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier caption en una escena de poster de parque nacional de estilo serigrafia vintage: montanas planas por capas, canones, lagos o secuoyas en unos pocos colores terrosos que llenan el tile completo de 32x32, manteniendo el sujeto centrado con su forma y colores originales.

El adaptador se activa anteponiendo la frase `national park poster` al caption. Esta disenado especificamente para los pesos d62-1211 de Solstice 62M (modelo Regular, tambien compatible con las variantes Turbo) y se distribuye en safetensors con rango 16 y 2,5 millones de parametros. Su relevancia radica en que demuestra un flujo de entrenamiento de estilos muy controlado sobre un modelo pequeno (62M), con un dataset sintetico generado por un modelo de imagen (Krea 2) y una receta reproducible documentada paso a paso.

La ficha se basa unicamente en la informacion publicada en la model card y los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; el texto se procesa como caption) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`national-park-poster.safetensors` en fp32 y `national-park-poster.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M (release d62-1211), es un modelo text-to-image de 62 millones de parametros que genera sprites de pixel art de 32x32. El LoRA se entrena con AdamW a tasa 2e-4, batch de 16, 1.500 pasos y espejado (mirroring) activado. La mitad de cada batch corresponde al conjunto previo (prior set): los sprites planos originales sin el trigger, lo que actua como regularizacion para limitar el drift.

Los datos de entrenamiento son sprites del propio modelo base redibujados por un modelo de imagen: cada sprite plano se genero a partir de un caption plano, se amplio y se redibujo con Krea 2 usando el LoRA de pixel art del autor (image-to-image a fuerza 0,9), con un prompt que anadia una de varias opciones de escena de poster de parque nacional de los anos 30 (picos nevados sobre bosque de pinos, canon profundo con paredes de roca roja, lago tranquilo bajo montanas altas, secuoyas gigantes con luz de manana), en pocos colores planos terrosos y sin texto. Despues se releia a 32x32. El LoRA se entreno con el sprite redibujado de cada par bajo el caption plano (incluidas las palabras de color) con el trigger delante. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto. Segun la model card, la save de 750 pasos ya llena el tile con una escena completa a fuerza 1,0 y en la mayoria de sujetos a 0,75 con el menor drift; la de 1.500 pasos anade poco.

## Capacidades

- Generacion de imagenes text-to-image de 32x32 en estilo pixel art con estetica de poster de parque nacional (serigrafia plana por capas).
- Aplicacion de estilo mediante trigger textual: anteponer `national park poster` al caption.
- Control de intensidad del estilo mediante `--lora-strength` (rango recomendado 0,75 a 1,0).
- Preservacion del sujeto: el sujeto del caption permanece centrado, con su tamano y colores originales, delante de la escena de fondo.
- Variacion de fondo segun el sujeto: picos nevados sobre lagos, bosques de pinos y secuoyas, canones de roca roja.
- Compatibilidad con las variantes Regular y Turbo del modelo base (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Sin trigger, el comportamiento queda cerca del modelo base (sprites transparentes).
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni multilingues: es un adaptador de estilo para generacion de imagenes.

## Casos de uso

- Generacion de iconos y tarjetas de escena para videojuegos indie: el LoRA produce tiles opacos de 32x32 con fondo de paisaje completo, utiles como scene cards o iconos con fondo en lugar de sprites recortados.
- Creacion de avatares y retratos pixel art con ambientacion: anteponiendo el trigger a un caption de personaje (por ejemplo, un anciano con barba blanca) se obtiene el personaje centrado sobre un paisaje de parque nacional, adecuado para perfiles o fichas de personaje.
- Ilustraciones para merchandising tematico de parques: la estetica de serigrafia vintage de los anos 30 encaja con posters, postales y camisetas, y el modelo es lo bastante ligero para generar lotes grandes en una GPU consumer.
- Prototipado rapido de fondos para escenas 2D: tiles de 32x32 con montanas, lagos o secuoyas sirven como fondos repetibles o placeholders en prototipos de juegos y aplicaciones.
- Generacion de assets para demos y pruebas de pipelines: al requerir solo 1,0 a 1,4 GB de VRAM con el text encoder Prism 60M, es viable ejecutarlo en CI o en portatiles para validar flujos de generacion con LoRA.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar con otros LoRAs de Solstice 62M para combinar estilos en un flujo visual.
- Experimentacion academica con LoRA y datasets sinteticos: la receta completa (dataset generado por Krea 2, prior set al 50%, 750 frente a 1.500 pasos) sirve como caso de estudio reproducible de entrenamiento de estilo con bajo drift.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder Prism 60M (`--text-encoder prism-60m`); con el text encoder por defecto (gated) el requisito es mayor y no se detalla en la model card.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de VRAM, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, con 1,0 a 1,4 GB de VRAM.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de alternativas comparables en la informacion proporcionada. Como referencia estructural, el propio ecosistema del autor incluye otros LoRAs para el mismo modelo base (listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) y el LoRA de pixel art para Krea 2 usado en la generacion del dataset, pero no hay cifras comparativas publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice National Park Poster LoRA | 2,5M (adaptador) sobre base de 62M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros LoRAs de Solstice 62M | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Krea 2 Pixel Art LoRAs | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos d62-1211 de Solstice 62M; no es compatible con otras versiones del modelo base.
- A fuerza 0,75 algunos tiles quedan parcialmente transparentes; para una escena completa en todos los sujetos hay que usar fuerza 1,0.
- A partir de 0,75 el sprite es un tile opaco completo: no sirve como sprite recortado con fondo transparente.
- En las variantes Turbo el efecto puede ser mas fuerte de lo esperado; conviene reducir la fuerza.
- Sin el trigger `national park poster`, el efecto es minimo y el resultado queda cerca del modelo base.
- El text encoder por defecto esta gated; para evitar la descarga restringida hay que usar Prism 60M.
- Resolucion fija de 32x32: no apta para imagenes de alta resolucion sin postprocesado.
- Dataset de entrenamiento sintetico (redibujado por Krea 2): puede heredar sesgos del modelo de imagen utilizado y de los captions planos de origen.
- Riesgo de alucinacion visual: el fondo se genera de forma estilizada y no representa escenas reales; no debe usarse para contenido factual o cartografico.
- La model card no detalla sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-national-park-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M (text encoder alternativo): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=national-park-poster
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
