# ThalisAI/solstice-gradients-lora

## Resumen

Solstice Gradients LoRA es un adaptador de bajo rango (rank 8, 1,2 M de parametros) desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagen a texto Solstice 62M en su version 1.0 (d62-1224), un modelo base de 62 millones de parametros especializado en pixel art de 32x32 pixeles. El LoRA ensena al modelo base a dibujar gradientes "escalonados" o bandeados, al estilo de los artistas de pixel art: unas pocas bandas planas extraidas de una paleta limitada, con tramado ordenado o en tablero de ajedrez opcional entre ellas y un contorno limpio de 1 pixel.

El problema que resuelve es muy concreto: el modelo base no generaba degradados de color con bandas discretas ni formas geometricas bien delimitadas con contorno, y este adaptador lo especializa mediante el trigger `banded gradient` seguido de una gramatica de captions que describe tipo de gradiente, forma, colores en orden, direccion o centro, numero de bandas, tramado y contorno. Es relevante para quienes construyen pipelines de generacion de sprites y assets pixelados sin depender de difusion de gran escala, ya que el conjunto (base + LoRA) puede ejecutarse en 1,0 a 1,4 GB de VRAM con el text encoder Prism 60M.

Se trata de una version experimental (d62-1224, 2026-12-27) y de un repositorio sin descargas registradas en el momento de la consulta; el autor advierte que los centros descentrados y los gradientes en rombo aun son debiles. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors (fp32 y bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de generacion de imagen a texto Solstice 62M; el LoRA es de rank 8 |
| Parametros totales | 1,2 M de parametros en el adaptador; el modelo base tiene 62 M |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de texto a imagen; el autor no publica ventana de texto del text encoder) |
| Tipos de cuantizacion | no se documentan cuantizaciones; los pesos se ofrecen en fp32 y bf16 |
| Idiomas soportados | no disponibles (la model card no declara idiomas; los prompts de entrenamiento estan en ingles) |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors (`gradients.safetensors` en fp32 y `gradients.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 8 con 1,2 M de parametros, en el mismo formato que los LoRA propios de la release del modelo base Solstice 62M. Se aplica sobre la release d62-1224 (1.0), modelo "Regular"; el autor indica que tambien funciona sobre los modelos Turbo, donde el efecto puede ser mas intenso y conviene bajar la fuerza del LoRA si se sobrepasa. El modelo base se genera a 32x32 pixeles y `generate.py` anade automaticamente el prefijo `pixel art, 32px, ` a los prompts.

El entrenamiento se realizo a partir de captions con una gramatica posicional estricta: `banded gradient, <tipo> , <colores en orden>, <direccion o centro>, <numero de bandas>, <tramado>, <contorno>`. Las categorias aprendidas incluyen tipos (linear, radial, conic, diamond, square, star de 4 a 8 puntas, starburst de 8 a 12 rayos, spiral, mirrored linear, sunset, two-colour dithered), formas (tile, orb, rounded square, star, heart, diamond, hexagon, shield badge, droplet, crescent, ring, con modificador "small"), direcciones (de arriba abajo, diagonal de abajo-izquierda a arriba-derecha, inclinacion suave, conico en sentido horario, espiral de dos vueltas), posiciones de centro, numero de bandas de tres a ocho, cuatro tipos de tramado/ordering y opciones de contorno (negro, morado oscuro o sin contorno). La version beta para d62-1211 se conserva en el directorio `d62-1211/` y la version previa para l62-1204 en `l62-1204/`. No se documenta el volumen de tokens de entrenamiento ni el proceso de preentrenamiento del modelo base en la informacion disponible. Las imagenes de showcase se generaron con T5Gemma, 30 pasos Heun, guidance 4 y fuerza de LoRA 1,0.

## Capacidades

- Generacion de gradientes bandeados en pixel art de 32x32: lineal, radial, conico, en rombo, cuadrado, estrella, starburst, espiral, lineal espejado, puesta de sol y de dos colores con tramado.
- Control fino de bandas (de tres a ocho), estrechamiento hacia el borde y tramado ordenado fino o suave o en tablero de ajedrez entre bandas.
- Formas delimitadas con contorno de 1 pixel: tile, orbe, cuadrado redondeado, estrella, corazon, rombo, hexagono, insignia tipo escudo, gota, media luna, anillo y variantes pequenas.
- Especificacion de paleta por nombre de color en orden (por ejemplo, de amarillo palido pasando por naranja a rojo oscuro).
- Control de direccion, centro y orientacion de gradientes, incluido numero de vueltas y sentido en espirales y conicos.
- Aplicacion de gradientes bandeados sobre sujetos cotidianos: hoja de espada rojo a amarillo, pocion morado a rosa, setas, etc.
- No declara capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Multilingue no documentado; los prompts de referencia estan en ingles.

## Casos de uso

- Generacion de sprites e iconos para videojuegos 2D: produccion rapida de tiles, orbes de habilidad, gemas, insignias y gotas con degradados bandeados y contorno, ajustando numero de bandas y paleta mediante el prompt para encajar con la paleta del juego.
- Assets de interfaz retro: fondos de boton, insignias de escudo y anillos de seleccion con gradientes conicos o radiales en 32x32, ideales para prototipado de HUD en juegos de pixel art.
- Ilustracion de objetos con acabado degradado: espadas con hoja de rojo a amarillo o pociones de morado a rosa describiendo el gradiente sobre la parte concreta del objeto, util para sets de objetos de inventario.
- Batches de fondos decorativos: tiles de gradiente lineal, puestas de sol con horizonte y starbursts para pantallas de titulo o tarjetas promocionales, explotando la variabilidad de semillas (0-3 por prompt en el showcase).
- Pruebas de concepto en investigacion sobre LoRA: por su reducido tamano (1,2 M de parametros) y su gramatica de captions estricta, sirve como caso de estudio reproducible de como un LoRA impone control composicional sobre un modelo de 62 M.
- Generacion local en equipos modestos: con el text encoder Prism 60M el conjunto cabe en 1,0 a 1,4 GB de GPU, por lo que puede ejecutarse en GPU de consumo o entornos sin conexion para arte procedural en herramientas internas.
- Flujos en ComfyUI: el adaptador se carga con el nodo LoRA de los Pixel Art Nodes del autor, lo que permite encadenarlo a otros LoRA de Solstice 62M dentro de un grafo de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye una nota cualitativa de evaluacion: sobre 12 prompts y 4 semillas (0-3) generados con el modelo Regular, T5Gemma, 30 pasos Heun, guidance 4 y fuerza de LoRA 1,0, el autor selecciono a mano dos imagenes por prompt para el showcase, indicando que los centros descentrados y los gradientes en rombo siguen siendo debiles.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU usando el text encoder Prism 60M (solstice-prism-60m-t5gemma2b) en lugar del text encoder por defecto, que esta restringido (gated).
- GPU recomendadas: no disponibles; por el rango de memoria citado, el modelo cabe en practicamente cualquier GPU con al menos 2 GB de VRAM, incluidas GPU de consumo antiguas o integradas, aunque el autor no nombra modelos concretos.
- Cabe en GPU de consumo: si, segun el rango de 1,0 a 1,4 GB indicado por el autor con Prism 60M.
- Opciones de despliegue: `generate.py` del repositorio base (30 pasos Heun, guidance 4, fuerza de LoRA 1,0 en los ejemplos) y nodo LoRA en Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de texto a imagen de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados ni especificaciones de otros adaptadores o modelos comparables; el propio autor remite al listado de todos los LoRA para Solstice 62M en Hugging Face como unica referencia de familia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comparacion |
|---|---|---|---|---|---|
| Solstice Gradients LoRA (este) | 1,2 M (LoRA) + 62 M base | no disponible | Apache 2.0 | Hugging Face | referencia |
| Otros LoRA para Solstice 62M | no disponible | no disponible | no disponible | Hugging Face (listado enlazado por el autor) | no disponible |

## Limitaciones y advertencias

- Version experimental: el autor indica explicitamente que los centros descentrados y los gradientes en rombo son debiles y que el release es "suficientemente bueno para usar y dar feedback".
- Dependencia fuerte de la gramatica de captions: los prompts deben empezar por el trigger `banded gradient` y seguir el orden tipo, forma, colores, direccion o centro, bandas, tramado y contorno; fuera de ese formato el control se degrada.
- Funciona en modelos Turbo con el efecto potencialmente mas fuerte; conviene reducir la fuerza del LoRA si se sobrepasa.
- El text encoder por defecto del modelo base esta restringido (gated); para evitar esa descarga hay que usar Prism 60M.
- Riesgo de alucinacion en el sentido habitual del termino (el autor no publica un analisis de resultados incorrectos): en este caso el riesgo se traduce en prompts fuera de dominio que pueden producir gradientes no fieles al tipo o al numero de bandas solicitados.
- Idiomas no documentados: los prompts de entrenamiento estan en ingles y no hay evidencia de soporte de prompts en castellano.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero debe respetarse la licencia del modelo base y del text encoder empleado.
- Repositorio de 0.0 GB y 0 descargas en el momento de la consulta; el autor indica que la version beta y la previa viven en subdirectorios (`d62-1211/`, `l62-1204/`).
- La resolucion es fija en 32x32 pixeles; no se documenta soporte de otras resoluciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-gradients-lora
- Modelo base (Solstice 62M pixel art): https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo (Solstice Prism 60M / T5Gemma): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gradients
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
