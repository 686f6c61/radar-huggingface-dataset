# poopro360/looped-qwen2.5-0.5b

## Resumen

Looped Qwen2.5-0.5B es una variante experimental del modelo base Qwen/Qwen2.5-0.5B publicada por el usuario poopro360 en Hugging Face. El proyecto transforma la arquitectura original de 24 capas en un transformer con bucle (looped/recursive transformer), donde un bloque intermedio de capas comparte los mismos pesos y se ejecuta repetidamente un numero configurable de veces en tiempo de inferencia. El objetivo es reducir el numero de parametros (de 494M a 375M en las variantes comprimidas, aproximadamente un 24% menos) manteniendo una profundidad efectiva equivalente.

La relevancia de este modelo es principalmente de investigacion: explora test-time compute (aumentar el numero de iteraciones del bloque en funcion de la dificultad de la tarea) y la reutilizacion de pesos en modelos ya entrenados, siguiendo lineas de trabajo como Universal Transformers (2018), Relaxed Recursive Transformers (DeepMind, 2024) y el enfoque de razonamiento latente con profundidad recurrente (Geiping et al., 2025). El autor publica tres checkpoints entrenados en una RTX 3060 (`compress-lower`, `compress-stepwise` y `deepen`) junto con scripts de evaluacion y comprobacion de correccion.

Se trata de un modelo pequeno (0.5B) orientado a experimentacion, no a produccion. El repositorio ocupa 5.0 GB e incluye codigo propio de forward y generate, no compatible de forma estandar con las clases de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped / recursive transformer basado en Qwen2 (bloque intermedio con pesos compartidos) |
| Parametros totales | 494M (variante `deepen`) / 375M (variantes `compress-*`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 24 capas con 494M parametros. El autor divide la red en tres segmentos: un preludio (capas 0-3), un bloque en bucle con pesos compartidos y una coda (capas 20-23). En las variantes `compress-*`, las capas 4-19 originales se sustituyen por 8 capas que se ejecutan 2 veces, reduciendo el total de capas con pesos propios a 16. Se exploran tres inicializaciones del bloque: `lower` (toma las capas 4-11 y descarta 12-19), `stepwise` (toma capas pares 4, 6, 8, ..., 18) y `average` (promedia las capas j y j+8). La variante `deepen` conserva las 24 capas y permite repetir el bloque central, sirviendo como control de correccion (con 1 vuelta reproduce exactamente el modelo original).

Se anaden dos mecanismos extra inicializados a cero: un embedding por vuelta (loop embedding) que indica al bloque en que iteracion se encuentra, y una inyeccion de entrada (input injection) que reintroduce la entrada original del bloque en cada vuelta para evitar la perdida de informacion. El KV cache se gestiona con un contador de ranuras (`slot`) que asigna una entrada distinta por llamada al bloque, no por capa, ya que las capas compartidas ven datos distintos en cada vuelta.

El entrenamiento se realizo en una RTX 3060 durante 1000 pasos con 16 secuencias de 1024 tokens por paso (aproximadamente 16,4 millones de tokens) sobre FineWeb-Edu (`sample-10BT`). Se uso AdamW (beta 0.9 y 0.95, weight decay 0, gradiente clipping 1.0), learning rate de 1e-4 para pesos originales y 1e-3 para los parametros nuevos, con 50 pasos de warmup y decaimiento coseno hasta el 10% del maximo. Los pesos se almacenan en float32 y el calculo se realiza en bfloat16. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en chino e ingles.
- Razonamiento basico y generacion de codigo heredados del modelo base Qwen2.5-0.5B.
- Numero de vueltas del bloque configurable en inferencia (test-time compute), aunque sin garantia de mejora fuera del rango entrenado.
- Generacion con KV cache implementada manualmente.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada a los dos idiomas indicados.

## Casos de uso

- Investigacion sobre reutilizacion de pesos: el modelo permite reproducir y extender experimentos de recursive transformers sobre un modelo ya entrenado, con scripts de evaluacion incluidos (`evaluate.py`, `sanity_check.py`).
- Estudio de test-time compute: sirve para medir como varia la perplejidad al aumentar el numero de vueltas del bloque (1 a 4 vueltas evaluadas), util para analizar el compromiso entre coste computacional y calidad.
- Validacion de metodos de inicializacion: los tres checkpoints (`lower`, `stepwise`, `average`) permiten comparar empiricamente que estrategia de compartir pesos funciona mejor tras un ajuste corto.
- Prototipado en hardware modesto: con 375M parametros en las variantes comprimidas, puede ejecutarse en portatiles con CPU (el autor evaluo en un Ryzen 7 5800H) o en GPU de gama de entrada como la RTX 3060 usada para entrenar.
- Educacion y demostracion: el codigo de forward y generate esta escrito de forma explicita en un solo archivo (`looped_qwen.py`), lo que facilita mostrar el flujo preludio-bucle-coda en docencia o articulos tecnicos.
- Base para futuros ajustes: al estar bajo licencia Apache 2.0 y derivar de Qwen2.5-0.5B, puede servir de punto de partida para experimentos propios de fine-tuning con arquitecturas recurrentes.

## Benchmarks y rendimiento

Los resultados publicados son de perplejidad (WikiText-2, primeros 8192 tokens, 8 segmentos de 1024; menor es mejor) y no incluyen benchmarks estandar como MMLU o HumanEval.

Estado sin entrenar:

| Diseno | 1 vuelta | 2 vueltas | 3 vueltas | 4 vueltas | Parametros |
|---|---|---|---|---|---|
| Modelo original (24 capas) | 16,98 | - | - | - | 494M |
| `deepen` | 16,98 | 20,44 | 29,91 | 48,76 | 494M |
| `compress-lower` | 435,1 | 239,8 | 228,1 | 261,2 | 375M |
| `compress-stepwise` | 836,0 | 1000,9 | 1725,2 | 3399,6 | 375M |
| `compress-average` | 2213,8 | 1574,6 | 1780,8 | 2241,9 | 375M |

Tras 1000 pasos de entrenamiento en RTX 3060, la model card indica que el ranking entre inicializaciones se mantiene, pero la diferencia entre `compress-lower` y `compress-stepwise` se reduce de un factor 4,2 a un 7%. En una prueba corta en CPU (15 pasos, 3840 tokens), `compress-lower` paso de loss 5,27 a 3,85 y de perplejidad 277 a 208 (con fragmentos de 256 tokens, no comparables directamente con la tabla anterior). Los resultados completos estan en `results/trained.md` y `results/untrained.md` del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 375M-494M parametros en bfloat16 el peso ronda 0,75-1 GB, mas KV cache y activaciones.
- GPU recomendadas: el autor entreno en una RTX 3060; el modelo cabe holgadamente en cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090, etc.). Tambien fue evaluado en CPU (Ryzen 7 5800H).
- Cabe en GPU consumer: si, incluidas las de gama de entrada.
- Opciones de despliegue: el autor proporciona `looped_qwen.py` con forward y generate propios; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI. La funcion `generate` solo soporta una secuencia por vez.
- Latencia y throughput: no disponibles. La model card advierte que reducir parametros no reduce tiempo de computo: ejecutar 2 vueltas de un bloque de 8 capas equivale en calculo a 16 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen2.5-0.5B (este) | 375M-494M | no disponible | Perplejidad WikiText-2: 16,98 (original), 239,8 (compress-lower sin entrenar, 2 vueltas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 494M | 32K (segun documentacion de Qwen2.5) | Perplejidad WikiText-2: 16,98 en la evaluacion del autor | Apache 2.0 | Hugging Face |
| Relaxed Recursive Transformers (DeepMind, 2024) | No disponible | No disponible | No disponible | No disponible | Paper, pesos no disponibles en la informacion |
| Universal Transformers (2018) | No disponible | No disponible | No disponible | No disponible | Paper |

La comparativa directa mas util es con el propio Qwen2.5-0.5B: el modelo looped reduce parametros un 24% en las variantes comprimidas, pero sin entrenamiento la calidad cae drasticamente (perplejidad de 240 frente a 17) y tras 1000 pasos de ajuste el autor no reporta que se iguale al original en la informacion disponible.

## Limitaciones y advertencias

- Calidad degradada: sin entrenamiento, las variantes comprimidas tienen perplejidades entre 240 y 3400 frente a 17 del original. Incluso tras 1000 pasos de ajuste, el autor no documenta paridad con Qwen2.5-0.5B.
- El modelo no ha sido evaluado en benchmarks estandar (MMLU, HumanEval, GSM8K); no hay evidencia de rendimiento en tareas reales.
- Sesgos: hereda los sesgos de Qwen2.5-0.5B y de FineWeb-Edu; no se documenta analisis de sesgos.
- Riesgo de alucinacion: alto, propio de un modelo de 0.5B con ajuste adicional limitado.
- Idiomas: solo chino e ingles; no hay soporte documentado de espanol.
- Contexto: no se especifica la longitud de contexto efectiva tras la modificacion; el KV cache por ranura puede crecer con el numero de vueltas.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del modelo y la ausencia de benchmarks lo hacen no apto para produccion sin evaluacion previa.
- `generate` solo procesa una secuencia cada vez; no hay soporte de batching ni de servidores de inferencia estandar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto personal sin validacion de la comunidad.
- La fecha de creacion indicada (2026-12-08) es posterior a la fecha actual; conviene verificar la procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/poopro360/looped-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Universal Transformers (Dehghani et al., 2018): no disponible enlace directo en la informacion proporcionada
- Relaxed Recursive Transformers (Bae et al., Google DeepMind, 2024): no disponible enlace directo en la informacion proporcionada
- Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach (Geiping et al., 2025): no disponible enlace directo en la informacion proporcionada
