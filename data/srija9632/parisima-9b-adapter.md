# Srija9632/parisima-9b-adapter

## Resumen

PARISIMA 9B adapter es un adaptador LoRA publicado por Srija9632 sobre el modelo base Qwen/Qwen3.5-9B, entrenado para una tarea muy concreta: la extraccion de plazos y datos de disputas civiles bajo la Indian Limitation Act de 1963. Forma parte de un estudio de escalado ("size-study") del proyecto PARISIMA, cuyo lector de referencia es un modelo de 4B (parisima-reader-4b-GGUF) entrenado sobre exactamente las mismas 1.927 filas verificadas de cuentas de cliente.

El adaptador se entrenó con QLoRA en 4 bits (r=32, alpha=64, dropout 0, todos los modulos lineales, 3 epocas) mediante Adaption AutoScientist y se publica en formato PEFT/safetensors con un tamano de repositorio de 0,3 GB. Su proposito no es ser un modelo generalista, sino medir si aumentar el modelo base de 4B a 9B mejora la calidad en la tarea legal especifica.

Es relevante ahora porque documenta de forma transparente un resultado negativo de escalado: el 9B obtiene un 85,16 % de tasa de preferencia juzgada por Gemini 3.1 Pro, por encima del 4B (65,9 %) pero por debajo de una ablacion de datos del 4B (89,1 %), lo que sugiere que la calidad de los datos pesa mas que el tamano del modelo en esta tarea. El autor recomienda seguir usando el lector 4B publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base Qwen3.5-9B; adaptador LoRA con r=32, alpha=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits; inferencia en bfloat16 segun la model card |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 (hereda la licencia del modelo base Qwen3.5-9B) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer decoder-only cargado en bfloat16 para inferencia. El entrenamiento se realizo con QLoRA en 4 bits usando Adaption AutoScientist (experimento efebd2fa-f11c-46d9-9a53-34fe9094efad, lanzado el 18 de diciembre de 2026). Los hiperparametros LoRA son r=32, alpha=64, dropout=0, con los siete modulos entrenables (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), 3 epocas, learning rate 1.5e-4 con schedule coseno (warmup 0.03, min-LR ratio 0.1), weight decay 0.01 y grad clip 1.0.

Los datos de entrenamiento son el mismo dataset `indian_civil_dispute_extraction` usado por el lector 4B: 1.927 filas verificadas por el motor (no las reescrituras de Adaptive Data). La innovacion del experimento no es arquitectonica sino metodologica: aislar el efecto del tamano del modelo manteniendo constante el conjunto de datos, y comparar contra una ablacion que mejora los datos en el mismo 4B. El resultado sugiere que la mejora por datos (89,1 %) supera a la mejora por parametros (85,16 %).

## Capacidades

- Generacion de texto y extraccion estructurada de informacion legal en ingles.
- Extraccion de plazos y datos de disputas civiles bajo la Indian Limitation Act de 1963.
- Razonamiento de un solo paso orientado a la tarea (lector de cuentas de cliente), no un asistente generalista.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de plazos de prescripcion en disputas civiles indias: el adaptador recibe una cuenta de cliente y devuelve los campos estructurados del caso; es adecuado porque fue entrenado especificamente sobre 1.927 filas verificadas de esa tarea.
- Estudio comparativo de escalado de modelos: sirve como punto de comparacion frente al lector 4B para medir el efecto de aumentar parametros con datos constantes.
- Investigacion sobre calidad de datos frente a tamano de modelo: el adaptador documenta que una ablacion de datos en 4B supera al 9B con los mismos datos, util para disenar pipelines de datos legales.
- Prototipado de asistentes legales de primera linea: puede usarse para preextraer campos de un expediente antes de revision humana, siempre con validacion por abogado.
- Evaluacion de adaptadores LoRA sobre modelos Qwen3.5: el repositorio sirve como referencia reproducible de hiperparametros QLoRA (r=32, alpha=64, 7 modulos) para tareas de extraccion legal.
- Generacion de conjuntos de datos etiquetados: el adaptador puede preetiquetar cuentas de cliente para revision posterior, aunque su tasa de preferencia del 85,16 % no equivale a precision legal.

## Benchmarks y rendimiento

| Modelo | Base | Filas de entrenamiento | Tasa de preferencia juzgada |
|---|---|---|---|
| Lector 4B publicado | Qwen3.5-4B | 1.927 (verificadas) | 65,9 % |
| Este adaptador 9B | Qwen3.5-9B | 1.927 (verificadas) | 85,16 % |
| Ablacion 4B Adaptive Data | Qwen3.5-4B | 1.927 (reescrituras) | 89,1 % |

La evaluacion la realizo Gemini 3.1 Pro sobre filas retenidas de la misma distribucion de entrenamiento, contando empates como medio punto. El autor advierte explicitamente de que esta metrica es una senal de preferencia, no precision legal. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3.5-9B en bfloat16 requiere del orden de 18-20 GB de VRAM, mas el adaptador LoRA (0,3 GB en disco).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base, encajan A100, H100 o GPUs con 24 GB o mas.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion del base, no documentada para este adaptador.
- Opciones de despliegue: PEFT + Transformers segun el ejemplo de la model card; llama.cpp, Ollama, vLLM o TGI no estan documentados para este adaptador concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| Este adaptador 9B | Qwen3.5-9B | 9B (base) + LoRA | No disponible | 85,16 % preferencia juzgada | Apache-2.0 |
| Lector 4B publicado | Qwen3.5-4B | 4B (base) + LoRA | No disponible | 65,9 % preferencia juzgada; 99,7 % ultimo dia exacto en 299 casos | Apache-2.0 |
| Ablacion 4B Adaptive Data | Qwen3.5-4B | 4B (base) + LoRA | No disponible | 89,1 % preferencia juzgada | Apache-2.0 |

## Limitaciones y advertencias

- La metrica del 85,16 % es una senal de preferencia juzgada por un LLM (Gemini 3.1 Pro), no una medida de precision legal; no debe usarse como garantia de correccion juridica.
- El autor recomienda el lector 4B publicado, no este adaptador, porque las cifras del benchmark PARISIMA (99,7 % de ultimo dia exacto en 299 casos, 298 de 299 sin plazo peligroso) se midieron alli.
- Entrenado exclusivamente en ingles y sobre una unica jurisdiccion (Indian Limitation Act de 1963); no es transferible sin reentrenamiento a otros ordenamientos.
- Conjunto de entrenamiento pequeno (1.927 filas), con riesgo de sobreajuste a la distribucion de esas cuentas.
- El adaptador hereda la licencia del modelo base Qwen3.5-9B; hay que revisar los terminos de Qwen si se redistribuyen pesos fusionados.
- Riesgo de alucinacion en plazos y fechas: no debe desplegarse en produccion legal sin revision humana.
- No hay informacion sobre sesgos conocidos, longitud de contexto ni rendimiento en dominios distintos del legal.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Srija9632/parisima-9b-adapter
- Repositorio principal de PARISIMA: https://github.com/SrijaMalhar/PARISIMA
- Lector 4B publicado (GGUF): https://huggingface.co/Srija9632/parisima-reader-4b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Srija9632/adaption_indian_civil_dispute_extract
- Nota del estudio de tamano: https://github.com/SrijaMalhar/PARISIMA/blob/main/docs/model_size_study.md
- Prompts del lector: https://github.com/SrijaMalhar/PARISIMA/blob/main/prompts.py
