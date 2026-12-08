# poopro360/looped-qwen2.5-0.5b

## Resumen

Looped Qwen es un experimento de investigación publicado por el usuario poopro360 que transforma el modelo Qwen2.5-0.5B de Alibaba en un transformer con capas recursivas o "looped". La idea central es que un tramo intermedio de capas comparta un único conjunto de pesos y se ejecute varias veces (N vueltas) durante la inferencia, mientras que las capas iniciales (prelude) y finales (coda) mantienen sus pesos propios. El objetivo es reducir el número de parámetros únicos del modelo (de 494M a 375M, un 24% menos) sin perder demasiada calidad, y permitir ajustar el cómputo en tiempo de inferencia según la dificultad de la tarea.

El repositorio no contiene pesos entrenados: al ejecutar el código se reconstruye el modelo looped a partir de los pesos originales de Qwen2.5-0.5B. La model card documenta con detalle la arquitectura, la verificación de correctitud y los resultados de perplejidad en WikiText-2 antes de cualquier entrenamiento. El entrenamiento real en GPU (previsto en una RTX 3060) todavía no se ha realizado, por lo que los resultados presentados corresponden únicamente a la evaluación del modelo sin ajuste.

Es relevante ahora porque explora una línea activa de investigación (Universal Transformers, Relaxed Recursive Transformers, recurrent depth) aplicada a un modelo pequeño y abierto, con código reproducible y métricas honestas sobre lo que ocurre al modificar la estructura sin reentrenar. Sirve como banco de pruebas para estudiar test-time compute y compartición de parámetros en modelos de menos de 500M de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con tramo intermedio recursivo (looped / recursive transformer), basado en Qwen2 |
| Parametros totales | 494M (variante `deepen`); 375M (variantes `compress-*`) |
| Parametros activos | no aplica (no es MoE); en `compress-*` solo se almacenan 16 capas únicas frente a 24 del original |
| Longitud de contexto | no disponible de forma explícita; heredada de Qwen2.5-0.5B (32 768 tokens según el modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el repositorio no publica pesos cuantizados; al cargar desde Qwen2.5-0.5B se podrían aplicar las cuantizaciones del modelo base) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se publican pesos; el modelo se reconstruye en tiempo de ejecución a partir de Qwen/Qwen2.5-0.5B, cuyos pesos están en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 24 capas con 494M de parámetros. La modificación consiste en dividir la pila en tres segmentos: un prelude (capas 0-3), un bloque recursivo de 8 capas que comparte pesos y se ejecuta N veces, y una coda (capas 20-23). Se definen cinco preajustes en `looped_qwen.py`: `deepen` (mantiene las 24 capas y permite repetir las capas 8-15), y tres variantes de compresión (`compress-lower`, `compress-stepwise`, `compress-average`) que sustituyen las capas 4-19 por 8 capas reutilizadas, con distintas estrategias de inicialización de pesos (tomar las capas bajas, tomar capas alternas o promediar pares de capas).

Se añaden dos mecanismos auxiliares inicializados a cero: un embedding por vuelta (loop embedding) que indica al bloque en qué iteración se encuentra, y una inyección de entrada (input injection) que reinyecta la entrada original del bloque en cada vuelta con un coeficiente aprendible, para evitar que la información inicial se degrade tras muchas iteraciones. La implementación incluye una KV cache con una ranura por llamada a capa (no por capa), ya que cada vuelta produce claves y valores distintos, y un `generate` propio que solo admite una secuencia por vez. No se ha realizado entrenamiento en GPU: la model card solo reporta una prueba de 15 pasos en CPU (3840 tokens) que redujo la pérdida de 5,27 a 3,85 y la perplejidad de 277 a 208 en fragmentos de 256 tokens.

## Capacidades

- Generación de texto autoregresiva en chino e inglés, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento básico y respuesta a preguntas simples (la model card cita el ejemplo de responder "Paris").
- Ajuste del número de vueltas en tiempo de inferencia (test-time compute): más vueltas implican mayor profundidad efectiva (hasta 48 capas en `deepen`, 40 en `compress-*`).
- Verificación de correctitud: `deepen` con una vuelta reproduce exactamente la salida del Qwen2.5-0.5B original (diferencia medida igual a 0).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a los idiomas declarados (zh, en); no se reportan evaluaciones en castellano.

## Casos de uso

- Investigación sobre compartición de parámetros: el repositorio permite reproducir los experimentos de la model card y comparar las tres estrategias de inicialización (`lower`, `stepwise`, `average`) con métricas de perplejidad en WikiText-2.
- Estudio de test-time compute: al poder fijar el número de vueltas en inferencia, sirve para medir la relación entre cómputo adicional y calidad en un modelo de 375M-494M de parámetros sin necesidad de GPUs de gran tamaño.
- Banco de pruebas para entrenamiento en hardware de consumo: `train.py` está pensado para ejecutarse en una RTX 3060, lo que permite validar hipótesis de la literatura (Bae et al., Geiping et al.) con recursos limitados.
- Docencia y divulgación: el código separa claramente prelude, bloque recursivo y coda en un único `forward`, lo que facilita explicar cómo funciona un transformer looped y una KV cache por iteración.
- Prototipado de asistentes conversacionales ligeros en chino o inglés: con 375M parámetros y licencia Apache 2.0, puede desplegarse en entornos con poca memoria una vez entrenado.
- Comparación de arquitecturas en pipelines de evaluación: `evaluate.py` y `sanity_check.py` ofrecen un marco reproducible para contrastar perplejidad y generación entre variantes estructurales.

## Benchmarks y rendimiento

Resultados de perplejidad en WikiText-2 (primeros 8192 tokens del conjunto de test, 8 segmentos de 1024 tokens), medidos en CPU (Ryzen 7 5800H) sin entrenamiento:

| Diseño | 1 vuelta | 2 vueltas | 3 vueltas | 4 vueltas | Parámetros |
|---|---|---|---|---|---|
| Original (24 capas) | 16,98 | — | — | — | 494M |
| `deepen` | 16,98 | 20,44 | 29,91 | 48,76 | 494M |
| `compress-lower` | 435,1 | 239,8 | 228,1 | 261,2 | 375M |
| `compress-stepwise` | 836,0 | 1000,9 | 1725,2 | 3399,6 | 375M |
| `compress-average` | 2213,8 | 1574,6 | 1780,8 | 2241,9 | 375M |

Prueba de entrenamiento en CPU (15 pasos, 3840 tokens, `compress-lower`): pérdida de 5,27 a 3,85; perplejidad en WikiText-2 de 277 a 208 con fragmentos de 256 tokens (no comparable con la tabla anterior). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: al no publicarse pesos cuantizados, la inferencia se hace cargando Qwen2.5-0.5B (aproximadamente 1 GB en fp16 para 494M parámetros) y reconstruyendo el modelo looped en memoria; las variantes `compress-*` reducen el número de capas únicas a 16, por lo que el peso en memoria es menor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; la model card menciona una RTX 3060 como objetivo para el entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para evaluación (la model card reporta ejecución en un Ryzen 7 5800H).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio usa un `forward` y un `generate` propios en PyTorch, por lo que el despliegue estándar requeriría adaptar el código.
- Latencia y throughput: no disponibles; la model card advierte que reducir parámetros no reduce el tiempo de cómputo (2 vueltas de 8 capas equivalen en FLOPs a 16 capas), solo el uso de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen (este) | 375M-494M | no disponible | Transformer con bloque recursivo, sin pesos entrenados publicados | Apache 2.0 | Código en HF, pesos no publicados |
| Qwen2.5-0.5B (base) | 494M | 32 768 tokens (según modelo base) | Transformer decoder-only estándar | Apache 2.0 | Pesos en HF |
| Relaxed Recursive Transformers (Bae et al., 2024) | no disponible | no disponible | Compartición de pesos en modelos preentrenados | no disponible | Paper, sin release público confirmado en la información disponible |
| Universal Transformers (Dehghani et al., 2018) | no disponible | no disponible | Capa única repetida con estado dinámico | no disponible | Paper |

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: cualquier uso en producción requiere ejecutar el código de reconstrucción o entrenar el modelo, y los resultados sin entrenamiento son muy pobres (perplejidad de 228 a 3399 en las variantes comprimidas).
- Sin entrenamiento, aumentar el número de vueltas degrada la calidad en `deepen` (de 16,98 a 48,76 al pasar de 1 a 4 vueltas), porque el modelo nunca aprendió a procesar la salida de una capa como entrada de sí misma.
- La inicialización de pesos influye drásticamente en el rendimiento sin entrenar (`lower` es la mejor, con 239,8 frente a 1000,9 y 1574,6 de las otras dos), pero la model card advierte que el ranking podría cambiar tras el entrenamiento.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el modelo base Qwen2.5-0.5B es pequeño y propenso a errores factuales.
- Idiomas limitados a chino e inglés; no hay evidencia de calidad en castellano.
- El `generate` propio solo admite una secuencia por vez, lo que limita el despliegue en servidores con batching.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-0.5B conviene revisar también las condiciones del modelo base.
- La fecha de creación del repositorio (2026-12-08) y la ausencia de descargas o likes indican que se trata de un proyecto incipiente sin validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poopro360/looped-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Universal Transformers (Dehghani et al., 2018): no disponible enlace directo en la información proporcionada
- Relaxed Recursive Transformers (Bae et al., Google DeepMind, 2024): no disponible enlace directo en la información proporcionada
- Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach (Geiping et al., 2025): no disponible enlace directo en la información proporcionada
- Documentación de uv: https://docs.astral.sh/uv/
