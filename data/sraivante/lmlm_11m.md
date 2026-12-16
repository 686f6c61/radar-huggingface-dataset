# sraivante/LMLM_11M

## Resumen

LMLM_11M es un modelo de lenguaje de tipo GPT denso con 11,01 millones de parámetros, entrenado desde cero por el usuario sraivante sobre un corpus en inglés de 8.020 millones de tokens. Se presenta como el punto de escala pequeño de la familia LMLM, compartiendo corpus, tokenizador y entrenador con los modelos LMLM_97M_1 y LMLM_97M_2, de modo que la única variable que cambia es el tamaño: 8 capas de anchura 256 frente a las 12 capas de anchura 768 de la variante de 97M.

No es un modelo de propósito general ni de conversación: es un modelo base que continúa texto y que el propio autor describe como una pieza de investigación y aprendizaje, útil para comparar efectos de escala y para validar pipelines de entrenamiento propios. Emplea PyTorch con código personalizado (no usa la librería `transformers`), arquitectura con RoPE y RMSNorm, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual es metodológica: sirve como referencia reproducible de bajo coste para estudiar escalado, estrategias de fusión de modelos y evaluación con scorers propios, además de incluir en el repositorio experimentos derivados como la técnica de "stitching" S4, que reporta una pérdida de validación inferior a igual tamaño de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT denso (decoder-only transformer) con RoPE y RMSNorm, código PyTorch personalizado |
| Parametros totales | 11.014.400 (11,01M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no publica recetas de cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB, librería `pytorch`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 8 capas y anchura 256, con atención rotatoria (RoPE) y normalización RMSNorm, implementado en PyTorch con código propio en lugar de la librería `transformers`. El entrenamiento se realizó desde cero sobre un corpus en inglés de 8.020 millones de tokens en una sola pasada, con precisión mixta bf16, usando el mismo tokenizador y el mismo entrenador que los modelos LMLM_97M. Los datasets declarados en la model card son FineWeb-Edu, TinyStories, SODA y Wikipedia en inglés.

El autor documenta además una línea experimental de "width stitching" (S4 stitch, variante F) que construye el modelo de 11M a partir de un árbol de siete modelos más pequeños (4 × 1,48M → 2 × 3,80M → 11,01M), duplicando la anchura en cada unión y entrenando cada nodo fusionado con datos nuevos más los de sus padres. Esa variante reporta pérdida de validación de 2,4157 frente a 2,5371 del modelo raíz y una precisión de siguiente token del 51,47 % frente al 49,06 %, con HellaSwag acc_norm idéntico (26,06). El propio autor advierte de que se trata de una única semilla, con aproximadamente 1,30× el cómputo de entrenamiento del modelo raíz y entrenada en fp32 estricto, por lo que la comparación no es de igual cómputo.

## Capacidades

- Generación de texto en inglés por continuación de secuencia (modelo base, sin ajuste conversacional).
- Escritura de historias simples y fluidas, favorecida por el entrenamiento con TinyStories.
- Razonamiento de sentido común a nivel muy básico: HellaSwag acc_norm del 26,06 %, aproximadamente un punto por encima del azar (25 %).
- Predicción de siguiente token con una precisión del 49,06 % en el conjunto de validación de cinco dominios.
- Soporte de tool calling / function calling: no disponible (modelo base sin instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Referencia de escalado en investigación: sirve como punto de comparación de 11M parámetros frente a los modelos LMLM_97M con el mismo corpus y tokenizador, permitiendo aislar el efecto del tamaño en pérdida de validación y precisión de siguiente token.
- Validación de pipelines de entrenamiento desde cero: al incluir código PyTorch propio y scripts de evaluación (`hellaswag_eval.py`), es útil para probar infraestructura de entrenamiento, tokenización y scoring antes de escalar a modelos mayores.
- Estudio de técnicas de fusión de modelos: el repositorio incluye el experimento S4 stitch con resultados por dominio, lo que permite reproducir y analizar estrategias de "width stitching" con datos acumulativos.
- Generación de texto creativo muy simple: puede producir microrrelatos o continuaciones de frases cortas en inglés, adecuado para demos educativas y pruebas de interfaz de generación.
- Evaluación comparativa de scorers: el autor puntúa HellaSwag con un scorer propio (loss sobre los tokens de la continuación, con y sin normalización por longitud), lo que lo convierte en un banco de pruebas para metodologías de evaluación.
- Docencia y divulgación: por su tamaño reducido y su licencia permisiva, es apto para explicar en clase cómo funciona un transformer decoder-only, RoPE y RMSNorm sin requerir hardware especializado.
- Filtrado o puntuación de texto a pequeña escala: su precisión de siguiente token (49,06 %) permite usarlo como modelo de lenguaje de referencia para calcular perplejidad por dominio en conjuntos de validación propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo | Parametros | Texto de entrenamiento | HellaSwag acc | HellaSwag acc_norm |
|---|---:|---|---:|---:|
| Azar | - | - | 25,00 % | 25,00 % |
| LMLM_11M (este modelo) | 11,0M | 8,02B tokens, una pasada | 26,55 % | 26,06 % |
| LMLM_97M_1 base | 97,6M | 8,23B tokens, una pasada (mismo corpus) | 29,32 % | 31,46 % |
| LMLM_97M_2 | 97,5M | fase 1 + 14,2B posiciones, 9 dominios | 29,97 % | 31,94 % |

Evaluación sobre los 10.042 ítems de validación de HellaSwag con el scorer propio `hellaswag_eval.py` (loss sobre los tokens de la continuación; `acc` con suma de loss, `acc_norm` con media por token). El error estándar de una puntuación es de aproximadamente 0,44 puntos.

Métricas adicionales del modelo raíz en el conjunto de validación de cinco dominios: pérdida de validación 2,529 y precisión de siguiente token 49,1 %. Desglose de pérdida por dominio: web 3,294; wiki 2,402; tiny 1,596; soda 2,103; general 3,290.

Variante experimental S4 stitch F (11,01M parámetros): pérdida de validación 2,4157, precisión de siguiente token 51,47 %, web 3,312, wiki 2,221, tiny 1,556, soda 1,845, general 3,143, HellaSwag acc_norm 26,06.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11M parámetros × 4 bytes ≈ 44 MB de pesos, más activaciones y overhead del runtime); en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs de gama de entrada (GTX 1650, RTX 3050) y en cualquier A100, H100 o RTX 4090 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en todas, con un consumo de memoria mínimo.
- Opciones de despliegue: PyTorch nativo con el código personalizado incluido en el repositorio (el modelo no usa `transformers`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos en GGUF, el despliegue con llama.cpp requeriría conversión propia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag acc_norm | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| LMLM_11M | 11,0M | No disponible | 26,06 % | Apache 2.0 | Hugging Face (sraivante/LMLM_11M) |
| LMLM_97M_1 base | 97,6M | No disponible | 31,46 % | No disponible en la información | Hugging Face (sraivante/LMLM_97M_1) |
| LMLM_97M_2 | 97,5M | No disponible | 31,94 % | No disponible en la información | Hugging Face (sraivante/LMLM_97M_2) |

La comparación natural es dentro de la propia familia LMLM, ya que comparten corpus, tokenizador y entrenador. Frente a LMLM_97M_1, con 9× más parámetros y prácticamente el mismo volumen de tokens, LMLM_11M conserva aproximadamente una sexta parte de la ventaja sobre el azar en HellaSwag. No se dispone de datos de otros modelos de 11M parámetros comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no está entrenado para chat, instrucciones ni diálogo; no debe usarse como asistente sin ajuste adicional.
- Alucinación alta: el autor indica explícitamente que escribe historias simples fluidas pero comete errores factuales.
- Rendimiento cercano al azar en sentido común: HellaSwag acc_norm del 26,06 % frente al 25 % del azar, con un error estándar de ~0,44 puntos; el autor señala que hace falta una diferencia superior a ~1,2 puntos para considerar una mejora significativa.
- Solo inglés: no hay soporte multilingüe declarado.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo no está diseñado para producción.
- Los resultados del experimento S4 stitch F provienen de una única semilla, con ~1,30× el cómputo del modelo raíz y entrenamiento en fp32 estricto, por lo que no constituyen una comparación de igual cómputo.
- El conjunto de validación S4 es un split nuevo: sus pérdidas no son comparables con el valor 2,529 publicado para el modelo raíz.
- El código es personalizado y no usa `transformers`, lo que complica la integración con ecosistemas estándar de despliegue.
- El modelo tiene 65 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11M
- Experimento S4 stitch: https://huggingface.co/sraivante/LMLM_11M/tree/main/experiments/s4_stitch_20261212
- LMLM_97M_1: https://huggingface.co/sraivante/LMLM_97M_1
- LMLM_97M_2: https://huggingface.co/sraivante/LMLM_97M_2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
