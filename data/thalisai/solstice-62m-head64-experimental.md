# ThalisAI/solstice-62m-head64-experimental

## Resumen

Solstice 62M 64 px Head (Experimental) es una cabeza de ampliación de 2,48 millones de parámetros que se acopla al modelo de generación de sprites pixel art Solstice 62M para producir imágenes de 64×64 píxeles a partir de las de 32×32. Lo desarrolla ThalisAI (thalismind) y se publica bajo licencia Apache 2.0 como versión experimental-1, fechada el 15 de diciembre de 2026. No es un modelo independiente: funciona exclusivamente en cascada sobre el modelo base congelado Solstice 62M (release d62-1211 Regular).

El problema que resuelve es el salto de resolución en pixel art sin perder el diseño original. En lugar de reentrenar un modelo completo de 64 px, la cabeza ejecuta el modelo de 32 px congelado sobre la imagen ruidosa reducida a la mitad y añade capas nuevas antes y después para predecir el detalle fino. Un mecanismo de anclaje (anchoring) sustituye la media 2×2 de la estimación por el sprite de 32 px durante el primer 75 % del muestreo, de modo que la forma, la pose, los colores y la vista se conservan exactamente y la cabeza solo rellena el detalle de 64 px.

Es relevante ahora porque demuestra una técnica de cascada de bajo coste (2,48 M de parámetros adicionales) para escalar modelos de difusión pequeños en dominios de resolución fija, y porque el propio autor reconoce sus límites: se entrenó con arte de 32 px ampliado, no con arte real de 64 px, por lo que mejora curvas y diagonales pero añade poco detalle interior nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de difusion en cascada sobre el modelo congelado Solstice 62M (d62-1211 Regular); capas nuevas antes y despues del modelo de 32 px |
| Parametros totales | 2,48 M (solo la cabeza, `head64.safetensors`, fp32); el modelo base Solstice 62M se carga aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion text-to-image; el texto se codifica con un encoder externo, por defecto T5Gemma o `prism-60m`) |
| Tipos de cuantizacion | No disponible; pesos de la cabeza en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`head64.safetensors`) |

## Arquitectura y entrenamiento

La cabeza es un módulo de difusión que envuelve al modelo de 32 px congelado. El proceso de cascada tiene cuatro pasos: (1) el modelo d62-1211 Regular dibuja el sprite de 32 px con 30 pasos Heun y guidance 4, partiendo de un ruido que es la media 2×2 del ruido de la etapa de 64 px; (2) la cabeza ejecuta el modelo de 32 px congelado sobre la imagen ruidosa de 64 px reducida 2× (coincidencia exacta con el nivel de ruido del modelo de 32 px) y predice la salida de 32 px ampliada 2× más una corrección; (3) durante el primer 75 % del muestreo (t ≥ 0,25) se ancla la media 2×2 de la estimación al sprite de 32 px; (4) se aplica un palette snap que mueve cada píxel al color más cercano de la paleta limpia del sprite de 32 px (la salida cruda tiene unas 1.500 tonalidades ligeramente distintas).

El entrenamiento usó 10.000 sprites generados por Solstice 62M (d62-1211 Regular) a partir de captions variados. Cada sprite se fusionó en color y se amplió 2× con escaladores de pixel art (nearest neighbour, EPX o Eagle, elegidos al azar), con fusión de paleta, adelgazamiento de contornos de 1 px y ligeros acentos de luces y sombras. Los captions son los prompts con los que se dibujaron los sprites. Una cabeza entrenada del mismo modo con 100.000 sprites ampliados hechos con Krea 2 y el LoRA de pixel art del autor se veía igual en la cascada, aunque esta resultó algo más fiel en pruebas sin anclaje. La receta completa de entrenamiento aparece truncada en la información disponible.

## Capacidades

- Generación text-to-image de sprites pixel art de 64×64 píxeles a partir de un prompt de texto, siempre a través de un sprite intermedio de 32×32.
- Ampliación de un sprite de 32×32 existente a 64×64 mediante la opción `--init-32`, describiendo el sprite en el prompt.
- Conservación exacta del diseño del sprite de 32 px: forma, pose, colores y vista.
- Suavizado de curvas, diagonales y formas redondas (pasos de 1 px donde una ampliación 2× deja escalones de 2×2) y sombreado de un solo píxel.
- Contornos mayoritariamente de 1 px oscuro, con anillo exterior de 2 px en algunos puntos.
- Palette snap integrado para obtener pixel art plano; opciones `--raw` y `--no-snap` para conservar los colores crudos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de difusión de imagen especializado en pixel art.
- No dispone de modo thinking ni de capacidades multilingües documentadas.

## Casos de uso

- Generación de assets para videojuegos indie: producir sprites de 64×64 coherentes con un diseño de 32 px ya aprobado, usando `--init-32` para ampliar el sprite existente y mantener exactamente la pose y la paleta.
- Prototipado rápido de personajes y objetos: generar primero el sprite de 32 px con Solstice 62M y obtener en la misma pasada la versión de 64 px para evaluar el diseño a mayor resolución antes de encargar arte definitivo.
- Ampliación de sprites heredados: subir sprites de 32×32 de proyectos antiguos a 64×64 con curvas más suaves que una ampliación nearest neighbour, describiendo el sprite en el prompt.
- Creación de hojas de sprites para prototipos de juego: con ~15 segundos por sprite en GPU CUDA (incluida la carga de modelos), es viable generar lotes pequeños de sprites con semillas fijas y comparar variantes.
- Pruebas de concepto de cascadas de difusión: servir como ejemplo reproducible de cómo una cabeza pequeña (2,48 M de parámetros) puede escalar un modelo de difusión congelado en un dominio de resolución fija, útil para investigación en eficiencia.
- Generación de iconos y objetos pixel art para interfaces retro: pociones, cofres, llaves y similares a 64×64 con paleta plana gracias al palette snap, adecuados para menús o inventarios de juegos con estética pixel art.
- Evaluación comparativa de escaladores: comparar la salida de la cascada frente a nearest neighbour, EPX o Eagle sobre los mismos sprites de 32 px, ya que el autor documenta ejemplos con esas tres técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que el modelo se juzgó únicamente a ojo sobre hojas fijas de sprites.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la cabeza pesa 2,48 M de parámetros en fp32 (unos 10 MB) y el modelo base Solstice 62M se carga aparte, por lo que el grueso del consumo corresponde al modelo de 62 M y al encoder de texto.
- GPU recomendadas: no disponible; el autor solo indica que se ha probado en CUDA.
- Cabe en GPU consumer: no disponible; no se especifica el modelo mínimo probado.
- Opciones de despliegue: scripts propios `cascade64.py` y `head64.py` con PyTorch, transformers, safetensors, numpy y pillow; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: aproximadamente 15 segundos por sprite en una GPU CUDA, incluida la carga de los modelos.
- El encoder de texto se selecciona como en `generate.py`; `--text-encoder prism-60m` evita la descarga con gated de T5Gemma, aunque no se ha probado con la cabeza.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (cabezas de ampliación en cascada para pixel art). Como referencia interna del propio proyecto, el autor menciona una cabeza entrenada con 100.000 sprites ampliados hechos con Krea 2 y su LoRA de pixel art, que se veía igual en la cascada pero algo menos fiel sin anclaje; no hay datos públicos de benchmarks para comparar.

## Limitaciones y advertencias

- Experimental: juzgado solo a ojo sobre hojas fijas; es un paso modesto sobre una ampliación 2× cuidadosa, no un modelo de 64 px.
- Entrenado con arte de 32 px ampliado, no con arte real de 64 px: añade poco detalle interior nuevo y muchos rellenos siguen leyéndose como bloques de 2×2. El autor indica que una versión entrenada con detalle real de 64 px está en progreso.
- Solo funciona con el modelo Regular d62-1211: los modelos Turbo (destilados) no se han probado y `cascade64.py` los rechaza; otras releases de Solstice no encajan.
- Las imágenes son únicamente de 64×64 y solo se producen a través del sprite de 32 px.
- Sin el palette snap la salida es moteada y tiene demasiados colores.
- Muestreada libremente desde ruido, la cabeza cambia los diseños (poses, props, vistas); siempre debe usarse en cascada con anclaje.
- Probado solo en CUDA.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Solstice 62M y el encoder de texto (T5Gemma, con descarga gated) tienen sus propias condiciones que deben verificarse.
- Riesgo de alucinación de detalle: la cabeza puede introducir sombreado de un solo píxel y contornos de 2 px no presentes en el diseño original; el anclaje con `--anchor-until 0.5` permite cambiar pequeños detalles como el color de una boca.
- No hay información sobre sesgos ni sobre idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-62m-head64-experimental
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- GitHub del autor: https://github.com/thalismind
