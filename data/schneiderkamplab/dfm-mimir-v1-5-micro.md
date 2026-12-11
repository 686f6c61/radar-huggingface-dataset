# schneiderkamplab/DFM-Mimir-v1.5-Micro

## Resumen

DFM-Mimir-v1.5-Micro es un modelo de lenguaje de tipo causal publicado por schneiderkamplab bajo el identificador `schneiderkamplab/DFM-Mimir-v1.5-Micro`. Se presenta como el checkpoint final de la variante "Micro" de la familia Mimir v1.5, entrenado durante tres épocas sobre una mezcla danesa-inglesa denominada DFM15. El modelo emplea la arquitectura `Mimir2ForCausalLM` y un tokenizador de 65.536 entradas, con un total de 311.428.096 parámetros según los pesos en safetensors. La exportación de inferencia utiliza pesos promediados por media móvil exponencial (EMA).

La relevancia del modelo radica en su enfoque en tareas danesas e inglesas y en la publicación de un archivo de evaluaciones por checkpoint con 23 de 25 pasos documentados, lo que facilita el análisis de la evolución del entrenamiento. Los resultados reportados incluyen puntuaciones en BoolQ, Winogrande, GSM8K, HumanEval, GEC-DaLA y PIQA-da, así como una métrica agregada "semantic-v1" que alcanza 51,42 en el paso 1.139.963. El autor advierte que parte de las tareas de evaluación presentan solapamiento con el corpus de entrenamiento DFM15, por lo que las cifras deben interpretarse con cautela.

El modelo se distribuye en formato transformers con pesos safetensors y está etiquetado como compatible con endpoints y orientado a generación de texto conversacional. No se especifican licencia ni idiomas en los metadatos de Hugging Face, y el tamaño del repositorio (140,2 GB) es notablemente superior al de los pesos del modelo, probablemente por los artefactos de evaluación y checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mimir2ForCausalLM (transformer causal) |
| Parametros totales | 311.428.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danes e ingles (segun la mezcla DFM15); no confirmado en metadatos |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Mimir2ForCausalLM`, un transformer causal de 311 millones de parámetros con un tokenizador de 65.536 entradas. El checkpoint final se entrenó durante tres épocas sobre la mezcla DFM15, que combina datos en danés e inglés, y el último paso de optimizador registrado es 1.139.963. La exportación para inferencia emplea pesos EMA, una técnica habitual para estabilizar la calidad del modelo final promediando parámetros a lo largo del entrenamiento.

El autor publica un archivo de evaluaciones por checkpoint con 23 de 25 pasos documentados, incluyendo revisiones de pesos y de reanudación, puntuaciones de benchmarks y registros numéricos descargables. La métrica agregada semantic-v1 pasa de 27,86 en el paso 50.000 a 51,42 en el paso 1.139.963, lo que refleja una mejora sostenida a lo largo del entrenamiento. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto causal y conversacional, según la etiqueta `text-generation` y `conversational`.
- Razonamiento y respuesta a preguntas de sentido común (evaluado en BoolQ y Winogrande).
- Razonamiento matemático (evaluado en GSM8K).
- Generación de código (evaluado en HumanEval).
- Corrección gramatical en danés (evaluado en GEC-DaLA).
- Inferencia de sentido común en danés (evaluado en PIQA-da).
- Soporte bilingüe danés-inglés según la mezcla de entrenamiento DFM15.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto conversacional en danés e inglés: el modelo puede emplearse en asistentes de chat de dominio general para estos dos idiomas, aprovechando su entrenamiento en la mezcla DFM15 y su formato de pesos listo para transformers.
- Respuesta a preguntas de comprensión lectora: con una puntuación de 84,92 en BoolQ, es adecuado para sistemas de pregunta-respuesta sobre pasajes cortos en inglés.
- Razonamiento de sentido común: su rendimiento en Winogrande (63,93) permite usarlo en tareas de resolución de ambigüedades y elección entre alternativas.
- Problemas matemáticos de primaria y secundaria: con 79,68 en GSM8K, puede integrarse en tutores automáticos o asistentes educativos que resuelvan problemas aritméticos paso a paso.
- Generación y asistencia de código: con 46,34 de tasa de paso en HumanEval, es viable para autocompletado o generación de fragmentos en entornos de desarrollo con supervisión humana.
- Corrección gramatical en danés: aunque GEC-DaLA reporta 0,00 en exact match, la tarea está contemplada en la evaluación; conviene validar su utilidad real antes de desplegarlo en producción para esta función.
- Investigación sobre dinámica de entrenamiento: el archivo de evaluaciones por checkpoint (23 de 25 pasos) lo convierte en un recurso útil para estudiar la evolución de métricas durante el preentrenamiento y el ajuste.

## Benchmarks y rendimiento

Resultados reportados por el autor (porcentajes). Las referencias externas corresponden a ejecuciones registradas en HRM-test; Gemma usa configuración sin thinking. Los protocolos de prompting, número de ejemplos y presupuestos de decodificación pueden diferir entre ejecuciones.

| Modelo y checkpoint | BoolQ | Winogrande | GSM8K | HumanEval | GEC-DaLA | PIQA-da |
|---|---:|---:|---:|---:|---:|---:|
| DFM-Mimir-v1.5-Micro · 1.139.963 | 84,92 | 63,93 | 79,68 | 46,34 | 0,00 | 40,74 |
| Qwen 3.5 9B | 89,30 | 75,14 | 95,53 | 87,80 | 51,95 | 62,04 |
| Gemma 4 E2B | 64,11 | 54,62 | 88,32 | 73,78 | 36,91 | 46,30 |

Evaluación agregada semantic-v1 (porcentajes):

| Modelo | Overall | Danés | Inglés | Math/Code |
|---|---:|---:|---:|---:|
| DFM-Mimir-v1.5-Micro · 1.139.963 | 51,42 | 55,59 | 65,45 | 40,63 |
| Qwen 3.5 9B · thinking disabled | 70,60 | 67,56 | 77,29 | 61,08 |

El autor advierte que la auditoría del corpus DFM15 encontró solapamiento de entrenamiento en varias tareas de evaluación, por lo que estas cifras son anteriores al filtrado de solapamiento y deben interpretarse como comparaciones descriptivas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 311 millones de parámetros, en fp16 los pesos ocupan aproximadamente 0,62 GB; en fp32, unos 1,25 GB. La VRAM total dependerá del contexto y del backend, pero cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para despliegue en servidor, A100 o H100 no son necesarias pero son compatibles.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer con más de 4 GB de VRAM, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BoolQ | Winogrande | GSM8K | HumanEval | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| DFM-Mimir-v1.5-Micro | 311 M | no disponible | 84,92 | 63,93 | 79,68 | 46,34 | no disponible |
| Qwen 3.5 9B | 9 B (aprox.) | no disponible | 89,30 | 75,14 | 95,53 | 87,80 | no disponible en la información |
| Gemma 4 E2B | no disponible | no disponible | 64,11 | 54,62 | 88,32 | 73,78 | no disponible en la información |

La comparación debe tomarse con cautela: los modelos de referencia son de mayor tamaño (Qwen 3.5 9B) o de familia distinta (Gemma 4 E2B), y los protocolos de evaluación pueden no ser idénticos. DFM-Mimir-v1.5-Micro supera a Gemma 4 E2B en BoolQ y Winogrande, pero queda por debajo en GSM8K, HumanEval y PIQA-da.

## Limitaciones y advertencias

- Solapamiento de entrenamiento: la auditoría del corpus DFM15 detectó solapamiento en varias tareas de evaluación, por lo que las puntuaciones de benchmarks pueden estar infladas y no reflejar generalización real.
- GEC-DaLA con exact match 0,00: la tarea de corrección gramatical en danés no muestra resultados útiles en la evaluación reportada, lo que limita su uso directo para esa función.
- Idiomas: el modelo está orientado a danés e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia no disponible: no se especifica licencia en los metadatos, lo que impide confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de un despliegue en producción.
- Riesgo de alucinación: como todo modelo causal de 311 millones de parámetros, es propenso a generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos: no se documentan sesgos conocidos en la información disponible; la mezcla danesa-inglesa puede introducir sesgos culturales y lingüísticos propios del corpus.
- Contexto: no se especifica la longitud máxima de contexto, lo que dificulta planificar casos de uso con ventanas largas.
- Tamaño del repositorio: 140,2 GB frente a los ~0,6 GB de pesos en fp16, lo que sugiere la presencia de checkpoints intermedios y artefactos de evaluación; conviene revisar qué se descarga antes de clonar.
- Madurez: 106 descargas y 0 likes en el momento de la consulta indican una adopción muy limitada; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schneiderkamplab/DFM-Mimir-v1.5-Micro
- Índice de evaluaciones por checkpoint: https://huggingface.co/schneiderkamplab/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/index.md
- CSV de evaluaciones por checkpoint: https://huggingface.co/schneiderkamplab/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/index.csv
- Resultados por tarea y fuentes: https://huggingface.co/schneiderkamplab/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/comparison.csv
- Métricas del paso 1.139.963: https://huggingface.co/schneiderkamplab/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/step-1139963.json
- Métricas de referencia semantic-v1: https://huggingface.co/schneiderkamplab/DFM-Mimir-v1.5-Micro/blob/main/checkpoint-evaluations/semantic-v1-baselines.json
- Protocolos de referencia del modelo base DFM-Mimir-v1.5: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5/blob/521b40b36a79918014544b970d4c2669ff1530eb/README.md#protocol-and-interpretation
- Repositorio del modelo base DFM-Mimir-v1.5: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5
