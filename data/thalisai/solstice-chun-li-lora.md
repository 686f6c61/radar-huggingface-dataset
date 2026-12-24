# ThalisAI/solstice-chun-li-lora

## Resumen

Solstice Chun-Li LoRA es un adaptador LoRA de bajo rango para el modelo de generación de imágenes pixel art Solstice 62M, desarrollado por ThalisAI. Su propósito es especializar el modelo base en la generación de sprites y retratos pixel art del personaje Chun-Li (Street Fighter, Capcom) en resolución 32×32, con seis conjuntos de vestuario distintos y control sobre proporciones (estilo videojuego o estilo película).

El adaptador se entrenó sobre 265 sprites sintéticos (84 de ellos retratos) generados con Krea 2, con rango y alpha 16 aplicados a las capas de atención y MLP, y un 50 % de preservación previa (prior preservation) para reducir el olvido catastrófico del modelo base. Funciona tanto con el modo Regular como con Turbo del modelo base, y se distribuye en dos formatos de precisión: fp32 y bf16.

Es relevante porque muestra un caso de uso muy concreto de fine-tuning ligero sobre modelos de difusión pequeños (62M de parámetros), orientado a la generación de assets pixel art para videojuegos con control de identidad de personaje, y porque documenta de forma explícita las implicaciones legales de entrenar adaptadores sobre personajes con derechos de autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image Solstice 62M |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes) |
| Tipos de cuantización | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 (sobre los pesos del adaptador) |
| Formato de pesos | safetensors (`chun-li.safetensors` fp32 y `chun-li.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M, un modelo de difusión text-to-image especializado en pixel art a 32×32. Se entrenó durante 1.250 pasos de un total planificado de 2.000, con una pérdida de validación que descendió de 0,1766 a 0,1104.

El conjunto de entrenamiento consta de 301 sprites sintéticos generados con Krea 2: 265 sprites de entrenamiento (incluidos 84 retratos) y 36 reservados para validación. Se aplicó un 50 % de prior preservation para mitigar el drift sobre prompts no relacionados. La model card reporta que, sobre 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +3,52 % respecto al modelo base, una medida de drift y no de fidelidad al personaje.

El adaptador se activa colocando el token `Chun-Li` al inicio del prompt y funciona con fuerza 1,0 tanto en el modo Regular como en el Turbo del modelo base. La generación se realiza mediante `generate.py` del repositorio base o mediante el nodo LoRA de Pixel Art Nodes para ComfyUI.

## Capacidades

- Generación de sprites pixel art a 32×32 de Chun-Li en seis vestuarios distintos (qipao azul con ribetes dorados, túnica blanca y azul, chaqueta deportiva roja, cheongsam negro, qipao azul con abertura lateral y top halter blanco y azul).
- Generación de retratos (cabeza y hombros) y figuras de cuerpo completo.
- Control de proporciones mediante etiquetas en el prompt: `game proportions` (cabeza más grande, cuerpo más corto) y `film proportions` (figura más alta); sin ninguna de las dos se generan retratos.
- Control de vista: frontal, tres cuartos, trasera, etc., mediante descriptores textuales.
- Compatibilidad con los modos Regular y Turbo del modelo base Solstice 62M.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.

## Casos de uso

- Generación de sprites para videojuegos indie: el adaptador produce sprites 32×32 de Chun-Li en seis vestuarios y múltiples vistas, adecuados como assets de prototipado o de juegos de estilo retro con permiso legal para usar el personaje.
- Creación de hojas de personaje (character sheets): combinando proporciones `game proportions` y `film proportions` con vistas frontales, traseras y retratos se pueden generar hojas de referencia coherentes para diseño de personajes.
- Prototipado rápido de arte pixel art: al funcionar también en modo Turbo, permite iterar prompts y semillas en segundos para explorar variantes de vestuario y pose antes de encargar arte final.
- Automatización de pipelines de assets en ComfyUI: el nodo LoRA de Pixel Art Nodes permite integrar la generación en flujos de trabajo por lotes para producir variantes de un mismo personaje con semillas controladas.
- Demostración de fine-tuning ligero: el repositorio incluye `train-config.json` y la configuración de entrenamiento, lo que lo convierte en un ejemplo reproducible de LoRA sobre modelos de difusión pequeños para investigación.
- Exploración de espacios de prompts y embeddings: los enlaces a LoRA Atlas y Embedding Atlas permiten inspeccionar cómo responde el adaptador a distintos prompts y comparar con el modelo base.
- Evaluación de drift y preservación previa: los controles sin el nombre del personaje publicados en la model card sirven como caso de estudio de cómo el prior preservation afecta a prompts no relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible. La model card únicamente reporta métricas de entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida de validación (inicio → fin) | 0,1766 → 0,1104 |
| Cambio de pérdida en 256 sprites sin el nombre | +3,52 % respecto al modelo base |
| Pasos de entrenamiento | 1.250 de 2.000 planificados |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parámetros, el requisito dominante es el del modelo base Solstice 62M, que no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño del modelo base (62M) es razonable esperar que quepa en GPU de consumo, pero no hay confirmación en la documentación.
- Opciones de despliegue: `generate.py` del repositorio del modelo base (PyTorch) y el nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador está diseñado específicamente para el modelo base Solstice 62M de ThalisAI, y no se han publicado comparativas con otros adaptadores de personajes ni con otros modelos de pixel art.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Chun-Li LoRA | LoRA sobre base de 62M | No aplica | Apache 2.0 (adaptador) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Derechos de personaje: Chun-Li es un personaje de Street Fighter propiedad de Capcom. El repositorio no está afiliado ni respaldado por Capcom, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, su nombre ni su semejanza. Es imprescindible revisar las normas aplicables antes de cualquier uso comercial.
- Sesgos y fidelidad: la model card advierte de que los abrigos de invierno a veces se interpretan como conjuntos rojos simples, y que los moños dobles y las cintas cargan gran parte del parecido en los retratos; un vestuario azul puede evocar las cintas incluso sin el nombre del personaje.
- Drift sobre prompts no relacionados: el adaptador introduce un cambio de pérdida del +3,52 % en sprites ordinarios sin el nombre, por lo que puede alterar ligeramente la generación de contenido no relacionado con el personaje.
- Entrenamiento incompleto: el adaptador se detuvo en el paso 1.250 de 2.000 planificados, por lo que no se ha completado el ciclo de entrenamiento previsto.
- Resolución limitada: el modelo está especializado en 32×32 píxeles; no se documenta soporte para resoluciones mayores.
- Idioma: los ejemplos de prompt están en inglés y no se documenta soporte multilingüe.
- Licencias de terceros: las licencias de Krea 2 y del pixel-art LoRA de ThalisAI aplican por separado a esas herramientas; no se usó ningún adaptador de personaje de terceros.
- Datos sintéticos: todo el entrenamiento se realizó con imágenes sintéticas generadas para esta ejecución; no se incluyen fotogramas de juego ni imágenes con derechos de autor en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-chun-li-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=chun-li
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Pixel-art LoRA de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
