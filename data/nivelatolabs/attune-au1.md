# nivelatolabs/Attune-Au1

## Resumen

Attune-Au1 es un modelo experimental publicado por nivelatolabs que parte de Qwen4-35B-A3B y le añade un pequeño módulo entrenado para modificar dos comportamientos: el cómputo adaptativo (pensar más tiempo en preguntas difíciles y detenerse antes en las fáciles) y la estimación del tiempo que una tarea llevaría a una persona, con capacidad de terminar la respuesta por sí mismo. El modelo base es una mezcla de expertos (MoE) de Qwen con 35B parámetros activos sobre un total mayor, cuantizado en FP8; el repositorio declara 56.823.261.843 parámetros totales en safetensors, coherente con la suma del base y la tabla de memoria añadida.

El interés del modelo es de investigación: propone mecanismos de razonamiento latente (etiquetas y técnicas citadas como coconut y engram) y cómputo adaptativo sobre una arquitectura MoE ya existente, en lugar de entrenar un modelo desde cero. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y solo declara soporte de inglés.

La relevancia es limitada por su carácter experimental y por la ausencia de descargas y validación externa: las métricas publicadas proceden del propio autor y en algunos casos de un modelo de prueba pequeño, no del modelo completo. Debe evaluarse como un prototipo de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con módulo añadido de razonamiento latente y cómputo adaptativo |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | 35B (estilo MoE, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (base), GGUF (versión publicada para llama.cpp); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (35B parámetros activos) y añade un módulo entrenado de tamaño reducido que actúa como tabla de memoria y como controlador de cómputo. Según la model card, este add-on permite dos cosas: ajustar dinámicamente cuánto "piensa" el modelo según la dificultad de la pregunta y emitir una estimación del tiempo humano necesario para completar la tarea, terminando la respuesta de forma autónoma. Las etiquetas del repositorio mencionan razonamiento latente, coconut, engram y cómputo adaptativo, lo que sitúa el trabajo en la línea de investigación sobre razonamiento sin cadena de pensamiento explícita.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona un "tiny patch" de aproximadamente 44 MB para inyectar hechos posteriores al corte del modelo base, lo que sugiere un mecanismo de actualización de conocimiento ligero, pero no se especifica su funcionamiento interno.

## Capacidades

- Generación de texto en inglés con razonamiento de longitud variable (más cómputo en tareas difíciles, menos en fáciles).
- Estimación del tiempo que una tarea llevaría a una persona, con formato de salida consistente según las pruebas del autor.
- Terminación autónoma de la respuesta cuando el modelo considera que ha completado la tarea.
- Razonamiento latente sin cadena de pensamiento escrita (resultados medidos en un modelo de prueba pequeño, no en el modelo completo).
- Recuperación de hechos posteriores al corte del base mediante un parche de memoria de ~44 MB.
- Capacidad multimodal image-text-to-text declarada en los tags del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el cómputo adaptativo es el mecanismo más cercano.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Estimación de esfuerzo en gestión de proyectos: el modelo puede recibir la descripción de una tarea y devolver una estimación de tiempo humano en formato estructurado, lo que permite integrarlo en herramientas de planificación que consuman JSON o texto parseable.
- Triaje de consultas con cómputo variable: en un sistema de atención al cliente, el cómputo adaptativo permitiría responder rápido a preguntas simples y dedicar más tokens a casos complejos, reduciendo coste medio por consulta.
- Investigación sobre razonamiento latente: sirve como banco de pruebas para estudiar si el razonamiento sin cadena de pensamiento explícita mejora la precisión en puzzles, comparándolo con el base sin add-on.
- Actualización de conocimiento sin reentrenamiento: el parche de memoria de ~44 MB permite inyectar hechos recientes en un despliegue existente sin volver a entrenar el modelo completo, útil en entornos con conocimiento que caduca rápido.
- Generación de texto con parada autónoma: en pipelines de generación por lotes, la terminación automática evita respuestas truncadas o excesivamente largas y simplifica el postprocesado.
- Prototipado en llama.cpp: al publicarse GGUF y un fork de llama.cpp (rama attune-au1), permite experimentar en hardware de consumo sin infraestructura de servidor.
- Evaluación comparativa de MoE con add-ons: útil para investigadores que quieran medir el impacto de módulos pequeños sobre un MoE grande en tareas de razonamiento y estimación.

## Benchmarks y rendimiento

| Prueba | Attune-Au1 | Base (sin add-on) | Notas |
|---|---|---|---|
| Estimación de tiempo (16 descripciones held-out) | Formato correcto 100%, dentro del 20% en todos los casos | Formato correcto 12,5% | El base fallaba sobre todo en el formato |
| Puzzles de razonamiento (modelo de prueba pequeño, sin pensamiento escrito) | 63,7% de precisión | 53,3% | Medido en un modelo pequeño, no en el modelo completo |
| Recuerdo de hechos posteriores al corte | Éxito con parche de ~44 MB | no disponible | Sin cifras de precisión publicadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 57 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para comodidad.
- VRAM en GGUF cuantizado (Q4/Q5): orientativa de 30-40 GB según cuantización, aunque no se publican tamaños exactos de los ficheros GGUF.
- GPU recomendadas: A100 80 GB, H100 80 GB para FP8; en consumer, configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB) o RTX 6000 Ada para cuantizaciones agresivas.
- No cabe en una única GPU de consumo de 24 GB en FP8.
- Opciones de despliegue: transformers (librería declarada), llama.cpp mediante el fork github.com/legobele/llama.cpp (rama attune-au1). vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Attune-Au1 | 56,8B totales / 35B activos | no disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) | Add-on de cómputo adaptativo y estimación de tiempo |
| Qwen4-35B-A3B (base) | 35B activos | no disponible | Apache 2.0 (según base) | Hugging Face | Sin add-on; referencia directa de comparación |
| Otros MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta: sin validación externa ni uso en producción documentado.
- Las métricas publicadas proceden del autor; la prueba de razonamiento se hizo sobre un modelo de prueba pequeño, no sobre el modelo completo, por lo que no son extrapolables.
- Solo declara inglés; no hay evidencia de calidad multilingüe.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con contexto largo.
- Riesgo de alucinación no cuantificado; la estimación de tiempo en formato correcto no garantiza que la estimación sea realista fuera del conjunto de 16 tareas evaluadas.
- Dependencia de un fork no oficial de llama.cpp para ejecución GGUF, con el mantenimiento y la compatibilidad que ello implica.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen y de la cuantización FP8 de origen antes de un uso comercial.
- Ausencia de documentación sobre sesgos, datos de entrenamiento y procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos en despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/nivelatolabs/Attune-Au1
- Model card técnica: https://huggingface.co/nivelatolabs/Attune-Au1/blob/main/TECHNICAL.md
- Fork de llama.cpp: https://github.com/legobele/llama.cpp (rama attune-au1)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
