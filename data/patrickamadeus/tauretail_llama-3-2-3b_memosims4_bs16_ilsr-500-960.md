# patrickamadeus/tauretail_Llama-3.2-3B_MemoSimS4_bs16_ILSR.500.960

## Resumen

tauretail_Llama-3.2-3B_MemoSimS4_bs16_ILSR.500.960 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el benchmark tau-bench retail, un entorno de evaluación de agentes conversacionales que deben resolver tareas de atención al cliente minorista (devoluciones, cambios, consultas de pedidos) mediante interacción multi-turno con un cliente simulado. No se trata de un modelo de propósito general, sino de un checkpoint experimental dentro de una línea de investigación sobre agentes y simulación de experiencias.

El nombre del repositorio codifica la configuración del entrenamiento: el brazo experimental MemoSimS4, un batch efectivo de 16 filas por paso y un esquema de 960 pasos del que se publican los pesos en el paso 500 (aproximadamente 1,04 épocas sobre 7.671 filas). Los pesos corresponden a un snapshot intermedio, no al final del entrenamiento, y el estado del optimizador no se incluye en el repositorio.

Por su naturaleza, es relevante para investigadores que trabajan en agentes basados en modelos de lenguaje, ajuste fino supervisado con datos sintéticos y evaluación en entornos tipo tau-bench. Su utilidad práctica fuera de ese contexto de investigación es limitada, y su licencia hereda las restricciones de Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso maximo 4.096 tokens) |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros con atención causal estándar y RoPE. Sobre esa base se aplicó un ajuste fino completo (no LoRA) mediante LlamaFactory SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

Los datos de la etapa ILSR combinan dos fuentes: 4.838 trayectorias de retail del dataset APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente; y 2.833 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados simulados con MemoSim (r3, r2 y reglas de dominio S4), filtradas con el modelo base. En total, 7.671 filas barajadas conjuntamente. El checkpoint publicado corresponde al paso 500 de un schedule de 960, es decir, 1,04 épocas. La innovación metodológica es el uso de reflexiones sintéticas simuladas (MemoSim) para enriquecer el entrenamiento del agente, más que cambios arquitectónicos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el dominio retail de tau-bench: consultas de pedidos, devoluciones, cambios y resolución de incidencias con un cliente simulado.
- Soporte de tool calling heredado del modelo base (formato de funciones de Llama 3.2 Instruct), aunque no se documenta entrenamiento específico en esta ficha.
- Razonamiento multi-paso dentro de un bucle de agente de hasta 30 pasos, según la configuración de evaluación.
- Capacidades multilingües: no documentadas específicamente para este ajuste; las del modelo base no se detallan en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en agentes conversacionales: reproducción de experimentos en tau-bench retail para comparar estrategias de ajuste fino con datos sintéticos de reflexión, usando el checkpoint como referencia del paso 500.
- Evaluación de pipelines de SFT: servir como punto de comparación frente al modelo base sin ajustar para medir el efecto del entrenamiento con trayectorias APIGen-MT-5k y reflexiones MemoSim.
- Generación de datos sintéticos para agentes: usar el modelo para producir respuestas de agente en dominios minoristas que luego se filtren y reutilicen en nuevos ciclos de entrenamiento.
- Estudio de robustez en diálogo multi-turno: analizar cómo el ajuste afecta al mantenimiento de contexto y a la coherencia en conversaciones de atención al cliente de hasta 30 turnos.
- Base para ajustes posteriores específicos de dominio: al ser un full fine-tune de 3B, puede servir de inicialización para tareas de retail o atención al cliente con datos propios.
- Docencia y divulgación: ejemplo reproducible de nomenclatura de checkpoints, procedencia de datos y evaluación en entornos de agente para cursos de IA aplicada.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test) | 4 trials, pass^1 y pass^4, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8, pesos en el update 500 de 960 | éxito 27,0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otras pruebas estándar, ni comparaciones numéricas con el modelo base en el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB en GPU.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican variantes GGUF en el repo.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para bf16 sin cuantizar; RTX 3090, RTX 4080 o RTX 4060 Ti 16 GB para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, con cuantización, en tarjetas de 8 GB o más; en bf16 requiere 12 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; Transformers con accelerate para uso directo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_MemoSimS4 (este) | 3,6 B | no disponible (entrenado a 4.096) | Agente retail en tau-bench | llama3.2 | Hugging Face, 20 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Propósito general, multilingüe | Apache 2.0 | Hugging Face, ampliamente disponible |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | Propósito general, razonamiento | MIT | Hugging Face, ampliamente disponible |

La comparación directa de rendimiento en tau-bench no está disponible para los modelos alternativos en la información proporcionada; el único dato numérico es el 27,0 de éxito del modelo ajustado.

## Limitaciones y advertencias

- El checkpoint es un snapshot intermedio (paso 500 de 960), no el modelo final del entrenamiento; su rendimiento puede no representar el del schedule completo.
- El ajuste está altamente especializado en tau-bench retail; su comportamiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación en consultas de pedidos o políticas de devolución no cubiertas por los datos de entrenamiento, especialmente con datos sintéticos filtrados.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés según el benchmark, lo que puede reducir el rendimiento en castellano.
- Licencia llama3.2: uso comercial permitido bajo los términos de la licencia de Llama 3.2, con obligaciones de atribución y restricciones de la política de uso aceptable de Meta; conviene revisar el texto completo antes de desplegar.
- El estado del optimizador no se incluye, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.
- Sin datos de benchmarks generales ni de evaluación en otros dominios; no se recomienda su uso en producción sin validación adicional.
- El modelo base y los datos sintéticos de reflexión provienen de Qwen3.8-27B-FP8, lo que introduce dependencias de procedencia que conviene auditar.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_MemoSimS4_bs16_ILSR.500.960
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de Llama 3.2: https://www.llama.com/
- tau-bench: no disponible en la información proporcionada
- APIGen-MT-5k: no disponible en la información proporcionada
