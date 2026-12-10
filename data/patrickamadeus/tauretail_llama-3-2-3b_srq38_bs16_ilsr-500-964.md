# patrickamadeus/tauretail_Llama-3.2-3B_SRq38_bs16_ILSR.500.964

## Resumen

tauretail_Llama-3.2-3B_SRq38_bs16_ILSR.500.964 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus. El modelo está especializado en tareas de atención al cliente para el dominio retail, concretamente en el entorno de evaluación tau-bench retail, donde actúa como agente conversacional que gestiona pedidos, devoluciones y consultas de clientes a lo largo de múltiples turnos.

Se trata de un checkpoint intermedio: los pesos corresponden al paso 500 de un calendario de 964 pasos de entrenamiento, lo que equivale aproximadamente a 1,04 épocas sobre un conjunto de 7.698 filas. El entrenamiento combina trayectorias de agente generadas con APIGen-MT-5k (4.838 trayectorias de retail) con 2.860 filas de reflexión generadas por Qwen3.8-27B-FP8, todo ello filtrado con el modelo base. La relevancia de este modelo es acotada: es un artefacto de investigación reproducible, no un modelo de propósito general listo para producción.

El modelo conserva la arquitectura original de Llama 3.2 3B (transformer denso con 3.606.752.256 parámetros) y hereda la licencia llama3.2 del modelo base. Su interés principal reside en el experimento de ajuste fino con datos de reflexión y su evaluación sobre tau-bench retail, no en capacidades nuevas más allá de las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del modelo base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin lista explícita en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer denso de aproximadamente 3,6 mil millones de parámetros. No se introduce ninguna modificación arquitectónica: se conservan la atención, las capas y el tokenizador del modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, calendario coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento constan de dos bloques mezclados y barajados: 4.838 trayectorias de retail de APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente; y 2.860 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados reales, filtradas con el propio modelo base. En total, 7.698 filas que suponen 1,04 épocas en el paso 500 de 964. No se documenta uso de RLHF ni DPO; el proceso es exclusivamente SFT supervisado.

## Capacidades

- Generación de texto conversacional multi-turno en el dominio de retail (pedidos, devoluciones, consultas de clientes).
- Actuación como agente con tool calling en el entorno tau-bench retail, con hasta 30 pasos de agente por tarea.
- Razonamiento de tipo reflexión, inducido por las filas de reflexión incluidas en el entrenamiento.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct (generación de texto, código básico, matemáticas elementales), aunque no se documentan específicamente para este checkpoint.
- Soporte multilingüe: no disponible de forma explícita; se hereda lo que ofrezca el modelo base.
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.

## Casos de uso

- Investigación reproducible en ajuste fino de agentes: el repositorio incluye configuración exacta, hashes de dataset y commit de git, lo que permite replicar el entrenamiento y comparar checkpoints intermedios.
- Evaluación de agentes en tau-bench retail: el modelo está diseñado para ser evaluado con las 115 tareas de test de tau-bench retail, con 4 ensayos y métricas pass^1 y pass^4.
- Estudio de datos de reflexión sintéticos: permite analizar el efecto de mezclar filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) con trayectorias de agente reales.
- Prototipado de asistentes de atención al cliente en retail: puede usarse como base para experimentar con flujos de devoluciones y gestión de pedidos en entornos simulados.
- Análisis de checkpoints intermedios: al ser un snapshot en el paso 500 de 964, sirve para estudiar la evolución del rendimiento a lo largo del entrenamiento.
- Comparación de estrategias de filtrado de datos: las filas de reflexión fueron filtradas con el modelo base, lo que permite evaluar el impacto de dicho filtrado en el rendimiento final.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test, 4 ensayos, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8) | success | 28,5 (pesos en el paso 500 de 964) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, unos 2 GB.
- GPU recomendadas: A100 o H100 para evaluación a gran escala con tau-bench (múltiples ensayos y pasos de agente); RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF, no publicada en el repo), transformers con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento tau-bench retail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRq38_bs16_ILSR.500.964 | 3,6 B | 4.096 (entrenamiento) | success 28,5 (paso 500/964) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128 K (nativo) | no disponible | llama3.2 | Hugging Face |
| Qwen3.8-27B-FP8 (usado como cliente y generador de reflexiones) | 27 B (aprox.) | no disponible | no disponible | no disponible | no disponible |

La comparación con el modelo base es la más relevante: este checkpoint parte de Llama-3.2-3B-Instruct y lo especializa en retail, a costa de un contexto de entrenamiento mucho menor (4.096 tokens) que el nativo del base. No se dispone de datos de rendimiento del modelo base en tau-bench retail en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 964, por lo que no representan el modelo final del calendario de entrenamiento.
- Dominio muy restringido: el ajuste está orientado exclusivamente a retail y tau-bench; el rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al del modelo base.
- Contexto de entrenamiento limitado a 4.096 tokens, muy por debajo del contexto nativo de Llama 3.2 3B.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para este checkpoint.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Sin datos de benchmarks más allá de tau-bench retail; no hay evaluación en MMLU, HumanEval, GSM8K ni otras tareas estándar.
- El estado del optimizador no se publica, solo los pesos y la configuración en `resume/`.
- No se publican cuantizaciones GGUF ni AWQ/GPTQ, lo que dificulta el despliegue en hardware de consumo sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRq38_bs16_ILSR.500.964
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- tau-bench (entorno de evaluación): no disponible en la información proporcionada
- APIGen-MT-5k (dataset de trayectorias): no disponible en la información proporcionada
