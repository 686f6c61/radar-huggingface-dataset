# ThalisAI/solstice-karlach-cliffgate-lora

## Resumen
Solstice Karlach Cliffgate LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art. Su proposito es incorporar el personaje Karlach Cliffgate (de Baldur's Gate 3) al modelo base: piel roja, dos cuernos grandes, cresta roja y cola, en formato sprite de 32x32 y bustos, con diversas vestimentas. El adaptador se publica en formato safetensors con licencia Apache 2.0.

El modelo resuelve un problema concreto de los pipelines de pixel art: la generacion de sprites consistentes de un personaje concreto sin reentrenar el modelo base. Al ser un LoRA de rango 16 sobre las capas de atencion y MLP, se puede cargar sobre el modelo base y aplicar con una fuerza de 1.0, manteniendo el resto de capacidades del modelo subyacente. Es relevante porque demuestra un flujo de trabajo reproducible (entrenamiento sintetico, preservacion previa del 50%, codificacion con tres text encoders distintos) para adaptar modelos generativos pequenos a personajes especificos.

La ficha se centra en el adaptador y en el modelo base referenciado (Solstice 62M), ya que la informacion disponible del adaptador es la de su model card y metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M; rango y alpha 16 en capas de atencion y MLP (bloques `all`) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible; pesos publicados en fp32 (`karlach.safetensors`) y bf16 (`karlach.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP de todos los bloques del modelo base Solstice 62M Pixel Art. Se entreno con 3.000 pasos (3.000 de 3.000), AdamW con learning rate 2e-4, 100 pasos de warmup y luego constante, batch de 16, con mirroring activado. Se aplico un 50% de preservacion previa (prior preservation) usando dibujos del propio modelo base sobre las mismas captions de entrenamiento pero sin el nombre del personaje, para reducir el olvido de conceptos no relacionados.

Los datos de entrenamiento son sprites sinteticos de Krea 2 (cuerpo completo, waist-up, busto y retrato), con aproximadamente una decima parte reservada para validacion. Cada caption de entrenamiento se codifico con uno de tres text encoders elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. El adaptador se publica con su rango completo de entrenamiento. La model card indica que funciona tanto con el modelo Regular (normal) como con Turbo, y con los text encoders Prism 60M, Prism 140M y T5Gemma 2B.

## Capacidades
- Generacion de sprites pixel art de 32x32 y bustos del personaje Karlach Cliffgate con multiples vestimentas (armadura de cuero oscuro, camisa verde, capa verde con capucha, chaqueta azul, top blanco, traje de bano turquesa).
- Control de encuadre mediante palabras clave: `portrait` (solo cara), `bust` (cabeza y hombros), `waist-up`, `full body`.
- Control de vistas: frontal, `side view, facing left`, `three-quarter view, facing front-right`, `back view, facing away`.
- Control de proporciones: `game proportions` (cabeza mas grande y cuerpo mas corto) frente a figura mas alta sin esa etiqueta. La model card advierte de no usar `film proportions`, ya que el LoRA no se entreno con esa etiqueta.
- Generalizacion a vestimentas no vistas en entrenamiento (por ejemplo, armadura de plata o impermeable amarillo) y a props como hacha de batalla o espada.
- Funciona con el modelo base en variante Regular y Turbo, y con tres text encoders distintos.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de un LLM.

## Casos de uso
- Generacion de assets para videojuegos indie: el adaptador produce sprites de 32x32 en multiples vistas (frontal, trasera, tres cuartos) y encuadres (cuerpo completo, busto, retrato) que se pueden usar directamente como hojas de sprites para un personaje jugable o NPC.
- Creacion de retratos y bustos para dialogos: con las palabras clave `bust` o `portrait` se obtienen imagenes de cabeza y hombros coherentes con el personaje, utiles para cajas de dialogo o fichas de personaje.
- Prototipado rapido de variantes de vestuario: el LoRA generaliza a vestimentas no entrenadas, lo que permite explorar disenos de armadura, ropa o accesorios sin reentrenar el adaptador.
- Ilustracion de fan art y contenido derivado: al estar bajo Apache 2.0 y entrenado sobre un personaje concreto, sirve para generar ilustraciones estilizadas en pixel art para blogs, wikis o material promocional.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador en un flujo de generacion por lotes de sprites con seeds fijas, util para producir conjuntos de imagenes consistentes.
- Experimentacion academica con LoRA y preservacion previa: el adaptador y su configuracion de entrenamiento (rango 16, 50% prior preservation, tres text encoders) sirven como caso de estudio reproducible para investigar adaptacion de modelos de difusion pequenos.
- Generacion de contenido para mods o conversiones de personajes: al soportar vistas traseras y laterales, se pueden producir las vistas necesarias para integrar el personaje en un motor 2D.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 62M de parametros y el adaptador es un LoRA de rango 16, por lo que la huella es reducida; los pesos del adaptador se publican en fp32 y bf16 (el bf16 ocupa la mitad).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base (62M), es previsible que quepa en GPU consumer, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible de forma explicita; el tamano del modelo base sugiere que si, pero no hay datos confirmados.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y el nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image).
- Latencia y throughput estimados: no disponibles. La model card indica que la variante Regular con T5Gemma 2B es mas lenta que Turbo con Prism 60M, y que Turbo usa 20 pasos.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de pixel art para personajes concretos sobre modelos de difusion pequenos).

## Limitaciones y advertencias
- Los dos cuernos se dibujan completos, por lo que falta el cuerno roto caracteristico del personaje.
- La capucha de la capa permanece bajada.
- Las vistas traseras suelen omitir la cola (solo la capa la muestra en el showcase); en la vista frontal de cine del traje de bano la cola flota junto a la pierna.
- En Turbo con Prism 60M, las vistas traseras con `game proportions` salen casi tan altas como las que no llevan esa etiqueta, y el traje de bano ignora `game proportions` en la vista frontal.
- El tono de piel es mas rojo con Prism 60M y mas naranja con T5Gemma 2B.
- Hay que mantener la fuerza en 1.0: a 0.5 el personaje se convierte en una persona normal sin cuernos ni piel roja.
- No usar `film proportions`: el LoRA no se entreno con esa etiqueta y suele recuperar la cabeza grande.
- En prompts sin el nombre del personaje, un diablo rojo puede adquirir cresta roja y a veces cola; para otros diablos conviene usar el modelo base.
- Riesgo de sesgo y alucinacion: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios). El modelo base y el text encoder T5Gemma 2B tienen sus propias condiciones; la model card indica que T5Gemma 2B es una descarga con acceso restringido (gated).
- Caveat para produccion: el adaptador esta entrenado sobre datos sinteticos y su consistencia depende de la fuerza, el text encoder y la variante (Regular o Turbo); conviene fijar seeds y validar las vistas traseras y el traje de bano.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-karlach-cliffgate-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=karlach
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
