# SmallAICreator/TRM-LM-v3-10M

## Resumen

TRM-LM v3 10M es un modelo de lenguaje de 9,82 millones de parametros desarrollado por UltraLabs (SmallAICreator) que emplea una arquitectura de transformer con profundidad recurrente: un nucleo de 5 bloques transformer se ejecuta `r` veces por token, de modo que el modelo "piensa mas" sin anadir pesos. El modelo se entreno desde cero mediante destilacion de conocimiento (distilacion exacta de logits) a partir de MiniGPT3-22M, su modelo profesor, sobre 30,33 mil millones de tokens en una unica sesion de Kaggle con TPU v5e-8.

Es relevante porque demuestra que la profundidad recurrente permite a un modelo de menos de 10 millones de parametros acercarse a su profesor (de 21,8 millones) y superar a modelos 11-16 veces mayores como Pythia-160M o Cerebras-GPT-111M en la media de seis tareas zero-shot. Es un modelo base, sin ajuste conversacional, orientado a investigacion sobre modelos pequenos y recurrentes, y a demos en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer): prelude de 1 bloque, nucleo de 5 bloques repetido `r` veces, coda de 1 bloque; pre-norm RMSNorm, atencion causal RoPE con 4 cabezas, SwiGLU con FF 704, anchura 256 |
| Parametros totales | 9,82M (5,63M no-embedding o "brain" + 4,19M de embedding atado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en fp32 y build fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict fp32 (`trm3_base.pt`), build fp16 en formato TRM2 (`TRM-LM-v3-10M-base.trm`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer con profundidad recurrente. La entrada pasa por un bloque prelude, despues por un nucleo de 5 bloques que se ejecuta `r` veces por token y finalmente por un bloque coda con cabeza de salida atada al embedding. Se entreno con `r` en {1, 2, 3, 4} con probabilidades 0,1 / 0,2 / 0,35 / 0,35; el valor recomendado es `r = 3` (con `r = 1` el modelo equivale a un transformer plano de 7 capas). El vocabulario es de 16.384 tokens BPE a nivel de byte, compartido con la familia MiniGPT2/MiniGPT3.

El entrenamiento consistio en destilacion exacta de logits desde MiniGPT3-22M (`pretrain-final`, 16,5M de parametros no-embedding), con una funcion de perdida de 0,9 · KL(profesor ‖ estudiante) + 0,1 · entropia cruzada. Se procesaron 30,33 mil millones de tokens en 115.714 pasos, durante 8,25 horas en una TPU v5e-8, usando datos de FineWeb-Edu, Cosmopedia y fragmentos de SlimPajama. La perdida en datos retenidos mejora de 3,562 (r=1) a 3,451 (r=3), frente a 3,333 del profesor; con r=6 el modelo no extrapola y la perdida sube a 4,598.

## Capacidades

- Generacion de texto autoregresiva en ingles: continuacion de texto y completado de frases cortas.
- Razonamiento basico y conocimiento del mundo muy limitado, propio de un modelo de 10M de parametros.
- Profundidad de computo configurable por llamada (`loops` de 1 a 4): menos bucles implican mayor velocidad y mas bucles mejor calidad de texto.
- Sin ajuste conversacional (modelo base): no soporta formato de chat ni instrucciones.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre transformers recurrentes: el modelo permite estudiar el efecto del numero de bucles `r` en la perdida y en benchmarks sin reentrenar, comparando r=1, 2, 3 y 4 sobre el mismo conjunto de pesos.
- Destilacion de conocimiento como caso de estudio: sirve para reproducir y analizar la destilacion exacta de logits de un profesor de 22M a un estudiante de 10M con una perdida KL ponderada.
- Demos en dispositivo: el build fp16 en formato TRM2 esta pensado para la aplicacion Android TRM Chat, de modo que puede integrarse en moviles con recursos muy limitados.
- Generacion de texto corto y fluido en aplicaciones educativas o de prototipado donde no se requiera fiabilidad factual, aprovechando su ventana de 1.024 tokens.
- Experimentos de eficiencia computacional: al cambiar `loops` por llamada, se puede medir el compromiso entre latencia y calidad en entornos con presupuesto de computo ajustado.
- Base para ajuste fino en tareas especificas de ingles: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para fine-tuning de clasificacion o generacion de texto muy acotada.
- Evaluacion de benchmarks en modelos pequenos: el repositorio incluye el script de evaluacion estilo lm-eval-harness y los resultados, utiles para replicar comparativas con Pythia-160M o Cerebras-GPT-111M.

## Benchmarks y rendimiento

Resultados zero-shot sobre conjuntos de test/validacion completos. ARC, HellaSwag y PIQA usan `acc_norm`; LAMBADA (OpenAI) y WinoGrande usan `acc`.

| Modelo | Total / brain | ARC-E | ARC-C | HellaSwag | LAMBADA | PIQA | WinoGrande | Media 6 |
|---|---|---|---|---|---|---|---|---|
| TRM-LM v3 10M (r = 3) | 9,8M / 5,6M | 36,11 | 23,12 | 27,17 | 20,26 | 56,53 | 50,83 | 35,67 |
| MiniGPT3-22M `pretrain-final` (profesor) | 21,8M / 16,5M | 36,28 | 22,27 | 28,84 | 26,30 | 57,89 | 49,17 | 36,79 |
| MiniGPT2-22M | 22,0M / 15,7M | 40,0 | 23,1 | 28,2 | 23,1 | 58,1 | 50,0 | 37,08 |
| Pythia-160M | 160M | 36,41 | 23,12 | 30,30 | 12,25 | 59,79 | 50,75 | 35,44 |
| Cerebras-GPT-111M | 111M | 35,06 | 20,99 | 27,20 | 19,12 | 58,11 | 49,01 | 34,91 |

Media de 4 tareas (ARC-E, ARC-C, HellaSwag, PIQA): TRM-LM v3 35,73 frente a 36,32 de MiniGPT3 base. El modelo queda a 1,1 puntos de su profesor con un tercio de los parametros "brain", y por delante de Pythia-160M y Cerebras-GPT-111M en la media de seis tareas. La mayor brecha con el profesor esta en LAMBADA.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (9,82M de parametros, unos 39 MB de pesos) y alrededor de 20 MB en fp16; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) y en moviles mediante el build TRM2.
- Opciones de despliegue: PyTorch con `modeling_trm2.py` y `tokenizers` (unica via documentada); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por token escala con el numero de bucles `loops` (1 a 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 6 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRM-LM v3 10M | 9,8M (5,6M brain) | 1.024 | 35,67 | Apache 2.0 | Hugging Face (SmallAICreator) |
| MiniGPT3-22M | 21,8M (16,5M brain) | No disponible | 36,79 | No disponible | Hugging Face (SmallAICreator) |
| Pythia-160M | 160M | 2.048 | 35,44 | Apache 2.0 | Hugging Face (EleutherAI) |
| Cerebras-GPT-111M | 111M | 2.048 | 34,91 | Apache 2.0 | Hugging Face (Cerebras) |

## Limitaciones y advertencias

- Modelo base sin ajuste conversacional: no sigue instrucciones ni mantiene formato de chat.
- Conocimiento del mundo muy limitado: inventa hechos con facilidad, puede derivar y repetir texto.
- Ventana de contexto de solo 1.024 tokens.
- Solo ingles; no hay soporte multilingue.
- No extrapola mas alla de 4 bucles: con r=6 la perdida se dispara (4,598 frente a 3,451 con r=3).
- La mayor debilidad frente al profesor es LAMBADA (20,26 frente a 26,30), habilidad dificil de heredar con 5,6M de parametros no-embedding.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es fiable para respuestas que deban ser correctas.
- Los resultados de benchmarks se midieron con un script propio estilo lm-eval-harness, no con el harness oficial; el autor indica que reproduce los numeros oficiales de MiniGPT3 en torno a 0,6 puntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmallAICreator/TRM-LM-v3-10M
- Modelo profesor MiniGPT3-22M: https://huggingface.co/SmallAICreator/MiniGPT3-22M
- Paper citado en las etiquetas: https://arxiv.org/abs/2606.22189
