# ThalisAI/solstice-poison-ivy-lora

## Resumen

Solstice Poison Ivy LoRA es un adaptador de bajo rango (LoRA) para el modelo de generación de imágenes píxel art ThalisAI/solstice-62m-pixel-art, desarrollado por ThalisAI. Su función es especializar el modelo base en la generación de sprites de 32×32 y retratos de un personaje concreto, Poison Ivy, en seis conjuntos de vestuario distintos y en dos proporciones de figura (game y film). El adaptador se publica bajo licencia Apache 2.0 y usa pesos en formato safetensors.

El modelo es relevante en el contexto de la generación de arte píxel asistida por IA porque demuestra un flujo de especialización reproducible sobre un modelo base pequeño (62 millones de parámetros), con un conjunto de entrenamiento sintético explícito (266 sprites de entrenamiento y 38 de validación) y una métrica de deriva medida sobre el modelo base. La versión documentada es v2 y el adaptador funciona tanto con la variante Regular como con la variante Turbo del modelo base.

La información disponible no especifica el número de parámetros del adaptador ni la longitud de contexto (no aplica a un modelo de difusión de imágenes). El repositorio ocupa 0.0 GB según Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo text-to-image base Solstice 62M pixel-art; rango y alpha 16, capas de atención y MLP |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes) |
| Tipos de cuantizacion | No disponible; se ofrecen pesos fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M pixel-art. Se entrenó con 266 sprites sintéticos de entrenamiento (84 de ellos retratos) generados con Krea 2, más 38 sprites reservados para validación, sobre un total de 304 sprites sintéticos. La configuración incluye una preservación del prior del 50% y se detuvo en el paso 1.500 de 2.000. La pérdida de validación descendió de 0,1153 a 0,0692. Sobre 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +3,36% respecto al modelo base, métrica que mide deriva y no similitud.

La configuración de entrenamiento está publicada en `train-config.json`. El adaptador está pensado para usarse con el nodo LoRA de Pixel Art Nodes o mediante el script `generate.py` del repositorio del modelo base, que añade automáticamente el prefijo de píxel art. Funciona con las variantes Regular (normal) y Turbo del modelo base, con una fuerza recomendada de inicio de 1.0 y la etiqueta `Poison Ivy` al principio del prompt.

## Capacidades

- Generación de sprites de 32×32 y retratos de un personaje concreto (Poison Ivy) en seis conjuntos de vestuario predefinidos.
- Control de proporciones mediante etiquetas de prompt: `game proportions` (cabeza más grande y cuerpo más corto), `film proportions` (figura más alta) o ninguna para retratos.
- Control de punto de vista: vistas frontales, traseras, de tres cuartos, cuerpo completo y retratos de cabeza y hombros.
- Compatibilidad con el modelo base en variantes Regular y Turbo.
- Condicionamiento por texto en inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Prototipado de personajes para videojuegos independientes: genera sprites de 32×32 en múltiples vistas y vestuarios a partir de prompts de texto, lo que permite iterar diseños de personaje sin trabajo manual de píxel art.
- Generación de hojas de personaje consistentes: el adaptador produce el mismo personaje en seis conjuntos de vestuario y cuatro vistas por columna, útil para fichas de personaje o referencias de animación.
- Creación de retratos y avatares: con prompts de retrato (cabeza y hombros) y sin etiqueta de proporciones, se obtienen retratos de 32×32 para avatares, diálogos o interfaces de juego.
- Integración en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generación con el modelo base 62M en flujos de trabajo de creación de assets.
- Exploración de variantes de vestuario: la tabla de outfits documentada permite cambiar de vestuario manteniendo el personaje y la vista, útil para generar catálogos de variantes de un mismo personaje.
- Evaluación de especialización de modelos pequeños: el repositorio publica métricas de deriva (+3,36% sobre prompts no relacionados) y comparativas con el modelo base, lo que sirve como caso de estudio reproducible para investigar LoRA sobre modelos de difusión de 62M parámetros.
- Generación de assets para prototipos de juegos retro: el formato 32×32 y las vistas traseras y frontales encajan con assets de juegos 2D de estilo retro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona únicamente métricas de entrenamiento: pérdida de validación de 0,1153 a 0,0692 y un cambio de pérdida del +3,36% sobre 256 sprites ordinarios sin el nombre del personaje respecto al modelo base, métrica que el propio autor describe como medida de deriva y no de similitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parámetros, la huella es la del modelo base más el adaptador, que se ofrece en fp32 y bf16 (bf16 con la mitad de tamaño).
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No se indica explícitamente; por el tamaño del modelo base (62M), es previsible que sí, pero no hay dato confirmado en la información disponible.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI y script `generate.py` del repositorio del modelo base, con la opción `--lora`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de personajes sobre modelos text-to-image de 62M). El propio repositorio incluye una comparativa visual con su modelo base (ThalisAI/solstice-62m-pixel-art) usando los mismos prompts y semillas, pero no con modelos de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible como métrica; el autor advierte de que los prompts de armadura a veces giran al personaje hacia el visor, y que el pelo largo oculta buena parte de la espalda, lo que complica distinguir la falda corta de hoja de la falda asimétrica larga.
- Limitaciones de idioma: los idiomas soportados no están disponibles; los prompts documentados están en inglés.
- Restricciones de licencia: la licencia Apache 2.0 cubre únicamente los pesos del adaptador. No otorga derechos sobre el personaje, el nombre ni la imagen, y el proyecto no está respaldado por los titulares de los derechos.
- Caveat para producción: el adaptador se entrenó sobre sprites sintéticos (Krea 2) y la métrica de deriva (+3,36%) mide cambio en prompts no relacionados, no fidelidad; no hay benchmarks ni evaluación cuantitativa de la calidad del personaje generado.
- El adaptador está pensado para el modelo base ThalisAI/solstice-62m-pixel-art y no se garantiza su funcionamiento con otros modelos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-poison-ivy-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Archivo de configuración de entrenamiento: `train-config.json` (referenciado en la model card del repositorio)
- Prompts de ejemplo: `prompts.txt` (referenciado en la model card del repositorio)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio)
