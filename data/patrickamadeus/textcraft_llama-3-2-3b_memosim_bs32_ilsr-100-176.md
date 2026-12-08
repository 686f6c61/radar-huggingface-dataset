# patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.100.176

## Resumen

textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.100.176 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas del entorno TextCraft, un benchmark de planificación y ejecución de recetas de crafteo expresadas en lenguaje natural, donde el agente debe encadenar acciones multi-paso para alcanzar un objetivo. El nombre del repositorio codifica la receta de entrenamiento: benchmark textcraft, modelo base Llama-3.2-3B, método ARM MemoSim, batch efectivo de 32 filas y una etapa de entrenamiento ILSR en el paso 100 de 176.

La relevancia del modelo es acotada pero concreta: se trata de un snapshot intermedio de un proceso de investigación sobre entrenamiento de agentes con memoria simulada (MemoSim), en el que se combinan trayectorias expertas con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas por el propio modelo base. El resultado es un modelo de 3.606.752.256 parámetros que alcanza un 46,5 % de éxito en las 170 metas de TextCraft sin trayectoria publicada, un dato útil para quien investigue agentes de planificación de talla pequeña.

Arquitectónicamente hereda íntegramente la estructura transformer decoder-only de Llama 3.2 3B Instruct, con contexto de 128.000 tokens en el modelo original, aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens. No se trata de un modelo de propósito general: su valor está en la reproducibilidad de la receta y en el rendimiento medido en un benchmark específico de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con max length 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, compatibles con cuantizacion estandar posterior) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Llama 3.2, oficialmente 8 idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de ajuste | LlamaFactory SFT, full fine-tune |
| Etapa de entrenamiento | ILSR, paso 100 de 176 (0,57 epocas sobre 5.623 filas) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.2 3B Instruct: transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm pre-norm y RoPE para codificación posicional. El ajuste es completo, no LoRA ni QLoRA, con precisión bf16 y optimizador paged AdamW de 8 bits. La tasa de aprendizaje es 1e-5 con schedule coseno y un 3 % de warmup por etapa, semilla 0 y longitud máxima de secuencia de 4.096 tokens.

La etapa documentada (ILSR, paso 100 de 176) combina dos fuentes de datos barajadas: 2.992 trayectorias expertas liberadas del benchmark (osunlp/early-experience, fichero textcraft/expert_sft.jsonl), una fila por paso, y 2.631 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas propias del modelo base, cuyos resultados fueron predichos por MemoSim desde memoria sin rebobinado y filtrados con el modelo base. En total, 5.623 filas, lo que supone 0,57 épocas al paso 100. El snapshot corresponde a un punto intermedio del schedule, no al modelo final. La innovación metodológica es precisamente el uso de MemoSim para predecir resultados de reflexiones sin ejecutar el entorno, reduciendo el coste de generación de datos de entrenamiento para agentes.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Planificación multi-paso en entornos de crafteo: el modelo está entrenado para descomponer metas de TextCraft en secuencias de acciones válidas.
- Ejecución de episodios de agente con hasta 20 rondas de interacción, según la configuración de evaluación reportada.
- Seguimiento de instrucciones en formato de trayectoria (estado del entorno, acción, observación), propio del benchmark TextCraft.
- Capacidad de reflexión aprendida de las filas sintéticas generadas por Qwen3.8-27B-FP8 durante el entrenamiento.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; heredable del modelo base, pero no validado tras el ajuste.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en agentes de planificación: el modelo sirve como referencia reproducible para estudiar cómo el ajuste fino con trayectorias expertas más reflexiones sintéticas afecta al éxito en tareas de planificación de horizonte medio, usando TextCraft como banco de pruebas controlado.
- Evaluación de métodos de aumento de datos para SFT: permite comparar el efecto de las filas de reflexión filtradas por MemoSim frente a entrenamiento solo con trayectorias expertas, manteniendo constante el resto de la receta.
- Baseline de talla pequeña en benchmarks de agentes: con 3.600 millones de parámetros y un 46,5 % de éxito en TextCraft, es un punto de comparación útil frente a modelos mayores en experimentos de eficiencia.
- Destilación y generación de datos sintéticos: el modelo puede emplearse para producir trayectorias candidatas en TextCraft que luego se filtren o se usen como datos de entrenamiento de modelos menores.
- Estudio de snapshots intermedios: al ser un checkpoint en el paso 100 de 176, permite analizar la evolución del rendimiento a lo largo del entrenamiento y la relación entre pasos y éxito en el benchmark.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en safetensors, puede servirse en una única GPU de consumo para experimentación con agentes, siempre que se cuantice adecuadamente y se acepte la pérdida de rendimiento asociada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| TextCraft | Tasa de exito | 46,5 | 170 metas sin trayectoria publicada, un episodio por meta, 20 rondas, temperatura 0,4, pesos en el update 100 de 176 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, con degradación de calidad no evaluada en este ajuste.
- GPU recomendadas: A100 40 GB o H100 para evaluación fiel al benchmark con contexto largo; RTX 4090 (24 GB) para experimentación cómoda en bf16; RTX 3090 y RTX 4080 también viables en bf16 con batches pequeños.
- GPU de consumo: cabe en tarjetas con 12 GB o más en bf16 con contexto moderado; en 8 bits o 4 bits cabe en GPUs de 8 GB, aunque el rendimiento en TextCraft no está validado en esas configuraciones.
- Opciones de despliegue: vLLM y TGI para servicio con throughput alto; llama.cpp y Ollama para ejecución local cuantizada; transformers con LlamaFactory para reevaluación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TextCraft (exito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.100.176 | 3,6 B | 128k (entrenado a 4k) | 46,5 | llama3.2 | Hugging Face, 45 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | No disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente especializados en TextCraft de mayor tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base en TextCraft no está publicada en la información disponible; el dato de 46,5 corresponde únicamente al ajuste. No se dispone de resultados de otros ajustes comparables sobre el mismo benchmark en la información proporcionada.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 100 de 176), no el modelo final del schedule; el rendimiento puede no representar el máximo alcanzable con la receta completa.
- El rendimiento está medido exclusivamente en TextCraft con una configuración concreta (temperatura 0,4, 20 rondas, un episodio por meta); la generalización a otras tareas de agente no está evaluada.
- Riesgo de alucinación inherente al modelo base Llama 3.2 3B, no mitigado específicamente por este ajuste.
- Sesgos conocidos del modelo base (sesgos de género, culturales y lingüísticos) que persisten tras el ajuste fino.
- Idiomas soportados no documentados en la model card; el entrenamiento se realizó presumiblemente en inglés, dado el benchmark.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (umbral de 700 millones de usuarios mensuales, obligación de atribución "Built with Llama" y de nombrar el modelo como Llama), pero conviene revisar los términos completos antes de producción.
- El modelo está pensado para investigación en agentes; no se recomienda su despliegue en producción sin una evaluación propia en el dominio objetivo.
- El repositorio tiene 45 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.100.176
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas citado: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Framework de entrenamiento citado (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
