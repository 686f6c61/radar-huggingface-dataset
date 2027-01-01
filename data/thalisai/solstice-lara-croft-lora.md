# ThalisAI/solstice-lara-croft-lora

## Resumen

Solstice Lara Croft LoRA es un adaptador LoRA de bajo rango para generación de imágenes de pixel art, desarrollado por ThalisAI y publicado el 16 de diciembre de 2026. Se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusión de 62 millones de parámetros especializado en sprites de 32×32 píxeles, y permite reproducir de forma consistente al personaje Lara Croft en siete atuaciones distintas y en cinco vistas (frontal y trasera de juego, frontal y trasera cinematográfica, y retrato).

El adaptador pesa 0,1 GB en el repositorio y se distribuye en safetensors en precisión fp32 y bf16. Su relevancia reside en que demuestra un flujo de personalización de personajes sobre un modelo de difusión muy pequeño (62M), entrenado con datos sintéticos y compatible con distintos codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B) y con los modos Regular y Turbo del modelo base. Esto lo hace interesante para pipelines de generación de assets pixel art en local con requisitos de hardware muy reducidos.

La ficha documenta el adaptador (no el modelo base), por lo que muchos datos de arquitectura y entrenamiento del backbone no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango y alpha 16) sobre modelo de difusión text-to-image Solstice 62M |
| Parametros totales | No disponible (repo de 0,1 GB; backbone de 62M parámetros según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (archivos `lara.safetensors` y `lara.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atención y MLP del modelo base Solstice 62M, un modelo de difusión text-to-image orientado a sprites de 32×32 píxeles. El entrenamiento del adaptador emplea sprites sintéticos generados con Krea 2 como datos de entrenamiento, con aproximadamente un octavo del conjunto reservado para validación. Se aplicó un 50 % de preservación previa (prior preservation) para reducir el desplazamiento del modelo base en prompts no relacionados con el personaje.

El adaptador funciona tanto con la variante Regular (checkpoint teacher) como con la variante Turbo (checkpoint student de 20 pasos) del modelo base, y es compatible con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO (en un modelo de difusión esta última técnica no aplica de forma estándar).

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles del personaje Lara Croft en cinco vistas: frontal de juego, trasera de juego, frontal cinematográfica, trasera cinematográfica y retrato de cabeza y hombros.
- Siete atuaciones controlables mediante prompt: camiseta de tirantes verde azulada con pantalón corto marrón, chaqueta bomber de cuero marrón con cuello de piel, neopreno negro y azul oscuro, camisa blanca de manga larga, tirantes gris oscuro verdoso con equipo de escalada, bikini negro y verde azulada, y top deportivo gris.
- Control de proporciones mediante el prompt: `game proportions` (cabeza más grande y cuerpo más corto) y `film proportions` (figura más alta); sin modificador se generan retratos.
- Encadenamiento de prompts de atuación y vista mediante texto en lenguaje natural; el autor documenta los prompts exactos de las siete atuaciones.
- Compatibilidad con los modos Regular y Turbo del modelo base y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Integración con ComfyUI mediante el nodo LoRA del paquete Pixel Art Nodes.
- No dispone de tool calling, razonamiento multi-paso, ni capacidades de audio o vídeo (es un adaptador de generación de imagen).

## Casos de uso

- Generación de assets para videojuegos 2D: producción de sprites de 32×32 de un personaje concreto en varias vistas y atuaciones, listos para integrar en hojas de sprites de un juego indie. La consistencia entre vistas y atuaciones se consigue fijando el trigger `Lara Croft` y los prompts documentados por el autor.
- Prototipado rápido de personajes en estudios pequeños: con un modelo base de 62M y un adaptador de 0,1 GB, el ciclo de iteración visual es muy corto y puede ejecutarse en equipos modestos, lo que permite explorar variaciones de vestuario antes de encargar arte definitivo.
- Creación de retratos pixel art para fichas de personaje o interfaces de juego: la variante de retrato (`head-and-shoulders portrait`) genera bustos coherentes con las siete atuaciones, útiles para diálogos o menús.
- Evaluación de técnicas de personalización LoRA: el adaptador sirve como caso de estudio reproducible para investigar prior preservation (50 % en este caso), compatibilidad de adaptadores con distintos codificadores de texto y comportamiento en prompts no relacionados.
- Generación de imágenes para redes sociales o contenido retro: los sprites de 32×32 pueden ampliarse con reescalado nearest-neighbor para publicaciones de estética pixel art sin coste de entrenamiento adicional.
- Docencia y demostraciones de difusión de bajo parámetro: el conjunto modelo base 62M + LoRA permite explicar el funcionamiento de LoRA y de la difusión text-to-image en hardware convencional, con ejemplos controlados de siete atuaciones y cinco vistas.
- Automatización de contenido mediante ComfyUI: el nodo LoRA de Pixel Art Nodes permite integrar la generación en flujos por lotes para producir variantes de un mismo personaje con semillas y prompts parametrizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,1 GB y el modelo base declarado tiene 62M de parámetros, por lo que el conjunto cabe holgadamente en cualquier GPU de consumo actual (el autor no publica cifras de VRAM).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del backbone (62M), no se requieren GPU de centro de datos (A100, H100).
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, incluida RTX 4090; el autor no detalla modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (con `--lora` y `--text-encoder`), y nodo LoRA del paquete ComfyUI `comfyui-pixel-art-nodes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput estimados: no disponibles. El autor indica que el modo Regular con T5Gemma 2B es más lento y de mayor calidad que el modo Turbo de 20 pasos con Prism 60M, pero no publica tiempos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de adaptadores LoRA comparables para pixel art ni de resultados cuantitativos que permitan una comparación numérica. Se incluye la única referencia directa disponible (el propio modelo base) como punto de comparación cualitativo.

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lara Croft LoRA | LoRA sobre Solstice 62M | Adaptador de 0,1 GB; backbone 62M | Sprites 32×32 | Apache-2.0 | Hugging Face |
| Solstice 62M pixel art (base) | Modelo de difusión text-to-image | 62M | Sprites 32×32 | No disponible | Hugging Face |
| Alternativas de mismo tamano o tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el personaje y sus atuaciones reflejan la representación de la franquicia de origen y los datos sintéticos usados en el entrenamiento.
- Riesgo de alucinación y artefactos: el autor advierte de que la trenza es más visible que la mochila pequeña en vistas traseras, que un abrigo de invierno puede parecer armadura y que algunas vistas frontales giran ligeramente hacia un lado. Además, sin el trigger `Lara Croft`, el prompt de control de la camiseta verde azulada sigue produciendo a Lara, lo que indica contaminación del adaptador hacia conceptos no deseados.
- Limitaciones de contexto o idioma: no disponibles; los prompts de ejemplo están en inglés y se recomienda colocar `Lara Croft` al principio del prompt.
- Restricciones de licencia: el adaptador se publica bajo Apache-2.0, pero no se indica la licencia del modelo base (ThalisAI/solstice-62m-pixel-art), que debe verificarse antes de uso comercial. El codificador T5Gemma 2B es una descarga con acceso restringido (gated).
- Caveats para producción: el adaptador está entrenado sobre datos sintéticos de Krea 2, con un octavo reservado a validación; no se publican métricas de calidad ni de fidelidad. La fuerza recomendada es 1.0; los resultados presentados corresponden a 20 pasos en modo Turbo con Prism 60M y semillas 0 y 1. No hay datos de latencia, throughput ni robustez ante prompts fuera de dominio más allá de las pruebas cualitativas del autor. El repositorio tiene 0 descargas en el momento de la consulta, lo que reduce la evidencia de uso comunitario.
- Idiomas soportados por el codificador de texto: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-lara-croft-lora
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.bf16.safetensors
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lara
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
