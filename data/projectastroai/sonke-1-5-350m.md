# ProjectAstroAI/Sonke-1.5-350M

## Resumen

Sönke-1.5-350M es un modelo de lenguaje de 348,7 millones de parámetros entrenado desde cero por ProjectAstroAI, un desarrollador individual, sobre hardware propio. Es la versión final del mismo entrenamiento que produjo Sönke-1.0-350M: la 1.0 correspondía al paso 72.480 con 22,8B tokens vistos y la 1.5 al mismo paso con 30B tokens, es decir, los últimos 7B tokens de cómputo adicional sobre la misma ejecución. El modelo está orientado a generación de texto conversacional en inglés, con capacidades básicas de matemáticas, código y un modo de razonamiento previo a la respuesta ("thinking") activable mediante la plantilla de chat.

La relevancia práctica es acotada pero clara: se trata de un ejercicio de entrenamiento reproducible con licencia Apache 2.0, útil para estudiar dinámicas de escalado en modelos pequeños, para experimentar con arquitecturas propias (requiere `trust_remote_code=True`) y como baseline en tareas de generación de texto donde el coste de inferencia es crítico. No compite con modelos de su tamaño en conocimiento factual: sus resultados en MMLU (27,1) están por debajo de SmolLM2-360M (25,0 en la misma evaluación) y muy lejos de Qwen2.5-0.5B (47,5).

Arquitectónicamente es un transformer causal con implementación personalizada del autor, entrenado sobre una mezcla de datasets públicos de preentrenamiento y SFT que incluye corpus educativos, código, matemáticas, datos de instrucciones y conjuntos de NVIDIA Nemotron. El contexto máximo no está declarado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con implementación propia (`custom_code`, requiere `trust_remote_code=True`) |
| Parámetros totales | 348.743.986 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; compatibilidad con GGUF/AWQ no declarada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0, con restricciones adicionales de uso derivadas de LICENSE-DEEPSEEK-MODEL (párrafo 5 y Anexo A) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 350M parámetros con arquitectura propia del autor, no basada en las clases estándar de transformers, lo que obliga a cargarlo con `trust_remote_code=True`. La model card no detalla el número de capas, dimensión oculta, cabezas de atención ni el tipo de positional encoding, por lo que estos datos no están disponibles. Tampoco se especifica si emplea GQA, atención lineal o alguna variante híbrida. Una limitación operativa declarada es que el batching requiere prompts de la misma longitud, lo que sugiere una implementación de atención sin padding dinámico.

El entrenamiento se realizó desde cero sobre 30B tokens, con un total de 72.480 pasos. La mezcla de datos combina corpus de preentrenamiento (finepdfs_edu, dclm, fineweb_edu, FinePhrase, Ultra-FineWeb-L3, Wikipedia), datos de código y matemáticas (UltraData-Code, UltraData-Math, IFM/Code-Reasoning, IFM/Math-Reasoning), datos de comportamiento e instrucciones (IFM/TxT360-v2, IFM/Pretrain-Behaviors) y conjuntos de NVIDIA Nemotron en sus variantes de preentrenamiento especializado, SFT de programación competitiva, matemáticas, ciencia, seguimiento de instrucciones conversacionales y Cascade-2. La proporción exacta de cada fuente no está disponible. No se documenta si hubo RLHF o DPO; los conjuntos Nemotron-SFT indican una fase de supervised fine-tuning. El modo de razonamiento previo se activa o desactiva mediante el parámetro `enable_thinking` de la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno en inglés mediante plantilla de chat (`apply_chat_template`).
- Modo de razonamiento previo a la respuesta, activable con `enable_thinking=True` (por defecto en la plantilla, se desactiva con `enable_thinking=False`).
- Matemáticas básicas: GSM8K de 19,9 en 0-shot sin thinking, una mejora de 7,6 puntos respecto a Sönke-1.0.
- Generación de código de pequeña escala: HumanEval pass@1 de 18,3, frente a 12,2 en la versión anterior.
- Seguimiento de instrucciones conversacionales, apoyado en el conjunto Nemotron-SFT-Instruction-Following-Chat-v3.
- Conocimiento factual general limitado (MMLU 27,1 en 5-shot).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni capacidades multimodales.
- Multilingüismo: únicamente inglés declarado.

## Casos de uso

- Experimentación académica con entrenamiento desde cero: el modelo sirve como caso de estudio de una ejecución completa de 30B tokens con curvas de evaluación publicadas en dos checkpoints (22,8B y 30B), útil para analizar qué tareas mejoran en la fase final del preentrenamiento.
- Baseline ligero en pipelines de generación de texto: con 350M parámetros y pesos en bfloat16 (aproximadamente 700 MB), puede desplegarse en entornos con recursos mínimos para tareas de completado de texto no críticas.
- Generación de datos sintéticos de bajo coste: útil para producir borradores o variaciones de texto a gran escala donde la calidad factual no es requisito, aprovechando su throughput en hardware consumer.
- Pruebas de integración de arquitecturas personalizadas: al requerir `trust_remote_code=True`, es un banco de pruebas para validar flujos de carga de código remoto, serialización de plantillas de chat y compatibilidad con versiones de transformers.
- Investigación sobre modos de razonamiento en modelos pequeños: la comparación entre GSM8K con y sin thinking permite estudiar si el razonamiento explícito aporta ganancia a esta escala.
- Docencia y demostraciones de fine-tuning: su tamaño permite hacer SFT completo en una sola GPU consumer, lo que lo hace adecuado para talleres prácticos de ajuste de modelos.
- Filtrado o clasificación de texto aproximada: con prompts bien acotados puede usarse para etiquetado preliminar en inglés, siempre con validación posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card. Sönke: MMLU 5-shot, HellaSwag y ARC-C 0-shot, GSM8K 0-shot sin thinking, HumanEval pass@1. Los de SmolLM2 en MMLU, ARC-C y HumanEval se ejecutaron con la misma metodología; el resto proviene de las model cards originales con distinto número de shots.

| Modelo | MMLU | HellaSwag | ARC-C | GSM8K | HumanEval |
|---|---|---|---|---|---|
| Sönke-1.5-350M | 27,1 | 43,3 | 29,3 | 19,9 | 18,3 |
| Sönke-1.0-350M | 28,6 | 42,0 | 28,8 | 12,3 | 12,2 |
| SmolLM2-360M | 25,0 | 54,5 | 38,4 | 3,2 | 12,2 |
| Qwen2.5-0.5B | 47,5 | 52,1 | 35,6 | 41,6 | 30,5 |
| Qwen2.5-1.5B | 60,9 | 67,9 | 54,7 | 68,5 | 37,2 |

Lectura de los datos: el modelo mejora claramente en matemáticas y código respecto a su versión anterior, pero retrocede 1,5 puntos en MMLU y queda por detrás de SmolLM2-360M en HellaSwag (43,3 frente a 54,5) y ARC-C (29,3 frente a 38,4). Frente a Qwen2.5-0.5B, la diferencia es de más de 20 puntos en MMLU y de más de 20 en GSM8K. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 1,5-2 GB con contexto moderado.
- Cabe holgadamente en cualquier GPU consumer con 4 GB o más: RTX 3050, RTX 3060, RTX 4060, RTX 4090, así como en GPUs de portátil.
- GPU de datacenter (A100, H100, L40S) no necesarias; solo tendrían sentido para servir muchas réplicas en paralelo.
- Despliegue: la vía documentada es transformers con `trust_remote_code=True`. No se declara soporte de vLLM, TGI, llama.cpp ni Ollama; dado que la arquitectura es personalizada y no hay pesos GGUF publicados, estas opciones no están garantizadas.
- El batching requiere prompts de la misma longitud, lo que limita el throughput en servidores con tráfico heterogéneo y obliga a agrupar peticiones por longitud.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Sönke-1.5-350M | 348,7M | No disponible | 27,1 | 19,9 | 18,3 | Apache 2.0 + restricciones DeepSeek | Hugging Face, transformers con código remoto |
| SmolLM2-360M | 362M | 8.192 tokens (según su model card) | 25,0 | 3,2 | 12,2 | Apache 2.0 | Hugging Face, transformers, GGUF, llama.cpp |
| Qwen2.5-0.5B | 494M | 32.768 tokens (según su model card) | 47,5 | 41,6 | 30,5 | Apache 2.0 | Hugging Face, transformers, GGUF, vLLM, Ollama |
| Qwen2.5-1.5B | 1.540M | 32.768 tokens (según su model card) | 60,9 | 68,5 | 37,2 | Apache 2.0 | Hugging Face, transformers, GGUF, vLLM, Ollama |

Sönke-1.5 destaca únicamente en GSM8K frente a SmolLM2-360M y HumanEval frente a SmolLM2-360M, pero pierde en HellaSwag y ARC-C. Frente a Qwen2.5-0.5B, que tiene un 42% más de parámetros, la diferencia es sustancial en todas las métricas. La ventaja de Sönke es la licencia Apache 2.0 sin gating y un tamaño mínimo, no el rendimiento.

## Limitaciones y advertencias

- El propio autor advierte: "es pequeño, se equivoca en hechos, pierde el hilo en conversaciones largas y a veces estropea el formato. No lo uses para nada que importe".
- Riesgo alto de alucinación en conocimiento factual: MMLU de 27,1 en 5-shot, cercano al azar en un test de cuatro opciones.
- Solo inglés declarado; no hay evaluación de robustez multilingüe.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo.
- La licencia Apache 2.0 viene acompañada de las restricciones de uso de LICENSE-DEEPSEEK-MODEL (párrafo 5 y Anexo A) porque parte de los datos de entrenamiento se generaron con modelos DeepSeek. Es imprescindible revisar ese fichero antes de un uso comercial.
- Requiere `trust_remote_code=True`: ejecuta código del repositorio, lo que implica un riesgo de seguridad en entornos no controlados y complica la auditoría en producción.
- El batching exige prompts de igual longitud, lo que limita su uso en servicios con peticiones concurrentes de distinta longitud.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ) ni integración declarada con motores de inferencia de alto rendimiento.
- Métricas de la comparativa con shot counts heterogéneos en algunos casos, según reconoce el autor; las diferencias pequeñas no son significativas.
- Sin datos de sesgos, toxicidad o evaluación de seguridad publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProjectAstroAI/Sonke-1.5-350M
- Versión anterior (checkpoint a 22,8B tokens): https://huggingface.co/ProjectAstroAI/Sonke-1.0-350M
- Fichero de restricciones de uso: LICENSE-DEEPSEEK-MODEL (incluido en el repositorio de Hugging Face)
- Créditos de datasets: NOTICE (incluido en el repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
