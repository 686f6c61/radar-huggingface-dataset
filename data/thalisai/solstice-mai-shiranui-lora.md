# ThalisAI/solstice-mai-shiranui-lora

## Resumen

Solstice Mai Shiranui LoRA es un adaptador LoRA de bajo rango para generación de imágenes de pixel art, desarrollado por ThalisAI, que añade el personaje de Mai Shiranui (de la saga de videojuegos de lucha) al modelo base ThalisAI/solstice-62m-pixel-art. El adaptador permite generar sprites de 32×32 píxeles en múltiples vistas (cuerpo completo, busto y retrato) y con distintos atuendos, incluyendo combinaciones no vistas durante el entrenamiento. El modelo base es un modelo de difusión de 62 millones de parámetros especializado en pixel art, y el LoRA se entrena con rango 16 y alpha 16 sobre todas las capas de atención y MLP.

El lanzamiento es relevante porque demuestra un flujo de personalización de personajes con un modelo de difusión pequeño (62M de parámetros) que puede ejecutarse en hardware muy modesto, usando codificadores de texto compactos como Prism 60M y Prism 140M, además de T5Gemma 2B. El LoRA funciona con las variantes Regular y Turbo del modelo base, lo que facilita tanto la iteración rápida como la generación de mayor calidad. La licencia Apache 2.0 permite uso comercial y modificación sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión de pixel art (arquitectura del modelo base no detallada) |
| Parametros totales | LoRA de rango 16 sobre atención y MLP; parámetros totales del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de text-to-image); longitud de prompt no especificada |
| Tipos de cuantizacion | safetensors en fp32 y bf16 |
| Idiomas soportados | No disponibles (prompts en inglés según ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El LoRA se aplica como adaptador de rango 16 y alpha 16 sobre todas las capas de atención y MLP del modelo base Solstice 62M. Se entrenó con datos sintéticos: sprites generados con Krea 2 (cuerpo completo, waist-up, busto y retrato), con aproximadamente una décima parte reservada para validación. El conjunto de entrenamiento final incluyó 205 sprites nuevos en cinco atuendos no relacionados con el traje clásico, reduciendo la proporción del atuendo canónico del 71% al 38%.

El entrenamiento usó preservación de prior del 50% (dibujos del propio modelo base para los captions sin el nombre del personaje), optimizador AdamW con learning rate 2e-4 (100 pasos de warmup y luego constante), tamaño de batch 16 y espejado activado. Cada caption de entrenamiento fue codificado por uno de tres codificadores de texto elegidos al azar: T5Gemma 2B (la mitad de las filas), Prism 60M (un cuarto) y Prism 140M (un cuarto). Se publica el paso 3000 de una ejecución de 5000 pasos; la pérdida de validación pasó de 0,1915 a 0,1255 (mínimo 0,1223 en el paso 4750). Sobre 256 sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre, la pérdida cambió un +2,5% respecto al base.

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles del personaje Mai Shiranui en vistas de cuerpo completo, waist-up, busto y retrato.
- Control de proporciones mediante prompts: `game proportions` (cabeza más grande y cuerpo más corto) y `film proportions` (figura más alta).
- Control de encuadre mediante palabras clave: `portrait`, `bust`, `waist-up`, `full body`.
- Generación de múltiples atuendos: traje rojo y blanco, chaqueta negra con pantalón rojo, top blanco con pantalón negro, sudadera verde con vaqueros, impermeable amarillo con botas y bañador de dos piezas azul; también funciona con atuendos no entrenados.
- Vista frontal y trasera; en las traseras la coleta larga y la cinta blanca se muestran sobre la espalda.
- Compatibilidad con las variantes Regular y Turbo del modelo base, y con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- Activación mediante la palabra clave `Mai` al inicio del prompt, con fuerza recomendada de 1.0.

## Casos de uso

- Generación de assets para videojuegos independientes: el LoRA produce sprites de 32×32 en vistas frontales y traseras con seed fija, lo que permite crear hojas de sprites coherentes para un personaje jugable sin contratar arte manual.
- Prototipado rápido de personajes en pixel art: con el modelo Turbo y el codificador Prism 60M el ciclo de generación es corto, lo que sirve para explorar variantes de vestuario y proporciones antes de producir arte final.
- Creación de retratos y bustos para diálogos o interfaces: las palabras clave `bust` y `portrait` permiten generar avatares del personaje para cajas de diálogo o menús de selección.
- Personalización de atuendos temáticos: el LoRA generaliza a atuendos no entrenados, de modo que se pueden generar variantes estacionales o de eventos especiales (por ejemplo, ropa de invierno) manteniendo el parecido del personaje.
- Integración en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de posprocesado o ampliación de sprites en un pipeline de producción artística.
- Generación de material promocional o fan art en pixel art: con la licencia Apache 2.0 se puede publicar y distribuir el resultado sin restricciones de licencia adicionales, siempre que se respeten los derechos sobre el personaje original.
- Experimentación académica con adaptadores de bajo rango: el LoRA documenta rango, alpha, preservación de prior y métricas de deriva, lo que lo convierte en un caso reproducible para estudiar personalización en modelos de difusión pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente métricas de entrenamiento: pérdida de validación de 0,1915 a 0,1255 (mínimo 0,1223 en el paso 4750) y un cambio de pérdida de +2,5% sobre 256 sprites retenidos del modelo base sin el nombre del personaje.

## Requisitos de hardware

- El modelo base tiene 62 millones de parámetros, por lo que la inferencia cabe con holgura en GPU de consumo.
- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo base (62M) y el LoRA (rango 16), es previsible que quepa en GPUs con 4-8 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas en la model card; cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para el modelo base de 62M, pero no hay confirmación oficial.
- Opciones de despliegue: script `generate.py` del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponibles; la variante Turbo de 20 pasos es más rápida que la Regular con T5Gemma 2B, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Mai Shiranui LoRA (sobre Solstice 62M) | Base 62M + LoRA rango 16 | No aplica (text-to-image) | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Otros LoRA de personajes para modelos de difusión pequeños | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos de difusión generalistas (por ejemplo, SD 1.5) | Aproximadamente 860M | No aplica | No comparable (distinto dominio) | Distintas licencias | Amplia disponibilidad |

No se dispone de información sobre adaptadores LoRA comparables en la misma categoría (pixel art y modelos de difusión de 62M); los datos de alternativas generalistas no son directamente comparables por tamaño y dominio.

## Limitaciones y advertencias

- Algunas vistas frontales añaden una cola o fajín blanco, oscuro o azul junto a la figura, con punta roja en el atuendo rojo y blanco.
- Desde el frente, `film proportions` se ve casi igual que `game proportions`.
- El bañador de dos piezas azul se representa como una sola pieza.
- El LoRA está entrenado con un solo personaje y no está pensado para otros; la palabra clave `Mai` debe ir al inicio del prompt para activarlo.
- Los prompts de ejemplo están en inglés y no se documentan otros idiomas soportados.
- Existe riesgo de deriva respecto al modelo base en prompts no relacionados (+2,5% de cambio de pérdida en sprites retenidos), aunque el umbral considerado aceptable es inferior al 3%.
- El personaje Mai Shiranui es propiedad intelectual de SNK; la licencia Apache 2.0 cubre los pesos del modelo, pero no los derechos sobre el personaje, por lo que el uso comercial del personaje puede requerir autorización del titular.
- La model card se publica truncada en la información disponible (el apartado de métricas de entrenamiento aparece cortado), por lo que pueden faltar datos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-mai-shiranui-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=mai-shiranui
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
