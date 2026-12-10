# ThalisAI/solstice-tileset-lora

## Resumen

Solstice Tileset es un adaptador LoRA de rango 16 (2,4 millones de parametros, fp32) para el modelo de generacion de imagenes Solstice 80M, especializado en producir tilesets de terreno de 32×32 píxeles con layout Wang de 16 tiles. Lo desarrolla ThalisAI (thalismind) y resuelve un problema muy concreto en el flujo de trabajo de pixel art para videojuegos: generar conjuntos de tiles que encajen entre si de forma geometricamente correcta, algo que los modelos text-to-image genericos no garantizan.

El adaptador recibe dos nombres de material (el que ocupa ciertas esquinas y el que queda debajo) y dibuja los 16 tiles del conjunto, con fronteras que cruzan cada borde por su punto medio, de modo que cualquier par de tiles que coincida en sus esquinas compartidas encaja. Segun la model card, generaliza a materiales no vistos en entrenamiento (monedas de oro, arandanos, miel, limo toxico, escamas de dragon, corteza de arbol, entre otros).

Es relevante ahora porque ataca una carencia tipica de los modelos de difusion aplicados a arte de videojuegos: la coherencia espacial entre assets. En lugar de generar una imagen bonita pero no reutilizable, produce un set completo y consistente a partir de una descripcion textual minima. El modelo base es pequeno (80M de parametros) y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 16) sobre todas las capas lineales de atencion y MLP del modelo base Solstice 80M (text-to-image) |
| Parametros totales | 2,4 millones (adaptador); modelo base: 80 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en fp32; cuantizacion del modelo base no especificada) |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tileset.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a cada capa lineal de atencion y MLP del modelo base Solstice 80M, en su variante Regular (teacher), release l62-1204. El entrenamiento uso AdamW con tasa de aprendizaje 1e-4, batch de 16 y 12.000 pasos, con mirroring desactivado (el espejo cambia el numero de tile y romperia la correspondencia con el layout Wang). Se completo en unos 80 minutos en una sola GPU compartida con otros trabajos.

Los datos consisten en 11.872 tiles organizados en 371 pares de materiales. Se usaron 104 texturas de material dibujadas como rellenos de pixel art por modelos de imagen, cada una verificada para descartar marcos incrustados y recortada para repetirse sin costuras, mas 14 colores planos (incluido negro sobre blanco en ambos ordenes). Un script compone cada tile a partir de dos rellenos y una mascara de esquinas: la frontera es irregular dentro del tile y cruza cada borde por su punto medio, con una sombra de 1 píxel sobre el material inferior. Los pares son aleatorios, de modo que cada material aparece tres veces arriba y tres veces debajo. Diez materiales se reservaron por completo para evaluar generalizacion: arandanos, monedas de oro, limo verde toxico, terciopelo rojo, suelo a cuadros blanco y negro, lava naranja brillante, miel, escamas de dragon, nieve blanca y corteza de arbol.

## Capacidades

- Generacion de tilesets de terreno de 32×32 píxeles en formato RGBA con layout Wang de 16 tiles (marching squares).
- Composicion de dos materiales por conjunto: uno que ocupa las esquinas indicadas y otro como material de fondo.
- Generalizacion a materiales no vistos en entrenamiento (monedas de oro, arandanos, miel, limo toxico, escamas de dragon, corteza, nieve, lava, terciopelo, tablero a cuadros).
- Acepta colores planos ("solid black", "solid red") utiles para mascaras de layout o bases de palette-swap.
- Coherencia de ruido: los 16 tiles se dibujan desde el mismo ruido, de modo que sus rellenos coinciden.
- Integracion con ComfyUI mediante el nodo Pixel Art LoRA, cargando el safetensors como cualquier LoRA de Solstice.
- Script auxiliar `make_tileset.py` que genera los 16 PNG, una hoja de sprites (`sheet.png`) y un mapa aleatorio (`map.png`) para verificar que los tiles encajan.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen.
- Capacidades multilingues: no disponibles; los prompts de entrenamiento estan en ingles y la model card recomienda nombres de material en ese idioma.

## Casos de uso

- Prototipado rapido de mapas en videojuegos 2D: el adaptador genera un set completo de 16 tiles que encajan entre si, lo que permite montar mapas jugables en minutos sin dibujar assets a mano. El script `make_tileset.py` produce directamente un `map.png` de prueba.
- Generacion de variantes tematicas para un mismo bioma: partiendo de un tileset base, se cambian los nombres de material ("hierba" por "musgo", "arena" por "nieve") para obtener reskins coherentes sin rehacer la geometria de las fronteras.
- Creacion de paletas y mascaras de layout: usando colores planos como materiales se generan tiles neutros que sirven como base para palette-swap o como mascara de composicion en el pipeline de arte.
- Iteracion de direccion artistica: al aceptar materiales organicos (liquidos, frutas, vegetacion, minerales) con buen rendimiento, el equipo de arte puede explorar combinaciones de texturas para un tileset antes de comprometerse a dibujarlo a mano.
- Generacion de assets para game jams y prototipos: el modelo base de 80M y un adaptador de 2,4M permiten ejecutar el pipeline en hardware modesto, adecuado para equipos pequenos o entornos con recursos limitados.
- Integracion en ComfyUI dentro de un flujo de produccion de pixel art: el nodo Pixel Art LoRA carga el adaptador y permite encadenar la generacion de tilesets con otros nodos de postproceso (escalado nearest-neighbor, paletizado, exportacion de atlas).
- Pruebas de generalizacion en investigacion: el conjunto de diez materiales retenidos y la metrica de corner accuracy ofrecen un banco de pruebas reproducible para estudiar la adherencia de LoRAs a restricciones espaciales.

## Benchmarks y rendimiento

La model card reporta una evaluacion de corner accuracy: para cada conjunto generado, cada esquina de los 14 tiles mixtos se etiqueta segun a que material se parece mas su color (tomado de `tile15` y `tile0` de ese conjunto) y se mide la proporcion que coincide con el numero de tile; el 50% equivale al azar. Se usan dos semillas por par.

| Pairs | Corner accuracy |
|---|---:|
| Train | dato no disponible en el extracto proporcionado |

No se han publicado en la informacion disponible resultados completos de esta tabla ni benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un adaptador text-to-image.

## Requisitos de hardware

- El adaptador pesa 2,4 millones de parametros en fp32 (unos 9,6 MB) y se suma a un modelo base de 80M de parametros, por lo que el conjunto es muy ligero.
- VRAM estimada: no disponible de forma explicita; por el tamano del modelo base (80M) cabe holgadamente en GPUs de consumo, aunque la cifra exacta depende de la implementacion de inferencia de Solstice.
- GPU recomendadas: cualquier GPU consumer moderna deberia bastar; el entrenamiento se hizo en una sola GPU en unos 80 minutos.
- Opciones de despliegue: el script `make_tileset.py` del repositorio y el nodo Pixel Art LoRA para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores de tileset ni con modelos text-to-image de pixel art. Como referencia interna, el propio modelo base Solstice 80M en su variante Turbo se menciona como alternativa, pero la model card advierte que sigue peor el layout de esquinas con este adaptador (los materiales se difuminan y algunas esquinas caen mal), por lo que recomienda usar la variante Regular.

## Limitaciones y advertencias

- Las fronteras encajan por el punto medio de cada borde, pero los rellenos pueden variar ligeramente de tono entre tiles, lo que se manifiesta como cuadrados tenues en areas planas grandes.
- Los patrones precisos son el punto debil: un tablero de ajedrez blanco y negro sale como parches de cuadros y rayas. Los materiales organicos (hierba, arena, musgo, monedas, fruta, liquidos) funcionan mejor.
- Es un adaptador de terreno cenital: dibuja suelo y superficies planas, no paredes con altura, acantilados ni tiles isometricos.
- La variante Turbo del modelo base degrada la adherencia al layout de esquinas; hay que usar la Regular.
- El mirroring esta desactivado en entrenamiento porque un espejo cambia el numero de tile; cualquier aumento por volteo rompe la correspondencia con el layout Wang.
- Los prompts de entrenamiento estan en ingles y la model card recomienda nombres de material simples y descriptivos; no hay datos sobre soporte de otros idiomas.
- No se han publicado datos sobre sesgos, riesgo de alucinacion en el sentido de materiales inventados ni sobre el comportamiento con prompts fuera de distribucion mas alla de los materiales retenidos.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Solstice 80M por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Modelo base Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Perfil del autor en GitHub: https://github.com/thalismind
- Nodo Pixel Art LoRA para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
