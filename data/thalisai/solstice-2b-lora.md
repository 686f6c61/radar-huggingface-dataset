# ThalisAI/solstice-2b-lora

## Resumen

Solstice 2B LoRA es un adaptador LoRA de rango 16 para generacion de sprites pixel art de 32×32 del personaje 2B (NieR: Automata), desarrollado por ThalisAI (thalismind). Se entrena sobre el modelo base Solstice 62M, un text-to-image especializado en pixel art, y permite que el modelo genere el personaje con su pelo bob blanco, venda negra y vestido negro en el atuendo, pose y vista que se describan en el prompt.

El adaptador resuelve un problema concreto: el modelo base sigue instrucciones de ropa y composicion, pero no dibuja al personaje. Con el trigger `2B` y las palabras clave `game proportions` o `film proportions`, el LoRA incorpora la identidad del personaje y controla las proporciones del sprite (cabeza grande y cuerpo corto frente a figura esbelta de unas siete cabezas). Se entrena con 307 sprites sinteticos de 32×32 RGBA generados localmente, sin frames de juego ni imagenes de terceros.

Es relevante por su enfoque de entrenamiento totalmente sintetico y por su integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo text-to-image Solstice 62M (arquitectura del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a "Sources and rights" |
| Formato de pesos | safetensors (`2b.safetensors`, rango 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a todas las capas lineales de atencion y MLP (`all`) del modelo base Solstice 62M. El entrenamiento usa AdamW con learning rate 2e-4, 100 pasos de warmup, batch de 16 y 2.000 pasos, con evaluacion cada 250 pasos.

Los datos consisten en 351 sprites de 32×32 RGBA generados localmente con Krea 2 Turbo text-to-image y el LoRA de pixel art del mismo autor. Cada atuendo se dibujo en ocho direcciones, como retrato de cabeza y hombros y como sprite de cuerpo completo en dos builds (una tal cual y otra pidiendo cabeza grande y cuerpo corto). Se reservaron 44 sprites para validacion, cubriendo todas las direcciones, ambos encuadres y todos los atuendos, dejando 307 sprites de entrenamiento. Cada caption empieza con el nombre del personaje; los de cuerpo completo indican `game proportions` o `film proportions`, y los de retrato no llevan ninguna de las dos. No se anadio ningun trigger global por parte del entrenador. No se usaron frames de juego o pelicula, imagenes online, imagenes privadas ni LoRAs de personajes de terceros.

## Capacidades

- Generacion de sprites pixel art de 32×32 del personaje 2B con identidad consistente (pelo bob blanco, venda negra, vestido negro).
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta de unas siete cabezas).
- Generacion de cuerpo completo y retratos de cabeza y hombros.
- Vistas frontales, tres cuartos, laterales y traseras.
- Generalizacion a atuendos nuevos no vistos en entrenamiento (el ejemplo de la model card pide un impermeable amarillo y botas marrones).
- Acciones y poses variables segun la semilla.
- No es un modelo de texto: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de sprites para videojuegos indie: el LoRA produce sprites de 32×32 listos para usar en un atlas, con vistas en ocho direcciones y dos builds de proporciones, lo que cubre los requisitos tipicos de un personaje jugable en un RPG o un juego de accion 2D.
- Prototipado rapido de personajes: permite iterar sobre atuendos y poses con prompts de texto antes de encargar arte final, gracias a que el LoRA generaliza a ropa no vista en entrenamiento.
- Creacion de retratos para dialogos o interfaces: la model card senala que los retratos son la parte mas solida del adaptador, con el personaje llenando el encuadre y leyendose con claridad.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite cargar `2b.safetensors` dentro de un grafo de generacion, encadenando el modelo base Solstice 62M con el adaptador para producir lotes de sprites.
- Generacion de variantes de atuendo para un mismo personaje: al aprender la cara y el pelo y tomar la ropa del prompt, sirve para crear conjuntos de skins coherentes entre si.
- Experimentacion academica con entrenamiento sintetico: el caso documenta un flujo completo de generacion de dataset sintetico, curacion y entrenamiento de LoRA sin datos de terceros, replicable para otros personajes o estilos.
- Pruebas de control de atributos en modelos de difusion: las palabras clave de proporciones permiten estudiar como un adaptador de bajo rango modifica atributos estructurales de la imagen sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta una metrica interna: en 256 sprites ordinarios de validacion, el LoRA incrementa la perdida del modelo base un 4,6 % cuando el prompt no incluye el nombre del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Solstice 62M y del text encoder (gated), no del LoRA, que es un fichero de rango 16 en fp32.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: script `generate.py` del repositorio base Solstice 62M con el flag `--lora`; nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice 2B LoRA | LoRA text-to-image (pixel art) | no disponible (rango 16) | no disponible | Apache 2.0 (pesos) | Hugging Face, 0 descargas |
| Solstice 62M | Modelo base text-to-image | 62M (segun nombre) | no disponible | no disponible | Hugging Face |
| Krea 2 Pixel Art LoRAs | LoRA text-to-image (pixel art) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva en prompts ajenos al personaje: el LoRA incrementa la perdida del modelo base un 4,6 % en 256 sprites ordinarios de validacion sin el nombre del personaje.
- Dependencia estricta del modelo base: el LoRA solo encaja con los pesos d62-1211 de Solstice 62M.
- El text encoder por defecto del modelo base esta gated, lo que anade un paso de acceso en el despliegue.
- Los prompts sin `2B` que describen el aspecto del personaje (bob blanco, venda, vestido negro) capturan parte de la identidad, lo que puede provocar activaciones no deseadas.
- La direccion y la pose varian segun la semilla, por lo que la reproducibilidad exacta requiere fijar semilla.
- Los derechos sobre el personaje 2B (NieR: Automata) no estan cubiertos por la licencia Apache 2.0 de los pesos; la model card remite a la seccion "Sources and rights".
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de sprites pixel art de 32×32.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-2b-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
