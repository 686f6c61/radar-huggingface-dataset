# siliconperception/vla

## Resumen

VLA (ConvDelta, bytes) es un modelo de lenguaje a nivel de byte desarrollado por Silicon Perception, entrenado completamente desde cero en una única GPU de consumo (NVIDIA RTX 4090). Con 23,9 millones de parámetros y sin tokenizador, procesa directamente bytes UTF-8 uno por tick, lo que elimina las tablas de embeddings y de salida y concentra todos los pesos en convoluciones.

Su arquitectura combina bloques residuales ConvDelta (convoluciones 3×3 sobre una rejilla de 9×9) con memorias asociativas de 24×24 escritas mediante la regla delta con compuerta y leídas por consulta, todo con un estado de tamaño fijo de 5,4 millones de valores que no crece con la longitud de la secuencia. Está diseñado como núcleo entrenado en texto para un sistema visión-lenguaje-acción orientado a robots autónomos con latencia determinista y bajo consumo energético.

El modelo es relevante por su enfoque poco convencional: sin codificador posicional, sin normalización, sin capa de salida y con un coste computacional constante de aproximadamente 1,95 G de multiplicaciones-acumulaciones por tick. La release actual (v791, paso 4.000.000) sigue en entrenamiento y los pesos se actualizan periódicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN recurrente con bloques ConvDelta y memorias asociativas por regla delta con compuerta (gated delta rule) |
| Parametros totales | 23,9 M (24.041.404 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado fijo de 5.388.768 valores; ventana de memoria base aprendida de 0,58 a 5,5 ticks por cabeza) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere cargar mediante `vla.py` del repositorio GitHub; no es un modelo de `transformers`) |

## Arquitectura y entrenamiento

El modelo opera sobre una rejilla de 9×9 posiciones con 256 canales. La entrada es el byte actual en one-hot sobre 256, copiado a todas las posiciones de la rejilla y mezclado con una convolución 1×1 (256 → 256), lo que actúa como un embedding de byte aprendido de 256 dimensiones. Le siguen cuatro bloques residuales ConvDelta; cada uno contiene nueve capas de convolución 3×3 con ReLU (sin normalización en ningún punto del modelo), suficientes para que cada posición de la rejilla vea a todas las demás dentro del bloque, más una convolución 1×1 alrededor de un skip. A continuación, en cada posición de la rejilla, 21 cabezas de memoria asociativa de 24×24 se escriben con la regla delta con compuerta y se leen mediante una consulta. La actualización de memoria sigue la forma M ← αM(I − βkkᵀ) + βvkᵀ, con q y k de longitud unitaria, β y α calculados a partir de la entrada en cada tick, y α = exp(−2σ(g)/w) con una ventana base aprendida w por cabeza. La salida es el promedio de la última rejilla sobre las 81 posiciones, cuyos 256 valores son directamente los logits del siguiente byte, sin capa de salida con pesos.

El entrenamiento se realizó desde cero en una sola ejecución con una arquitectura única, acumulando 4.000.000 de pasos (64,0 M de bytes, 15.625 actualizaciones del optimizador) sobre el dataset HuggingFaceFW/fineweb. Cada fila entrena con ventanas de 256 ticks procesadas de forma paralela mediante un scan exacto por chunks, con el estado propagándose entre ventanas y el gradiente detenido al inicio de cada ventana. El optimizador es SGD simple. El coste computacional es constante: aproximadamente 1,95 G de multiplicaciones-acumulaciones por tick, con convoluciones que se transmiten fila a fila.

## Capacidades

- Generación de texto a nivel de byte en inglés, sin tokenizador, leyendo y escribiendo UTF-8 un byte por tick.
- Estado recurrente de tamaño fijo (5,4 M de valores) que no crece con la longitud de la secuencia.
- Memoria asociativa con ventana de olvido aprendida por cabeza (0,58 a 5,5 ticks en la release actual), ajustable byte a byte por la entrada.
- Procesamiento de secuencias largas con coste computacional constante por tick.
- Capacidad de arranque desde vacío (símbolo `<NUL>`) para generación sin prompt.
- No dispone de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en arquitecturas recurrentes sin tokenizador: el modelo sirve como banco de pruebas reproducible (entrenado en una sola RTX 4090) para estudiar reglas delta con compuerta, memorias asociativas y convoluciones sobre rejilla en lugar de atención.
- Prototipado de control embebido de baja latencia: su coste fijo de ~1,95 G de MAC por tick y su estado de tamaño constante lo hacen adecuado para experimentar con inferencia determinista en sistemas con restricciones de memoria y energía.
- Generación de texto en inglés para tareas de continuación de prompt: los ejemplos de la model card (recetas, historia, jardinería) muestran su uso mediante `vla.py --generate` con prompts en inglés.
- Estudio de compresión de modelos: al no tener tablas de embeddings ni capa de salida, permite analizar cuánta capacidad de lenguaje cabe en 23,9 M de parámetros puramente convolucionales.
- Base para un sistema visión-lenguaje-acción: es el núcleo entrenado en texto de un diseño VLA orientado a robots autónomos, por lo que sirve como punto de partida para integrar percepción (sonido, vídeo, tacto) en fases posteriores.
- Evaluación de ventanas de memoria adaptativas: las ventanas aprendidas por cabeza (0,58 a 5,5 ticks, ajustables sin límite superior) permiten experimentar con mecanismos de olvido controlado por la entrada en tareas de modelado de lenguaje a nivel de byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB y los pesos son de 23,9 M de parámetros, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo; el estado recurrente de 5,4 M de valores añade una huella mínima.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX 4090; para inferencia es suficiente cualquier GPU con soporte CUDA (el script admite `--device cuda`).
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: carga mediante `vla.py` del repositorio GitHub (tag `v791` o `main` posterior); no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput estimados: no disponibles; el coste computacional es constante de ~1,95 G de multiplicaciones-acumulaciones por tick (un byte por tick).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de lenguaje a nivel de byte con arquitectura CNN recurrente y regla delta).

## Limitaciones y advertencias

- El modelo sigue en entrenamiento: los pesos, la model card y `metrics.json` se reemplazan periódicamente, y no se conservan versiones anteriores de los pesos.
- Solo soporta inglés y opera a nivel de byte, sin tokenizador, lo que limita su eficiencia en comparación con modelos basados en tokens.
- No es un modelo de `transformers`: requiere el código de `vla.py` del repositorio GitHub para cargar los pesos.
- No hay resultados de benchmarks publicados en la información disponible, por lo que su calidad real en tareas de lenguaje no está cuantificada.
- Al ser un modelo de 23,9 M de parámetros entrenado con SGD simple, es previsible un riesgo elevado de alucinación y de incoherencias en generaciones largas, aunque no se documenta explícitamente.
- La licencia MIT permite uso comercial, pero el modelo está pensado como núcleo de investigación para un diseño VLA, no como producto final.
- No dispone de tool calling, agentes, visión ni otras capacidades avanzadas; su uso en producción requeriría validación adicional.
- El estado recurrente y las ventanas de memoria cortas (0,58 a 5,5 ticks) pueden limitar la coherencia en dependencias de largo alcance.

## Enlaces

- Hugging Face: https://huggingface.co/siliconperception/vla
- Repositorio GitHub: https://github.com/siliconperception/vla
- Código de la release v791: https://github.com/siliconperception/vla/tree/v791
- Especificación funcional: https://github.com/siliconperception/vla/blob/v791/docs/spec/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Papers referenciados en los tags: arxiv:2412.06464, arxiv:2406.06484, arxiv:2102.11174, arxiv:2006.16236, arxiv:2405.21060, arxiv:1506.04214, arxiv:1512.03385, arxiv:1502.01852, arxiv:2212.14052, arxiv:2312.00752, arxiv:2103.00065, arxiv:2406.17557
