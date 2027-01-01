# ThalisAI/solstice-bloodrayne-lora

## Resumen

Solstice BloodRayne LoRA es un adaptador LoRA de generación de texto a imagen desarrollado por ThalisAI, diseñado para añadir el personaje BloodRayne al modelo base Solstice 62M Pixel Art. El adaptador permite generar sprites y retratos en estilo pixel art de 32×32 píxeles con cinco conjuntos de vestuario distintos y varias vistas (frontal y trasera de juego, frontal y trasera cinematográfica, y retrato). El modelo está etiquetado con el pipeline `text-to-image` y se distribuye bajo licencia Apache 2.0 en formato safetensors.

El LoRA funciona tanto con la variante Regular como con Turbo del modelo base, y es compatible con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B. La fuerza recomendada de partida es 1.0, colocando la palabra clave `BloodRayne` al inicio del prompt. El repositorio ocupa 0.0 GB y registra 10 likes en Hugging Face, sin descargas contabilizadas en el momento de la consulta.

Su relevancia radica en que demuestra un flujo de trabajo de ajuste fino ligero (LoRA de rango 16) sobre un modelo de difusión de solo 62 millones de parámetros orientado a pixel art, lo que permite personalización de personajes con requisitos de cómputo muy reducidos y despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión de texto a imagen Solstice 62M Pixel Art |
| Parametros totales | No disponible (el modelo base tiene 62M; el adaptador se entrenó a rango y alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusión de texto a imagen) |
| Tipos de cuantizacion | No disponible; se publican pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts del ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bloodrayne.safetensors` en fp32 y `bloodrayne.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M Pixel Art. Se entrenó sobre sprites sintéticos generados con Krea 2, reservando aproximadamente una octava parte del conjunto para validación. El entrenamiento empleó preservación previa del 50% (sprites ordinarios generados por el modelo base 1.0 sin la palabra clave del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y después constante), tamaño de lote 16 y aumento de datos mediante espejado horizontal. Los pesos se publican a su rango completo de entrenamiento.

Cada pie de imagen de entrenamiento fue codificado por uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. Esta estrategia de codificación mixta permite que un mismo LoRA funcione con los tres codificadores en inferencia. El adaptador está pensado para aplicarse sobre las variantes Regular (modelo profesor) y Turbo (modelo estudiante de 20 pasos) del modelo base.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje BloodRayne en cinco conjuntos de vestuario: cuero negro con paneles rojos, abrigo largo granate, chaqueta militar marfil, vestido de satén carmesí y corsé de cuero negro.
- Generación de vistas específicas: cuerpo completo frontal y trasero con proporciones de juego, cuerpo completo frontal y trasero con proporciones cinematográficas, y retrato de cabeza y hombros.
- Control de proporciones mediante indicaciones textuales (`game proportions` para cabeza más grande y cuerpo más corto, `film proportions` para figura más alta, o ninguna para retratos).
- Compatibilidad con los modos Regular y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Integración con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base (que añade automáticamente el prefijo de pixel art).
- Funcionamiento con fuerza de LoRA configurable, recomendándose 1.0 como valor de partida.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.

## Casos de uso

- Generación de hojas de sprites para videojuegos 2D: el adaptador produce vistas frontales y traseras con proporciones de juego, lo que permite montar animaciones o sprites de personaje para motores 2D sin modelado manual, con salida de 32×32 píxeles directamente utilizable.
- Creación de retratos y avatares de personaje: la vista de retrato con indicaciones de vestuario permite generar iconos de diálogo o avatares para interfaz de juego con coherencia de personaje entre expresiones y atuendos.
- Prototipado rápido de vestuario y variantes de personaje: los cinco conjuntos de ropa predefinidos y la posibilidad de describir variaciones en el prompt permiten explorar alternativas de diseño antes de encargar arte final.
- Integración en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar en grafos de generación por lotes para producir catálogos de sprites controlados por semilla y prompt.
- Pruebas de preservación de personaje en prompts no relacionados: el autor documenta cómo el adaptador afecta a prompts sin la palabra clave (por ejemplo, cambios de pelo y armadura en figuras no relacionadas), lo que resulta útil para estudiar el grado de "fuga" de un LoRA de personaje.
- Generación en equipos de gama de consumo: al ser un adaptador LoRA sobre un modelo base de 62M de parámetros, puede ejecutarse en GPU modestas, lo que lo hace adecuado para talleres educativos o demostraciones de ajuste fino ligero de modelos de difusión.
- Evaluación comparativa de codificadores de texto: el diseño con codificación mixta (T5Gemma 2B, Prism 60M, Prism 140M) permite comparar cómo cada codificador interpreta los mismos prompts de personaje en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí documenta observaciones cualitativas del autor: la coleta del personaje puede situarse más alta en el retrato con corsé, las poses de carrera a veces parecen estáticas y las cuchillas del antebrazo son poco fiables. También se documenta que el adaptador altera ligeramente prompts sin la palabra clave (una mujer pelirroja en ambas semillas con piel más oscura, pelo más rojo en un músico, armadura más completa en un caballero).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 62M de parámetros y el adaptador se ofrece en fp32 y bf16, lo que sugiere requisitos muy bajos, pero no se cuantifica.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no se especifica; por el tamaño del modelo base (62M) y el formato bf16, es plausible que quepa en GPU de consumo, pero es una estimación no confirmada en la documentación.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI y script `generate.py` del modelo base (requiere completar la configuración del repositorio base). No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de difusión de texto a imagen.
- Latencia y throughput estimados: no disponibles; se menciona que el modo Regular con T5Gemma 2B es más lento que Turbo 20-step con Prism 60M, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice BloodRayne LoRA | Adaptador LoRA (rango 16) sobre base de 62M | No aplica | Sin benchmarks publicados; evaluación cualitativa en model card | Apache 2.0 | Hugging Face, ComfyUI vía Pixel Art Nodes |
| Solstice 62M Pixel Art (modelo base) | 62M | No aplica | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (`ThalisAI/solstice-62m-pixel-art`) |
| Alternativas de personalización de personaje pixel art | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros adaptadores LoRA equivalentes de pixel art en la información proporcionada para establecer una comparativa cuantitativa; el único punto de referencia documentado es el propio modelo base, frente al que el adaptador añade el personaje BloodRayne con sus cinco vestuarios.

## Limitaciones y advertencias

- Los sesgos conocidos no están documentados en la información disponible.
- Riesgo de alucinación y artefactos: el autor reconoce que la coleta puede aparecer más alta en el retrato con corsé, que las poses de carrera a veces parecen estáticas y que las cuchillas del antebrazo no se generan de forma fiable.
- El adaptador contamina prompts no relacionados: con prompts que no mencionan el personaje se observan cambios como piel más oscura en una mujer pelirroja o armadura más completa en un caballero, lo que exige revisar los resultados en usos que combinen el LoRA con indicaciones ajenas al personaje.
- Los vestuarios alternativos (columnas 2 a 5) son variaciones creativas del autor, no diseños canónicos del personaje.
- Limitaciones de idioma y de contexto: no disponibles; todos los ejemplos documentados están en inglés y no se indica soporte de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propio repositorio.
- Caveats para producción: el modelo no documenta benchmarks, latencias ni requisitos de hardware cuantificados; se debe validar la calidad de salida de forma empírica antes de integrarlo en un pipeline.
- La disponibilidad del codificador T5Gemma 2B requiere un descarga con control de acceso (gated download), lo que puede complicar despliegues automatizados.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-bloodrayne-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=bloodrayne
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
