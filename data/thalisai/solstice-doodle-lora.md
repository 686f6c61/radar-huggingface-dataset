# ThalisAI/solstice-doodle-lora

## Resumen

Solstice Doodle LoRA es un adaptador LoRA de rango 16 (2,5 millones de parametros en fp32) publicado por ThalisAI para el modelo base Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en pixel art de 32x32. El adaptador resuelve un problema concreto de flujo de trabajo: convertir dibujos rapidos hechos a mano (boligrafo, rotulador, cera) o recortes toscos en sprites limpios y listos para videojuego, manteniendo la forma, la pose y los colores principales del boceto original.

La pieza clave es que no requiere palabra de activacion: el LoRA opera sobre la imagen de entrada mediante el pipeline image-to-image de `generate.py`, y el prompt textual solo describe el sujeto. Se distribuye como un unico fichero `doodle.safetensors` compatible con ComfyUI a traves del nodo LoRA del paquete Pixel Art Nodes, bajo licencia Apache 2.0. Es relevante ahora porque demuestra un caso de uso muy practico de adaptacion ligera sobre modelos pequenos de difusion: con solo 690 pares de entrenamiento se consigue reducir la perdida de validacion de 1,741 a 0,840 en los puntos de inicio de image-to-image.

El adaptador esta atado exclusivamente a los pesos de la release d62-1211 del modelo Regular (teacher) de Solstice 62M y no funciona con otras variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre un modelo de difusion de 62M de parametros; rango 16, alpha 16, aplicado a todas las capas lineales de atencion y MLP mas las capas de pixel (`all+pix`) |
| Parametros totales | 2,5 millones (adaptador LoRA); el modelo base tiene 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion de imagen) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en fp32 |
| Idiomas soportados | no disponible (modelo de imagen; los prompts se ejemplifican en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`doodle.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre Solstice 62M, un modelo de difusion entrenado para generar sprites de pixel art de 32x32 pixeles. El LoRA tiene rango 16 y alpha 16, y se aplica a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas especificas de pixel (`all+pix`). El fichero resultante pesa 2,5 millones de parametros en precision fp32 y sigue el mismo formato que los LoRA propios de la release del modelo base.

El entrenamiento uso 690 pares de dibujo y sprite de 32x32, con 40 pares reservados para validacion. Los dibujos se generaron por dos vias: dibujos con rotulador, cera y boligrafo producidos con Krea 2, y dibujos sinteticos (manchas planas y trazos de boligrafo) derivados de sprites ordinarios. Los sprites objetivo se obtuvieron redibujando cada dibujo con Krea 2 y el LoRA de pixel art del autor, en image-to-image con fuerza 0,75 para dibujos coloreados y 0,85 para lineas sin colorear. Las captions describen el sujeto y los colores.

La receta empleo AdamW con tasa 2e-4, 100 pasos de calentamiento, batch 16 y 1.500 pasos (se selecciono el punto de menor perdida de validacion; una ejecucion de 2.000 pasos se estanco). La mitad de las filas ensenan el dibujo como punto de partida de image-to-image (una mezcla ruidosa de dibujo y ruido con `t` entre 0,3 y 0,9 se desruidiza hasta el sprite) y la otra mitad como referencia de autocondicionamiento. Se aplico preservacion de priors en la mitad de cada batch (400 sprites ordinarios generados por el modelo base a partir de sus propios prompts) y aumento por espejo horizontal con intercambio de izquierda y derecha en la caption. La perdida de validacion en los 40 pares reservados fue de 1,741 para el modelo base y 0,840 con el LoRA.

## Capacidades

- Conversion image-to-image de dibujos a mano (boligrafo, rotulador, cera) a sprites limpios de 32x32 pixeles.
- Conversion de recortes toscos de imagenes a sprites, siempre que la imagen de entrada tenga fondo transparente.
- Preservacion de forma, pose y colores principales del dibujo original.
- Limpieza de trazos: contornos temblorosos, rellenos granulosos de cera y lineas sin colorear salen como sprites coloreados y limpios.
- Coloreado de line art sin color mediante fuerza 0,85 y referencia de imagen hasta `t` 0,2, dejando que el prompt aporte los colores.
- Control del grado de fidelidad al dibujo mediante el parametro de fuerza (0,7 por defecto; valores mas bajos conservan mas boceto, valores mas altos redibujan mas).
- Sin palabra de activacion: el adaptador actua sobre la imagen de entrada y el prompt solo nombra el sujeto y los colores.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, que incluye un flujo de ejemplo "doodle to sprite".
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto mas alla de la caption del prompt.

## Casos de uso

- Prototipado rapido de sprites para videojuegos: un disenador dibuja un boceto a mano alzada en papel o tableta, lo recorta con fondo transparente y obtiene en segundos un sprite de 32x32 listo para integrar en un atlas. La fuerza 0,7 y el LoRA a 0,6 conservan la pose y los colores del boceto, lo que acelera la iteracion de diseno.
- Generacion de assets para juegos indie con presupuesto minimo: el modelo base de 62M y el LoRA de 2,5M caben en GPUs de consumo, de modo que un estudio pequeno puede producir sprites de forma local sin depender de servicios en la nube.
- Ilustracion de fichas de personajes y objetos: a partir de un dibujo de un "cofre de madera" o una "seta roja con manchas blancas", el prompt aporta los colores y detalles que el dibujo no especifica, generando variantes consistentes para catalogos o menus.
- Coloreado de line art: bocetos a boligrafo sin relleno se convierten en sprites coloreados usando fuerza 0,85 con `--reference-image` y `--reference-until 0.2`, donde el dibujo guia la forma hasta `t` 0,2 y el prompt rellena los colores.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar la conversion de bocetos con otros nodos de postprocesado (escalado, paletas, atlas) dentro de un flujo automatizado de produccion de assets.
- Educacion y talleres de pixel art: el flujo "doodle to sprite" sirve para ensenar a principiantes como un boceto se traduce en un sprite limpio, mostrando de forma visual la relacion entre forma, pose y paleta.
- Generacion de iconos y monedas para interfaces: los ejemplos del autor incluyen monedas y animales dibujados a mano que se convierten en sprites planos de color, utiles para HUDs y menus de juegos retro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la perdida de validacion en los 40 pares reservados en los puntos de inicio de image-to-image: 1,741 para el modelo base frente a 0,840 con el LoRA. Ademas, el autor indica que, sin imagen de entrada, el LoRA incrementa la perdida del modelo base en 256 sprites ordinarios reservados un 3,8 % a fuerza 1,0 (por debajo del 5 % que considera aceptable) y menos a fuerza 0,6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62 millones de parametros y el adaptador 2,5 millones en fp32, por lo que la huella es muy reducida y cabe en GPUs de consumo.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (gama RTX 30/40 o equivalente) deberia ser suficiente, aunque el autor no publica requisitos concretos.
- Cabe en consumer GPU: si, por el tamano reducido del modelo base y del adaptador.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M (con soporte de `--init-image`, `--lora`, `--lora-strength`, `--strength`, `--guidance`, `--reference-image` y `--reference-until`), y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput estimados: no disponible. El autor indica que se usan 30 pasos Heun del teacher, de los cuales 21 se ejecutan desde el dibujo con fuerza 0,7, y guidance 4,0, pero no publica tiempos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El propio autor menciona que el LoRA se apoya en Krea 2 y en su LoRA de pixel art para generar los sprites de entrenamiento, y que en dibujos muy simples Solstice 62M solo ya obtiene buenos resultados, siendo la ganancia del LoRA mayor en dibujos toscos de boligrafo y cera. No se aportan cifras de esos modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Doodle LoRA (sobre Solstice 62M) | 2,5M (adaptador) / 62M (base) | no aplica | perdida de validacion 0,840 frente a 1,741 del base | Apache 2.0 | Hugging Face, ComfyUI |
| Krea 2 (usado para generar datos) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Krea-2-Pixel-Art-LoRAs | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos de la release d62-1211 del modelo Regular (teacher) de Solstice 62M; no se ha probado con otras variantes.
- La imagen de entrada debe tener fondo transparente: un dibujo con fondo se convierte en un rectangulo relleno. Es necesario recortar el sujeto o eliminar el fondo antes de usarlo.
- Las imagenes mayores de 32x32 se reducen para que su lado largo ocupe 28 celdas; solo las de 32x32 exactos se usan pixel a pixel.
- A fuerza 1,0 el adaptador oscurece y desatura los dibujos planos y lava las imagenes; el autor recomienda 0,6.
- Las figuras de palo salen como maniquies marrones simples; hay que describir la ropa en el prompt.
- Los detalles pequenos y los objetos con varios colores se simplifican a un color principal.
- No esta pensado para sellos ni impresiones escaneadas, que requieren otra receta.
- Deriva leve en otros prompts: sin imagen de entrada, el LoRA aumenta la perdida del modelo base un 3,8 % a fuerza 1,0 en 256 sprites reservados. Debe cargarse solo cuando haya entrada de dibujo.
- Riesgo de alucinacion en el sentido de que el prompt gana cuando entra en conflicto con el dibujo: si la descripcion textual no coincide con el boceto, el resultado sigue al texto.
- No se han publicado sesgos conocidos ni restricciones de uso comercial adicionales a la licencia Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-doodle-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
