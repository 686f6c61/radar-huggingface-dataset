# ThalisAI/solstice-witcher-lora

## Resumen

Solstice The Witcher LoRA es un adaptador LoRA de bajo rango para generacion de imagenes text-to-image, disenado para el modelo base ThalisAI/solstice-62m-pixel-art. Lo desarrolla ThalisAI y su proposito es especializar el modelo base en la generacion de sprites y retratos pixel-art de 32x32 de dos personajes concretos: Yennefer of Vengerberg y Triss Merigold, cada uno con cinco conjuntos de ropa distintos.

El adaptador permite controlar la identidad del personaje mediante el nombre en el prompt, manteniendo proporciones de juego o de pelicula, vistas de cuerpo completo o retratos, y orientaciones concretas. Es relevante porque demuestra un flujo de personalizacion de modelos generativos pequenos (62 millones de parametros) mediante LoRA, con un coste de entrenamiento bajo y un peso de adaptador reducido, lo que facilita su despliegue en entornos con recursos limitados.

El modelo base tiene 62 millones de parametros y el adaptador se distribuye en formato safetensors en fp32 y bf16. La licencia del adaptador es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image ThalisAI/solstice-62m-pixel-art |
| Parametros totales | No disponible (el modelo base tiene 62 millones; el adaptador usa rank y alpha 16 en capas de atencion y MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se ofrecen pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (witcher.safetensors en fp32 y witcher.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo text-to-image especializado en pixel-art de 32x32. El entrenamiento se realizo sobre 240 sprites sinteticos generados con Krea 2: 210 sprites de entrenamiento (incluyendo 70 retratos) y 30 de validacion. Cada personaje aporto 105 sprites de entrenamiento y 15 de validacion. Se aplico un 50% de preservacion previa (prior preservation) para reducir el olvido de las capacidades del modelo base.

El entrenamiento se detuvo en el paso 1.750 de 2.000. La perdida de validacion evoluciono de 0.1448 a 0.0969. En 256 sprites ordinarios sin ninguno de los nombres de los personajes, la perdida cambio un +3,74% respecto al modelo base, lo que mide deriva (drift) y no similitud. El adaptador funciona tanto con el modo Regular como con Turbo del modelo base, y se recomienda una fuerza de 1.0 con el nombre del personaje al inicio del prompt.

## Capacidades

- Generacion de sprites pixel-art de 32x32 de dos personajes: Yennefer of Vengerberg y Triss Merigold.
- Generacion de retratos (head-and-shoulders) y figuras de cuerpo completo.
- Control de proporciones: "game proportions" (cabeza mas grande y cuerpo mas corto) y "film proportions" (figura mas alta); sin ninguna de las dos se generan retratos.
- Control de vistas: frontal, tres cuartos, vista trasera y orientaciones concretas mediante el prompt.
- Cinco conjuntos de ropa por personaje, con descripciones textuales detalladas (chaquetas, vestidos, capas, botas, etc.).
- Mantenimiento de rasgos distintivos del personaje (pelo) al intercambiar ropa entre personajes en pruebas de dos semillas.
- Soporte de generacion condicionada por prompt en ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso, al tratarse de un modelo text-to-image.

## Casos de uso

- Generacion de sprites para videojuegos pixel-art: el adaptador produce sprites de 32x32 de dos personajes con cinco atuendos cada uno, listos para integrarse en hojas de sprites de un juego 2D. Es adecuado porque el modelo base y el LoRA estan entrenados especificamente para esa resolucion y estilo.
- Creacion de retratos para dialogos o menus: con prompts de tipo "head-and-shoulders portrait" y vistas de tres cuartos, se generan retratos coherentes con la identidad del personaje, utiles para interfaces de juego o fichas de personaje.
- Prototipado rapido de variaciones de vestuario: los cinco conjuntos de ropa por personaje permiten explorar disenos alternativos sin reentrenar, usando descripciones textuales de cada atuendo.
- Generacion de material de referencia para artistas: el adaptador sirve para producir vistas frontales, traseras y de tres cuartos de un mismo personaje y atuendo, lo que facilita la consistencia en ilustracion o animacion.
- Pruebas de personalizacion con LoRA en modelos pequenos: el caso de uso tecnico es evaluar el flujo de entrenamiento de LoRA sobre un modelo de 62M con datos sinteticos, util para investigacion sobre eficiencia y deriva.
- Demostraciones interactivas en navegador o entornos ligeros: al ser un adaptador de bajo rango sobre un modelo de 62M, puede desplegarse en equipos con recursos modestos para demos de generacion pixel-art.
- Generacion de assets para mods o fan art: los personajes y atuendos descritos permiten crear material visual coherente para proyectos derivados, respetando la licencia Apache 2.0 del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0.1448 a 0.0969 y un cambio de perdida del +3,74% en 256 sprites sin los nombres de los personajes respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 62 millones de parametros, los requisitos son reducidos y compatibles con GPU consumer.
- GPU recomendadas: no se especifican; por el tamano del modelo base, es viable en GPU consumer como RTX 3060, RTX 4090 o superiores, y probablemente en GPU integradas con suficiente memoria.
- Cabe en GPU consumer: si, dado el tamano del modelo base (62M) y el peso reducido del adaptador (repo de 0,0 GB segun Hugging Face).
- Opciones de despliegue: el script generate.py del modelo base con el flag --lora, o el nodo LoRA de Pixel Art Nodes para ComfyUI (github.com/thalismind/comfyui-pixel-art-nodes). No se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (LoRA de pixel-art sobre modelos text-to-image pequenos) en la informacion disponible.

## Limitaciones y advertencias

- Los prompts deben estar en ingles y colocar el nombre del personaje primero; no se documenta soporte multilingue.
- El adaptador esta entrenado para un unico personaje por prompt; las pruebas no cubrieron escenas con dos personajes.
- Las variaciones de ropa alternativas son creativas y pueden no corresponder a disenos canonicos.
- Una chaqueta sin nombre puede producir un vestuario vacio o adoptar pelo oscuro; el caminar puede parecer estar de pie.
- La deriva medida (+3,74% en sprites sin nombre) indica un impacto leve pero no nulo sobre prompts no relacionados.
- Los datos de entrenamiento son sprites sinteticos generados con Krea 2; no se documenta la composicion completa del dataset ni posibles sesgos.
- La licencia Apache 2.0 cubre los pesos del adaptador; los derechos sobre los personajes (Yennefer of Vengerberg y Triss Merigold) no estan cubiertos por la model card y deben verificarse antes de uso comercial.
- No hay informacion sobre cuantizacion ni sobre requisitos de hardware detallados.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-witcher-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-witcher-lora/resolve/main/witcher.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-witcher-lora/resolve/main/witcher.bf16.safetensors
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=witcher
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia: https://huggingface.co/ThalisAI/solstice-witcher-lora/blob/main/LICENSE
