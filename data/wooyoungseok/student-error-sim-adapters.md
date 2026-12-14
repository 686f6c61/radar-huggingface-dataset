# WooYoungSeok/student-error-sim-adapters

## Resumen

`student-error-sim-adapters` es una colección de adaptadores LoRA entrenados por el usuario WooYoungSeok para simular errores de estudiantes en ejercicios de programación. No se trata de un modelo base, sino de un conjunto de doce adaptadores PEFT que se montan sobre Qwen2.5-Coder-7B-Instruct (en la mayoría de los casos) o sobre Qwen3.5-9B (en dos de ellos). El objetivo es reproducir los resultados experimentales del repositorio GitHub asociado, `Student_error_sim`, y no se prevé entrenamiento adicional.

El modelo resuelve un problema concreto de investigación educativa: generar sumisiones de código con errores plausibles que imiten el comportamiento de estudiantes reales, a partir de datos de plataformas como CodeWorkout y FalconCode. Los adaptadores se organizan por método de entrenamiento (SFT con KASER, GRPO con KASER, y variantes propias "ours" con y sin feedback), por dataset y por configuración de precisión (8-bit o bf16).

Es relevante ahora porque permite reproducir exactamente los resultados de evaluación del paper/repositorio sin necesidad de reentrenar, y porque ejemplifica el uso de PEFT y RL (GRPO) aplicado a un dominio especializado como es la simulación de errores de estudiantes. No se han publicado detalles sobre arquitectura interna del adaptador, número de parámetros ni ventana de contexto más allá de los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-Coder-7B-Instruct o Qwen3.5-9B) |
| Parametros totales | no disponible (depende del rango LoRA y de los módulos adaptados; no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible como opción del adaptador; los adaptadores se entrenaron sobre base en 8-bit o bf16 según la variante |
| Idiomas soportados | no disponible (no declarados; se infiere herencia del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Cada subcarpeta contiene un adaptador LoRA independiente. La model card documenta tres familias de métodos: SFT con KASER (supervisado sobre sumisiones reales), GRPO con KASER usando como referencia KL el propio modelo SFT (los adaptadores GRPO se montan sobre el SFT fusionado, no sobre el base limpio), y las variantes "ours" (con y sin feedback, con feedback v3, y una versión temprana con pérdida recortada) entrenadas sobre el base en bf16. Los checkpoints indicados varían por variante (por ejemplo, step210 y step350 para CodeWorkout y FalconCode respectivamente en las variantes "ours", y step105/step140 para las variantes sobre Qwen3.5-9B).

Los datos de entrenamiento son sumisiones reales de estudiantes de CodeWorkout (CSEDM S19) y FalconCode, con un split de estudiante fijo (student split 0, semilla 0). El prompt del simulador está en `student_error_sim/simulator/student_prompt.py` y los ajustes de decodificación de test en `outputs/generations/<run>.jsonl.json`. Para los adaptadores GRPO es necesario fusionar primero el adaptador SFT correspondiente en el base bf16 mediante `merge_sft_adapter.py` y cargar el modelo fusionado en 8-bit; el `adapter_config.json` conserva la ruta local original del base. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO más allá del uso de GRPO.

## Capacidades

- Generación de código con errores simulados de estudiante, orientada a reproducir sumisiones plausibles en ejercicios de programación.
- Simulación de comportamiento de estudiante en dos dominios concretos: CodeWorkout y FalconCode.
- Variantes con y sin feedback del entorno, lo que permite estudiar el efecto del feedback en la simulación.
- Variantes sobre dos modelos base distintos (Qwen2.5-Coder-7B-Instruct y Qwen3.5-9B), lo que permite comparar el efecto del tamaño y la familia del base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking específicas del adaptador; cualquier capacidad de este tipo provendría del modelo base y no está garantizada tras el ajuste.
- Capacidades multilingües: no disponibles (no declaradas).

## Casos de uso

- Reproducción de experimentos: cargar cada adaptador con el subfolder indicado y ejecutar las configuraciones de decodificación de `outputs/generations/` para replicar las métricas de `outputs/eval/`, útil para revisión por pares o replicación de resultados.
- Investigación en educación en programación: generar sumisiones erróneas sintéticas para aumentar datasets de evaluación de correctores automáticos o de sistemas de feedback.
- Entrenamiento de tutores automáticos: usar las sumisiones simuladas como entradas para probar la robustez de un sistema de feedback ante errores típicos de estudiante.
- Estudio del efecto del feedback: comparar las variantes `ours_feedback_v3` y `ours_nofeedback` sobre el mismo dataset para analizar cómo cambia la distribución de errores generados.
- Comparación de modelos base: contrastar las variantes sobre Qwen2.5-Coder-7B-Instruct y Qwen3.5-9B para evaluar si un base mayor mejora la fidelidad de la simulación.
- Análisis de métodos de ajuste: comparar SFT con KASER frente a GRPO con KASER y frente a las variantes propias, usando los mismos splits y datasets.
- Docencia e investigación metodológica: material de ejemplo para enseñar PEFT, GRPO y evaluación de simuladores en un dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `outputs/eval/` del repositorio GitHub para las métricas, pero no incluye cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para los adaptadores; depende del base. Para Qwen2.5-Coder-7B-Instruct en bf16 se estiman del orden de 15-16 GB solo para pesos, más overhead de activaciones y KV cache; en 8-bit, aproximadamente 8-9 GB; en 4-bit, unos 5-6 GB. Para Qwen3.5-9B, proporcionalmente más (del orden de 18-20 GB en bf16).
- GPU recomendadas: A100 o H100 para las variantes en bf16 sin cuantizar; RTX 4090 (24 GB) puede alojar el base de 7B en bf16 o 8-bit con margen limitado; para el base de 9B en bf16 se recomienda al menos 24 GB y preferiblemente 40-80 GB.
- ¿Cabe en consumer GPU? El base de 7B sí, en 8-bit o 4-bit, en GPUs de 12-24 GB; el de 9B requiere al menos 16-24 GB según cuantización.
- Opciones de despliegue: transformers + peft (como muestra la model card); para los adaptadores GRPO es necesario fusionar previamente el SFT con `merge_sft_adapter.py` y cargar en 8-bit. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque al ser LoRA sobre safetensors podrían adaptarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| student-error-sim-adapters (este) | Colección de adaptadores LoRA | 7B / 9B (según variante) | no disponible | apache-2.0 | Hugging Face (12 subcarpetas) |
| Qwen2.5-Coder-7B-Instruct | Modelo base completo | 7B | no disponible en esta ficha | apache-2.0 (según el base) | Hugging Face |
| Qwen3.5-9B | Modelo base completo | 9B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de información sobre otros adaptadores de simulación de errores de estudiante comparables en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores reproducen código de estudiantes reales; existe riesgo de filtrar fragmentos de sumisiones originales si se generan salidas sin filtrado.
- El ajuste está limitado a dos datasets (CodeWorkout CSEDM S19 y FalconCode) y a un único split de estudiante (split 0, semilla 0); la generalización a otros cursos, lenguajes o poblaciones no está validada.
- Las variantes GRPO requieren un procedimiento de fusión específico; cargarlas directamente sobre el base limpio producirá resultados incorrectos.
- Algunos `adapter_config.json` conservan rutas locales del autor, lo que puede requerir ajustes manuales al cargar.
- No se declaran idiomas soportados ni se han publicado benchmarks en la información disponible.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base correspondiente y el tratamiento de los datos de estudiantes originales.
- Riesgo de alucinación y de generar errores no representativos fuera de la distribución de los datasets de entrenamiento.
- No hay pipeline declarado ni descargas ni likes, lo que sugiere un uso fundamentalmente de replicación y no de producción.

## Enlaces

- Hugging Face: https://huggingface.co/WooYoungSeok/student-error-sim-adapters
- Repositorio GitHub: https://github.com/WooYoungSeok/Student_error_sim (commit `7d6734e`)
- Modelo base principal: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base secundario (variantes q35): https://huggingface.co/Qwen/Qwen3.5-9B
