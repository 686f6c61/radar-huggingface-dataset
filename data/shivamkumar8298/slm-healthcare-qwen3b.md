# ShivamKumar8298/slm-healthcare-qwen3b

## Resumen

El modelo `slm-healthcare-qwen3b` es un ajuste fino (fine-tuning) mediante adaptadores LoRA sobre la base `Qwen/Qwen2.5-3B-Instruct`, orientado a tareas de expansion de abreviaturas clinicas y reescritura en lenguaje llano dentro del dominio sanitario. Lo publica el usuario ShivamKumar8298 en Hugging Face y esta pensado como un SLM (small language model) de 3B parametros que pueda ejecutarse en hardware modesto, como dos GPU T4 en Kaggle, para demostrar un flujo completo de entrenamiento y evaluacion reproducible.

El modelo aborda un problema concreto de documentacion clinica: las notas medicas contienen abundantes abreviaturas (por ejemplo "Tab.", "BD") que dificultan la comprension para pacientes o para sistemas automaticos. El ajuste se entrena sobre los datasets `medal-emnlp` y `medicaltranscriptions`, con un unico prompt de tarea definido en `src/common.py`, y se evalua sobre un conjunto de test propio incluido en `eval/`.

La relevancia actual radica en su caracter de demostracion reproducible end-to-end: el autor documenta el pipeline de entrenamiento DDP, la generacion y evaluacion, las curvas y una tabla de contaminacion en `reports/`. No obstante, la informacion publica es escasa en cuanto a licencia, idiomas y resultados numericos concretos, y el repositorio ocupa 66,5 GB, lo que sugiere la presencia de pesos o artefactos intermedios de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) con adaptadores LoRA |
| Parametros totales | 3B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun tags del repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de 3B parametros, y aplica un ajuste fino mediante adaptadores LoRA. El entrenamiento se realiza con `src/train_ddp.py` en configuracion de datos paralelos sobre 2 GPU (DDP), con batch efectivo de 32 (micro-batch 2, acumulacion de gradientes y 2 GPU), semilla 42. El script de entrenamiento imprime la configuracion efectiva en cada ejecucion.

Los datos de entrenamiento provienen de los datasets `medal-emnlp` y `medicaltranscriptions`, con un pipeline de limpieza definido en `src/common.py` y un unico prompt de tarea (Task 1). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor incluye una tabla de contaminacion y curvas de entrenamiento en `reports/`, lo que indica cierta preocupacion por la trazabilidad, pero sus resultados numericos no se detallan en la model card.

## Capacidades

- Expansion de abreviaturas clinicas en texto medico (por ejemplo, "Tab." a "Tablet", "BD" a "twice daily").
- Reescritura de notas clinicas en lenguaje llano para pacientes.
- Generacion de texto en el dominio sanitario a partir de instrucciones.
- Ejecucion offline mediante `demo.py` con un adaptador entrenado.
- Capacidades heredadas del modelo base Qwen2.5-3B-Instruct (generacion general, codigo, matematicas) sujetas a posible degradacion por el ajuste especifico.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o vision: no disponible.

## Casos de uso

- Expansion de abreviaturas en historiales clinicos: dado un texto como "Tab. Metformin 500 mg <<BD>> after meals", el modelo genera la version expandida ("Tablet Metformin 500 mg twice daily after meals"), util para normalizar registros antes de indexarlos en un sistema de informacion hospitalaria.
- Traduccion de notas medicas a lenguaje llano: reescribir instrucciones de prescripcion en un registro comprensible para el paciente, reduciendo errores de comprension en el alta hospitalaria.
- Preprocesamiento para pipelines de NLP clinico: normalizar abreviaturas antes de alimentar modelos de codificacion medica (ICD-10, SNOMED) o sistemas de extraccion de entidades.
- Generacion de resumenes de consulta: a partir de notas taquigraficas con abreviaturas, producir un resumen legible para el paciente o para otro profesional.
- Demostracion educativa y reproducible: el notebook de Kaggle con 2 T4 permite reproducir el entrenamiento y la evaluacion completos, adecuado para cursos o talleres de NLP clinico.
- Asistencia en documentacion de enfermeria: convertir registros abreviados ("BD", "TDS") en texto completo para auditoria o facturacion.
- Prototipado de asistentes clinicos de bajo coste: al ser un modelo de 3B, puede desplegarse en infraestructura modesta para pruebas de concepto en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de `reports/` con numeros, tabla de contaminacion y curvas, y un conjunto de evaluacion propio en `eval/`, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K ni metricas especificas de la tarea de expansion de abreviaturas) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 3B en FP16 se estiman en torno a 6-8 GB, y en cuantizacion de 4 bits en torno a 2-3 GB, aunque estos valores no los confirma el autor.
- GPU recomendadas: el autor valida el flujo en 2 x T4 (16 GB cada una) en Kaggle, lo que sugiere que el entrenamiento y la inferencia caben en GPU de gama media.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB), aunque no confirmado por el autor.
- Opciones de despliegue: el autor proporciona `demo.py` para inferencia offline con adaptador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| slm-healthcare-qwen3b | 3B (base Qwen2.5-3B-Instruct) | no disponible | no disponible | Hugging Face (repo 66,5 GB) |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica de Qwen) | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face |
| Meditron-7B | 7B | no disponible | Llama 2 license | Hugging Face |

La comparativa se limita a datos publicos de los modelos alternativos; no se dispone de resultados de rendimiento del modelo evaluado para contrastar. El modelo se posiciona como un ajuste de dominio sanitario sobre una base generica de 3B, por lo que su comparacion natural es con Qwen2.5-3B-Instruct (su base) y con SLM medicos de tamano similar.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados: aunque la base Qwen2.5 es multilingue, no se garantiza el rendimiento en castellano ni en otros idiomas distintos del ingles clinico.
- Riesgo de alucinacion: en dominio sanitario, una expansion incorrecta de una abreviatura o una reescritura ambigua puede tener consecuencias clinicas; se requiere supervision humana.
- Sesgos: no documentados; los datasets de origen (`medal-emnlp`, `medicaltranscriptions`) pueden no representar la diversidad de practicas clinicas.
- Contexto y cuantizacion no documentados: dificulta planificar el despliegue.
- Repositorio de 66,5 GB: puede incluir checkpoints intermedios o duplicados; conviene revisar antes de descargar.
- Sin descargas ni likes: modelo sin validacion comunitaria, lo que aumenta el riesgo de que el ajuste no este suficientemente probado.
- No se documentan evaluaciones de seguridad ni de sesgo clinico.

## Enlaces

- Hugging Face: https://huggingface.co/ShivamKumar8298/slm-healthcare-qwen3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset MEDAL: https://huggingface.co/datasets/medal-emnlp (referencia citada en la model card)
- Dataset Medical Transcriptions: https://www.kaggle.com/datasets/tboyle10/medicaltranscriptions (referencia citada en la model card)
- Notebook de reproduccion: disponible en el repositorio del autor (`notebook.ipynb`), no se proporciona URL directa.
