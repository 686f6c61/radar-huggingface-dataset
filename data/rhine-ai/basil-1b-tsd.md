# Rhine-AI/basil-1b-tsd

## Resumen
Basil-1B-TSD es un modelo de lenguaje de difusión de aproximadamente 1.000 millones de parámetros desarrollado por Rhine AI Lab en la Universidad de Basilea. Se trata de un ajuste fino del checkpoint base Rhine-AI/basil-1b mediante la técnica Temporal Self-Distillation (TSD), descrita en el artículo arXiv:2609.15177, cuyo objetivo es acelerar la decodificación paralela en modelos de difusión sin sacrificar demasiada precisión. El modelo está entrenado desde cero sobre unos 89.000 millones de tokens y orientado a matemáticas y código.

La arquitectura combina un transformer con profundidad en bucle (looped transformer) y difusión por bloques de estado uniforme con tamaño de bloque 32. Cada bloque se inicializa con tokens aleatorios y se refina en paralelo, mientras los bloques anteriores permanecen fijos y se cachean. El modelo emplea un preludio de 2 bloques, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques, lo que da 29 bloques efectivos por pasada hacia delante con 1.000 millones de parámetros.

Su relevancia radica en que alcanza precisión comparable a modelos de mayor tamaño como LLaDA-8B o Gemma-3-1B en pruebas de matemáticas y código, con un coste de entrenamiento mucho menor, y ofrece velocidades de decodificación de hasta 1.459 tokens por segundo en FP8 sobre una única GPU H200. Es un checkpoint orientado a velocidad y precisión máxima dentro de la familia Basil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad en bucle (looped transformer) y difusión por bloques de estado uniforme |
| Parametros totales | 1.000.251.680 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.864 tokens (max_seq en el ejemplo de inferencia) |
| Tipos de cuantizacion | BF16 y FP8 (float8_e4m3fn estático por tensor, lm_head en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,0 GB |
| Modelo base | Rhine-AI/basil-1b (finetune) |
| Tamano de bloque de difusion | 32 |
| Bloques por pasada | 29 (2 preludio + 5 núcleo x hasta 4 + 7 coda) |
| Tokens de entrenamiento | Aproximadamente 89.000 millones (modelo base) |

## Arquitectura y entrenamiento
El modelo se basa en un transformer con profundidad en bucle: un preludio de 2 bloques, un núcleo de 5 bloques que se reutiliza hasta 4 veces y una coda de 7 bloques, sumando 29 bloques efectivos por pasada hacia delante. Utiliza difusión por bloques de estado uniforme con tamaño de bloque 32: cada bloque comienza como tokens aleatorios y se refina en paralelo, mientras los bloques previos se mantienen fijos y se cachean. Esto permite decodificación paralela en lugar de autorregresiva.

El entrenamiento se realizó desde cero sobre aproximadamente 89.000 millones de tokens, con un coste de unas 1.900 horas de GPU y sin pesos preentrenados en su linaje. El post-entrenamiento incluye RL con GDSD (arXiv:2605.29398) y, en este checkpoint, Temporal Self-Distillation (TSD). TSD destila la distribución top-K del profesor en el momento de commit de cada bloque hacia pasos de denoising anteriores, usando JSD top-K con alpha 0,5 y un ancla reverse-KL congelada con semilla emparejada, sobre rollouts verificados de matemáticas, código y STEM. Esto incrementa la aceptación paralela entre un 11 % y un 17 %, permitiendo comprometer más tokens por pasada a cambio de aproximadamente un punto de precisión frente a basil-1b en FP8.

## Capacidades
- Generación de texto con razonamiento en modo think, usando etiquetas think antes de la respuesta, y modo no-think con bloque think vacío pre-rellenado.
- Razonamiento matemático y resolución de problemas algebraicos y de cálculo.
- Generación de código y resolución de problemas de programación.
- Razonamiento multi-paso en dominios STEM.
- Decodificación paralela por bloques con distintos modos de operación (prefix_eb, gated_of, self_of).
- Soporte de precisión BF16 y FP8 para distintos compromisos de velocidad y precisión.
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de visión ni audio.

## Casos de uso
- Resolución de problemas matemáticos en producción: el modelo puede resolver ecuaciones y problemas de MATH-500 con un 46,2 % de acierto en modo prefix_eb, adecuado para asistentes educativos o verificación de cálculos.
- Generación de código en pipelines de CI/CD: con un 47,0 % en HumanEval y 37,0 % en MBPP, puede integrarse en herramientas de autocompletado o generación de tests donde se priorice velocidad.
- Razonamiento STEM por lotes: gracias a sus 1.459 tokens por segundo en FP8 con el modo self_of, es adecuado para procesar grandes volúmenes de consultas técnicas donde el throughput sea crítico.
- Asistentes de tutoría matemática: el modo think permite mostrar el razonamiento paso a paso antes de la respuesta final, útil en entornos educativos.
- Evaluación y benchmarking de modelos de difusión: sirve como referencia de velocidad y precisión para investigación en decodificación paralela.
- Despliegue en una única GPU H200: al caber en una sola GPU y ofrecer más de 900 tokens por segundo en BF16, es viable para servicios de inferencia con requisitos de baja latencia.
- Investigación en destilación y decodificación: los distintos modos de operación permiten estudiar el compromiso entre precisión y velocidad en modelos de difusión.

## Benchmarks y rendimiento
Resultados sobre splits de test completos: GSM8K (1.319), MATH-500 (500, 4k), MBPP (500) y HumanEval (164), con 2.483 preguntas en total. Zero-shot, 1x H200, batch size 1. FP8 es float8_e4m3fn estático por tensor con lm_head en BF16.

| Punto de operacion | Modo | Precision | GSM8K | MATH-500 | MBPP | HumanEval | Media | tok/s |
|---|---|---|---|---|---|---|---|---|
| Prefix-EB (precision maxima) | prefix_eb | bf16 | 73,5% | 46,2% | 37,0% | 47,0% | 50,93% | 903 |
| Gated-OF + free | gated_of | fp8 | 70,8% | 45,2% | 34,2% | 44,5% | 48,68% | 1.318 |
| Order-free (velocidad maxima) | self_of | fp8 | 70,1% | 41,2% | 35,0% | 42,1% | 47,10% | 1.459 |

El modelo base Rhine-AI/basil-1b reporta puntos adicionales: BF16/FP8 sin perdida (49,97% a 749 tok/s), gated_of_nofree (49,78% a 1.111 tok/s) y FP8 gated_of recomendado (49,71% a 1.185 tok/s). Según la model card, el modelo está a la par de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval, y es más rápido que todos los modelos de difusión medidos.

## Requisitos de hardware
- VRAM estimada: alrededor de 2 GB para los pesos en BF16 (1.000 millones de parámetros), más overhead de activaciones y caché de bloques; en FP8 aproximadamente la mitad para los pesos.
- GPU recomendadas: H200 para los resultados reportados; cualquier GPU CUDA moderna para BF16; FP8 requiere arquitectura Hopper o Blackwell (SM90+).
- Cabe en GPU de consumo: sí, en BF16 cabe en GPUs consumer con al menos 4-6 GB de VRAM, aunque los modos FP8 requieren hardware Hopper/Blackwell.
- Opciones de despliegue: el repositorio oficial Rhine-AI-Lab/basil con el paquete basil_infer (SigmaFastBlockEngine, generate, load_basil_checkpoint) y el comando basil-infer. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 903 tok/s en BF16 (prefix_eb), 1.318 tok/s en FP8 (gated_of) y 1.459 tok/s en FP8 (self_of) sobre una H200 con batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basil-1B-TSD | 1.000 millones | 4.864 tokens | 50,93% (prefix_eb BF16) | No disponible | Hugging Face |
| Basil-1B | 1.000 millones | No disponible | 49,97% (BF16/FP8) | No disponible | Hugging Face |
| Gemma-3-1B | 1.000 millones | No disponible | A la par según model card | No disponible | No disponible en la informacion |
| LLaDA-8B | 8.000 millones | No disponible | A la par según model card | No disponible | No disponible en la informacion |

La model card indica que Basil-1B está a la par de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval, y que es más rápido que todos los modelos de difusión medidos, incluido DiffusionGemma-26B. No se proporcionan cifras detalladas de los competidores en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Limitaciones de idioma: solo se declara soporte de inglés.
- Limitaciones de contexto: la ventana máxima documentada es de 4.864 tokens, inferior a la de muchos modelos autorregresivos actuales.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- FP8 requiere hardware Hopper o Blackwell (SM90+); en GPUs anteriores solo está disponible BF16.
- El modo de velocidad máxima (self_of en FP8) pierde aproximadamente 3,8 puntos de media frente al modo de precisión máxima.
- La decodificación por bloques con tamaños de bloque de 32 puede no ser adecuada para tareas que requieran control fino token a token.
- No se documenta soporte de tool calling, visión ni audio, lo que limita su uso en pipelines de agentes complejos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Modelo base: https://huggingface.co/Rhine-AI/basil-1b
- Blog: https://basil.rhinelab.ai
- Repositorio de inferencia: https://github.com/Rhine-AI-Lab/basil
- Laboratorio: https://rhinelab.ai
- Artículo TSD: https://arxiv.org/abs/2609.15177
- Artículo GDSD: https://arxiv.org/abs/2605.29398
