# WUrbane/biofacts-520m

## Resumen

BioFacts 520M es un conjunto de cuatro checkpoints de 520M de parametros derivados de un estudio controlado sobre optimizadores (AdamW frente a Muon) publicado bajo el marco RebindEval. El autor, WUrbane, parte de dos checkpoints preentrenados con 42B de tokens (uno optimizado con AdamW y otro con Muon, ambos de 520M) y los afina durante una epoca sobre BioFacts, una tarea sintetica de control que mide memorizacion de hechos: 16 familias de 32 personas ficticias con cuatro atributos cada una, presentadas con distintas frecuencias segun el nivel.

El objetivo no es un modelo de proposito general, sino un banco de pruebas reproducible para responder a una pregunta mecanistica: cuando un modelo resuelve problemas de razonamiento generados por reglas, ejecuta el calculo aprendido o recupera de memoria. RebindEval evalua con numeros nuevos (Seen) y con nombres entrenados trasladados a roles que nunca ocuparon (Rebind). La relevancia actual radica en que proporciona evidencia empirica sobre como la eleccion del optimizador afecta al enlace de variables, un aspecto poco estudiado frente al debate sobre datos y arquitectura.

Los modelos emplean la arquitectura Llama clásica (decodificador transformer denso) con 32 capas, dimension oculta de 1024, MLP de 4096 y 16 cabezas de atencion. Cada subcarpeta del repositorio contiene un directorio completo de modelo (pesos, configuracion, tokenizador, model card y `EXPORT.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decodificador denso), 32 capas, hidden size 1024, MLP 4096, 16 cabezas |
| Parametros totales | 799,6M totales / 536,9M sin embeddings |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (prompt <= 1024, objetivo <= 768) |
| Tipos de cuantizacion | no disponible (pesos exportados en FP32) |
| Idiomas soportados | en (ingles) |
| Licencia | base-model-terms (licencia "other", heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo estandar de tipo Llama, denso y de tamano medio (536,9M de parametros no-embedding, 799,6M totales), con 32 capas, ancho de 1024, MLP de 4096 y 16 cabezas de atencion. No hay innovaciones arquitectonicas propias; el interes reside en el protocolo de entrenamiento y evaluacion.

Los modelos base se preentrenaron sobre 42B de tokens con dos optimizadores distintos (AdamW o Muon), produciendo dos "fuentes" (A y M). Sobre cada fuente se ejecuta un ajuste fino de una sola epoca (682 pasos, batch de 64 secuencias, hasta 2048 tokens) sobre BioFacts, replicado con AdamW y Muon. El optimizador comparado actualiza las matrices ocultas de atencion y MLP; embeddings, capa de salida y normas usan siempre AdamW con η = 3e-5. Muon emplea momento 0.95 con Nesterov, cinco iteraciones de Newton-Schulz y escala de actualizacion √max(1, m/n). Learning rates: 1e-4 (fuente AdamW, AdamW), 1e-3 (fuente AdamW, Muon), 3e-5 (fuente Muon, AdamW) y 3e-4 (fuente Muon, Muon). Sin weight decay, clipping de gradiente a norma 1, calentamiento lineal de 48 pasos seguido de coseno hasta 0,1× el pico, precision FP32 con productos en TF32. Hardware de entrenamiento: NVIDIA H100, H200, A100 y A800.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre prompts estructurados de BioFacts.
- Recuerdo de hechos almacenados (recall) evaluado mediante teacher forcing en prompts tipo cloze con la formulacion de entrenamiento.
- Razonamiento de composicion de dos saltos (TwoHop) evaluado sobre la respuesta greedy completa.
- Enlace de variables (variable binding) y evaluacion de rebinding: trasladar nombres entrenados a roles nuevos.
- Capacidad de respuesta a prompts de hasta 1024 tokens generando hasta 768 tokens objetivo (ventana total 2048).
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre optimizadores: comparar AdamW y Muon manteniendo fijos datos, arquitectura y presupuesto de pasos, usando los cuatro checkpoints como replicas controladas de un mismo experimento.
- Estudios de mecanica interpretativa: analizar si el modelo recupera hechos de memoria o ejecuta un calculo aprendido, aprovechando la separacion entre particiones Seen y Rebind.
- Evaluacion de memorizacion frente a generalizacion: usar las frecuencias 320, 16, 4 y 1 por persona para trazar curvas de memorizacion y elegir el regimen util en experimentos de control.
- Banco de pruebas de metricas de binding: validar nuevas metricas de enlace de variables con un conjunto sintetico de estructura conocida y ground truth exacto.
- Reproduccion de resultados: los `EXPORT.json` por subcarpeta registran learning rates, matrices bajo Muon, potencia espectral y hash de schedule, lo que permite auditar y replicar cada ejecucion.
- Deteccion de fugas por memoria en modelos de razonamiento: usar Rebind como prueba adversarial para comprobar si un modelo de 520M generaliza reglas o memoriza cadenas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion se realiza con las metricas propias de RebindEval (recall de BioFacts por teacher forcing y TwoHop sobre la respuesta greedy) y los registros estan en el dataset `WUrbane/rebindeval-results`; los valores numericos concretos no se especifican en la model card proporcionada.

## Requisitos de hardware

- Inferencia en FP32: los pesos de 799,6M de parametros ocupan aproximadamente 3,2 GB, mas la cache KV para 2048 tokens (32 capas, 16 cabezas), lo que situa el consumo en torno a 4-5 GB de VRAM.
- Cuantizacion: no se distribuyen variantes cuantizadas; el protocolo de evaluacion asume FP32.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3090, RTX 4090, incluso 8 GB) y tambien en A100, H100, A800 y H200, que fueron las usadas en entrenamiento.
- Despliegue: compatible con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) usando `subfolder`; al ser arquitectura Llama estandar es convertible a GGUF/llama.cpp y soportado por vLLM y TGI, aunque no hay pipelines publicados para este checkpoint.
- Prestaciones estimadas: no disponibles; el entrenamiento uso GPUs H100/H200/A100/A800 con FP32 y TF32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| BioFacts 520M (este) | 799,6M totales / 536,9M sin embeddings | 2048 | base-model-terms | Control de memorizacion y binding |
| AdamW source 520M | misma arquitectura | 2048 | base-model-terms | Preentrenamiento AdamW (42B tokens) |
| Muon source 520M | misma arquitectura | 2048 | base-model-terms | Preentrenamiento Muon (42B tokens) |
| Llama de ~0,8B tipo SmolLM/Qwen2 | ~0,5-1B | 2048-32 768 | Apache-2.0 / MIT | Proposito general |

La comparacion con modelos de proposito general no es significativa en rendimiento de tareas estandar, ya que BioFacts 520M no fue ajustado para ello; la comparativa relevante es frente a sus propios checkpoints de origen y a las otras variantes del estudio RebindEval.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta destinado a produccion ni a tareas generales de generacion.
- Especializado en una tarea sintetica (BioFacts) con prompts muy concretos; fuera de ese formato su utilidad es limitada.
- Solo ingles y vocabulario/tokenizador heredados del preentrenamiento base.
- Riesgo elevado de alucinacion fuera del dominio; incluso dentro de BioFacts, el modelo puede memorizar en lugar de ejecutar el razonamiento, precisamente lo que RebindEval mide.
- Licencia `base-model-terms` (no estandar); revisar las condiciones heredadas del modelo base antes de cualquier uso comercial.
- El entrenamiento uso kernels GPU no deterministas, por lo que una reproduccion exacta de resultados requiere tolerancia en las metricas.
- El repositorio ocupa 12,8 GB y contiene cuatro modelos completos en FP32; descargar solo la subcarpeta necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/biofacts-520m
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_520m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_520m_4
- Pagina del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Codigo en GitHub: https://github.com/WenbinWang12/RebindEval
- Dataset de resultados: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Coleccion de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
