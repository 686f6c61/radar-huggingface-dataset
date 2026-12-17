# Zijolpa/nanbeige4.3-3b

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por Nanbeige, construido sobre Nanbeige4.2-3B mediante destilación on-policy desde el modelo mayor Nanbeige4.3-33B. Emplea una arquitectura Looped Transformer con solo 3B de parámetros no de embedding y está orientado a tareas de programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento. El repositorio Zijolpa/nanbeige4.3-3b es una réplica o redistribución del modelo oficial Nanbeige/Nanbeige4.3-3B bajo licencia Apache 2.0.

Su relevancia radica en que, según la model card, supera a todas las líneas base de 4B o menos en 41 benchmarks y toma la delantera general frente a modelos de 9B y 15B, manteniendo un tamaño reducido apto para despliegue local. Incluye un modo Non-Thinking para interacción de baja latencia que, según el autor, sigue superando a líneas base de 4B o menos con pensamiento activado en 19 benchmarks profesionales y de investigación. Soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (derivada de Nanbeige4.2-3B) |
| Parametros totales | 3B (parámetros no de embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio con tamaño 0.0 GB; librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Looped Transformer, es decir, un transformer con capas reutilizadas en bucle, con 3B de parámetros no de embedding. Parte de Nanbeige4.2-3B como modelo base y se entrena en dos fases principales: primero un ajuste supervisado (SFT) y después una fase de destilación on-policy (OPD) intercalada antes del refuerzo por aprendizaje (RL).

La destilación on-policy transfiere capacidades agénticas de largo horizonte desde Nanbeige4.3-33B al estudiante de 3B mediante dos componentes: curaduría de datos sensible a capacidades (mezcla de formatos de pensamiento y no pensamiento, sobremuestreo de recuperación de errores y turnos estructurales críticos, con filtrado por juez) y un objetivo OPD ponderado por recompensa que combina ventajas de reverse-KL a nivel de token desde el profesor congelado con pesos de respuesta normalizados por lote obtenidos de juicio por pares. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Programación y tareas de codificación (evaluado en benchmarks como DeepSWE).
- Uso de herramientas (tool calling) y comportamiento agéntico de múltiples pasos.
- Tareas de largo horizonte como Terminal-Bench 4.1 y OfficeQA-Pro v2.
- Trabajo de oficina profesional y tareas de investigación profunda.
- Modo de pensamiento activable/desactivable mediante `enable_thinking=False` para interacción de baja latencia (etiquetas think).
- Generalización entre distintos arneses de agentes (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Atención al cliente automatizada en inglés y chino: el modelo puede gestionar conversaciones multi-turno con razonamiento y modo no pensante para respuestas rápidas en entornos locales.
- Generación de código en producción: su rendimiento en benchmarks de codificación y su soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, revisión y generación de parches.
- Agentes autónomos de terminal y automatización de sistemas: su desempeño en Terminal-Bench 4.1 lo hace adecuado para ejecutar tareas multi-paso con herramientas en entornos de línea de comandos.
- Investigación profunda y síntesis documental: el modelo puede encadenar búsquedas, lectura y resumen en tareas de research de largo horizonte evaluadas en OfficeQA-Pro v2.
- Asistentes de oficina profesional: redacción de informes, extracción de datos y flujos administrativos con razonamiento estructurado en modo pensamiento.
- Despliegue local en estaciones de trabajo: con solo 3B de parámetros no de embedding, es viable en GPU de consumo para prototipado y aplicaciones de baja latencia con el modo Non-Thinking.
- Integración en arneses de agentes existentes: su generalización entre CodeBuddy Code, DeepSeek Harness y Claude Code facilita el plug-and-play en distintos entornos.

## Benchmarks y rendimiento

La model card menciona resultados agregados, pero no incluye tablas numéricas en la información proporcionada. Los datos cualitativos disponibles son:

| Afirmación | Detalle |
|---|---|
| Comparativa global | Supera a todas las líneas base de 4B o menos en 41 benchmarks y lidera frente a modelos de 9B y 15B |
| Tareas agénticas duras | Mejoras en DeepSWE, Terminal-Bench 4.1 y OfficeQA-Pro v2 frente a líneas base comparables |
| Generalización entre arneses | Primer puesto en todas las combinaciones benchmark–arnés evaluadas (CodeBuddy Code, DeepSeek Harness, Claude Code) |
| Modo Non-Thinking | Supera en promedio a líneas base de 4B o menos con pensamiento activado en 19 benchmarks profesionales y de investigación |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 3B de parámetros no de embedding, una estimación habitual en FP16 rondaría los 6-7 GB, pero no se confirma en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño reducido sugiere viabilidad en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: la librería indicada es transformers con custom_code; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona un modo Non-Thinking para baja latencia sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B | 3B (no embedding) | No disponible | Lidera frente a 9B-15B según el autor | Apache 2.0 | Hugging Face |
| Nanbeige4.2-3B | 3B | No disponible | Modelo base del que deriva | No disponible | Hugging Face |
| Nanbeige4.3-33B | 33B | No disponible | Modelo profesor en la destilación | No disponible | Hugging Face |

No se dispone de datos numéricos de modelos comparables de 4B o menos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente; como todo LLM, es susceptible de generar contenido incorrecto.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; la longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia.
- Caveats para producción: el repositorio Zijolpa/nanbeige4.3-3b tiene tamaño 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar subidos o ser una réplica incompleta; se recomienda verificar el repositorio oficial Nanbeige/Nanbeige4.3-3B. El modelo requiere custom_code en transformers, lo que puede complicar la integración con frameworks estándar.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/Zijolpa/nanbeige4.3-3b
- Modelo oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe técnico: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
