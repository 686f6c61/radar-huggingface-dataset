# XingYing-stack/FocalRL-4B

## Resumen

FocalRL-4B es un agente de investigación profunda (deep research) construido sobre el modelo base Qwen3.5-4B y entrenado con la metodología FocalRL, desarrollada por Microsoft. El modelo resuelve el problema de la asignación de crédito en trayectorias largas de agentes: en lugar de recompensar únicamente el resultado final de una búsqueda web de muchos pasos, FocalRL combina recompensas de resultado de trayectoria completa con recompensas de reparación local de acciones, puntuadas mediante rúbricas específicas de tarea.

El checkpoint se distribuye en formato Hugging Face Transformers con pesos safetensors y 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones). Está pensado para usarse como modelo de política junto al agente Deep Research del repositorio oficial de FocalRL, que emplea búsqueda web y descarga de páginas con resumen mediante navegador para recopilar evidencia.

Su relevancia actual radica en que demuestra que un modelo de 4B puede competir y superar a otros agentes de búsqueda de su categoría en benchmarks de deep research (BrowseComp, BrowseComp-ZH, xbench y GAIA-text), con licencia Apache-2.0 y compatibilidad con endpoints. El modelo se publicó en octubre de 2026 y se actualizó en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajustada mediante RL con FocalRL |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | no disponible (el benchmark BrowseComp-ZH sugiere capacidad en chino, pero no se declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,66 mil millones de parámetros, y se entrena con FocalRL, un algoritmo de aprendizaje por refuerzo para agentes de horizonte largo. La innovación central es la asignación de crédito focal: se recogen trayectorias completas, se identifican errores consecuentes en los intentos fallidos y se ramifica desde los estados previos al error. Las continuaciones cortas (como máximo cinco turnos del asistente) se puntúan contra rúbricas de reparación específicas de la tarea, con recompensa 0 si se repite el error identificado, 0,5 si se evita y 1 si se evita y además se aplica la corrección especificada.

La política se optimiza de forma conjunta con recompensas de resultado de trayectoria completa y recompensas de reparación local. El agente utiliza búsqueda web y descarga de páginas para reunir evidencia, con resumen mediante navegador del contenido descargado. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Investigación profunda en web: planificación y ejecución de trayectorias largas de búsqueda, navegación y recopilación de evidencia.
- Uso de herramientas de búsqueda web y descarga de páginas (page fetching) como parte del bucle del agente.
- Razonamiento multi-paso con corrección local de errores: el entrenamiento con FocalRL refuerza la evitación y reparación de errores consecuentes en pasos intermedios.
- Resumen de contenido descargado mediante navegador (browser summarization) para condensar evidencia.
- Capacidad multimodal de entrada: los tags incluyen image-text-to-text, lo que indica soporte de entrada imagen y texto.
- Multilingüismo parcial: evaluado en BrowseComp-ZH (chino) además de benchmarks en inglés, aunque no se declara una lista formal de idiomas.
- Integración como modelo de política en el agente Deep Research de FocalRL; no se documenta soporte genérico de function calling fuera de ese entorno.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Investigación de mercado automatizada: el modelo puede lanzar búsquedas encadenadas, descargar fuentes y sintetizar evidencia sobre competidores o tendencias, aprovechando su entrenamiento específico en trayectorias largas de búsqueda web.
- Verificación de hechos y fact-checking: dado un enunciado, el agente busca fuentes, contrasta y produce una conclusión con evidencia; su entrenamiento en reparación de errores reduce la probabilidad de persistir en una línea de búsqueda equivocada.
- Asistencia a analistas e investigadores: generación de informes con referencias a partir de preguntas abiertas, usando el pipeline Deep Research con búsqueda, navegación y resumen.
- Monitorización competitiva y vigilancia tecnológica: ejecuciones programadas que rastrean páginas y resumen cambios, integradas en el agente FocalRL.
- Evaluación de agentes y reproducción de benchmarks: sirve como política de referencia para reproducir resultados en BrowseComp, xbench y GAIA-text en entornos de investigación.
- Búsqueda empresarial sobre fuentes públicas: despliegue interno como agente de consulta que combina búsqueda web con resumen de páginas para equipos de soporte a decisiones.
- Docencia y experimentación en RL para agentes: al ser Apache-2.0 y de 4B, permite estudiar asignación de crédito y reparación local en hardware moderado.

## Benchmarks y rendimiento

Resultados de precisión (%) en cinco benchmarks de Deep Research, comparados con agentes de búsqueda de 4B:

| Modelo | Parametros | BrowseComp | BrowseComp-ZH | xbench-2505 | xbench-2510 | GAIA-text |
|---|---:|---:|---:|---:|---:|---:|
| DR-Venus | 4B | 29,1 | 37,7 | 74,7 | 40,7 | 64,4 |
| AgentCPM-Explore | 4B | 24,1 | 29,1 | 70,0 | 34,0 | 63,9 |
| ABSeeker | 4B | 37,3 | 39,1 | 77,0 | 46,0 | 81,6 |
| FocalRL-4B | 4B | 41,3 | 46,1 | 78,0 | 48,0 | 82,5 |

En la comparación por escala de parámetros, la model card indica FocalRL-4B con 41,3% y FocalRL-9B con 57,9% en el conjunto completo de BrowseComp (1.266 tareas). La figura de comparación con línea base y GRPO se refiere a Qwen3.5-9B en Deep Research y a Qwen3.5-4B en SWE-bench Verified, con BrowseComp limitado a las primeras 200 tareas; no se proporcionan los valores numéricos de esa figura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 4,66B, en FP16 se requieren aproximadamente 9,3 GB solo para pesos (el repo ocupa 9,3 GB), más memoria para KV cache y el bucle del agente.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPU de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) en FP16, y en GPUs profesionales tipo A100 o H100 para mayor throughput; no hay datos oficiales de latencia.
- Cabe en GPU de consumo: probable en FP16 en tarjetas de 24 GB; en cuantizaciones de 8 o 4 bits cabría en GPUs de 12-16 GB, aunque el repo no publica versiones cuantizadas.
- Opciones de despliegue: Transformers (formato nativo), endpoints compatibles; el uso previsto es como política del agente FocalRL. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BrowseComp | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| FocalRL-4B | 4B | no disponible | 41,3 | Apache-2.0 | Hugging Face (XingYing-stack) |
| ABSeeker | 4B | no disponible | 37,3 | no disponible | no disponible en la información |
| DR-Venus | 4B | no disponible | 29,1 | no disponible | no disponible en la información |
| AgentCPM-Explore | 4B | no disponible | 24,1 | no disponible | no disponible en la información |

FocalRL-4B lidera la categoría de 4B en los cinco benchmarks reportados por el autor. No se dispone de datos de contexto ni de licencia de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-4B y entrenarse sobre datos web, puede heredar sesgos del corpus y de las fuentes consultadas.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el pipeline de Deep Research mitiga parcialmente mediante recuperación de evidencia, pero no lo elimina.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara; la cobertura idiomática no está formalizada, aunque se evalúa en chino e inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de las fuentes web consultadas por el agente.
- Uso previsto acotado: está diseñado como política del agente FocalRL; su rendimiento fuera de ese entorno (por ejemplo, como chatbot genérico o con function calling arbitrario) no está validado.
- Dependencia de infraestructura externa: requiere servicios de búsqueda web y descarga de páginas; la calidad y disponibilidad de estos afectan directamente a los resultados.
- Madurez: 19 descargas y 0 likes en el momento de la consulta; ecosistema pequeño y poca validación comunitaria independiente.
- Fecha de creación futura respecto a la información habitual de referencia; verificar la vigencia de los enlaces y del repositorio antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XingYing-stack/FocalRL-4B
- Model card completa: https://huggingface.co/XingYing-stack/FocalRL-4B/blob/main/MODEL_CARD.md
- Repositorio FocalRL (Microsoft): https://github.com/microsoft/FocalRL
- Configuración de Deep Research: https://github.com/microsoft/FocalRL/blob/main/docs/deep_research.md
- Guía de entrenamiento: https://github.com/microsoft/FocalRL/blob/main/docs/training.md
- Implementación del agente: https://github.com/microsoft/FocalRL/blob/main/adaptive_branching/src/deep_research/agent.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
