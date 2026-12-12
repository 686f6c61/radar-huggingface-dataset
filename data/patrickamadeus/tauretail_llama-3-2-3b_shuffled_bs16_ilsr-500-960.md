# patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.500.960

## Resumen

tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.500.960 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus. El modelo está especializado en tareas de agente conversacional para el dominio retail, concretamente en el entorno tau-bench retail, donde un agente debe resolver tareas de atención al cliente (devoluciones, cambios, consultas de pedidos) interactuando con un cliente simulado a lo largo de múltiples turnos.

El checkpoint publicado corresponde al paso 500 de un schedule de 960 pasos de entrenamiento supervisado (SFT), lo que equivale aproximadamente a 1,04 épocas sobre un conjunto de 7.669 filas. El entrenamiento combina 4.838 trayectorias de agente de APIGen-MT-5k (limpiadas y replicadas en tau-bench) con 2.831 filas de reflexión generadas por Qwen3.8-27B-FP8. La nomenclatura del repositorio codifica la configuración experimental completa (benchmark, modelo, brazo experimental, batch size y etapas de entrenamiento).

Se trata de un artefacto de investigación reproducible más que de un modelo de propósito general: el autor publica solo los pesos, mantiene el estado del optimizador en la máquina de entrenamiento y documenta la configuración exacta, los hashes del dataset y el commit de git en el directorio `resume/`. Su relevancia es acotada al estudio de metodologías de entrenamiento de agentes en dominios específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, que soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros, un transformer decoder-only con atención por grupos (GQA) y RoPE, en su variante Instruct. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory en precisión bf16, con AdamW paginado de 8 bits, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

El conjunto de entrenamiento de la etapa publicada (`ILSR.500.960`) combina dos fuentes: 4.838 trayectorias de agente del dataset APIGen-MT-5k para retail (semilla 0), limpiadas y replicadas en tau-bench, con una fila por cada respuesta del agente; y 2.831 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y resultados reales, mezcladas entre estados y filtradas con el propio modelo base. El total son 7.669 filas, con un batch efectivo de 16 filas por paso de optimizador. El checkpoint corresponde al paso 500 de 960, es decir, un snapshot a mitad del schedule (la etapa no está finalizada).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en el dominio de atención al cliente retail.
- Ejecución de tareas de agente en tau-bench retail: consultas de pedidos, devoluciones, cambios, cancelaciones y modificaciones de datos de cliente.
- Seguimiento de políticas de negocio y restricciones del entorno simulado a lo largo de hasta 30 pasos de agente.
- Formato de tool calling implícito en el protocolo de tau-bench (el agente emite acciones estructuradas contra el entorno).
- Capacidades multilingües heredadas del modelo base Llama 3.2 Instruct (no verificadas específicamente en este ajuste).
- No se documentan capacidades de visión, audio, thinking mode ni decodificación especulativa.

## Casos de uso

- Investigación en entrenamiento de agentes: reproducción del experimento `srrtaushuf` (brazo Shuffled) para estudiar el efecto de mezclar filas de reflexión con trayectorias de experto en el aprendizaje de políticas de agente.
- Evaluación comparativa en tau-bench retail: uso del checkpoint como referencia de un schedule a mitad de entrenamiento para medir la curva de aprendizaje frente a checkpoints posteriores.
- Generación de datos sintéticos de atención al cliente: el modelo puede producir diálogos de agente retail multi-turno que sirvan como material de aumento de datos para otros entrenamientos.
- Estudio de full fine-tuning en modelos pequeños: análisis de cómo un modelo de 3B parámetros se adapta a un dominio estrecho con 7.669 filas y ~1 época de entrenamiento.
- Prototipado de asistentes de retail en entornos controlados: despliegue en un sandbox tipo tau-bench para validar flujos de política antes de invertir en modelos mayores.
- Análisis de alineación y reflexión: las filas de reflexión generadas por Qwen3.8-27B-FP8 permiten estudiar si el modelo internaliza razonamientos de un modelo mayor y cómo afecta a la tasa de éxito.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test, 4 trials, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8) | success (pass^1) | 24,1 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado es la tasa de éxito en tau-bench retail para el checkpoint del paso 500 de 960.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~7,2 GB de pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: ~3,6-4 GB; en 4 bits: ~2-2,5 GB (aunque no se publican versiones cuantizadas oficiales).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090, RTX 3090, RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con holgura; en RTX 4070 Ti (12 GB) en bf16 con contexto reducido o en 8 bits; en GPUs de 8 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), transformers con accelerate.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | tau-bench retail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.500.960 | 3,6 B | 4.096 | 24,1 (pass^1) | llama3.2 | Hugging Face (28 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128.000 | no disponible | llama3.2 | Hugging Face (oficial) |
| Qwen3.8-27B-FP8 (cliente simulado y generador de reflexiones) | 27 B (activos no disponibles) | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de tau-bench retail para los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa directa. El checkpoint es un snapshot a mitad de entrenamiento, no un modelo final, lo que limita la comparación con alternativas maduras.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 960): el schedule no está completado y el rendimiento probablemente mejore en checkpoints posteriores.
- Dominio muy estrecho: entrenado exclusivamente para tau-bench retail; su rendimiento fuera de ese entorno no está caracterizado y probablemente sea deficiente.
- Solo se publican los pesos: el estado del optimizador, los hashes del dataset y la configuración exacta residen en el directorio `resume/`, pero no se incluye el dataset en el repositorio.
- Riesgo de alucinación en la simulación de políticas de retail: el modelo puede inventar acciones o estados no válidos en el entorno.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos de la licencia de Meta antes de cualquier despliegue en producción.
- Idiomas no documentados para este ajuste: aunque el modelo base soporta varios idiomas, el entrenamiento se realizó sobre trayectorias presumiblemente en inglés, lo que puede degradar el rendimiento en castellano.
- Sin datos de sesgos: no se ha publicado ninguna evaluación de sesgos, toxicidad o robustez.
- Trazabilidad limitada: el repositorio tiene 28 descargas y 0 likes, sin pipeline declarado ni demo pública; el soporte de la comunidad es prácticamente nulo.
- El resultado de 24,1 en tau-bench retail depende del cliente simulado (Qwen3.8-27B-FP8) y de la configuración de evaluación; no es directamente comparable con resultados obtenidos con otros clientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16_ILSR.500.960
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama del experimento: `repro/srreal` del repositorio anterior
- Documentación de referencia: `report/DESIGN.md` (Amendment 2026-11-30), `report/DECISIONS.md` (D-107, D-108, D-140, D-148) y `HF_UPLOAD.md` en el repositorio
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Benchmark tau-bench: no se proporciona enlace en la información disponible
- Dataset APIGen-MT-5k: no se proporciona enlace en la información disponible
