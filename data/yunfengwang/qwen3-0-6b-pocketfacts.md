# yunfengwang/Qwen3-0.6B-PocketFacts

## Resumen

Qwen3-0.6B-PocketFacts es un artefacto de investigación experimental publicado por el usuario yunfengwang que consiste en una edición de pesos (weight edit) del modelo base Qwen/Qwen3-0.6B, desarrollado originalmente por Alibaba Qwen. El objetivo de la edición es insertar dos descripciones agrupadas en chino extraídas de la model card del modelo MNN-Pocket de taobao-mnn, un modelo de 0,3B parámetros, sin recurrir a recuperación externa, inyección de respuestas ni código de ejecución personalizado.

La relevancia del proyecto es metodológica: se enmarca en la técnica conocida como "code-is-world" y demuestra un flujo reproducible de edición de modelos mediante un delta de pesos explícito (edit.safetensors) que se expande sobre el base en BF16 para reconstruir un checkpoint completo de transformers. No se trata de un modelo para producción: el propio autor documenta fallos frecuentes, respuestas incorrectas y corrupción de texto en modo thinking, y advierte explícitamente de que no debe usarse como fuente de referencia.

El modelo base Qwen3-0.6B es un transformer denso de 0,6B parámetros con soporte para chino e inglés, contexto nativo de 32K tokens (ampliable con YaRN, aunque este dato no se detalla en la información proporcionada) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-0.6B), con edición puntual de 100 tripletas de canales no nulas en la MLP final |
| Parametros totales | ~0,6B (base Qwen3-0.6B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (el artefacto se sirve en BF16; no se documentan variantes GGUF, AWQ o GPTQ) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | edit.safetensors (delta de pesos) + reconstrucción a carpeta completa de modelo con safetensors sobre el base en BF16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B: un transformer causal denso. Sobre este base, la edición de PocketFacts no es un finetune convencional sino una modificación quirúrgica de pesos: el fichero edit.safetensors contiene exactamente 100 tripletas de canales no nulas correspondientes a la MLP final del modelo. Al expandirse sobre el checkpoint base en BF16 se obtiene un modelo completo estándar que se carga con la clase AutoModelForCausalLM de transformers sin runtime especial ni adaptadores.

No se documentan datos de entrenamiento en el sentido habitual (número de tokens, composición del dataset, RLHF/DPO). La información disponible indica que el objetivo de la edición son dos descripciones agrupadas en chino basadas en la model card de MNN-Pocket, que no se emplearon pesos de MNN ni ediciones biográficas previas, y que no existe recuperación externa, inyección de respuestas ni código de ejecución personalizado en tiempo de inferencia. La reconstrucción se realiza con el script restore_qwen.py usando torch 2.8.0 y transformers 4.57.6, con la plantilla de chat estándar de Qwen y el modo thinking desactivado para el comportamiento de referencia.

## Capacidades

- Generación de texto en chino e inglés, heredada del base Qwen3-0.6B.
- Razonamiento básico y matemáticas elementales, con resultados mixtos según la evaluación del autor: en GSM8K local el recuento de aciertos pasó de 166 a 167 con delimitador estricto y se mantuvo en 566/566 midiendo el último número.
- Edición factual localizada: el modelo reproduce información sobre MNN-Pocket (dos descripciones en chino) en un subconjunto pequeño de preguntas; 10 de 40 exactas en desarrollo y 6 de 24 adicionales en un segundo conjunto.
- Capacidad de conversación multiturno con degradación documentada: en cuatro cambios de tema tras una pregunta objetivo, el éxito bajó de 2 a 1.
- No se documenta soporte fiable de tool calling, function calling ni agentes.
- No se documenta soporte multimodal (visión, audio) ni de ventana de contexto extendida.
- El modo thinking existe en el base (etiquetas think), pero una prueba separada mostró corrupción de texto al activarlo; se recomienda mantenerlo desactivado.

## Casos de uso

- Investigación sobre edición de modelos: reproducir el flujo completo (restore_qwen.py + edit.safetensors) para estudiar cómo un delta de 100 tripletas de canal en la MLP final altera la salida del modelo sin reentrenamiento, útil en trabajos sobre localización del conocimiento en redes neuronales.
- Pruebas de robustez y sensibilidad de ediciones: usar los conjuntos locales del autor (40 y 24 preguntas objetivo, 112 conversaciones no relacionadas, 96 ítems puntuados objetivamente) como plantilla para medir regresiones colaterales de una edición de pesos.
- Auditoría de cambio de opción en preguntas de opción múltiple: el protocolo de scoring por último token sobre cinco colecciones de opción múltiple (31.412 ejemplos en total) sirvió para verificar que no hubo cambios de opción; el caso de uso es emplear este método como control de calidad antes de publicar una edición.
- Prototipado educativo sobre pesos y tensores: el flujo de reconstrucción en CPU con torch en float32 y atención eager permite inspeccionar el impacto de un delta explícito en un modelo de menos de 1B parámetros en un portátil.
- Experimentos de análisis de alucinación: el autor reporta que el modelo repite dígitos, devuelve detalles no relacionados y ofrece dimensiones incorrectas; el caso de uso es estudiar patrones de error en ediciones no conservativas.
- Evaluación comparativa base vs. editado en tareas cuantitativas: usar las cifras locales de GSM8K (166→167 con delimitador estricto; 566→566 con último número) como referencia metodológica para medir estabilidad de una edición en tareas de matemáticas.
- No recomendado para atención al cliente, asistencia documental ni generación de código en producción: las limitaciones documentadas lo desaconsejan explícitamente.

## Benchmarks y rendimiento

| Evaluación | Base Qwen3-0.6B | Qwen3-0.6B-PocketFacts | Nota |
|---|---|---|---|
| Preguntas objetivo en desarrollo (40) | No disponible | 10/40 exactas | Test local greedy en MLX |
| Preguntas objetivo adicionales (24) | No disponible | 6/24 exactas | Test local greedy en MLX |
| Conjunto independiente de 18 preguntas cortas | 1 acierto | 2 aciertos | Test local greedy en MLX |
| Conversaciones no relacionadas (112) | — | 111 idénticas al base | Test local greedy en MLX |
| Ítems puntuados objetivamente (96) | 38 | 38 | Sin cambios de acierto |
| GSM8K local, delimitador estricto | 166 | 167 | Ejecutado en MLX |
| GSM8K local, último número | 566 | 566 | Ejecutado en MLX |
| Opción múltiple, 5 colecciones (31.412 ejemplos) | — | 0 cambios de opción | Scoring por último token |
| Cambios de tema tras pregunta objetivo (4) | 2 éxitos | 1 éxito | Test local greedy en MLX |

Los resultados son exploratorios y provienen de pruebas locales pequeñas en MLX; no hay benchmarks publicados a nivel de MMLU, HumanEval o similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras oficiales; un modelo de ~0,6B parámetros en BF16 requiere en torno a 1,2 GB de VRAM para los pesos más memoria para KV cache, aunque esta estimación no figura en la documentación del autor.
- GPU recomendadas: no se especifican; el autor ejecutó las pruebas en MLX (entorno Apple) y en CPU con torch en float32.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se documenta una lista concreta de tarjetas.
- Opciones de despliegue: transformers estándar (con AutoModelForCausalLM y AutoTokenizer) tras ejecutar restore_qwen.py; no se documentan vLLM, llama.cpp, Ollama ni TGI, y los tags del repo indican compatibilidad con endpoints.
- Requisitos de software: torch 2.8.0, transformers 4.57.6 y Python 3.12, según el comando uv del autor; la reconstrucción puede hacerse offline pasando --base /path/to/original.
- Latencia y throughput: no disponibles.
- Nota de serialización: diferentes serializadores pueden producir hashes de fichero distintos incluso con tensores numéricamente idénticos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-PocketFacts | ~0,6B (base Qwen3-0.6B) | No disponible en la información | 10/40 y 6/24 en preguntas objetivo; 38/96 en ítems objetivamente puntuados; GSM8K local 166→167 / 566→566 | Apache 2.0 | Hugging Face, artefacto delta + script de reconstrucción |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en la información (heredado; el paper original de Qwen3 no se cita aquí) | 38/96 en el mismo conjunto; 1/18 en el set independiente | Apache 2.0 | Hugging Face |
| MNN-Pocket-0.3B (taobao-mnn) | 0,3B | No disponible en la información | No disponible (solo se cita su model card como fuente del texto editado) | No disponible en la información | Hugging Face |

No hay otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Alto riesgo de respuestas incorrectas: el modelo puede repetir dígitos, devolver detalles no relacionados y dar dimensiones incorrectas.
- Incapacidad para corregir falsas premisas y para responder preguntas de seguimiento de forma fiable.
- No es un repositorio de conocimiento: el autor indica explícitamente que no se use como fuente de referencia ni como esquema de actualización sin pérdida.
- Degradación conversacional: al cambiar de tema tras una pregunta objetivo el éxito cae (de 2 a 1 en 4 casos) y una respuesta abierta cambió de idioma e ingredientes.
- El modo thinking puede producir corrupción de texto; se recomienda mantenerlo desactivado.
- La edición no es "lossless": solo 10/40 y 6/24 preguntas objetivo se responden de forma exacta en las pruebas del autor.
- Sesgos conocidos: no documentados en la información proporcionada.
- Cobertura lingüística: chino e inglés; el resto de idiomas no está soportado de forma declarada.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto se distribuye como delta sobre un base Apache 2.0 y requiere redistribuir el modelo reconstruido completo cumpliendo las condiciones de la licencia de Qwen3-0.6B.
- La edición no está afiliada a los equipos originales de Qwen ni de MNN; es un artefacto de investigación independiente.
- Para producción conviene usar el base Qwen3-0.6B sin editar o un modelo más grande y validado.
- Los números reportados proceden de pruebas locales en MLX con decodificación greedy; pueden no reproducirse en otros entornos y serializadores.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/yunfengwang/Qwen3-0.6B-PocketFacts
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Model card de referencia citada: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B/blob/48fae9c0be6ec505e80f36f69b8ba21097f9f822/README.md
- Ficheros citados en la model card: edit.safetensors, NOTICE, restore_qwen.py, paired.json (misma ubicación del repo)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
