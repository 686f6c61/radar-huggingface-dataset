# WUrbane/biofacts-300m

## Resumen

WUrbane/biofacts-300m es un repositorio que agrupa cuatro modelos de lenguaje de 300M de parametros (arquitectura Llama) obtenidos mediante ajuste fino sobre dos checkpoints preentrenados distintos, uno entrenado con AdamW (`OptimizerStudy/adamw_300m_4`) y otro con Muon (`OptimizerStudy/muon_300m_4`), ambos sobre 24.000 millones de tokens. El objetivo no es ofrecer un asistente generalista, sino servir de material experimental para RebindEval, un banco de pruebas que estudia "Same Fit, Different Bindings: Muon and AdamW Diverge on Variable Rebinding": si un modelo aprende a ejecutar el computo aprendido o si depende de la memorizacion.

La tarea de ajuste fino es BioFacts, una tarea de control sintetica con 16 familias de 32 personas ficticias con cuatro atributos cada una, que aparecen 320, 16, 4 o 1 veces segun el nivel. Cada checkpoint fuente se ajusta durante una epoca (682 pasos, 43.648 problemas) una vez con AdamW y otra con Muon, produciendo cuatro variantes alojadas en subcarpetas del mismo repositorio. La relevancia actual es metodologica: permite comparar optimizadores manteniendo fijos datos, arquitectura y presupuesto de computo.

El repositorio tiene un tamano de 8,0 GB, no registra descargas ni "likes" en el momento de la consulta y se publico el 22 de noviembre de 2026, con ultima actualizacion el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 32 capas, dimension oculta 768, MLP de 3.072, 12 cabezas de atencion |
| Parametros totales | 499,0M (302,0M sin contar embeddings) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens como maximo en entrenamiento (prompt <= 1.024, objetivo <= 768); no se documenta contexto extendido en inferencia |
| Tipos de cuantizacion | no disponible (los ejemplos de la model card usan FP32; no se publican pesos GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | `other`, con nombre `base-model-terms` (terminos del modelo base) |
| Formato de pesos | safetensors, via `transformers` |

## Arquitectura y entrenamiento

Los cuatro modelos parten de dos checkpoints de 300M preentrenados sobre 24.000 millones de tokens, uno con AdamW y otro con Muon, y comparten arquitectura Llama de 32 capas, 768 de dimension oculta, MLP de 3.072 y 12 cabezas. El ajuste fino se hace durante una epoca sobre BioFacts (43.648 problemas, 682 pasos, lotes de 64 secuencias de hasta 2.048 tokens), con perdida de entropia cruzada sobre los tokens objetivo y el token de fin de secuencia, sin perdida en el prompt y sin token de inicio de secuencia. El optimizador comparado actualiza las matrices ocultas de los bloques de atencion y MLP, mientras que embeddings, capa de salida y normalizaciones se actualizan siempre con AdamW a tasa 3e-5. Las tasas de aprendizaje son 3e-4 (fuente AdamW, ajuste con AdamW), 3e-3 (fuente AdamW, ajuste con Muon), 3e-5 (fuente Muon, ajuste con AdamW) y 3e-4 (fuente Muon, ajuste con Muon).

Detalles de optimizacion: Muon usa momento 0.95 con actualizaciones Nesterov, 5 iteraciones de Newton-Schulz y escalado de la actualizacion de una matriz m x n por sqrt(max(1, m/n)); AdamW usa beta = (0.9, 0.95) y epsilon = 1e-8. Sin decaimiento de peso en ningun parametro y recorte de gradiente por norma 1. El calendario de tasa es calentamiento lineal de 48 pasos seguido de coseno hasta 0,1 veces el pico. Precision FP32 en parametros y estados del optimizador, con productos matriciales en TF32. El orden de datos usa una rotacion con semilla 20261022. El entrenamiento se ejecuto en GPUs NVIDIA H100, H200, A100 y A800.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre prompts de la tarea BioFacts.
- Recuperacion de hechos almacenados sobre personas ficticias (tarea de control de memorizacion).
- Composicion de dos saltos (TwoHop) sobre la respuesta generada de forma codiciosa.
- Evaluacion de enlace de variables (variable binding) y rebindeo de nombres a roles no vistos durante el entrenamiento.
- Inferencia determinista reproducible con decodificacion codiciosa y sin token de inicio de secuencia, tal como se uso en entrenamiento y evaluacion.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre optimizadores: comparar AdamW y Muon con datos, arquitectura y presupuesto de computo identicos, usando los cuatro modelos como una unica linea base experimental.
- Estudio de memorizacion frente a ejecucion: evaluar con teacher forcing en prompts cloze si el modelo recupera hechos vistos 320, 16, 4 o 1 veces durante el entrenamiento.
- Analisis de enlace de variables: medir si el modelo generaliza a nombres nuevos en el mismo rol y a nombres entrenados movidos a roles que nunca ocuparon (condicion Rebind).
- Reproduccion de resultados del articulo: cada subcarpeta incluye configuracion, tokenizador, model card y `EXPORT.json` con tasas de aprendizaje, matrices bajo Muon y hash del calendario, lo que permite repetir exactamente cada bloque experimental.
- Banco de pruebas de composicion de dos saltos: usar la tarea TwoHop para estudiar el encadenamiento de hechos aprendidos con decodificacion codiciosa.
- Educacion y divulgacion tecnica: modelos de 300M que caben en una GPU de consumo para demostrar efectos de optimizador y de frecuencia de datos en un entorno controlado.
- Comparacion de sensibilidad a la tasa de aprendizaje: las cuatro variantes cubren tasas separadas por ordenes de magnitud (3e-4, 3e-3, 3e-5, 3e-4) sobre las mismas fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia de evaluacion (recuerdo de BioFacts con teacher forcing sobre prompts cloze en el fraseo entrenado, y composicion TwoHop sobre la respuesta codiciosa completa), con intervalos de bootstrap sobre familias y bloques, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en FP32 por el total de 499,0M de parametros, mas memoria para el estado de KV y activaciones; en BF16/FP16 rondaria 1 GB de pesos. No se publican pesos cuantizados.
- GPU recomendadas: H100, H200, A100 y A800 son las usadas en el entrenamiento; para inferencia de 300M basta cualquier GPU de consumo reciente.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) sin problemas, incluso en FP32.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `subfolder` (soporte nativo del ejemplo oficial); el repositorio marca `endpoints_compatible`. No se documentan pesos GGUF ni integracion con llama.cpp u Ollama; vLLM y TGI no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WUrbane/biofacts-300m (este) | 499,0M totales / 302,0M no-embedding | hasta 2.048 en entrenamiento | ajuste fino en BioFacts (tarea sintetica de control) | base-model-terms | Hugging Face, 4 subcarpetas |
| OptimizerStudy/adamw_300m_4 | 300M | no disponible | preentrenamiento con AdamW sobre 24B tokens | no disponible | Hugging Face (modelo base) |
| OptimizerStudy/muon_300m_4 | 300M | no disponible | preentrenamiento con Muon sobre 24B tokens | no disponible | Hugging Face (modelo base) |
| Otros modelos de la misma escala (p. ej. familia Llama de 300M-400M) | del orden de 300-500M | variable | proposito general | variable | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo de investigacion especializado en una tarea sintetica de control; no esta pensado como asistente general ni para produccion.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo alto de alucinacion fuera del dominio BioFacts, ya que el ajuste fino es de una epoca sobre datos sinteticos de personas ficticias.
- El entrenamiento uso kernels de GPU no deterministas, por lo que reentrenar una configuracion puede no reproducir exactamente los pesos; la reproducibilidad es estadistica, no exacta.
- La licencia es `other` con nombre `base-model-terms`: hay que revisar los terminos de los modelos base antes de cualquier uso comercial.
- El repositorio no registra descargas ni "likes", lo que sugiere ausencia de validacion externa.
- No se publican cuantizaciones ni SOPORTE para herramientas de inferencia optimizada; el despliegue depende de `transformers`.
- La evaluacion debe hacerse con el formato exacto del apendice "Control Tasks" (sin token de inicio de secuencia, decodificacion codiciosa); usar otro formato invalida las comparaciones.
- El contexto maximo de 2.048 tokens limita tareas de razonamiento de cadena larga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/biofacts-300m
- Pagina del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Codigo en GitHub: https://github.com/WenbinWang12/RebindEval
- Coleccion de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset de registros de evaluacion: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_300m_4 (revision `bbaf9e556f0b`)
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_300m_4 (revision `d876956fc69e`)
- Subcarpetas de modelos:
  - `rrbf-300m-A-adamw-lr3e-4-k1-o22`: https://huggingface.co/WUrbane/biofacts-300m/tree/main/rrbf-300m-A-adamw-lr3e-4-k1-o22
  - `rrbf-300m-A-muon-lr3e-3-k1-o22`: https://huggingface.co/WUrbane/biofacts-300m/tree/main/rrbf-300m-A-muon-lr3e-3-k1-o22
  - `rrbf-300m-M-adamw-lr3e-5-k1-o22`: https://huggingface.co/WUrbane/biofacts-300m/tree/main/rrbf-300m-M-adamw-lr3e-5-k1-o22
  - `rrbf-300m-M-muon-lr3e-4-k1-o22`: https://huggingface.co/WUrbane/biofacts-300m/tree/main/rrbf-300m-M-muon-lr3e-4-k1-o22
- Articulo asociado: seccion "Why the Deficit Arises" (parrafo "Fact memorization does not follow the gap") y apendice "Control Tasks"; no se proporciona URL directa en la informacion disponible.
