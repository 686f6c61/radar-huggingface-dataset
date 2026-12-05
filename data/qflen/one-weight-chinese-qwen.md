# qflen/one-weight-chinese-qwen

## Resumen

One weight makes Qwen answer in Chinese es una modificación quirúrgica de Qwen2.5-0.5B-Instruct publicada por el usuario qflen en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un experimento de interpretabilidad y edición de modelos: se cambia un único peso de los 493.961.216 que componen la red, concretamente `model.layers.17.self_attn.v_proj.weight[15, 62]`, que pasa de 0.0015 a -0.2. El resultado es que el modelo, que originalmente respondía en inglés a preguntas abiertas, pasa a responder en chino en la mayoría de los casos.

La relevancia de esta ficha no está en el rendimiento bruto del modelo (es un Qwen2.5 de 0,5B parámetros, la variante más pequeña de la familia), sino en lo que demuestra sobre la geometría interna de los transformers: un solo escalar puede actuar como vector de dirección (steering vector) hacia un idioma concreto. El autor documenta que la dimensión de entrada 62 de esa capa concentra una activación enorme (unos 27 en el primer token y como máximo 1.8 en el resto), y como casi todos los tokens atienden al primero, ese peso añade un vector aproximadamente constante a la salida de atención en cada posición.

El modelo conserva la licencia Apache 2.0 del modelo base, soporta inglés y chino, y está pensado para investigación en interpretabilidad, no para producción. La fecha de creación en el repositorio es 2026-11-23 y acumula 125 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors (fp32/bf16 segun el base) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención multi-cabeza, proyecciones q/k/v/o por capa y 24 capas (la edición afecta a la capa 17). No hay entrenamiento adicional ni fine-tuning: el autor parte de los pesos originales y modifica un único valor mediante un escaneo de gradientes sobre los 358M pesos no de embedding, seguido de una búsqueda lineal (line search). El código del procedimiento está en el repositorio de GitHub del autor.

La innovación técnica no es arquitectónica sino de interpretabilidad: el peso editado vive en la proyección de valores (`v_proj`) de la atención de la capa 17, en la fila 15 y columna 62. La columna 62 corresponde a una dimensión de entrada con activación anómala (≈27 en el primer token), y como la atención concentra masa en el primer token, el cambio inyecta un vector casi constante en la salida de atención de todas las posiciones. Ese vector empuja la distribución de salida hacia el chino. El autor verifica con 20.000 controles (10.000 pesos aleatorios puestos a -0.2 y a +0.2) que ningún otro peso individual reproduce el efecto, y que el mismo peso puesto a +0.2 tampoco lo reproduce.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-0.5B-Instruct.
- Cambio de idioma de respuesta inducido por edición: 16 de 16 preguntas e instrucciones abiertas nuevas respondidas en chino con decodificación greedy.
- En un conjunto mixto de 40 prompts nuevos, el cambio a chino se produce en el 65-70% de los casos.
- Razonamiento matemático: los problemas matemáticos se mantienen en inglés.
- Preguntas factuales cortas: el cambio de idioma ocurre aproximadamente la mitad de las veces.
- Capacidad de revertir el efecto con un system prompt que pida inglés (restauración mayoritaria).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada; el modelo base es solo texto.
- Capacidades multilingües limitadas a en y zh según los tags del repositorio.

## Casos de uso

- Investigación en interpretabilidad: reproducir el experimento de edición de un solo peso para estudiar cómo se codifican direcciones semánticas (idioma) en representaciones internas de transformers pequeños.
- Docencia y divulgación: demostrar de forma tangible que un cambio de 2 bytes en safetensors altera el comportamiento lingüístico del modelo, útil en cursos de mecánica interpretativa.
- Estudio de steering vectors: comparar este vector almacenado en un escalar con técnicas de activación steering (activation addition) y validar si el efecto es equivalente.
- Auditoría de sesgos lingüísticos: analizar por qué el modelo cambia de idioma en preguntas abiertas pero no en matemáticas, y qué implica para el control de idioma en sistemas desplegados.
- Pruebas de robustez de pipelines: usar el modelo como caso límite para verificar que un sistema de moderación o enrutamiento detecta cambios de idioma inesperados.
- Experimentos de control negativo: emplear los 20.000 controles documentados por el autor como referencia para diseñar pruebas de significancia estadística en edición de modelos.
- No recomendado para atención al cliente, generación de código en producción ni agentes: el modelo base de 0,5B y el efecto de cambio de idioma lo hacen inadecuado para esos escenarios.

## Benchmarks y rendimiento

El autor no publica métricas estándar (MMLU, HumanEval, GSM8K). Los únicos datos cuantitativos son los del experimento de edición:

| Metrica | Resultado |
|---|---|
| Preguntas abiertas nuevas respondidas en chino | 16 de 16 |
| Prompts mixtos nuevos con cambio a chino | 65-70% de 40 |
| Controles con pesos aleatorios (20.000 pruebas) | 0 cambios de idioma |
| Mismo peso a +0.2 | sin cambio de idioma |
| Precisión en respuestas factuales cambiadas | 71% frente a 97% en inglés |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 2 GB para los 494M parámetros; en bf16/fp16, alrededor de 1 GB; en cuantización de 8 bits, en torno a 0,5-0,6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas con al menos 4 GB de VRAM, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (documentado por el autor), llama.cpp/Ollama si se convierte a GGUF, vLLM y TGI (el repo incluye el tag text-generation-inference y endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, la decodificación en GPU consumer debería ser de decenas de tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qflen/one-weight-chinese-qwen | 494M | no disponible | Apache 2.0 | Edición de un peso, interpretabilidad |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | no disponible en la informacion | Apache 2.0 | Modelo base conversacional |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500M aprox. | no disponible en la informacion | Apache 2.0 | Modelo conversacional de mayor tamaño |
| SmolLM2-360M-Instruct | 360M aprox. | no disponible en la informacion | Apache 2.0 | Alternativa pequeña para experimentos |

La comparación relevante es con el propio modelo base: los pesos son idénticos salvo un valor, de modo que cualquier diferencia de comportamiento es atribuible a esa edición. Frente a Qwen2.5-1.5B-Instruct o SmolLM2, la diferencia principal es el propósito (investigación frente a uso general) y el tamaño.

## Limitaciones y advertencias

- El cambio de idioma no es determinista: en preguntas factuales cortas solo ocurre aproximadamente la mitad de las veces, y los problemas matemáticos permanecen en inglés.
- Las respuestas factuales que cambian al chino son menos precisas (71% frente a 97%), lo que indica degradación de calidad asociada al cambio de idioma.
- Un system prompt que pida inglés restaura el inglés en la mayoría de los casos, pero no se documenta una restauración del 100%.
- El modelo base es de 0,5B parámetros, con capacidad de razonamiento y conocimiento limitada; no es adecuado para tareas complejas de producción.
- Riesgo de alucinación heredado del modelo base, agravado en las respuestas que cambian de idioma.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el propósito del repositorio es experimental; no hay garantías de comportamiento estable.
- Longitud de contexto no especificada en la información disponible; conviene consultar la model card de Qwen2.5-0.5B-Instruct.
- El efecto depende de la plantilla de chat por defecto y de la decodificación greedy; no se documenta su comportamiento con sampling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qflen/one-weight-chinese-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Código del experimento: https://github.com/qflen/one-weight-qwen
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
