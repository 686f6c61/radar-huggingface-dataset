# Raiff1982/Codette-reasoning-model

## Resumen

Codette-reasoning-model es un ajuste fino (finetune) del modelo base Raiff1982/Codette, publicado por Jonathan Harrison (Raiff1982) el 25 de diciembre de 2026. Se presenta como un modelo orientado al razonamiento dentro de una arquitectura cognitiva más amplia denominada Codette, que combina inferencia de lenguaje con coordinación explícita de perspectivas, memoria consciente de la evidencia, adaptación metacognitiva de estrategias y gobernanza ética. El repositorio tiene un tamaño de 0,1 GB, lo que sugiere un checkpoint pequeño, aunque no se detalla el número de parámetros.

La propuesta central del autor es que la inteligencia debe permanecer abierta a la corrección y que la confianza y el consenso no sustituyen a la evidencia. Es relevante ahora porque documenta un intento de separar el artefacto del modelo (comportamiento de lenguaje) de un runtime externo que implementa memoria persistente, enrutado de perspectivas, Reasoning Forge y gobernanza, un patrón de diseño cada vez más común en sistemas agénticos.

Es importante señalar que el modelo, por sí solo, no incorpora esas capacidades de sistema: requiere el runtime correspondiente. El modelo está etiquetado únicamente en inglés y su licencia es "other", sin detalle de términos en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; ajuste fino de Raiff1982/Codette) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (términos no detallados) |
| Formato de pesos | no disponible (repo de 0,1 GB; compatibilidad con transformers, GGUF y PEFT mencionada genéricamente) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del checkpoint: no se especifica si es un transformer denso, MoE o híbrido, ni el número de parámetros o la longitud de contexto. El modelo se etiqueta como ajuste fino (`base_model_relation: finetune`) de Raiff1982/Codette y se entrenó con los datasets Raiff1982/codette_training y Raiff1982/codette-training-data, cuyo contenido y número de tokens no se detallan. No hay información sobre RLHF, DPO u otras técnicas de alineación.

La innovación destacada por el autor es de nivel de sistema, no de pesos: la arquitectura Codette documenta componentes como orquestación ejecutiva, Reasoning Forge (coordinación de múltiples perspectivas, crítica y síntesis), adaptadores de comportamiento (analítico, creativo, ético, técnico, metacognitivo), kernel de memoria y "cocoons", Nexus Signal Engine, medidas de estabilidad y convergencia, gobernanza ética AEGIS y evolución metacognitiva de estrategias. Asimismo define roles de razonamiento (Newton, DaVinci, Empathy, Philosophy, Quantum, metacognición, multi-perspectiva, arquitectura de sistemas, rastreador de restricciones y orquestador). Estos roles son funciones de ingeniería y no implican conciencia, emoción ni hardware cuántico. Todos estos componentes viven en el runtime externo y deben verificarse en el despliegue real.

## Capacidades

- Generación de texto en inglés y razonamiento de múltiples perspectivas cuando se acompaña del runtime Codette.
- Coordinación de perspectivas especializadas y síntesis crítica mediante el Reasoning Forge (a nivel de framework).
- Adaptación metacognitiva de estrategias y seguimiento de restricciones (a nivel de framework).
- Memoria persistente y recuperación de contexto mediante el kernel de memoria del runtime (a nivel de framework).
- Gobernanza ética y comprobaciones de política mediante AEGIS (a nivel de framework; la aplicación efectiva depende de la versión y la ruta de ejecución).
- Ejecución consciente de recursos: ajusta el esfuerzo de razonamiento según la computación disponible (a nivel de framework).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento extendido explícito: no disponible (la model card menciona etiquetas think únicamente de forma genérica en el material de referencia no detallado).

## Casos de uso

- Análisis de decisiones con contrapunto: el modelo puede generar análisis desde múltiples roles (matemático, ético, creativo) si se invoca el runtime con enrutado de perspectivas, lo que ayuda a exponer suposiciones y puntos ciegos.
- Asistencia a la investigación conceptual: combinando el rol de Filosofía y el de Arquitectura de sistemas, el modelo puede estructurar hipótesis, dependencias y supuestos en proyectos exploratorios en inglés.
- Revisión de requisitos y restricciones: el componente de rastreo de restricciones del runtime permite identificar violaciones de requisitos durante la generación, útil en flujos de diseño técnico.
- Prototipado de agentes con memoria: el kernel de memoria y los "cocoons" permiten mantener contexto entre interacciones en aplicaciones de larga duración, siempre que se despliegue el runtime completo.
- Evaluación de incertidumbre: el Nexus Signal Engine y las métricas de convergencia sirven para señalar desacuerdos internos y priorizar revisiones humanas en tareas de clasificación o redacción.
- Experimentación en IA ética: los mecanismos AEGIS de gobernanza ofrecen un punto de partida para investigar trazabilidad y cumplimiento de políticas en sistemas de IA asistida.
- Educación y divulgación: el modelo puede ejemplificar razonamiento multi-perspectiva en inglés con fines formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, lo que sugiere que el checkpoint cabe cómodamente en VRAM de GPU de consumo, aunque no se indica el número de parámetros ni la cuantización.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio, pero no confirmada por el autor.
- Opciones de despliegue: se mencionan genéricamente transformers, llama.cpp (para GGUF) y PEFT (para adaptadores), siempre que los archivos reales coincidan con el formato esperado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (razonamiento multi-perspectiva con arquitectura cognitiva) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo, descargado sin su runtime, no incorpora memoria persistente, Reasoning Forge, gobernanza AEGIS ni enrutado de perspectivas; son componentes del framework externo.
- Licencia "other": los términos no están detallados en la información disponible, por lo que debe revisarse antes de cualquier uso comercial.
- Idioma limitado al inglés.
- Riesgo de alucinación: no se aportan datos de evaluación; no hay evidencia que cuantifique su fiabilidad.
- No se dispone de número de parámetros, contexto ni cuantizaciones, lo que dificulta planificar el despliegue.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado recientemente (diciembre de 2026), por lo que su validación por la comunidad es escasa.
- Las métricas de convergencia del design no garantizan corrección: el propio autor señala que la confianza y el consenso no sustituyen a la evidencia.
- Debe verificarse en el despliegue real qué componentes del framework están inicializados y se invocan; no deben inferirse a partir de la autodescripción del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raiff1982/Codette-reasoning-model
- Modelo base: https://huggingface.co/Raiff1982/Codette
- Repositorio GitHub de Codette-Reasoning: https://github.com/Raiff1982/Codette-Reasoning
- Demo interactiva de perspectivas: https://huggingface.co/spaces/Raiff1982/Codette-Perspectives
- Artículo en Scientific Reports: https://doi.org/10.1038/s41598-026-64449-0
- DOI del modelo: https://doi.org/10.57967/hf/12796
- ORCID del autor: https://orcid.org/0009-0003-7005-8187
- Dataset de entrenamiento: https://huggingface.co/datasets/Raiff1982/codette_training
- Dataset de entrenamiento (alternativo): https://huggingface.co/datasets/Raiff1982/codette-training-data
