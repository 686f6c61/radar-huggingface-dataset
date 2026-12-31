# ThalisAI/solstice-lola-bunny-lora

## Resumen
Solstice Lola Bunny LoRA es un adaptador de bajo rango (rank 16) para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion concreta es incorporar el personaje de Lola Bunny de Space Jam como sprite pixel art de 32x32, con rasgos caracteristicos como flequillo crema, orejas largas y trenza con banda azul, permitiendo controlar el atuendo, la pose y el angulo de vision mediante texto.

Tecnicamente es un LoRA en formato safetensors (fp32 y bf16) entrenado sobre sprites sinteticos y compatible con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B. El modelo base, Solstice 62M, es un generador text-to-image de 62 millones de parametros orientado especificamente a pixel art.

Su relevancia radica en la especializacion: los adaptadores LoRA permiten anadir personajes concretos a modelos pequenos y de baja latencia sin reentrenar el modelo base completo, lo que resulta util para pipelines de generacion de sprites en desarrollo de videojuegos retro o prototipado rapido. La version actual es d62-1224 (30 de diciembre de 2026) y coexiste con una version beta previa (d62-1211) incluida en el repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Solstice 62M; rank 16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); restricciones adicionales para el personaje, ver advertencias |
| Formato de pesos | safetensors (fp32 en `lola.safetensors`, bf16 en `lola.bf16.safetensors`) |

## Arquitectura y entrenamiento
El LoRA se aplica sobre Solstice 62M, un modelo text-to-image de 62 millones de parametros disenado para generar sprites pixel art. El adaptador tiene rango 16 y se distribuye en dos precisiones: fp32 (formato identico al de los LoRA propios del release base) y bf16 (aproximadamente la mitad de tamano). Fue entrenado sobre sprites sinteticos y es compatible con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B, lo que permite equilibrar calidad y velocidad de codificacion textual.

El LoRA aprende la cara y el pelo del personaje, pero toma la ropa del prompt, exigiendo que el usuario describa el atuendo explicitamente. Incluye dos modos de proporcion para sprites de cuerpo completo: `game proportions` (cabeza grande y cuerpo corto, estilo sprite clasico de videojuego) y `film proportions` (figura esbelta y cabeza mas pequena). Los retratos de busto se entrenaron sin ninguna de estas palabras clave. El modelo base ofrece dos variantes de inferencia: Turbo 20-step (por defecto, mas rapido) y Regular (mayor calidad, con T5Gemma 2B como codificador de texto). No se proporciona informacion sobre tecnicas de entrenamiento como RLHF, DPO, decodificacion especulativa u otras innovaciones.

## Capacidades
- Generacion de sprites pixel art de 32x32 del personaje Lola Bunny en multiples atuendos, poses y angulos.
- Control de proporciones de cuerpo completo mediante las palabras clave `game proportions` y `film proportions`.
- Generacion de retratos de busto (head-and-shoulders portraits) sin palabra clave de proporcion.
- Generacion de vistas frontal, trasera y tres cuartos mediante indicaciones de framing and direction en el prompt.
- Compatibilidad con tres codificadores de texto (Prism 60M, Prism 140M, T5Gemma 2B) para distintos equilibrios velocidad/calidad.
- Carga en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con modelos Solstice 62M Regular y Turbo (en Turbo el efecto puede ser mas intenso y conviene reducir la fuerza).
- No disponible: soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues o modos especiales (thinking, vision, audio) — fuera del alcance de un adaptador text-to-image.

## Casos de uso
- Generacion de sprites para juegos retro: describir atuendo, pose y angulo de vision en el prompt para obtener sprites 32x32 coherentes del personaje, acelerando el prototipado de assets en desarrollo de videojuegos 2D.
- Generacion de variantes de atuendo sobre un mismo personaje: como el LoRA aprende la cara y el pelo y toma la ropa del prompt, permite generar rapidamente diferentes vestuarios (equipacion de baloncesto, ropa deportiva, monos, vestidos) manteniendo la consistencia del personaje.
- Creacion de hojas de personaje (character sheets): generar vistas frontal, trasera y tres cuartos en distintos atuendos y proporciones (game o film) para documentar el diseno del personaje.
- Retratos de busto para dialogos o iconos de interfaz: los retratos head-and-shoulders, entrenados sin palabra clave de proporcion, sirven para iconos de personaje en menus, cuadros de dialogo o avatares.
- Integracion en pipelines de ComfyUI: cargar el LoRA con el nodo de Pixel Art Nodes dentro de flujos de trabajo de generacion por lotes para producir conjuntos de sprites consistentes.
- Experimentacion con LoRA sobre modelos pequenos: el adaptador sirve como ejemplo tecnico de como especializar un modelo text-to-image de 62M con un LoRA de rank 16, util para investigacion en eficiencia y personalizacion de modelos pequenos.
- Generacion rapida en entornos con recursos limitados: al ser un adaptador sobre un modelo de 62M y repo de 0,1 GB, es viable en maquinas locales modestas para prototipado iterativo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA de rank 16 sobre un modelo de 62M de parametros, el requisito de memoria es bajo y escala principalmente con el codificador de texto elegido (Prism 60M frente a T5Gemma 2B).
- GPU recomendadas: no disponible. El tamano del repositorio (0,1 GB) y el modelo base de 62M sugieren compatibilidad con GPUs consumer modestas, pero no hay datos oficiales.
- Cabe en consumer GPU: no disponible de forma explicita; el tamano reducido del modelo base y del adaptador apunta a que es viable en GPUs consumer actuales, aunque no se especifica cuales.
- Opciones de despliegue: `generate.py` del repositorio Solstice 62M (Turbo 20-step o Regular), y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput estimados: no disponible; el modelo base ofrece la variante Turbo 20-step como opcion por defecto mas rapida y la variante Regular como opcion de mayor calidad pero mas lenta.

## Comparativa con modelos similares
| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lola Bunny LoRA (este) | Solstice 62M | Adaptador rank 16 sobre 62M | No disponible | Apache 2.0 (con restricciones del personaje) | Hugging Face (ThalisAI/solstice-lola-bunny-lora) |
| Solstice 62M (base) | — | 62M | No disponible | No disponible en esta ficha | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRA para Solstice 62M | Solstice 62M | Adaptadores rank 16 | No disponible | No disponible | Hugging Face (coleccion de LoRA del mismo autor) |

No se dispone de datos comparativos de rendimiento ni de modelos equivalentes de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de derechos sobre el personaje: la licencia Apache 2.0 cubre los pesos, pero el personaje Lola Bunny (de Space Jam) puede estar sujeto a derechos de propiedad intelectual; el repositorio incluye una seccion "Sources and rights" sobre el personaje que debe consultarse antes de usos comerciales.
- Los retratos head-and-shoulders se entrenaron sin palabra clave de proporcion: no conviene anadir `game proportions` o `film proportions` en prompts de retrato.
- El LoRA aprende la cara y el pelo pero no la ropa: es obligatorio describir el atuendo en el prompt para un resultado coherente.
- En los modelos Turbo el efecto puede ser mas intenso de lo esperado y puede requerir reducir la fuerza del adaptador.
- Los ficheros actuales solo funcionan con los pesos d62-1224 (1.0); la version beta d62-1211 requiere los ficheros de la carpeta `d62-1211/`.
- Posibles sesgos y riesgo de alucinacion: no disponible; al ser un modelo especializado en sprites de un unico personaje, la generalizacion fuera de el es limitada.
- Idioma: no disponible; las palabras clave y prompts de la model card estan en ingles.
- No se ha publicado informacion sobre cuantizaciones, contexto, benchmarks ni requisitos de hardware.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-lola-bunny-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lola
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- GitHub del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
