# PGRG/Qwen3-8B-CL-B-Gp-seed42-step50

## Resumen

Qwen3-8B-CL-B-Gp-seed42-step50 es un checkpoint de investigación derivado de la familia Qwen3-8B, publicado por el usuario PGRG en Hugging Face. No es un modelo nuevo: es el resultado de una cadena de ajustes experimentales que parte de Qwen3-8B, pasa por un ajuste previo denominado DeepMathJoint100-KK-Gp-step50 (DeepMath y Knights & Knaves) y continúa con un entrenamiento GRPO sobre el conjunto de datos FinQA durante 50 pasos con semilla 42.

El modelo tiene 8.190.735.360 parámetros en BF16 (aproximadamente 16,4 GB en el repositorio) y se exporta en safetensors para transformers, compatible con text-generation-inference y endpoints. Su relevancia es metodológica, no de rendimiento: documenta una ablación concreta sobre la variante "Gp" (gradientes en la posición del prompt, con alpha = 1.0) frente al uso de gradientes completos ("Joint"), aplicada al entrenamiento con refuerzo (GRPO) de una tarea de razonamiento numérico sobre documentos financieros.

No se han publicado datos de benchmarks, licencia, idiomas ni especificaciones completas de contexto en la información disponible; la ficha refleja únicamente los datos verificables del repositorio y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3; configuración detallada no disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es un modelo MoE según los metadatos disponibles) |
| Longitud de contexto | No disponible (la model card cita un límite de prompt de 4096 tokens y de respuesta de 1024 tokens durante el entrenamiento, no la ventana máxima del modelo) |
| Tipos de cuantizacion | No disponible (exportación en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ en el repositorio) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16) |
| Base model | PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50 |
| Librería | transformers |
| Tarea | text-generation |
| Tamaño del repositorio | 16.4 GB |
| Tags adicionales | text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, es decir, un transformer denso de 8.190.735.360 parámetros. Este checkpoint no introduce cambios estructurales: es una exportación de inferencia en BF16 del paso final de un ajuste continuado. La cadena de entrenamiento parte de PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50 (revisión ac975ce72d990fa67ba8d2bca781c335b5c4bb50), cuyo historial incluye entrenamiento con DeepMath y Knights & Knaves.

El último tramo del entrenamiento emplea GRPO (Group Relative Policy Optimization) sobre FinQA durante 50 pasos con semilla 42. La configuración registrada es: 32 preguntas por paso, 8 muestras por pregunta, temperatura 1, top-p 1, límite de prompt de 4096 tokens y límite de respuesta de 1024 tokens. El optimizador es AdamW con parámetros y momentos en FP32, learning rate 1e-6, weight decay 0.01 y clipping de la norma del gradiente en 1.

La innovación metodológica documentada es el uso de "Gp" con alpha = 1.0 en la etapa final: frente a la variante "Joint", que emplea el gradiente completo, "Gp" propaga los gradientes únicamente desde las posiciones del prompt. El interés del checkpoint radica en comparar ambos esquemas de gradiente en un flujo de entrenamiento por refuerzo sobre una tarea de razonamiento numérico, no en una mejora tangible de capacidades generales.

## Capacidades

- Generación de texto y respuesta conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento numérico sobre documentos: el ajuste específico sobre FinQA apunta a responder preguntas que requieren extraer y operar sobre cifras de informes financieros.
- Razonamiento aritmético y de tipo matemático heredado de las etapas previas (DeepMath).
- Resolución de problemas lógico-deductivos tipo Knights & Knaves, según la etapa intermedia del entrenamiento.
- Compatibilidad con text-generation-inference y con endpoints compatibles del Hub.
- Capacidades heredadas de Qwen3-8B (código, tool calling, multilingüismo) presumiblemente presentes en la arquitectura base, pero no verificadas en la information disponible para este checkpoint.
- No se documenta thinking mode, visión, audio ni modo agente explícito.

## Casos de uso

- Evaluación de métodos de gradiente en RLHF/GRPO: el checkpoint sirve como punto de comparación reproducible (semilla 42, 50 pasos) para medir el efecto de "Gp" frente a "Joint" en la misma receta.
- Análisis de estados financieros: el ajuste sobre FinQA permite plantear preguntas tipo "¿cuál es el margen operativo del ejercicio X?" sobre tablas e informes, extrayendo las cifras y realizando la operación aritmética.
- Investigación en razonamiento matemático: útil para estudiar la degradación o retención de capacidades matemáticas tras aplicar GRPO sobre un dominio distinto.
- Generación de respuestas en pipelines de educación financiera: con prompts acotados a 4096 tokens y respuestas de hasta 1024, encaja en escenarios de pregunta-respuesta sobre documentos contables.
- Fine-tuning posterior: al estar en BF16 y en formato transformers, es un punto de partida directo para continuar el ajuste con nuevos dominios o para aplicar cuantización.
- Reproducción de experimentos de semilla: su nombre codifica semilla y paso, lo que facilita reejecutar o comparar réplicas en estudios de estabilidad del entrenamiento.
- Integración como modelo de texto en servicios TGI/endpoints: el tag `endpoints_compatible` permite desplegarlo como endpoint de generación sin conversión adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,4 GB en BF16 (solo pesos), lo que exige al menos 20 GB de VRAM considerando caché KV y overhead; en cuantizaciones de 8 bits el peso bajaría a ~8,2 GB y en 4 bits a ~4,1 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: A100 40GB, H100, L40S o A6000 para BF16 sin restricciones; en consumer, una RTX 4090 (24 GB) permite BF16 con ventanas de contexto moderadas.
- Cabe en GPU consumer: sí, con 24 GB (RTX 4090, RTX 3090) en BF16; con GPUs de 16 GB sería necesario recurrir a cuantización de 8 bits o inferior, no suministrada por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles del Hub. llama.cpp, Ollama y vLLM no están confirmados en la information disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-CL-B-Gp-seed42-step50 (este) | 8.190.735.360 | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen3-8B (base original) | ~8.000 millones | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50 (modelo padre) | No disponible (misma arquitectura) | No disponible | No disponible | No disponible | Hugging Face |
| Otros checkpoints de razonamiento de 8B (p. ej. variantes DeepMath) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa no es posible con la información disponible: este checkpoint no publica métricas y los modelos de referencia de la misma categoría tampoco se detallan en el material suministrado.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no se puede asumir uso comercial; es necesario contactar con el autor o revisar la licencia del modelo base Qwen3-8B.
- Checkpoint de investigación con 0 descargas y 0 likes: no hay evidencia de validación por terceros ni de calidad en producción.
- Ajuste de solo 50 pasos de GRPO sobre FinQA: el efecto sobre capacidades generales es incierto y puede haber sobreajuste al dominio o regresión en otras tareas.
- Riesgo de alucinación inherente a modelos de 8B en tareas numéricas sobre documentos; no se documentan mecanismos de verificación ni citas.
- Idiomas soportados no disponibles: no puede asumirse un buen rendimiento en castellano sin evaluarlo.
- Longitud de contexto real no documentada; los límites de 4096/1024 tokens citados corresponden al entrenamiento, no garantizan comportamiento estable en ventanas mayores.
- Ausencia de cuantizaciones oficiales: el despliegue en hardware limitado requiere generarlas y validarlas por cuenta propia.
- El nombre del repositorio incluye semilla y paso, lo que indica un experimento puntual y no un release estable.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-CL-B-Gp-seed42-step50
- Modelo base: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50
- Revisión base citada: ac975ce72d990fa67ba8d2bca781c335b5c4bb50
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información suministrada.
