# psyche-org/qwen3.5-2b-centaur-lora-p101-all

## Resumen

`qwen3.5-2b-centaur-lora-p101-all` es un adaptador LoRA desarrollado por `psyche-org` sobre el modelo base `Qwen/Qwen3.5-2B-Base` (revisión `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`). Su propósito no es la generación de texto general, sino la predicción de respuestas humanas en experimentos de comportamiento: se ha ajustado durante una época sobre el dataset `psyche-org/centaur-psych-101-size-all-studies-full-sessions`, compuesto por 80.874 transcripciones.

El adaptador emplea LoRA de rango 64 con rsLoRA y se entrenó con 528,8 millones de tokens en 2.528 pasos de optimizador, con una ventana de contexto de hasta 131.072 tokens por transcripción. Las respuestas del sujeto humano se marcan con el token ` <<response>>` y la función de pérdida se calcula únicamente sobre los tokens de respuesta, lo que convierte al modelo en un predictor condicionado por el contexto del experimento.

Forma parte de una curva de escala: existe la misma receta aplicada a conjuntos de entrenamiento anidados R1, R2 y R3 para varios tamaños de modelo, y el repositorio incluye instantáneas (snapshots) del adaptador a umbrales acumulados de 5M, 10M, 20M, 50M, 100M, 200M y 500M tokens. Es relevante para investigación en simulación de participantes y modelos de comportamiento, no como un asistente conversacional generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-2B) con adaptador LoRA; rango 64, alpha 64, rsLoRA, dropout 0, 10 tipos de modulo objetivo |
| Parametros totales | Adaptador LoRA sobre un modelo base de 2B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens por transcripcion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA), repositorio de 2,0 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3.5-2B-Base`, un transformer decoder-only de 2.000 millones de parámetros. El ajuste usa PEFT con LoRA de rango 64, alpha 64, rsLoRA activado, dropout 0 y 10 tipos de módulos objetivo. El entrenamiento se realizó durante una época sobre `psyche-org/centaur-psych-101-size-all-studies-full-sessions` (revisión `e5c5b564c4276fbf8405c59bd69d1dccd7cae7f5`), con 80.874 transcripciones, 528.857.801 tokens totales, 13.403.259 tokens de respuesta y 10.517.082 respuestas.

La configuración de optimización incluye tasa de aprendizaje de 5e-05 con schedule lineal, 127 pasos de warm-up, 2.528 pasos de optimizador, acumulación de gradiente 32, micro-batch 1, normalización de pérdida por paso y semilla 3407. El punto clave de diseño es que la pérdida se computa solo sobre los tokens posteriores a la marca ` <<response>>`, con lo que el modelo aprende a predecir respuestas humanas condicionadas por el historial de la sesión experimental, no a modelar el texto del experimentador. El repositorio guarda el registro completo en `training-manifest.json` y `train-audit.json`, además de las instantáneas intermedias por número acumulado de tokens.

## Capacidades

- Predicción de respuestas humanas en experimentos de comportamiento, condicionada por el contexto de la transcripción.
- Procesamiento de transcripciones de sesión completas de hasta 131.072 tokens, adecuado para diseños experimentales largos y multi-turno.
- Generación de texto autoregresiva como modelo causal (pipeline `text-generation`).
- Formato de salida controlado: la respuesta esperada se emite tras la marca ` <<response>>`.
- Extracción de snapshots intermedios (5M a 500M tokens) para análisis de curvas de escala y estudio de la evolución del ajuste.
- Integración directa con `transformers` y `peft` mediante `PeftModel.from_pretrained`.
- Tool calling, function calling, agentes, visión, audio, razonamiento matemático y modo thinking: no disponibles en la información proporcionada; el modelo está especializado en una única tarea.

## Casos de uso

- Simulación de participantes en estudios psicológicos: el modelo predice la respuesta de un sujeto virtual dado el contexto completo de la sesión experimental, útil para pre-testear diseños antes de reclutar participantes reales.
- Evaluación de modelos cognitivos de decisión: permite comparar respuestas generadas frente a respuestas humanas reales del corpus Psych-101 y medir el ajuste a nivel de sesión.
- Estudio de curvas de escala temporal: los snapshots a 5M, 10M, 20M, 50M, 100M, 200M y 500M tokens permiten analizar cómo mejora la fidelidad de la predicción a medida que aumenta el entrenamiento, sin reentrenar.
- Generación de datos sintéticos condicionados: rellenar sesiones faltantes o contrafactuales en un corpus experimental manteniendo la estructura de condiciones y estímulos.
- Detección de sesiones atípicas: comparar la respuesta predicha con la respuesta real para señalar transcripciones con baja probabilidad bajo el modelo, como control de calidad del corpus.
- Análisis de robustez a contexto largo: al soportar transcripciones de hasta 131.072 tokens, sirve para estudiar degradación de la predicción en diseños experimentales extensos.
- Investigación metodológica sobre fine-tuning con pérdida selectiva: el esquema de máscara sobre tokens de respuesta es replicable en otras tareas de predicción de anotaciones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (ni MMLU, ni HumanEval, ni GSM8K, ni métricas específicas de predicción de respuestas como exactitud o verosimilitud media).

## Requisitos de hardware

- Modelo base de 2B parámetros en precisión bf16/fp16: aproximadamente 4 GB de pesos; el adaptador LoRA añade un volumen reducido (repositorio de 2,0 GB incluyendo snapshots).
- Inferencia con el adaptador en bf16: VRAM estimada de 6 a 10 GB, dependiendo de la longitud de contexto y del tamaño de lote; no disponible una medición oficial.
- Cabe en GPU de consumo (RTX 3090, RTX 4090, RTX A5000, L40S) en bf16 si se limita el contexto; en GPU de 16 GB puede requerir cuantización o contexto reducido.
- GPU de datacenter recomendadas para contextos largos (hasta 131.072 tokens): A100 40/80 GB, H100, H200.
- Entrenamiento del adaptador: el run usó 2.528 pasos con acumulación de gradiente 32 y micro-batch 1; no se especifica el hardware empleado.
- Opciones de despliegue: PEFT + transformers (ruta oficial en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `psyche-org/qwen3.5-2b-centaur-lora-p101-all` | Base 2B + LoRA rank 64 | 131.072 tokens | Prediccion de respuestas humanas en experimentos | No disponible | Hugging Face (PEFT) |
| `Qwen/Qwen3.5-2B-Base` | 2B | No disponible en la informacion | Generacion de texto general | No disponible en la informacion | Hugging Face |
| Otros modelos de la curva de escala `centaur-lora` (R1, R2, R3 y otros tamanos) | Varios | Hasta 131.072 tokens | Prediccion de respuestas humanas | No disponible | Referenciados en la model card, sin detalle |

No se dispone de alternativas comparables con datos verificados de rendimiento en la información proporcionada; la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo no es un asistente conversacional general: está especializado en predecir respuestas humanas en contextos experimentales del corpus Psych-101 y su uso fuera de ese dominio no está validado.
- Requiere la marca ` <<response>>` en el contexto para funcionar según el esquema de entrenamiento; un prompt sin esa estructura probablemente degrade la calidad de la predicción.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Idiomas soportados no disponibles; el corpus de entrenamiento no especifica composición lingüística.
- Riesgo de alucinación y de sesgo de imitación del corpus: las predicciones reproducen los sesgos presentes en las 80.874 transcripciones, no un comportamiento humano representativo.
- Riesgo de fuga de información: al condicionar por el contexto completo de la sesión, el modelo podría aprovechar artefactos del dataset en lugar de mecanismos conductuales reales.
- El número exacto de parámetros entrenables del adaptador no está publicado; el tamaño del repositorio (2,0 GB) incluye las instantáneas, por lo que no debe interpretarse como tamaño del adaptador final.
- No hay benchmarks publicados, de modo que no es posible comparar su calidad frente a alternativas sin evaluar por cuenta propia.
- El adaptador depende de una revisión concreta del modelo base (`b1485b2fa6dfa1287294f269f5fb618e03d52d7c`); usar otra revisión puede romper la compatibilidad.
- La API de carga en la model card usa `Qwen3_5ForCausalLM`; verificar la disponibilidad de esa clase en la versión de `transformers` instalada antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/psyche-org/qwen3.5-2b-centaur-lora-p101-all
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/psyche-org/centaur-psych-101-size-all-studies-full-sessions
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
