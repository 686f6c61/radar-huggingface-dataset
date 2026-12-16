# ThalisAI/solstice-poison-ivy-lora

## Resumen

Solstice Poison Ivy LoRA es un adaptador LoRA de rango 16 para generacion de imagenes texto-a-imagen, disenado para el modelo base ThalisAI/solstice-62m-pixel-art. Lo desarrolla ThalisAI (thalismind) y su proposito es especializar el modelo base en la generacion de sprites pixel art de 32x32 del personaje Poison Ivy de DC Comics, con su pelo rojo largo y su traje verde oscuro con patron de hojas. El adaptador se entrena sobre 182 sprites sinteticos generados localmente con Krea 2 Turbo y un LoRA de pixel art del propio autor.

El modelo base Solstice 62M es un modelo de difusion texto-a-imagen de 62 millones de parametros orientado a pixel art, lo que sitúa a este LoRA en la categoria de adaptadores ligeros para modelos pequenos. La relevancia practica del adaptador radica en que permite controlar proporciones del personaje mediante palabras clave ("game proportions" o "film proportions"), vistas (frontal, tres cuartos, lateral, trasera) y atuendos concretos, algo poco comun en modelos de este tamano. Se distribuye bajo licencia Apache 2.0 para los pesos, con advertencias sobre los derechos del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Solstice 62M |
| Parametros totales | No disponible (LoRA de rango 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen, no de lenguaje) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo alternativo) |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje Poison Ivy sujetos a la seccion "Sources and rights" |
| Formato de pesos | safetensors (`poison-ivy.safetensors` en fp32, `poison-ivy.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 en fp32 que se acopla exclusivamente a los pesos de la release d62-1211 de Solstice 62M. No modifica la arquitectura del modelo base, sino que anade matrices de bajo rango en las capas del transformer de difusion. El modelo base es un difusion transformer de 62 millones de parametros especializado en sprites pixel art de 32x32, con un text encoder por defecto que esta restringido (gated) y una alternativa abierta, Solstice Prism 60M, que permite ejecutar el pipeline en 1,0 a 1,4 GB de memoria GPU.

El entrenamiento del LoRA se realizo sobre 182 sprites sinteticos de 32x32 en RGBA generados localmente con Krea 2 Turbo texto-a-imagen y un LoRA de pixel art del mismo autor. Los datos de entrenamiento cubren cuatro atuendos (traje de hojas, vestido de noche, blazer y jersey), vistas frontal, tres cuartos, lateral y trasera, y dos configuraciones de proporciones controladas por las palabras clave "game proportions" (cabeza grande, cuerpo corto) y "film proportions" (figura esbelta, cabeza pequena). La model card indica que el LoRA tambien funciona sobre las variantes Turbo del modelo base, donde el efecto puede ser mas fuerte y conviene reducir la fuerza.

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Poison Ivy a partir de prompts en texto.
- Control de proporciones mediante palabras clave: "game proportions" para estilo de sprite de videojuego clasico y "film proportions" para figura esbelta.
- Seleccion de atuendo mediante vocabulario especifico de las captions de entrenamiento: traje de hojas (signature), vestido de noche esmeralda, blazer verde y jersey verde.
- Control de vistas y encuadre: vistas frontal, tres cuartos, lateral y trasera; sprites de cuerpo completo y retratos de cabeza y hombros.
- Direccion y pose variables segun la semilla.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Funcionamiento con el text encoder por defecto (restringido) o con Solstice Prism 60M como alternativa abierta.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agentes, al ser un modelo texto-a-imagen.

## Casos de uso

- Generacion de assets para videojuegos 2D: el LoRA produce sprites de 32x32 con vistas frontal, lateral y trasera y proporciones de juego, listos para integrarse en hojas de sprites de un juego indie retro.
- Creacion de retratos de personaje para dialogos: los retratos de cabeza y hombros se entrenaron sin palabra clave de proporciones y llenan el encuadre con claridad, utiles para cajas de dialogo.
- Prototipado rapido de variantes de vestuario: con las cuatro descripciones de atuendo de la tabla de captions se pueden generar variantes consistentes de un mismo personaje para explorar direccion de arte.
- Produccion de fan art y contenido derivado: el adaptador reproduce el personaje de DC Comics bajo licencia Apache 2.0 en los pesos, con las cautelas de derechos del personaje indicadas por el autor.
- Integracion en pipelines de ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA con el modelo base para generar lotes de sprites por seed y prompt.
- Experimentacion con modelos de difusion pequenos: con 62M de parametros y ejecucion en 1,0 a 1,4 GB de VRAM con Solstice Prism 60M, es adecuado para entornos con recursos limitados o para investigacion sobre adaptadores LoRA en modelos compactos.
- Generacion de conjuntos de datos sinteticos: los sprites generados pueden servir como datos de entrenamiento para clasificadores o para otros adaptadores del mismo ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, etc.) en la informacion disponible. La model card aporta una unica metrica de deriva: en 256 sprites ordinarios de validacion, el LoRA incrementa la loss del modelo base en un 2,50% cuando el prompt no contiene el nombre del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU con el text encoder Solstice Prism 60M; con el text encoder por defecto (restringido) el requisito no esta detallado en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabe en cualquier GPU consumer con al menos 2 GB de memoria (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Cabe en GPU consumer: si, dado el bajo consumo de memoria indicado.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M y nodo LoRA en ComfyUI mediante Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Poison Ivy LoRA | LoRA rango 16 sobre base de 62M | Adaptador LoRA texto-a-imagen | Sprites 32x32 | Apache 2.0 (pesos) | Hugging Face, 0 descargas |
| Solstice 62M (base) | 62M | Difusion texto-a-imagen | Sprites 32x32 | No disponible en la informacion | Hugging Face |
| Solstice Prism 60M | 60M | Text encoder alternativo | No aplica | No disponible en la informacion | Hugging Face |
| Krea 2 Turbo | No disponible | Texto-a-imagen | No disponible | No disponible | Usado para generar los datos de entrenamiento |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva en prompts ajenos al personaje: en 256 sprites ordinarios de validacion, el LoRA incrementa la loss del modelo base en un 2,50% sin el nombre del personaje; la model card muestra ejemplos de deriva leve (capa y ribete dorado en un caballero, pixeles sueltos junto a una manzana).
- A fuerza 0,5 el personaje a menudo conserva pelo verde en lugar de rojo; se recomienda fuerza 1,0.
- El LoRA solo encaja con los pesos de la release d62-1211 del modelo base; no es compatible con otras versiones.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte y requerir reducir la fuerza.
- Los prompts de los ejemplos estan en ingles; no hay informacion sobre soporte multilingue.
- Riesgo de derechos de propiedad intelectual: Poison Ivy es un personaje de DC Comics; la licencia Apache 2.0 cubre los pesos, pero el autor remite a la seccion "Sources and rights" para los derechos del personaje.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No se dispone de informacion sobre sesgos, alucinacion en texto (no aplica) ni limitaciones de contexto al ser un modelo de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-poison-ivy-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos ComfyUI de pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art usado en la generacion de datos: https://huggingface.co/ThalisAI/Kr (enlace truncado en la model card)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
