# UpendraTomar/tinystories-27m

## Resumen

TinyStories 27M (llama2.c) es un modelo de lenguaje de 27 millones de parámetros entrenado desde cero por UpendraTomar sobre el conjunto de datos TinyStories, utilizando la implementación en C de Andrej Karpathy, llama2.c. Se trata de un modelo base de estilo Llama, diseñado exclusivamente para continuar texto de cuentos infantiles cortos, no para dialogar ni seguir instrucciones.

El modelo es relevante como ejemplo didáctico de entrenamiento reproducible de bajo coste: se entrenó en una GPU de portátil (RTX 4050 Laptop) durante aproximadamente 3,5 horas, con 20.000 iteraciones de 32.768 tokens cada una. Su arquitectura es deliberadamente pequeña (8 capas, dimensión 512, 8 cabezas, contexto de 256 tokens y vocabulario de 4.096 tokens), lo que lo convierte en un caso práctico para estudiar el pipeline completo de llama2.c, desde la tokenización hasta la inferencia en CPU.

No obstante, sus capacidades son muy limitadas y su uso en producción real es prácticamente nulo fuera de experimentación educativa. La licencia MIT y la disponibilidad de los pesos en formato nativo de llama2.c facilitan su inspección y reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (8 capas, dim 512, 8 cabezas) |
| Parametros totales | 27 millones (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (entrenado presumiblemente en inglés, no declarado) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y formato binario llama2.c (model.bin) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de llama2.c: un transformer decoder-only con 8 capas, dimensión de modelo 512, 8 cabezas de atención, contexto máximo de 256 tokens y vocabulario de 4.096 tokens. No incorpora innovaciones como atención lineal, decodificación especulativa ni mezcla de expertos; es una implementación estándar y minimalista.

El entrenamiento se realizó desde cero sobre el dataset roneneldan/TinyStories, con 20.000 iteraciones de 32.768 tokens por iteración (aproximadamente 655 millones de tokens procesados en total). Se ejecutó en una RTX 4050 Laptop GPU durante unas 3,5 horas. La pérdida final fue de 1,1294 en entrenamiento y 1,1226 en validación (por token, con vocabulario de 4.096). No se documenta el uso de RLHF, DPO ni ajuste por instrucciones; es un modelo base puro.

## Capacidades

- Generación de texto: continúa cuentos infantiles cortos y simples a partir de un prefijo.
- No sigue instrucciones ni mantiene formato de chat; es un modelo base.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- Capacidades multilingües: no declaradas; probablemente limitadas al inglés de TinyStories.
- No tiene modo de razonamiento (thinking), visión ni audio.
- Calidad narrativa limitada: pierde la coherencia de personajes en textos largos y a veces produce frases fluidas pero ilógicas.

## Casos de uso

- Docencia y experimentación con llama2.c: permite reproducir el pipeline completo de entrenamiento e inferencia en hardware modesto, ideal para cursos de sistemas de IA.
- Inferencia en CPU y dispositivos embebidos: con 27M parámetros y contexto de 256 tokens, puede ejecutarse en CPU con `run.c` o `sample.py` sin GPU.
- Generación de cuentos infantiles sintéticos: útil para crear datos de ejemplo o aumentar corpus de cuentos muy simples en tareas de investigación.
- Pruebas de tokenizadores y pipelines de preprocesado: el tokenizador `tok4096.model` sirve para validar flujos de tokenización de vocabulario reducido.
- Benchmarking de infraestructura ligera: sirve como carga de trabajo mínima para medir latencia y throughput en entornos de bajo consumo.
- Estudio de curvas de pérdida y checkpoints: los checkpoints en los pasos 7.000 y 20.000 permiten analizar la evolución del aprendizaje en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se documentan las pérdidas de entrenamiento y validación (1,1294 y 1,1226 por token respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en punto flotante de 32 bits (27M parámetros); el repositorio ocupa 0,9 GB incluyendo checkpoints.
- GPU recomendadas: cualquier GPU consumer; el propio autor entrenó en una RTX 4050 Laptop. Para inferencia basta CPU.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos de bajos recursos.
- Opciones de despliegue: llama2.c (`sample.py`, `run.c`); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, la inferencia en CPU es viable con latencias bajas para secuencias de hasta 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyStories 27M (llama2.c) | 27M | 256 | MIT | Pesos en HF (.pt y .bin) |
| TinyStories 1M-33M (variantes de Karpathy) | 1M-33M | 256-512 | MIT | Repositorio llama2.c |
| Modelos TinyStories en HF de otros autores | ~10M-50M | variable | variable | HF |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento con alternativas.

## Limitaciones y advertencias

- Solo escribe cuentos infantiles simples; no sigue instrucciones ni mantiene conversaciones.
- Pierde la coherencia de personajes en textos largos y puede generar frases fluidas pero ilógicas.
- Contexto muy limitado (256 tokens), insuficiente para documentos o diálogos extensos.
- Idiomas soportados no declarados; probablemente limitado al inglés de TinyStories.
- Riesgo alto de alucinación y contenido sin sentido fuera de su dominio.
- Licencia MIT permite uso comercial, pero la calidad del modelo hace inviable su uso en producción real.
- No hay cuantizaciones publicadas ni integración con frameworks de serving estándar.

## Enlaces

- Hugging Face: https://huggingface.co/UpendraTomar/tinystories-27m
- Repositorio llama2.c: https://github.com/karpathy/llama2.c
- Notas y código del experimento: https://github.com/upendra-sin1100/tinystories-gpt-from-scratch
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
