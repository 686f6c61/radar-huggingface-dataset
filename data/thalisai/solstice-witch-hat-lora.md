# ThalisAI/solstice-witch-hat-lora

## Resumen

Solstice Witch Hat LoRA es un adaptador de estilo (LoRA) desarrollado por ThalisAI (thalismind) para el modelo generativo de pixel art Solstice 62M. Su funcion es anadir un elemento visual concreto y consistente a cualquier sprite generado: un sombrero de bruja negro, puntiagudo, con cinta morada y hebilla dorada. El adaptador no modifica la identidad del sujeto, sino que lo viste con el sombrero cuando se antepone la etiqueta de activacion `witch hat` al pie de imagen.

El adaptador se publica como safetensors con rango 16 y 2,5 millones de parametros, compatible exclusivamente con los pesos d62-1211 de Solstice 62M. Se distribuye bajo licencia Apache 2.0 y se integra en ComfyUI mediante un nodo LoRA especifico. Su relevancia radica en que demuestra un flujo de personalizacion estilistica muy ligero (2,5 M de parametros) sobre un modelo generativo pequeno de 62 M, entrenado con datos sinteticos generados por un modelo de imagen externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de difusion/generativo de pixel art (Solstice 62M) |
| Parametros totales | 2,5 M (rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible (entrada en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`witch-hat.safetensors` fp32, `witch-hat.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

El adaptador aplica un LoRA de rango 16 sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M (release d62-1211), es un generador de pixel art de 62 millones de parametros que produce sprites de 32x32. El LoRA se entrena con AdamW a 2e-4, batch de 16, 1.500 pasos y mirroring activado.

Los datos de entrenamiento son sprites generados por el propio modelo base, redibujados por un modelo de imagen externo (Krea 2 con un LoRA de pixel art propio) mediante image-to-image a fuerza 0,9, con un prompt que describe el sujeto llevando el sombrero de bruja. Cada par de imagenes (sprite original y sprite redibujado) se usa: el redibujado con la etiqueta `witch hat` al frente del caption, y el original sin la etiqueta como conjunto de conservacion (prior set), que constituye la mitad de cada batch. Un 10 % de los pares se reserva para validacion. La perdida de validacion baja de 0,1447 (modelo base) a 0,1064 en el paso 750 y se estabiliza entre 0,1055 y 0,1058 hasta el paso 1.500; se elige el checkpoint de 750 pasos por conservar mejor los sujetos redondos y mantenerse mas cerca del modelo base sin la etiqueta de activacion (perdida solo un 1,9 % superior en sprites no activados).

## Capacidades

- Generacion de pixel art de 32x32 condicionada por texto en ingles.
- Aplicacion consistente de un sombrero de bruja negro, puntiagudo, con cinta morada y hebilla dorada sobre cualquier sujeto cuando se antepone `witch hat` al caption.
- Conservacion de la forma, pose, props y colores del sujeto original.
- Funciona sobre sujetos muy diversos: personas, animales, objetos (manzana, tetera, bota, espada) e incluso figuras que ya llevan sombrero (el mago lo sustituye).
- Sin la etiqueta de activacion, el comportamiento se mantiene cercano al modelo base.
- Compatible con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas intenso y conviene reducir la fuerza).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, vision ni capacidades multilingues (es un adaptador text-to-image).

## Casos de uso

- Generacion de sprites tematicos de Halloween: anteponiendo `witch hat` a cualquier caption se obtienen sprites de 32x32 con el sombrero de bruja, utiles para packs de assets de videojuegos con tematica de festividad.
- Creacion de variantes de personajes existentes: partiendo de captions de personajes ya definidos, el LoRA anade el sombrero sin alterar pose ni props, lo que permite generar sets coherentes de un mismo personaje en distintos disfraces.
- Prototipado rapido de assets para juegos indie: con un modelo base de 62 M y un LoRA de 2,5 M, el coste computacional es minimo y permite iterar cientos de sprites en una GPU de consumo.
- Produccion de iconos y avatares pixelados: el sombrero se dibuja lo bastante grande para leerse a 32 pixeles, adecuado para avatares de perfil o iconos de interfaz con tematica de brujeria.
- Automatizacion de pipelines de contenido estacional: el LoRA puede cargarse en ComfyUI dentro de un grafo que genere lotes de sprites con la etiqueta activada, para publicar colecciones tematicas de forma reproducible (semillas fijas como 42 y 43).
- Educacion y experimentacion con LoRA: el repositorio incluye `train-config.json` y detalla el recipe completo, lo que lo convierte en un caso de estudio practico para aprender a entrenar adaptadores de estilo con conjuntos de datos sinteticos y conjuntos de conservacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible. Los unicos datos cuantitativos son de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion, modelo base | 0,1447 |
| Perdida de validacion, paso 750 | 0,1064 |
| Perdida de validacion, pasos 1.000-1.500 | 0,1055 - 0,1058 |
| Perdida en sprites no activados (checkpoint 750) | +1,9 % respecto al base |

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de GPU usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`); el codificador por defecto esta restringido (gated) y no se detalla su consumo.
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM es suficiente; no se requieren A100 ni H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) gracias al tamano de 62 M del modelo base y 2,5 M del LoRA.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M y nodo LoRA en ComfyUI (Pixel Art Nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput: no disponibles. La generacion de las imagenes de muestra uso 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base Solstice 62M sin el adaptador:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Witch Hat LoRA | 2,5 M (adaptador sobre 62 M) | no aplica | perdida val. 0,1064 | Apache 2.0 | Hugging Face |
| Solstice 62M (base, sin LoRA) | 62 M | no aplica | perdida val. 0,1447 | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones.
- Los sujetos de cima redondeada pueden fusionarse con el sombrero: la copa de una seta puede convertirse en el ala del sombrero.
- A fuerza 1,25 el sombrero crece y empieza a tapar la parte superior de sujetos pequenos; se recomienda 0,75-1,0 para el aspecto completo.
- En los modelos Turbo el efecto puede ser mas intenso de lo esperado y requiere bajar la fuerza.
- El texto de los prompts debe estar en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion visual: el modelo base ya dibuja sombreros de colores y formas mezcladas cuando aparece la etiqueta sin el LoRA; el adaptador fuerza la apariencia concreta, pero no garantiza fidelidad perfecta en todos los sujetos.
- Las evaluaciones se limitan a las semillas 42 y 43; no hay evaluacion a gran escala.
- El codificador de texto por defecto esta restringido (gated); para evitarlo hay que usar `prism-60m`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del codificador de texto asociados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-witch-hat-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2 usado en la generacion de datos: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodo LoRA para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
