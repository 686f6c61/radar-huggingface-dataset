# ThalisAI/solstice-pooh-lora

## Resumen

Solstice Pooh LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M Pixel Art, desarrollado por ThalisAI (thalismind). Su proposito es especializar el modelo base en la generacion de sprites pixel art de 32x32 del personaje Winnie-the-Pooh con las proporciones y el estilo de las ilustraciones originales de E. H. Shepard para el libro de 1926. El adaptador se activa mediante el trigger textual `winnie the pooh` y permite controlar pose, vista y orientacion del personaje.

El modelo resuelve un problema concreto: el modelo base, sin el LoRA, genera criaturas inconsistentes (monos, hamsters, caras de bulldog) cuando se le pide un oso Pooh. El LoRA fija una representacion coherente del personaje en todas las poses y angulos. Es relevante por su enfoque de entrenamiento con preservacion de conocimiento previo (prior preservation) y por su publicacion bajo licencia Apache 2.0, lo que facilita su uso en proyectos de pixel art y videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusion Solstice 62M Pixel Art |
| Parametros totales | 2.5M (adaptador LoRA, rank 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); ver advertencias sobre el personaje |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 y alpha 16 aplicado sobre todas las capas lineales de atencion y MLP, ademas de las capas de pixel (`all+pix`) del modelo base Solstice 62M (release d62-1211, modelo Regular). El entrenamiento se realizo con AdamW a 2e-4 (100 pasos de warmup), batch 16, durante 300 pasos, seleccionados por ser el minimo de perdida de validacion de una ejecucion de 800 pasos. Se aplico preservacion de conocimiento previo: la mitad de cada batch consistio en 400 sprites ordinarios generados por el modelo base sin el trigger. Tambien se activo el espejado con intercambio de izquierda y derecha en las captions.

Los datos de entrenamiento son 19 sprites (de 22 originales, tras descartar 4 por redibujado defectuoso y reservar 3 para validacion) derivados de ilustraciones de E. H. Shepard para *Winnie-the-Pooh* (1926), obtenidas de Project Gutenberg (ebook #67098). El line art en blanco y negro se recorto y se redibujo como pixel art 32x32 mediante un modelo de imagen (Krea 2 con un LoRA de pixel art, image-to-image a fuerza 0.85). Las captions describen pose, vista y orientacion. La perdida de validacion paso de 0.1325 en el modelo base a 0.0980 con el LoRA.

## Capacidades

- Generacion de sprites pixel art 32x32 del personaje Winnie-the-Pooh mediante el trigger `winnie the pooh`.
- Control de vistas: frontal, lateral (izquierda o derecha), tres cuartos y trasera (el conjunto de entrenamiento incluye cinco vistas traseras).
- Control de poses: de pie, caminando, sentado, inclinado, a cuatro patas, estirandose, abrazando o comiendo de una olla de miel.
- Consistencia del personaje: mismo color dorado, cuerpo redondo y orejas pequenas en todas las poses y angulos.
- Generacion de retratos: "head and shoulders portrait" produce una cara grande con la expresion solicitada.
- Accesorios: las ollas de miel funcionan bien; un globo se representa como una bola roja cerca de la cabeza.
- Sin trigger: los prompts que no contienen `winnie the pooh` se mantienen casi intactos, permitiendo cargar el LoRA junto con otros sprites.
- Ropa: por defecto sin ropa (como en los dibujos de Shepard); si se pide ropa, se anade (sombrero, bufanda); una camiseta roja debe solicitarse explicitamente.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generacion de assets para videojuegos retro: el LoRA produce sprites 32x32 consistentes de un personaje concreto en multiples poses y vistas, adecuados para hojas de sprites de juegos de plataformas o RPG.
- Prototipado rapido de personajes: permite iterar sobre poses y orientaciones de un personaje sin reentrenar el modelo base, gracias al trigger y a la preservacion de conocimiento previo.
- Ilustracion editorial de dominio publico: al basarse en las ilustraciones de 1926 de E. H. Shepard (dominio publico en EE. UU. desde 2022), puede emplearse en proyectos que reinterpreten la obra original.
- Generacion de retratos pixel art: el modo "head and shoulders portrait" permite crear avatares o retratos de personaje con expresiones controladas.
- Composicion de escenas con multiples sprites: al no alterar significativamente los prompts sin trigger, el LoRA puede permanecer cargado mientras se generan otros sprites en la misma sesion.
- Experimentacion con tecnicas de LoRA y prior preservation: el repositorio documenta la receta completa (rank, alpha, pasos, fuerza de image-to-image), lo que lo convierte en referencia para investigacion sobre adaptacion de modelos de difusion pequenos.
- Integracion en pipelines de ComfyUI: mediante Pixel Art Nodes se puede incorporar la generacion de sprites Pooh en flujos de trabajo automatizados de creacion de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento y validacion:

| Metrica | Modelo base | Con LoRA |
|---|---|---|
| Perdida de validacion (3 sprites reservados) | 0.1325 | 0.0980 |
| Incremento de perdida sin trigger (256 sprites) | no aplica | +2.2% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M parametros y el adaptador 2.5M en fp32, por lo que la huella es reducida y cabe en GPUs consumer.
- GPU recomendadas: no disponible; el entrenamiento de 800 pasos se realizo en una NVIDIA RTX A6000 compartida con otras tres ejecuciones (13 minutos).
- Cabe en GPU consumer: si, por el tamano del modelo base (62M) y del adaptador (2.5M); no se especifican modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio base, ComfyUI con Pixel Art Nodes, y el formato safetensors compatible con el release.
- Latencia y throughput estimados: no disponibles. Se recomienda muestreo con 30 pasos Heun y guidance 4.0.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (LoRA de pixel art para modelos de difusion pequenos).

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- Deriva en prompts sin trigger: en 256 sprites ordinarios reservados, la perdida del modelo base aumenta un 2.2%, lo que se manifiesta como destellos o artefactos ocasionales.
- El globo no se genera correctamente: aparece como una bola roja cerca de la cabeza en lugar de un globo con cuerda.
- La ropa no forma parte del entrenamiento; la camiseta roja debe solicitarse explicitamente y puede no ser fiable.
- Los retratos tienen menos cuerpo que los del modelo base.
- Riesgo de sobreajuste: todas las ejecuciones del barrido mostraron su minima perdida de validacion entre 200 y 400 pasos y sobreajustaron despues.
- Sesgos: el conjunto de entrenamiento es muy pequeno (19 sprites) y proviene de una unica fuente (ilustraciones de 1926), lo que limita la diversidad de poses y expresiones.
- Restricciones de licencia: los pesos son Apache 2.0, pero el personaje Winnie-the-Pooh tiene implicaciones de derechos de autor distintas segun jurisdiccion; la model card remite a la seccion "Sources and rights" y solo confirma el dominio publico en Estados Unidos desde 2022.
- El codificador de texto por defecto del modelo base esta restringido (gated), lo que anade un paso de acceso en el flujo de uso.
- No se dispone de informacion sobre idiomas soportados ni sobre cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-pooh-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Ilustraciones originales (Project Gutenberg, ebook #67098): https://www.gutenberg.org/ebooks/67098
