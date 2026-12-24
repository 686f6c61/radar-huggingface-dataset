# WUrbane/igsm-finetune-520m

## Resumen
igsm-finetune-520m es un repositorio de Hugging Face que agrupa cuatro modelos de lenguaje de 520M de parametros fine-tuneados por WUrbane sobre la tarea sintetica iGSM, en el marco del benchmark RebindEval. RebindEval estudia si un modelo fine-tuneado en problemas de razonamiento generados por reglas ejecuta realmente el computo aprendido o si depende de la memoria, evaluandolo con numeros nuevos ("Seen") y con nombres entrenados trasladados a roles que nunca ocuparon ("Rebind").

Los cuatro modelos responden a un diseno 2x2: dos checkpoints base preentrenados con AdamW y Muon respectivamente (`OptimizerStudy/adamw_520m_4` y `OptimizerStudy/muon_520m_4`, 42B tokens de preentrenamiento), cada uno fine-tuneado durante una epoca sobre iGSM con AdamW y con Muon. La arquitectura es tipo Llama con 32 capas, hidden size 1.024, MLP de 4.096 y 16 cabezas de atencion; 536,9M parametros no de embedding y 799,6M totales. Es relevante ahora porque permite comparar directamente el efecto del optimizador (AdamW frente a Muon) en la generalizacion de rutinas de razonamiento con binding de variables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden size 1.024, MLP 4.096, 16 cabezas) |
| Parametros totales | 799,6M (536,9M no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 2.048 tokens en entrenamiento (prompt <= 1.024, target <= 768); max_new_tokens=768 en el ejemplo de generacion |
| Tipos de cuantizacion | no disponible (la model card usa torch_dtype=torch.float32) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | `other` / `base-model-terms` (terminos del modelo base) |
| Formato de pesos | safetensors |

Ademas: el repositorio pesa 12,8 GB e incluye cuatro subcarpetas, cada una con pesos, configuracion, tokenizador, model card y `EXPORT.json`.

## Arquitectura y entrenamiento
Arquitectura Transformer densa tipo Llama con 32 capas. El modelo base se preentreno con 42B tokens bajo dos optimizadores distintos (AdamW y Muon), generando dos "sources". Cada source se fine-tuneo una epoca sobre iGSM (43.648 problemas, 682 pasos, 64 secuencias por paso, hasta 2.048 tokens) con el optimizador bajo comparacion aplicado a las matrices ocultas de atencion y MLP, mientras embedding, capa de salida y normas se actualizan siempre con AdamW a eta = 3e-5. Los learning rates del optimizador comparado varian segun la celda: AdamW a 3e-5 y 1e-5, Muon a 1e-3 y 3e-4.

El trabajo pertenece al paper "Same Fit, Different Bindings: Muon and AdamW Diverge on Variable Rebinding" (RebindEval), concretamente al apendice "Oracle Prefix on iGSM". iGSM es una tarea de razonamiento aritmetico modulo 23 con formato Define/so y respuesta final "Answer: n". El entrenamiento y la evaluacion usan decodificacion greedy y sin token de inicio de secuencia. No se menciona RLHF ni DPO; el ajuste es supervisionado sobre datos sinteticos.

## Capacidades
- Generacion de texto autoregresiva en ingles con decodificacion greedy.
- Razonamiento aritmetico modular (modulo 23) siguiendo un formato estricto Define/so con linea final "Answer: n".
- Binding de variables y multiples entidades/roles en problemas de tipo iGSM.
- Trazado explicito de cadenas de derivacion paso a paso.
- Capacidad de instruccion basica por prompt en el formato de la tarea (no es un modelo conversacional).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.
- No dispone de modo de razonamiento extendido ni etiquetas think segun la informacion disponible.

## Casos de uso
- Investigacion de optimizadores: comparar systematically AdamW frente a Muon fijando arquitectura, datos y presupuesto (2x2 diseno) para medir divergencia en generalizacion. Es el proposito principal del release.
- Evaluacion de generalizacion frente a memorizacion: usar las condiciones Seen y Rebind para detectar si un modelo ejecuta el algoritmo o depende de patrones memorizados.
- Estudio de binding de variables: analizar como cambia el rendimiento cuando un nombre entrenado en un rol se asigna a un rol nunca visto.
- Analisis con prefijo oraculo: usar los modelos para alimentar la seccion "Oracle Prefix on iGSM" del paper y estudiar el efecto de prefijos correctos en la generacion.
- Prototipado de modelos pequenos de razonamiento aritmetico (0,8B) sobre datos sinteticos, como linea base en experimentos academicos.
- Reproducibilidad de pipelines: cada subcarpeta incluye `EXPORT.json` y model card para trazabilidad de experimentos en entornos de investigacion.
- Ensenanza de tecnicas de evaluacion: caso practico para explicar disenos factoriales 2x2 y metricas de memorizacion/generalizacion en LLMs pequenos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el diseno experimental (Seen y Rebind, oracle prefix) pero no incluye tabla de numeros por modelo. Existe un dataset de registros de evaluacion enlazado: `WUrbane/rebindeval-results`.

## Requisitos de hardware
- VRAM estimada: en float32, ~3,2 GB solo para pesos (799,6M x 4 bytes); con overhead de estados de inferencia y cache KV para hasta ~2.048 tokens, en torno a 4-5 GB. En float16/bfloat16 (si se convierte manualmente) ~1,6 GB de pesos.
- GPU recomendadas: cualquier GPU con >=8 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) resulta suficiente por tamano; A100/H100 no son necesarias pero agilizan barridos.
- Cabe en consumer GPU: si, en RTX 3060 (12 GB) o superiores; incluso en GPUs de 6-8 GB si se carga en fp16.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder`), y previsiblemente llama.cpp/Ollama y vLLM si se exportan pesos; la model card solo documenta transformers y safetensors.
- Latencia y throughput: no disponibles. El ejemplo usa decodificacion greedy con `max_new_tokens=768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| igsm-finetune-520m (este) | 799,6M totales | hasta 2.048 en entrenamiento | base-model-terms | Fine-tune especifico en iGSM, 4 variantes AdamW/Muon |
| OptimizerStudy/adamw_520m_4 | ~800M | no disponible | no disponible | Source AdamW, preentrenado con 42B tokens |
| OptimizerStudy/muon_520m_4 | ~800M | no disponible | no disponible | Source Muon, preentrenado con 42B tokens |
| Modelos tipo Llama 3.2 1B / Qwen2.5 1.5B | 1B-1,5B | 128K+ / 32K | Llama/Qwen community | Generales, conversacionales; no comparables en la tarea iGSM |

En la misma categoria de modelos pequenos de razonamiento sintetico (tipo iGSM a escala 0,5B), no se han identificado comparables publicos en la informacion disponible.

## Limitaciones y advertencias
- Especializacion extrema: solo entrenado en iGSM; no es un modelo conversacional ni generalista y respondera mal fuera del formato Define/so y la aritmetica modulo 23.
- Idioma: solo ingles; no soporta castellano.
- Riesgo de alucinacion y de memorizacion: precisamente la tarea mide si el modelo depende de memoria; las condiciones Rebind pueden degradar fuertemente el rendimiento.
- Longitud de contexto reducida (hasta 2.048 tokens en entrenamiento); prompts mas largos pueden quedar fuera de distribucion.
- Licencia: `other` con `base-model-terms`; hay que revisar los terminos del modelo base para uso comercial. No se especifican restricciones concretas en la informacion disponible.
- Repositorio con 0 descargas y 0 likes, creado en noviembre de 2026: es un artefacto de investigacion reciente sin validacion comunitaria amplia.
- Cuatro subcarpetas comparten repo; es necesario especificar `subfolder` al cargar y elegir correctamente el modelo segun el diseno 2x2.
- Sin cuantizaciones oficiales (GGUF/GPTQ) publicadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WUrbane/igsm-finetune-520m
- Subcarpeta AdamW source + AdamW lr3e-5: https://huggingface.co/WUrbane/igsm-finetune-520m/tree/main/rrsurf-v5520m-A-adamw-lr3e-5-k0-o23
- Subcarpeta AdamW source + Muon lr1e-3: https://huggingface.co/WUrbane/igsm-finetune-520m/tree/main/rrsurf-v5520m-A-muon-lr1e-3-k0-o23
- Subcarpeta Muon source + AdamW lr1e-5: https://huggingface.co/WUrbane/igsm-finetune-520m/tree/main/rrsurf-v5520m-M-adamw-lr1e-5-k0-o23
- Subcarpeta Muon source + Muon lr3e-4: https://huggingface.co/WUrbane/igsm-finetune-520m/tree/main/rrsurf-v5520m-M-muon-lr3e-4-k0-o23
- Modelo base (AdamW source): https://huggingface.co/OptimizerStudy/adamw_520m_4
- Modelo base (Muon source): https://huggingface.co/OptimizerStudy/muon_520m_4
- Dataset de entrenamiento: https://huggingface.co/datasets/WUrbane/rebindeval-igsm-v1
- Registros de evaluacion: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Coleccion RebindEval (23 repositorios): https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Pagina del proyecto: https://wenbinwang12.github.io/RebindEval/
- Codigo en GitHub: https://github.com/WenbinWang12/RebindEval
