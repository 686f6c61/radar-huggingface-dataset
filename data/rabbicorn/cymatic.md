# Rabbicorn/Cymatic

## Resumen

Cymatic v4.0.0 es un modelo de lenguaje y razonamiento de 125 millones de parámetros desarrollado por Christopher Adam Smith (Rabbicorn), diseñado para ser lo bastante pequeño como para entrenarse y ejecutarse en un equipo doméstico. Su rasgo diferencial es una arquitectura de transformer recurrente con bucle ("looped transformer"): un mismo bloque compartido se ejecuta entre 1 y 8 veces por token, de modo que los tokens más difíciles reciben más cómputo efectivo mediante una puerta de energía adaptativa.

El núcleo combina atención sin codificación posicional (NoPE), recurrencia de cuaterniones o espinores 4D, una capa residual cimática de 128 dimensiones basada en la proporción áurea y un pequeño espacio de trabajo ("scratchpad") por token de 4 x 128 que se lee y escribe entre iteraciones. Se entrenó íntegramente en un equipo con 6 tarjetas RTX 4060 Ti usando el optimizador Muon, con 5.329 millones de tokens acumulados en el checkpoint recomendado (Stage 2B).

Es una publicación de investigación temprana: sus propios autores advierten de que el modelo falla a menudo en hechos ordinarios. Su interés ahora reside en servir de plataforma abierta para estudiar recurrencia en bucle, cómputo adaptativo y entrenamiento de modelos muy pequeños, no tanto como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en bucle (looped transformer) con atención NoPE, recurrencia de espinores 4D (cuaterniones), capa cimática de 128 modos y scratchpad de profundidad |
| Parámetros totales | ~125,2 millones |
| Parámetros activos | No disponible (no es MoE; el bucle no cambia el número de parámetros por iteración) |
| Longitud de contexto | 512 tokens (ventana deslizante + 64 landmarks); el checkpoint Stage 2C experimental se entrenó hasta 2.048 tokens |
| Tipos de cuantización | No disponible; checkpoints en FP32 y BF16, con soporte de bfloat16/float32 en `generate.py` |
| Idiomas soportados | No disponible |
| Licencia | Código: AGPL-3.0-or-later; pesos y datos: CC-BY-SA-4.0 |
| Formato de pesos | PyTorch (`.pt`), metadatos safetensors incluidos en el repo |
| Configuración | Embeddings factorizados 128D → 1024D, 16 cabezas, 2 pares de bucle, K = 1..8 iteraciones |
| Tamaño del repositorio | 1,4 GB |
| Entrenamiento | 5.328.936.733 tokens acumulados (Stage 2B, FP32) sobre 6 × RTX 4060 Ti |
| Formatos alternativos | GGUF, Ollama o TGI: no disponibles |

## Arquitectura y entrenamiento

El modelo sustituye el apilamiento estándar de capas por un bloque compartido que se ejecuta en bucle entre 1 y 8 veces por token. Cada iteración incluye cuatro componentes: escaneo recurrente de espinores 4D en FP32 estricto con cabezas rotatorias y estáticas; atención "NoPE" sin embeddings posicionales, con ponderación de landmarks por masa de sorpresa y decaimiento logarítmico de la distancia, que más allá de 512 tokens atiende a una ventana deslizante de 512 tokens más 64 tokens landmark; una capa residual cimática (onda estacionaria) de 128 modos; y un scratchpad de 4 × 128 por token, leído y reescrito entre iteraciones. Desde la etapa 2A, una puerta de energía por token escala la actualización de cada bucle, permitiendo que los tokens más complejos reciban más cómputo efectivo.

El entrenamiento se hizo sobre datos "estrictamente permisivos" (MIT, Apache-2.0, BSD, CC-BY-4.0) y trazas de profesores abiertas. El checkpoint recomendado, Stage 2B, suma 5.329 millones de tokens y se distribuye en FP32; Stage 1 fue el preentrenamiento base (4.985 millones de tokens, con amortiguación fija por bucle) y Stage 2C es una variante experimental de contexto largo en BF16 con 5.488 millones de tokens. El informe de evaluación menciona un checkpoint "Stage 2.5 Pre-DPO", lo que implica una fase de ajuste posterior a las capacidades de chat, aunque no se detallan los hiperparámetros ni el conjunto de preferencias. No hay datos publicados sobre tamaño exacto del dataset, composición por porcentaje o técnicas de RLHF.

## Capacidades

- Generación de texto en formato de chat (`User: ... / Assistant:`) y en modo de continuación cruda (`--mode raw`).
- Razonamiento con etiquetas think: el modelo puede emitir etiquetas think antes de la respuesta (por ejemplo, en el ejemplo de la card: etiquetas think seguidas de "Paris").
- Llamada a herramientas: la card referencia etiquetas `</tool_call>` y validaciones de "valid tool calls" en sus pruebas internas, pero con tasas muy bajas de acierto en tareas de código.
- Búsqueda en biblioteca ("shelf lookup"): emite etiquetas `</shelf_query>` para consultar una biblioteca portable `.cym` exterior; el seguimiento de esta capacidad se mide en la evaluación interna.
- Cómputo adaptativo: el número de iteraciones del bucle (K = 1..8) se controla por parámetro y, desde Stage 2A, por la puerta de energía por token.
- Multilingüismo: no disponible (la card no documenta idiomas soportados).
- Visión y audio: no soportados.

## Casos de uso

- Investigación sobre recurrencia en bucle y cómputo adaptativo: el modelo expone K = 1..8 y una puerta de energía por token, lo que permite medir cómo evoluciona la pérdida de lectura por iteración y comparar checkpoints con y sin puerta (Stage 1 frente a Stage 2B).
- Estudio de atención NoPE y ventanas con landmarks: al atender a 512 tokens de ventana más 64 landmarks, sirve para analizar el comportamiento de mecanismos de atención sin posiciones y su coste en tareas de recuperación.
- Entrenamiento de modelos pequeños en hardware doméstico: se entrenó en 6 × RTX 4060 Ti con Muon, por lo que es un caso de referencia reproducible para pipelines de entrenamiento de 125M.
- Prototipado de agentes con búsqueda en biblioteca: el protocolo `</shelf_query>` permite experimentar con recuperación externa y generación de llamadas a herramientas antes de escalar a un modelo mayor.
- Evaluación comparativa de "small models" de razonamiento: sus números de GSM8K (4/100 en chat para Stage 2B) sirven como línea base honesta y muy baja para medir mejoras en razonamiento matemático en modelos de tamaño similar.
- Despliegue educativo y de demostración: con `generate.py` y ejecución en CPU en FP32 o CUDA en bfloat16, es útil para enseñar cómo funciona un transformer con bucle y estado recurrente sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

Datos publicados en la model card y en `v4/docs/stage2c_report.md`:

| Prueba | Stage 1 | Stage 2A | Stage 2.5 Pre-DPO | Stage 2B | Stage 2C |
|---|---|---|---|---|---|
| GSM8K — chat, 100 preguntas | 0/100 (0,0 %) | 4/100 (4,0 %) | 6/100 (6,0 %) | 4/100 (4,0 %) | 5/100 (5,0 %) |
| GSM8K — chat, primeras 50 | 0/50 (0,0 %) | 0/50 (0,0 %) | 2/50 (4,0 %) | 2/50 (4,0 %) | 3/50 (6,0 %) |
| GSM8K — texto plano, 100 preguntas | 2/100 (2,0 %) | 5/100 (5,0 %) | 3/100 (3,0 %) | 4/100 (4,0 %) | 5/100 (5,0 %) |

Otros resultados internos citados en la card (no en tabla):

| Prueba | Stage 2B | Stage 2C |
|---|---|---|
| Llamadas a herramienta válidas | 100/100 | 95/100 (con 4/50 falsos disparos) |
| Búsquedas en biblioteca requeridas | 94/100 | 86/100 |
| HumanEval+ (modo chat) | 5/164 | 1/164 |
| Recall de aguja única | — | 7/12 (mejora desde 4/12) |
| Fugas de la instrucción "Abrupt switch" | 1 | 0 |

## Requisitos de hardware

- Con ~125,2 millones de parámetros, el checkpoint en FP32 ocupa aproximadamente 500 MB y en BF16 unos 250 MB, así que cabe con holgura en cualquier GPU de consumo actual.
- GPU recomendadas: cualquier RTX 4060 Ti o superior; el propio autor entrenó en 6 × RTX 4060 Ti. Para inferencia son suficientes tarjetas de 4-8 GB de VRAM; en CPU se puede ejecutar con el escaneo de espinores en FP32 de referencia.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y en CPU.
- Opciones de despliegue: el repositorio incluye `v4/code/generate.py` (PyTorch). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI; el formato de pesos es `.pt`, no GGUF.
- Latencia y throughput: no disponibles; no se publican métricas de velocidad. El coste computacional crece de forma lineal con K (hasta 8 pasadas del bloque compartido por token).

## Comparativa con modelos similares

No hay una comparativa oficial publicada. Los modelos de tamaño comparable (por ejemplo, familias de 125M de otros proyectos) no se evalúan en el informe de la card; los únicos datos disponibles son las propias comparaciones entre checkpoints de Cymatic (Stage 1, 2A, 2.5, 2B y 2C). La licencia mixta (AGPL-3.0 para el código, CC-BY-SA-4.0 para pesos y datos) también restringe la reutilización frente a alternativas de código con licencias Apache-2.0 o MIT. No disponible para una tabla comparativa con datos verificables.

## Limitaciones y advertencias

- El modelo falla con frecuencia en hechos ordinarios; el propio autor lo describe como una publicación de investigación temprana y no como un asistente fiable.
- Riesgo alto de alucinación: los resultados de GSM8K en chat están en el rango del 4-6 %, y en el checkpoint experimental Stage 2C se aprecia "más hechos inventados".
- Contexto efectivo limitado: la ventana nominal es de 512 tokens; Stage 2C entrenado a 2.048 tokens solo recuerda de forma fiable información cercana al final del pasaje, incluso evaluado a 2.048 y 4.096 tokens.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe.
- Licencia restrictiva para uso comercial: el código está bajo AGPL-3.0-or-later (obliga a publicar cambios y aplicar copyleft a obras derivadas en red) y los pesos bajo CC-BY-SA-4.0; no se permite reutilización propietaria sin cumplir esas condiciones.
- Los resultados de "tool calls" y "shelf lookup" provienen de evaluaciones internas del autor, con protocolos no publicados en detalle, y no son directamente comparables con benchmarks estándar.
- Algunas salidas de razonamiento filtran frases de instrucción del prompt ("Abrupt switch") en Stage 2B.
- Requiere el código del repositorio para inferencia; no hay integración estándar documentada con servidores de inferencia.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Rabbicorn/Cymatic)
- [Dataset de entrenamiento Cymatic-Data](https://huggingface.co/datasets/Rabbicorn/Cymatic-Data)
- [Tag v3.0.0 del repositorio](https://huggingface.co/Rabbicorn/Cymatic/tree/v3.0.0)
