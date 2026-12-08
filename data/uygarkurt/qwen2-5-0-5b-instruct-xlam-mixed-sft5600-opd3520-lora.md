# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd3520-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd3520-lora` es un adaptador LoRA desarrollado por Uygar Kurt que se monta sobre `Qwen/Qwen2.5-0.5B-Instruct` para especializarlo en tool calling estructurado y en la abstención cuando las herramientas ofrecidas son irrelevantes. No se trata de un modelo completo, sino de pesos de adaptador PEFT que deben cargarse sobre el modelo base original de Qwen.

El entrenamiento combina dos fases: 5.600 actualizaciones de supervised fine-tuning (SFT) seguidas de 3.520 actualizaciones de on-policy distillation (OPD), en las que un profesor congelado (`Qwen/Qwen2.5-3B-Instruct`) transfiere sus distribuciones de probabilidad de token sobre las respuestas generadas por el propio alumno. El conjunto de datos empleado es `uygarkurt/xlam-tool-calling-mixed`, orientado a la generación de llamadas a funciones y a la decisión de no invocar ninguna herramienta cuando el contexto no lo justifica.

Su relevancia es metodológica más que de rendimiento: demuestra que es posible especializar un modelo de 0,5B parámetros en tool calling en una GPU de consumo y en poco más de dos horas de entrenamiento. El resultado, sin embargo, es mixto: mejora la precisión de llamada en BFCL single-turn (53,04% a 56,53%) y la relevancia de invocación (83,33% a 100%), pero degrada la precisión exacta de tool-call en xLAM (78,99% a 69,25%) y la detección de irrelevancia (49,46% a 8,55%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5) con adaptador LoRA |
| Parámetros totales | 0,5B en el modelo base; adaptador LoRA de rango no disponible |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5 soporta 32.768 tokens; la evaluación del adaptador trunca prompts a 640 tokens) |
| Tipos de cuantización | No disponible para el adaptador; el base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) vía herramientas externas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen2.5-0.5B-Instruct`, un transformer decoder-only denso de 0,5B parámetros con atención causal estándar. El adaptador es de tipo LoRA (Low-Rank Adaptation) y se distribuye en formato PEFT, por lo que requiere cargar el modelo base original y aplicar los pesos del adaptador encima. No se especifica el rango ni el módulo de aplicación del LoRA en la información disponible.

El proceso de entrenamiento consta de dos etapas. La primera es un SFT de 5.600 actualizaciones (0,9 horas) sobre el dataset mixto de tool calling. La segunda es una destilación on-policy de 3.520 actualizaciones (1,3 horas) en la que el alumno genera respuestas y el profesor `Qwen2.5-3B-Instruct` proporciona las probabilidades objetivo token a token. El tiempo total de entrenamiento reportado es de 2,2 horas, excluyendo carga de modelos, preparación de datos y evaluación externa. El autor publica una cita asociada a un artículo en Research Square titulado "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU".

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: generación de llamadas a funciones en formato JSON con nombre de función y argumentos.
- Abstención ante herramientas irrelevantes: el adaptador está entrenado explícitamente para no invocar funciones cuando el contexto no lo requiere, aunque los resultados de evaluación muestran que esta capacidad empeora tras la fase OPD.
- Razonamiento básico y matemáticas heredados del modelo base, con rendimiento limitado por el tamaño (0,5B).
- Soporte de conversaciones multi-turno heredado del formato instruct del base.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Prototipado de agentes con tool calling en local: el adaptador permite experimentar con flujos de function calling sobre un modelo de 0,5B que cabe en cualquier GPU de consumo, útil para validar pipelines antes de escalar a modelos mayores.
- Enrutamiento de intenciones en asistentes: dado un conjunto de herramientas disponibles, el modelo decide si invocar una función o abstenerse, adecuado para clasificadores de intención ligeros en entornos con recursos limitados.
- Evaluación de técnicas de post-entrenamiento: sirve como referencia reproducible para comparar SFT frente a SFT + OPD en tareas de tool calling, con métricas publicadas y scripts de evaluación enlazados.
- Educación e investigación: ejemplo didáctico de destilación on-policy con profesor congelado y alumno pequeño, documentado con tiempos y checkpoints.
- Generación de llamadas a API en entornos de bajo coste: para tareas simples de extracción de parámetros y formateo de llamadas donde la latencia y el coste importan más que la precisión exacta.
- Pruebas de robustez de abstención: el contraste entre los checkpoints SFT y SFT + OPD permite estudiar cómo la destilación afecta la calibración de la decisión de invocar o no una herramienta.

## Benchmarks y rendimiento

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Adaptador SFT inicial | SFT 5.600 | 39,42% | 18,00% | 31,24% | 78,99% | 96,86% | 53,04% | 83,33% | 49,46% | 0,9 |
| SFT + OPD (este adaptador) | OPD 3.520 | 39,28% | 17,40% | 31,24% | 69,25% | 87,51% | 56,53% | 100,00% | 8,55% | 2,2 |

Notas de evaluación según la model card: xLAM ETC es precisión exacta de tool-call y xLAM FNA es precisión del nombre de función, medidos sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el límite de 640 tokens de prompt. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3 single-turn. Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa precisión estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios del autor.

## Requisitos de hardware

- VRAM para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB; en cuantización de 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA añade una sobrecarga mínima (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para inferencia no interactiva.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp y Ollama requieren fusionar el adaptador con el base y convertir a GGUF; vLLM y TGI admiten adaptadores LoRA de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia muy baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | No disponible (base: 32.768) | Especializado, con abstención | No disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Básico, no especializado | Apache 2.0 (según el base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Bueno, sin entrenamiento específico | Apache 2.0 (según el base) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | No disponible | Especializado, sin OPD | No disponible | Hugging Face |

La comparación con el base y con el profesor es la más informativa: el adaptador mejora el base en tool calling estructurado a costa de degradar otras métricas, y se queda por debajo del profesor de 3B en capacidad general, como era de esperar por tamaño.

## Limitaciones y advertencias

- La fase OPD degrada métricas clave: xLAM ETC baja de 78,99% a 69,25%, xLAM FNA de 96,86% a 87,51% y la detección de irrelevancia cae de 49,46% a 8,55%. El modelo tiende a invocar herramientas incluso cuando no procede.
- El rendimiento general es bajo por el tamaño del base: MMLU 39,28%, MATH-500 17,40% e IFEval 31,24%, insuficientes para tareas de razonamiento complejo o generación de código fiable.
- Solo soporta inglés según la model card; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- La evaluación trunca prompts a 640 tokens y descarta 743 de 3.289 ejemplos, lo que limita la validez de las métricas para contextos largos.
- Licencia no especificada: no se puede confirmar el uso comercial del adaptador. El modelo base Qwen2.5 se distribuye bajo Apache 2.0, pero el adaptador no declara licencia propia.
- Riesgo de alucinación en argumentos de funciones y en la selección de herramientas, especialmente en dominios no cubiertos por el dataset de entrenamiento.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autónomo y el repositorio pesa 0,0 GB (solo pesos del adaptador).
- Sin datos de sesgos publicados; al entrenarse sobre un dataset específico de tool calling, la distribución de dominios es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd3520-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Artículo citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
