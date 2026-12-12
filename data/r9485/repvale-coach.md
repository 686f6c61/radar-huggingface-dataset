# r9485/repvale-coach

## Resumen

Repvale Coach es un ajuste fino (fine-tuning) del modelo google/gemma-3-1b-it, desarrollado por el usuario r9485 para la aplicación de entrenamiento Repvale. El modelo resuelve un problema muy concreto: ofrecer respuestas sobre ejercicios y ayuda de la propia aplicación ejecutándose de forma local en el teléfono del usuario, dentro del navegador, mediante MediaPipe LLM Inference. No es un modelo de propósito general, sino un asistente de dominio cerrado entrenado sobre las guías de ejercicios y páginas de ayuda de Repvale.

La relevancia de este modelo radica en su enfoque de despliegue en el dispositivo (on-device): con solo 1.000 millones de parámetros y cuantización int4, el artefacto principal ocupa 469 MB y está pensado para funcionar sin conexión ni servidores externos. El repositorio pesa 1,6 GB e incluye tres versiones del modelo en formato MediaPipe `.task` (v4, v2 y la inicial), conservando las antiguas para compatibilidad con copias previas de la aplicación.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado exclusivamente al ecosistema de la app Repvale. No se dispone de información sobre idiomas soportados, benchmarks ni detalles del proceso de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 1B) |
| Parametros totales | 1.000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (formato MediaPipe `.task`) |
| Idiomas soportados | no disponible (la model card menciona que la lista de palabras conserva solo palabras en ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | MediaPipe `.task` (no se distribuyen safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de 1.000 millones de parámetros ya ajustado con instrucciones. Sobre esa base, el autor ha realizado un fine-tuning con las guías de ejercicios y las páginas de ayuda de Repvale, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO adicionales.

La innovación técnica destacable no está en la arquitectura, sino en el empaquetado y despliegue: el modelo se distribuye en formato MediaPipe `.task` con cuantización int4 y una lista de palabras reducida que conserva únicamente las palabras en inglés necesarias. La versión v4 ocupa 469 MB y reduce el consumo de memoria respecto a versiones anteriores. El modelo se ejecuta en el navegador del propio teléfono mediante MediaPipe LLM Inference, lo que elimina la dependencia de infraestructura en la nube.

## Capacidades

- Respuesta a preguntas sobre ejercicios y contenido de ayuda de la aplicación Repvale, a partir de sus propias guías.
- Sugerencia de botones de la aplicación (capacidad introducida en la versión v4).
- Redirección a un médico ante dolor, lesiones o malestar, como salvaguarda de seguridad.
- Ejecución local en el dispositivo mediante MediaPipe LLM Inference, sin conexión a servidores.
- Generación de texto conversacional en inglés (la model card no documenta otros idiomas).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente integrado en la app Repvale: el modelo responde dudas sobre ejercicios usando las guías propias de la aplicación, sin salir del teléfono ni enviar datos a la nube.
- Guía de uso de la interfaz: la versión v4 puede sugerir qué botón de la aplicación pulsar en cada momento, reduciendo la fricción para usuarios nuevos.
- Detección de riesgo y derivación médica: ante consultas sobre dolor, lesiones o malestar, el modelo responde derivando a un profesional sanitario, lo que ayuda a cumplir salvaguardas básicas en una app de fitness.
- Funcionamiento sin conexión: al ejecutarse en el navegador con MediaPipe, resulta adecuado para usuarios en gimnasios o entornos con conectividad limitada.
- Compatibilidad con versiones antiguas de la app: las versiones v2 y la inicial se conservan para que copias previas de la aplicación sigan funcionando.
- Privacidad por diseño: al no requerir backend, las consultas del usuario sobre su entrenamiento permanecen en el dispositivo, lo que simplifica el cumplimiento de normativa de datos.
- Prototipado de asistentes de dominio cerrado: sirve como referencia de cómo empaquetar un Gemma 3 1B ajustado en formato `.task` int4 para despliegue móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto v4 pesa 469 MB en int4 y la model card indica que reduce el uso de memoria respecto a versiones previas.
- GPU recomendadas: no aplica; el despliegue objetivo es en el propio teléfono mediante MediaPipe LLM Inference en el navegador.
- Cabe en GPU de consumo: no disponible; el modelo está pensado para ejecución móvil, no para GPU de escritorio.
- Opciones de despliegue: MediaPipe LLM Inference (formato `.task`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Repvale Coach (este modelo) | ~1.000 M | no disponible | MediaPipe `.task` int4 | Gemma Terms of Use | Asistente de fitness on-device para una app concreta |
| google/gemma-3-1b-it | ~1.000 M | no disponible en la informacion | safetensors, GGUF y otros | Gemma Terms of Use | Modelo base de propósito general ajustado con instrucciones |
| Gemma 3 270M | 270 M | no disponible en la informacion | safetensors y otros | Gemma Terms of Use | Modelo más pequeño de la familia, orientado a tareas ligeras on-device |

La comparación se limita a la familia Gemma porque no se dispone de datos de benchmarks ni de otros ajustes finos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que las respuestas pueden ser erróneas y que el modelo no constituye consejo médico.
- Dominio muy restringido: está entrenado sobre las guías y páginas de ayuda de Repvale, por lo que su utilidad fuera de ese contexto es limitada.
- Idiomas: la model card solo menciona la conservación de palabras en inglés en la lista de vocabulario de la v4; no se documentan capacidades multilingües.
- Riesgo de alucinación en recomendaciones de ejercicio o interpretación de síntomas, con implicaciones de seguridad para el usuario.
- Licencia Gemma Terms of Use: el uso comercial y la redistribución están sujetos a dichos términos y a la Gemma Prohibited Use Policy; el modelo ha sido modificado respecto al Gemma original.
- No se distribuyen pesos en safetensors ni GGUF, lo que limita la reutilización, la inspección y el despliegue fuera de MediaPipe.
- Sin datos publicados de benchmarks, contexto máximo ni evaluación de sesgos; no se recomienda su uso en producción sin una validación propia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/r9485/repvale-coach
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
