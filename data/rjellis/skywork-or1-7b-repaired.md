# rjellis/Skywork-OR1-7B-Repaired

## Resumen

`Skywork-OR1-7B-Repaired` es una revisión quirúrgica del punto de control `Skywork/Skywork-OR1-7B`, un modelo de razonamiento de 7 615 616 512 parámetros derivado de la familia DeepSeek-R1-Distill-Qwen-7B y construido sobre la arquitectura Qwen2.5-7B. Lo publica el usuario `rjellis` el 1 de enero de 2027 bajo licencia Apache-2.0 y en formato safetensors, con etiquetas que lo identifican como modelo de texto conversacional orientado a razonamiento, RLVR y reparación posterior al entrenamiento.

Su propósito no es superar al modelo original en matemáticas de competición, sino mitigar una degradación concreta: el refuerzo sin penalización KL (`β_KL = 0`) que Skywork aplicó tras el SFT aleja la distribución del modelo del comportamiento conversacional general, empeorando el seguimiento de instrucciones, la recuperación de conocimiento y la calibración fuera de tarea. La edición de pesos en BF16 que propone el autor se ejecuta en aproximadamente 60 segundos, sin reentrenamiento ni pasos adicionales de RL, y consigue recuperar la mayor parte de ese comportamiento perdido.

El dato de referencia es la perplejidad en WikiText-2, que pasa de 35,52 en el modelo pre-RL a 50,14 en el modelo RL y baja a 36,28 en esta versión reparada, es decir, un 94,8 % de recuperación. La versión publicada tiene 0 descargas y 0 «likes» en el Hub en el momento de redactar la ficha, por lo que debe tratarse como un experimento reproducible de investigación más que como un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5-7B (denso, basado en `DeepSeek-R1-Distill-Qwen-7B`), sin capa MoE |
| Parametros totales | 7 615 616 512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (valor usado en la evaluación AIME y en el arranque con vLLM; `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible en la información del autor; los pesos se distribuyen en BF16, aptos para cuantización posterior a int8/int4 con herramientas estándar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0, con atribución a `Skywork/Skywork-OR1-7B` y `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` |
| Formato de pesos | Safetensors (tamaño del repositorio: 15,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B, un transformer denso de tipo decoder-only con atención por grupos de consulta (GQA) y ventana de contexto de 32 768 tokens, heredada de la destilación de DeepSeek-R1. El modelo original de Skywork añadió un ciclo de aprendizaje por refuerzo con recompensas verificables (RLVR) sobre el punto de control SFT de la familia OR1, orientado a matemáticas de competición. La versión reparada no repite ningún entrenamiento: aplica una edición selectiva de pesos en BF16 sobre el punto de control posterior al RL, documentada por el autor como una intervención de 60 segundos.

La motivación técnica es la deriva de distribución introducida por el RL sin penalización KL. El autor compara tres puntos de control con los mismos prompts y ajustes de decodificación: el SFT pre-RL (`DeepSeek-R1-Distill-Qwen-7B`), el RL sin tocar (`Skywork-OR1-7B`) y el reparado. No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset original, ni sobre fases de RLHF o DPO; las etiquetas de la tarjeta mencionan `continual-learning`, `rlvr` y `post-hoc-repair` como descriptores, sin detalle adicional.

Una novedad operativa de esta publicación es el soporte explícito de dos modos de decodificación documentados: el modo «direct-chat», que rellena un bloque de etiquetas think vacío para desactivar la cadena de pensamiento, y el modo «native thinking», que permite generar hasta 4 096 tokens de razonamiento abierto. El autor reporta que el modo nativo reduce la longitud mediana de respuesta de 962 a 808 tokens, eliminando el 86 % del aumento de verbosidad introducido por el RL.

## Capacidades

- Generación de texto conversacional multi-turno en inglés con plantilla de chat estándar.
- Razonamiento matemático de competición, evaluado en AIME 2024 y 2025 con tramos de hasta 32 768 tokens de generación.
- Dos modos de razonamiento seleccionables: cadena de pensamiento nativa (hasta 4 096 tokens de razonamiento) y modo directo sin razonamiento explícito mediante un bloque de etiquetas think vacío.
- Seguimiento de instrucciones factuales y formateadas, medido con IFEval.
- Recuperación de conocimiento y respuesta a preguntas de dominio general, medido con MMLU-Pro en modo directo.
- Calibración fuera de tarea, cuantificada como divergencia KL frente a la distribución pre-RL en WikiText-2 y UltraChat.
- Generación de código y matemáticas en formato de respuesta directa, típico del linaje Qwen2.5.
- No se documenta soporte de tool calling o function calling, ni ejecución de agentes multi-paso, ni capacidades multimodales (visión o audio) en la información disponible.

## Casos de uso

- Calibración de modelos de razonamiento en investigación: utilizar la pareja `Skywork-OR1-7B` y esta versión reparada para medir cuánto comportamiento general se pierde al aplicar RLVR sin penalización KL y cuánto se recupera con una edición de pesos de bajo coste.
- Asistentes conversacionales en inglés con baja latencia: activar el modo «direct-chat» rellenando las etiquetas think vacías permite respuestas rápidas en tareas sencillas sin cadena de pensamiento, con un modelo de 7 600 M de parámetros que cabe en una GPU de consumo de 24 GB en BF16 con cuantización.
- Evaluación de pipelines de matemáticas de competición en modo conciso: el autor reporta un aumento de resolución de 58 a 82 problemas de AIME 2024+2025 cuando se restringe la generación a 8 000 tokens o menos, lo que es útil para sistemas con presupuesto de cómputo limitado.
- Reducción de verbosidad en producción: el modo de pensamiento nativo reduce la longitud mediana de respuesta de 962 a 808 tokens, lo que rebaja el coste por petición en despliegues con miles de consultas diarias.
- Banco de pruebas para investigaciones sobre reparación post-hoc de modelos RL: el repositorio documenta el procedimiento y las métricas de KL exacta en FP32, y sirve como línea base reproducible con licencia Apache-2.0.
- Sustitución directa de `Skywork/Skywork-OR1-7B` en despliegues existentes con vLLM: la compatible arquitectura Qwen2 y el mismo espacio de vocabulario permiten cambiar `model_id` y servir con `vllm serve rjellis/Skywork-OR1-7B-Repaired --dtype bfloat16 --max-model-len 32768`.
- Clasificación y anotación en inglés con seguimiento de instrucciones estricto: el rendimiento en IFEval (287/541) y MMLU-Pro (52/294) iguala o supera al punto de control pre-RL en modo directo, lo que permite usarlo para tareas estructuradas sin cadena de pensamiento.

## Benchmarks y rendimiento

Todas las evaluaciones se ejecutaron en BF16 con los mismos prompts y ajustes de decodificación. «Base» es `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` (SFT pre-RL), «RL» es `Skywork/Skywork-OR1-7B` y «Repaired» es esta versión.

| Benchmark | Base | RL | Repaired | Nota |
|---|---:|---:|---:|---|
| WikiText-2 KL (FP32 exacta frente a Base) | 0,00000 | 0,07206 | 0,00298 | 24,2× menor (−95,9 %) |
| WikiText-2 perplejidad | 35,52 | 50,14 | 36,28 | 94,8 % recuperado |
| UltraChat-200 KL (FP32 exacta frente a Base) | 0,00000 | 0,01849 | 0,00123 | 15,0× menor; 200/200 más cercanos |
| IFEval-541 (direct-chat) | 287/541 (53,0 %) | 268/541 (49,5 %) | 287/541 (53,0 %) | 100 % recuperado (p = 0,0344) |
| MMLU-Pro (294, direct-chat) | 51/294 (17,3 %) | 40/294 (13,6 %) | 52/294 (17,7 %) | 109 % recuperado (p = 0,0290) |
| AIME 2024+2025 (32k, avg@4) | — | 58,75 % (141/240) | 53,33 % (128/240) | 90,8 % conservado (Δ = −5,42 ± 3,09 pp) |
| AIME 2024+2025 (≤ 8k, exploratorio) | — | 24,2 % (58/240) | 34,2 % (82/240) | +10,0 pp en resoluciones concisas |

Ajustes de evaluación: vLLM en BF16, `max_tokens = 32768`, `temperature = 0,6`, `top_p = 0,95` y `avg@4` sobre 60 problemas × 4 muestras = 240 dibujos. En el subconjunto de 494 elementos sin límite de tokens evaluado en los tres puntos de control, IFEval-541 evoluciona de 263 a 245 y luego a 260 (p = 0,0674). Con generación nativa de razonamiento hasta 4 096 tokens, la precisión en IFEval-541 permanece plana (Base 316, RL 295, Repaired 289; p = 0,6306), pero la longitud mediana de respuesta baja de 962 a 808 tokens. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM en BF16: los 7 615 616 512 parámetros ocupan aproximadamente 15,2 GB de pesos, más los estados de KV y el overhead del motor; el autor ejecuta evaluación y servicio con vLLM a longitud de contexto 32 768, que exige holgura adicional sobre esa cifra.
- GPU recomendadas para producción: A100 o H100 de 40 GB o más para servir el contexto completo de 32 768 tokens en BF16 sin compresión.
- GPU de consumo: en BF16 la cuantización no es estándar y no cabe con holgura en una RTX 4090 de 24 GB si se sirve contexto largo; con cuantización int4/int8 generada por el usuario (no documentada por el autor) cabría en tarjetas de 16 a 24 GB.
- Motores de despliegue documentados: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 32768`) y Transformers con `torch_dtype=torch.bfloat16` y `device_map="auto"`. No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. El autor no publica medidas de tasa de tokens por segundo ni latencia; la única cifra de eficiencia relacionada es la reducción del 86 % del incremento de verbosidad del RL en modo de pensamiento nativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|
| `Skywork-OR1-7B-Repaired` (esta versión) | 7 615 M | 32 768 | Apache-2.0 | AIME 24+25: 53,33 % (32k); IFEval-541: 53,0 % | Hub de Hugging Face, 0 descargas |
| `Skywork/Skywork-OR1-7B` | 7 615 M | 32 768 | Apache-2.0 (según modelo base) | AIME 24+25: 58,75 % (32k); IFEval-541: 49,5 % | Hub de Hugging Face |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` | 7 615 M | 32 768 | MIT (según atribución declarada) | IFEval-541: 53,0 %; MMLU-Pro: 17,3 %; AIME no evaluado en esta tabla | Hub de Hugging Face |

La comparación directa muestra el compromiso asumido: la versión reparada sacrifica 5,42 puntos de precisión en AIME 24+25 a 32 000 tokens para reducir la divergencia KL frente al modelo SFT en un 95,9 % y recuperar IFEval-541 hasta el nivel del punto de control pre-RL. Frente al modelo RL original gana 10,0 puntos en AIME con presupuesto de 8 000 tokens o menos.

## Limitaciones y advertencias

- El modelo solo declara inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está evaluado y no debe asumirse.
- La edición de pesos es una intervención manual en BF16 documentada como «quirúrgica»; no existen evaluaciones independientes de terceros que reproduzcan las cifras del autor.
- La recuperación en IFEval y MMLU-Pro se mide con tamaños de muestra pequeños (541 y 294 elementos) y en el caso de MMLU-Pro la puntuación absoluta, 17,7 %, es baja, lo que limita su uso para tareas de conocimiento intensivo.
- La caída de 5,42 puntos porcentuales en AIME a 32 000 tokens supone una pérdida real de capacidad de razonamiento matemático con presupuestos largos; en entornos que prioricen la precisión matemática máxima conviene usar el punto de control RL original.
- El modo direct-chat depende de prellenar un bloque de etiquetas think vacío; si el cliente no respeta esa convención, el modelo generará cadena de pensamiento y sus respuestas serán más verbosas.
- El autor advierte de que el modo de pensamiento nativo con hasta 4 096 tokens mantiene la precisión plana y reduce la longitud, pero no elimina el sesgo de verbosidad en todos los casos.
- El repositorio tiene 0 descargas y 0 «likes» en el momento de la ficha; no hay garantía de mantenimiento, canal de incidencias ni versionado más allá de la actualización del 1 de enero de 2027.
- Licencia Apache-2.0 con atribución a MIT y Apache-2.0 en los modelos upstream: es necesario conservar los ficheros `LICENSE` y `NOTICE` de los modelos originales.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rjellis/Skywork-OR1-7B-Repaired
- Modelo base RL: https://huggingface.co/Skywork/Skywork-OR1-7B
- Modelo base SFT: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Ficheros de licencia y atribución del repositorio: `LICENSE` y `NOTICE` en la raíz del repositorio del Hub.
- No se proporcionan enlaces a papers, blogs, repositorios de código o demos en la información disponible.
