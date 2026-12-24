# ThalisAI/solstice-witch-hat-lora

## Resumen
Solstice Witch Hat LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI. Su funcion es anadir un elemento visual concreto: al anteponer el disparador `witch hat` a cualquier caption, el sujeto representado aparece con un sombrero de bruja negro, puntiagudo, con cinta morada y hebilla dorada, manteniendo la forma y los colores originales del sujeto.

El adaptador es extremadamente ligero (2,5 millones de parametros, rango 16, en fp32 o bf16) y esta disenado para el checkpoint d62-1211 de Solstice 62M. La relevancia practica radica en que demuestra un flujo de entrenamiento reproducible y de bajo coste para estilos y objetos especificos sobre modelos de difusion o pixel art pequenos, con un conjunto de datos generado sinteticamente a partir de los propios sprites del modelo base redibujados por un modelo de imagen externo.

Se publica bajo licencia Apache 2.0, con pesos en formato safetensors, y se integra en ComfyUI mediante los nodos de pixel art del mismo autor. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks cuantitativos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de pixel art Solstice 62M; rango 16 en todas las capas lineales de atencion, MLP y capas de pixel |
| Parametros totales | 2,5 millones (adaptador LoRA); el modelo base Solstice 62M tiene 62 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors (`witch-hat.safetensors` en fp32 y `witch-hat.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento
El adaptador aplica un LoRA de rango 16 sobre todas las capas lineales de atencion y MLP del modelo base Solstice 62M, ademas de las capas de pixel. El entrenamiento empleo AdamW con tasa de aprendizaje 2e-4, tamano de lote 16, 1.500 pasos y aumento de datos mediante espejado horizontal. La mitad de cada lote corresponde al conjunto "prior": sprites sin disparador, para preservar el comportamiento del modelo base cuando no se activa el LoRA.

Los datos se construyeron a partir de los propios sprites del modelo base, redibujados por el modelo de imagen Krea 2 con el LoRA de pixel art del mismo autor (image-to-image a fuerza 0,9), pidiendo el sujeto con un sombrero de bruja puntiagudo negro con cinta morada y hebilla dorada, y releyendo el resultado a 32x32. Se descartaron algunos redibujados en los que el sombrero ocultaba al sujeto. El LoRA se entreno sobre el sprite redibujado bajo el caption original (con palabras de color) precedido del disparador, usando el sprite plano como referencia prior. Un 10 % de los pares se reservo para validacion. La perdida de validacion bajo de 0,1447 en el modelo base a 0,1064 en el paso 750 y se mantuvo entre 0,1055 y 0,1058 hasta el paso 1.500; se eligio el guardado de 750 pasos por inspeccion visual porque conserva mejor los sujetos redondos y permanece mas cerca del modelo base sin disparador.

## Capacidades
- Generacion de imagenes pixel art (32x32) condicionada por texto, mediante el modelo base Solstice 62M.
- Inyeccion de un estilo o atributo concreto mediante un disparador textual (`witch hat`), aplicable a cualquier sujeto: personas, animales, objetos (manzana, tetera, bota, espada).
- Control de intensidad del efecto mediante el parametro de fuerza del LoRA (0,5 a 1,0; a 1,25 el sombrero crece y puede tapar sujetos pequenos).
- Preservacion de la pose, los accesorios y los colores originales de personas y animales.
- Sustitucion de sombreros preexistentes (por ejemplo, el de un mago) por el sombrero de bruja.
- Comportamiento cercano al modelo base cuando el disparador no aparece en el prompt.
- Compatibilidad con los modelos Turbo de Solstice 62M (efecto potencialmente mas fuerte, requiere bajar la fuerza).
- Integracion con ComfyUI mediante los nodos de pixel art del autor.
- No se documentan capacidades de vision, audio, tool calling ni agentes.

## Casos de uso
- Generacion de sprites tematicos de Halloween: al anteponer `witch hat` a captions existentes se obtienen sprites de personajes y animales con sombrero de bruja, adecuados para juegos 2D de tematica festiva.
- Creacion de catalogo de assets variados: el adaptador aplica el sombrero a objetos cotidianos (manzana, tetera, bota, espada), lo que permite generar rapidamente iconos decorativos coherentes para una interfaz o un inventario de juego.
- Prototipado de mods y skins: sobre el modelo base ya entrenado en pixel art, el LoRA permite anadir una variante visual concreta sin reentrenar el modelo completo, reduciendo el coste a un adaptador de 2,5 millones de parametros.
- Flujos de trabajo en ComfyUI: los nodos de pixel art del autor cargan el LoRA directamente en un pipeline visual, util para artistas que quieran previsualizar variantes de un personaje con y sin sombrero.
- Investigacion sobre tecnicas de adaptacion: el repositorio documenta el conjunto de datos sintetico, la receta de entrenamiento y la seleccion por validacion, por lo que sirve como referencia reproducible para entrenar LoRAs de atributos sobre modelos pequenos.
- Generacion por lotes de sprites para pruebas de juego: con 32x32 de salida y un coste de memoria bajo (1,0 a 1,4 GB de GPU con el codificador de texto alternativo), es viable generar cientos de variantes en una GPU consumer.
- Control de estilo condicional con y sin disparador: el comportamiento prior permite generar sprites normales y variantes con sombrero en el mismo pipeline, manteniendo coherencia visual en un mismo conjunto de assets.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. El unico dato cuantitativo es la perdida de validacion durante el entrenamiento: 0,1447 en el modelo base, 0,1064 en el paso 750 y entre 0,1055 y 0,1058 hasta el paso 1.500; y un incremento del 1,9 % en la perdida sobre sprites de validacion ordinarios sin disparador respecto al modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: 1,0 a 1,4 GB de memoria GPU usando el codificador de texto alternativo `prism-60m` (Solstice Prism 60M); con el codificador de texto por defecto (gated) el requisito no esta especificado.
- GPU recomendadas: no se especifican modelos concretos; el bajo consumo de memoria permite usar GPUs consumer.
- Cabe en GPU consumer: si, segun los 1,0 a 1,4 GB estimados con el codificador alternativo.
- Opciones de despliegue: `generate.py` y `model.py` del repositorio de Solstice 62M; nodos de pixel art para ComfyUI (`comfyui-pixel-art-nodes`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: el LoRA solo encaja con los pesos del checkpoint d62-1211 de Solstice 62M.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Witch Hat LoRA (este adaptador) | 2,5 M (LoRA rango 16) | No disponible | Perdida de validacion 0,1055-0,1064 | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M (modelo base) | 62 M | No disponible | Perdida de validacion 0,1447 | No disponible en esta ficha | Hugging Face |
| Otros LoRA de Solstice 62M | No disponible | No disponible | No disponible | No disponible | Listados en Hugging Face por `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Krea 2 con LoRA de pixel art (usado para generar el dataset) | No disponible | No disponible | No disponible | No disponible | Hugging Face (`ThalisAI/Krea-2-Pixel-Art-LoRAs`) |

No se dispone de datos suficientes para comparar de forma cuantitativa con modelos de generacion de pixel art de otras familias.

## Limitaciones y advertencias
- Riesgo de fusion en sujetos redondos: la copa de una seta puede transformarse en el ala del sombrero en lugar de vestir el sombrero encima.
- A fuerza 1,25 el sombrero crece y puede cubrir la parte superior de sujetos pequenos; se recomienda mantenerse entre 0,75 y 1,0.
- En los modelos Turbo el efecto puede ser mas intenso de lo esperado y requiere reducir la fuerza.
- El LoRA solo es compatible con el checkpoint d62-1211 de Solstice 62M; usarlo sobre otros pesos no dara resultados validos.
- El codificador de texto por defecto del modelo base esta restringido (gated); el README indica que se puede usar `prism-60m` para evitar la descarga restringida.
- Las notas de comportamiento se basan en las semillas 42 y 43; la variabilidad con otras semillas no esta documentada.
- No se dispone de informacion sobre sesgos, rendimiento multilingue ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar si el modelo base Solstice 62M y el codificador de texto alternativo aplican condiciones adicionales.
- El modelo no tiene datos de descargas ni likes en el momento de la consulta, lo que limita la evidencia externa de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-witch-hat-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=witch-hat
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Lista de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia: https://huggingface.co/ThalisAI/solstice-witch-hat-lora/blob/main/LICENSE
