# ThalisAI/solstice-ice-lora

## Resumen

Solstice Ice LoRA es un adaptador LoRA de bajo rango (rank 16, 2,5 millones de parametros en fp32) desarrollado por ThalisAI para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es forzar que cualquier sujeto descrito en un prompt se represente como si estuviera hecho de hielo, independientemente de los colores que el propio prompt especifique. Se activa anteponiendo el disparador `made of ice, ` al inicio de la descripcion, y su intensidad actua como un deslizador entre 0.25 y 1.0.

El adaptador resuelve un problema concreto del modelo base: aunque Solstice 62M puede dibujar un objeto "made of ice" si se le pide directamente, esa formulacion descarta el resto de la descripcion, y el disparador sin LoRA solo funciona en algunos sujetos. Con el LoRA, el material hielo prevalece sobre las palabras de color y se conservan la forma, la pose y los detalles del sprite original. Es relevante para flujos de generacion de sprites 2D con coherencia de material, donde se necesita variar el acabado superficial sin redibujar cada sujeto.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors, y esta pensado para cargarse junto a los pesos del modelo base d62-1211 mediante `generate.py` o mediante el nodo LoRA de Pixel Art Nodes para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; rank 16, alpha 16, aplicado a todas las capas lineales de atencion y MLP mas las capas de pixel (`all+pix`) |
| Parametros totales | 2,5 millones (adaptador LoRA); modelo base Solstice 62M: 62 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`ice.safetensors`, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 y alpha 16 insertado en todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel (`all+pix`). El modelo base, Solstice 62M (release d62-1211, variante Regular), es un generador text-to-image de pixel art de 62 millones de parametros con prefijo automatico `pixel art, 32px, `. El LoRA solo es compatible con los pesos d62-1211.

El entrenamiento se realizo con datos generados por el propio modelo base: 249 sujetos dibujados dos veces con la misma semilla, una desde una descripcion plana con sus colores y otra como "<sujeto> made of ice". Tras revision visual se conservaron 199 pares, y el LoRA se entreno sobre el sprite de hielo bajo la descripcion plana con el disparador antepuesto, de modo que el disparador aprende a anular los colores del prompt. Se reservaron 20 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto.

La receta emplea optimizador AdamW a 2e-4 con 100 pasos de warmup, batch de 16, 750 pasos (guardado de una ejecucion de 1500 pasos) y preservacion de prior en la mitad de cada batch (los 199 sprites planos sin disparador). Se aplico espejado con intercambio de izquierda y derecha en la descripcion. La perdida de validacion en los pares reservados bajo de 0,1673 en el modelo base a 0,1582 a los 750 pasos; el guardado de 1500 pasos se degrada por encima de fuerza 1.0, por lo que se publico el de 750.

## Capacidades

- Generacion de sprites pixel art con acabado de hielo controlado por el disparador `made of ice, ` antepuesto a la descripcion.
- Control de intensidad del efecto como deslizador entre 0.25 y 1.0; a 1.0 todos los sujetos de las pruebas se convierten en hielo azul palido.
- Preservacion de forma, pose y detalles del sujeto original (contorno, accesorios, orientacion) a lo largo de la columna de fuerza.
- Efecto selectivo por sujeto: cada sujeto cambia dentro de un intervalo de aproximadamente 0.25 de fuerza (teapot, calavera, arbol y silla a 0.25; gato, cangrejo y rana a 0.5; seta a 0.75; arquero al final).
- Las personas son los sujetos que mas tardan en convertirse y requieren fuerza 0.75-1.0.
- Los prompts sin el disparador quedan practicamente inalterados, lo que permite mantener el LoRA cargado para otros sprites.
- Pequenos acentos de color pueden sobrevivir a fuerza 1.0 (hoja de la manzana, pico naranja del pato, espada de acero apenas cambia).
- Soporte de ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un adaptador text-to-image.

## Casos de uso

- Generacion de assets de hielo para videojuegos: anteponer `made of ice, ` a descripciones de objetos existentes (cofres, armas, decoracion) para obtener variantes heladas coherentes sin redibujar cada sprite a mano, manteniendo la silueta y la pose del original.
- Tematizacion estacional de sprites: aplicar el LoRA con fuerza intermedia (0.5-0.75) para crear variantes parcialmente heladas de enemigos o props en un evento invernal, aprovechando el cambio selectivo por sujeto.
- Produccion de sprites para escenarios de hielo: generar conjuntos de personajes y objetos (caballero, arquero, mago, seta, arbol) con acabado uniforme de hielo azul palido usando fuerza 1.0 y semillas fijas para reproducibilidad.
- Prototipado rapido de materiales en pipelines de arte: mantener el LoRA cargado y alternar entre prompts con y sin disparador para comparar acabados sin recargar pesos, ya que los prompts sin disparador apenas se alteran.
- Integracion en ComfyUI para artistas tecnicos: usar el nodo LoRA de Pixel Art Nodes dentro de grafos existentes de generacion de pixel art para anadir la variante de hielo como opcion de postprocesado o variacion.
- Generacion de iconografia y elementos de interfaz tematicos: crear iconos de objetos (tetera, silla, manzana) en version helada para menus o inventarios de un juego ambientado en frio, con control de fuerza para ajustar el grado de congelacion.
- Experimentacion e investigacion sobre LoRA de material: servir como caso reproducible de entrenamiento de un adaptador de material con preservacion de prior, util para estudiar como un disparador anula palabras de color en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval u otros) en la informacion disponible. El unico dato cuantitativo reportado es la perdida de validacion en los pares reservados: 0,1673 para el modelo base frente a 0,1582 a los 750 pasos del LoRA.

| Metrica | Modelo base | LoRA (750 pasos) |
|---|---|---|
| Perdida de validacion (pares reservados) | 0,1673 | 0,1582 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 2,5 millones de parametros en fp32 (aproximadamente 10 MB), por lo que el requisito dominante es el del modelo base Solstice 62M, no el del LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo base de 62 millones de parametros, es previsible que quepa en GPU de consumo, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: no confirmado explicitamente en la informacion disponible.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M con los flags `--lora` y `--lora-strength`; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un adaptador text-to-image de este tipo).
- Latencia y throughput: no disponibles. Los ajustes de muestreo usados en las imagenes de ejemplo son 30 pasos Heun, guidance 4.0 y semillas 42 y 43.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo menciona como modelo relacionado el Solstice Gold LoRA, elaborado con el mismo metodo para el mismo modelo base, pero no se ofrecen datos comparativos de parametros, contexto, rendimiento ni licencia de alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Ice LoRA | 2,5 M (adaptador); base 62 M | no aplica | perdida val. 0,1582 | Apache 2.0 | Hugging Face |
| Solstice Gold LoRA | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los pares de entrenamiento son dibujos del propio modelo base, por lo que el LoRA no puede dibujar un material mejor de lo que el modelo base lo hace a partir de un prompt.
- El LoRA solo es compatible con los pesos d62-1211 del modelo base; no funciona con otras versiones.
- El efecto es selectivo por sujeto y no un tinte uniforme: a fuerzas bajas algunos sujetos no cambian, y las personas requieren fuerza 0.75-1.0 para convertirse.
- Por encima de fuerza 1.0 el guardado de 1500 pasos se degrada; se recomienda mantenerse en el rango 0.25-1.0 con el guardado de 750 pasos publicado.
- Algunos acentos de color pueden permanecer a fuerza 1.0 (hoja de la manzana, pico del pato, espada de acero), lo que puede no ser deseable si se busca un acabado completamente monocromo.
- El modelo base requiere un text encoder con acceso restringido (gated) segun el quickstart del release; hay que solicitar acceso antes de ejecutar el pipeline.
- No se dispone de datos sobre sesgos, tasas de alucinacion, soporte multilingue ni comportamiento fuera del dominio de pixel art.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia habituales; no se indican restricciones adicionales en la informacion disponible.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB en los metadatos, lo que sugiere un publicacion muy reciente o sin traccion; conviene verificar la integridad de los archivos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-ice-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Gold LoRA: https://huggingface.co/ThalisAI/solstice-gold-lora
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
