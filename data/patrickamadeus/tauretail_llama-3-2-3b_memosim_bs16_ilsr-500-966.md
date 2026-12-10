# patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16_ILSR.500.966

## Resumen

tauretail_Llama-3.2-3B_MemoSim_bs16_ILSR.500.966 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo forma parte de una línea de experimentos de investigación sobre agentes conversacionales orientados a tareas de retail, entrenados con el benchmark tau-bench retail como referencia de evaluación. El nombre codifica la configuración exacta del entrenamiento: brazo experimental MemoSim, batch efectivo de 16 filas, y un checkpoint tomado en el paso 500 de una planificación de 966 pasos.

El modelo resuelve un problema acotado: la ejecución de tareas de agente multi-paso en dominios de atención al cliente minorista, donde el agente debe interpretar peticiones del usuario, consultar y modificar el estado de un sistema (pedidos, devoluciones, cambios) y mantener coherencia a lo largo de varios turnos. La relevancia es fundamentalmente de investigación: se publican únicamente los pesos, sin estado del optimizador, y con la configuración exacta de reanudación documentada en el repositorio de GitHub del autor.

Arquitectura transformer decoder-only de Llama 3.2, con 3.606.752.256 parámetros reales según los safetensors y una longitud de entrenamiento de 4.096 tokens. El checkpoint está incompleto respecto a su planificación (paso 500 de 966), por lo que representa una instantánea intermedia y no el modelo final del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2-3B: no disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa documentada (ILS R, paso 500 de 966) combina dos tipos de filas mezcladas y barajadas: 4.838 trayectorias de retail de APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente; y 2.878 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados simulados por MemoSim (r2), filtradas con el modelo base. En total, 7.716 filas, lo que equivale a 1,04 épocas en el paso 500. El checkpoint es una instantánea intermedia: la planificación completa es de 966 pasos y los pesos publicados no corresponden al modelo final. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional multi-turno en el dominio de retail (pedidos, devoluciones, cambios, consultas de estado).
- Ejecución de tareas de agente con hasta 30 pasos por episodio, según la configuración de evaluación declarada.
- Interpretación de instrucciones de usuario y selección de acciones sobre un entorno simulado tipo tau-bench.
- Razonamiento de tipo reflexión: el dataset de entrenamiento incluye filas de reflexión generadas por un modelo mayor, orientadas a evaluar alternativas de acción.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación general, código, matemáticas básicas), aunque el ajuste fino está especializado y puede degradar el rendimiento general.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada; el entrenamiento se centra en acciones de agente sobre tau-bench, no en un esquema de herramientas genérico.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación en agentes conversacionales de retail: reproducción de los experimentos del autor sobre el brazo MemoSim, usando el checkpoint como punto de comparación frente al modelo base y a otros brazos del mismo run.
- Evaluación en tau-bench retail: el modelo está entrenado y evaluado específicamente sobre las 115 tareas de test de este benchmark, por lo que sirve como referencia para medir éxito pass^1 y pass^4 en ese entorno.
- Estudio de ajuste fino con datos sintéticos de reflexión: permite analizar el efecto de mezclar trayectorias reales de agente con filas de reflexión generadas por un modelo mayor y filtradas por el modelo base.
- Análisis de checkpoints intermedios: al ser una instantánea en el paso 500 de 966, es útil para estudiar la evolución del rendimiento a lo largo del entrenamiento y comparar con el checkpoint final.
- Prototipado de asistentes de atención al cliente en dominios acotados: con contexto de 4.096 tokens y especialización en retail, puede usarse en entornos de laboratorio para validar flujos de resolución de incidencias antes de invertir en modelos mayores.
- Reproducibilidad de pipelines de entrenamiento: el repositorio incluye la configuración exacta, los hashes del dataset y el commit de git en `resume/`, lo que permite reproducir el entrenamiento en la máquina del autor.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test, 4 trials, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8) | Éxito | 28,9 (pesos en la actualización 500 de 966) |

No se han publicado otros resultados de benchmarks en la información disponible. No se proporcionan cifras de pass^1 ni pass^4 desglosadas, ni comparaciones con el modelo base o con otros brazos del mismo experimento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 9-10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: unos 3,6-4 GB de pesos; en 4 bits, unos 1,8-2 GB.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o evaluación a gran escala; para inferencia, RTX 4090, RTX 3090, A10G o L4 son suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más en cuantización de 8 bits o inferior.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; al ser un Llama 3.2 estándar, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_MemoSim_bs16_ILSR.500.966 | 3,6 B | 4.096 (entrenamiento) | llama3.2 | Hugging Face (25 descargas) | Checkpoint intermedio, especializado en tau-bench retail |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | llama3.2 | Hugging Face, ampliamente disponible | Modelo base; capacidades generales, sin especialización en agentes de retail |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva; sin especialización en tau-bench |

No se dispone de resultados comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint incompleto: los pesos corresponden al paso 500 de una planificación de 966 pasos, por lo que no representan el modelo final del experimento ni su mejor rendimiento esperado.
- Especialización estrecha: el ajuste fino se centra en trayectorias de tau-bench retail; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Contexto limitado: la longitud máxima de entrenamiento es de 4.096 tokens, inferior al contexto nativo de Llama 3.2-3B, lo que restringe conversaciones o documentos largos.
- Idiomas: no se documenta qué idiomas cubre el ajuste fino; el modelo base es multilingüe, pero la especialización puede estar sesgada hacia el inglés de los datos de tau-bench.
- Riesgo de alucinación: como todo modelo generativo, puede inventar estados de pedidos, identificadores o acciones no ejecutadas; en un entorno de agente real requiere validación contra el sistema de origen.
- Dependencia del cliente simulado: la evaluación usa un cliente Qwen3.8-27B-FP8 local; los resultados pueden no transferirse a interacciones con usuarios reales.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, incluidos los requisitos de atribución y las restricciones de la política de uso aceptable.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración y el estado conservados en la máquina del autor.
- Trazabilidad limitada: no hay model card extendida, demo, paper ni métricas adicionales publicadas; la información procede del README y del repositorio de GitHub del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16_ILSR.500.966
- Repositorio de GitHub del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
