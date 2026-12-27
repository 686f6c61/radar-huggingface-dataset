# stealth-model/union-alpha

## Resumen

Union Alpha es el nombre con el que apareció el 16 de septiembre de 2026 un sistema presentado por Stealth Models y desvelado dos días después como Pareto 26.9, producto de Circuit & Chisel (también citado como Unbiased). No es un modelo de pesos abiertos al uso: se trata de un sistema alojado que coordinaba modelos ya existentes, como GPT-6 Astra, para resolver tareas concretas. Su rasgo diferencial era el rendimiento en tareas que exigen planificación a largo plazo, medido en el benchmark propietario StealthMark.

El sistema quedó fuera de servicio el 27 de noviembre de 2026, cuando Circuit & Chisel cerró Pareto y las claves de API dejaron de funcionar. Los pesos nunca se publicaron, de modo que el repositorio de Hugging Face funciona como ficha histórica y de documentación, no como punto de descarga: el tamaño del repo es de 0,0 GB y no contiene artefactos utilizables.

La relevancia actual es, por tanto, documental y comparativa. La ficha conserva las especificaciones declaradas (contexto de 262.144 tokens, entrada de texto e imagen, soporte de llamadas a herramientas y unos 26 tok/s en las pruebas del autor) y los resultados de StealthMark 1.10.3, útiles para entender cómo se evaluaba un sistema de orquestación de modelos frente a un modelo monolítico como GPT-6 Astra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. El autor lo describe como un sistema alojado que coordina modelos existentes (entre ellos GPT-6 Astra), no como un modelo único con arquitectura publicada. |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (no se distribuyeron pesos) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 (texto e imágenes del repositorio y de stealthmodels.com) |
| Formato de pesos | No disponible: los pesos nunca se publicaron |

## Arquitectura y entrenamiento

No hay información pública sobre arquitectura interna, datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO. La model card describe el sistema como una capa de orquestación que hacía trabajar juntos a modelos preexistentes; el ejemplo explícito que cita es GPT-6 Astra como uno de los modelos coordinados. Cualquier detalle sobre enrutado, agregación de respuestas o presupuesto de cómputo por consulta no está disponible.

La única innovación técnica documentada es de producto y de evaluación: el sistema se optimizaba para tareas con horizonte de planificación amplio, y la propia documentación señala que "destacaba cuando la tarea exigía planificar con antelación". En las pruebas del autor superó dos de los tres niveles de la prueba Foresight de StealthMark, sin alcanzar el nivel restante. No se describe decodificación especulativa, atención lineal ni ninguna otra técnica concreta.

## Capacidades

- Generación de texto en un pipeline de text-generation, con entrada de texto e imagen según la tabla de hechos de la model card.
- Llamadas a herramientas (tool calls): el campo "Tool calls" figura como "Yes" en las especificaciones publicadas.
- Planificación a largo plazo y razonamiento multi-paso: es la capacidad en la que el autor reporta mejores resultados (78,7 en Foresight).
- Tareas de percepción visual: la entrada admite imagen y la puntuación de "Visual Intelligence" es de 69,5 en StealthMark 1.10.3.
- Coordinación de otros modelos: el sistema podía delegar en modelos externos como GPT-6 Astra.
- Capacidades multilingües: no disponibles; el campo de idiomas del repositorio figura como no disponible.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Planificación de proyectos de varios pasos: el sistema obtenía su mejor puntuación (78,7) en la prueba Foresight, orientada a anticipar consecuencias de decisiones, por lo que encajaba en tareas de descomposición de objetivos y secuenciación de subtareas.
- Agentes que delegan en varios modelos: al coordinar modelos como GPT-6 Astra, podía usarse como capa intermedia que decidía qué modelo resolvería cada subtarea. Esta era la propuesta de valor declarada del sistema.
- Flujos con llamadas a herramientas: con soporte de tool calls y 262.144 tokens de contexto, era adecuado para pipelines que encadenan consultas a APIs y mantienen estado durante muchas interacciones.
- Análisis de documentos e imágenes combinados: la entrada mixta texto-imagen permitía tareas de revisión de material visual con instrucciones textuales largas.
- Evaluación comparativa de sistemas multi-modelo: sus resultados en StealthMark servían como referencia para medir si la orquestación de modelos supera a un modelo único en tareas de planificación. GPT-6 Astra por sí solo seguía obteniendo una puntuación superior.
- Integración en productos de desarrollo asistido: las etiquetas del repositorio incluyen "coding", aunque no se publican resultados específicos de código en la información disponible.

Ninguno de estos casos es hoy ejecutable con este sistema, ya que la API dejó de funcionar el 27 de noviembre de 2026.

## Benchmarks y rendimiento

Resultados publicados de StealthMark 1.10.3 para Union Alpha (Pareto 26.9):

| Métrica | Puntuación |
|---|---|
| Benchmark score | 61,5 |
| General Intelligence | 57,4 |
| Visual Intelligence | 69,5 |
| Foresight | 78,7 |
| Selfie | 76,5 |
| Beach | 71,5 |
| Raccoon | 68,7 |
| Ground Truth | 63,3 |
| Mona Lisa | 59,1 |
| Newton's Mirror | 52,0 |
| Latch | 36,5 |
| Last Hour | No probado |
| Stitchlight | No probado |

Velocidad declarada por el autor en sus pruebas: aproximadamente 26 tok/s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica además que GPT-6 Astra por sí solo obtiene una puntuación superior a Union Alpha en el mismo benchmark.

## Requisitos de hardware

- No aplica: el sistema era un servicio alojado de Circuit & Chisel y no se distribuyeron pesos, por lo que no hay requisitos de VRAM ni de GPU que documentar.
- Opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI): no disponibles, al no existir artefactos descargables.
- Latencia y throughput: el único dato disponible es la velocidad de aproximadamente 26 tok/s registrada por el autor en sus propias pruebas; no se publican cifras de latencia por solicitud.
- Estado del servicio: cesado el 27 de noviembre de 2026; las claves de API dejaron de ser operativas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en StealthMark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Union Alpha (Pareto 26.9) | Sistema que coordina modelos existentes | 262.144 tokens | 61,5 (benchmark score); 78,7 en Foresight | CC BY 4.0 para texto e imágenes del repo | Fuera de servicio desde el 27-11-2026; sin pesos |
| GPT-6 Astra | Modelo coordinado por Union Alpha | No disponible en la información | Superior a Union Alpha, según el autor | No disponible | Acceso mediante su propio proveedor; no consta como entrada pública del repo |
| Modelos alternativos gratuitos citados por el autor | No especificados | No disponible | Puntuaciones que la web del autor compara con Union Alpha; dos de ellos ejecutables en equipo propio | No disponible | Enlazados desde union-alpha.com |

La documentación del autor menciona alternativas gratuitas con dos modelos "que se ejecutan en tu propio PC", pero no identifica sus nombres ni sus especificaciones en la información disponible.

## Limitaciones y advertencias

- El modelo no está disponible: la API se apagó el 27 de noviembre de 2026 y los pesos nunca se publicaron. No puede desplegarse ni evaluarse hoy.
- No existen datos de arquitectura, entrenamiento, sesgos ni composición del dataset, lo que impide auditar su comportamiento o reproducir resultados.
- No hay información sobre idiomas soportados; el repositorio declara el campo de idiomas como no disponible.
- El benchmark de referencia es propietario (StealthMark 1.10.3) y lo publica el mismo autor del modelo, por lo que las comparaciones con modelos externos no son independientes.
- Dos pruebas de StealthMark (Last Hour y Stitchlight) no se ejecutaron, de modo que la cobertura de la evaluación está incompleta.
- La propia model card reconoce que un modelo único coordinado, GPT-6 Astra, puntúa por encima del sistema; no se publican cifras concretas de esa comparación en la información disponible.
- La licencia CC BY 4.0 se aplica al texto y las imágenes del repositorio, no a pesos de modelo, que no existen.
- Cualquier referencia a "Union Alpha" debe tratarse como una entrada histórica para consulta: no hay una ruta de producción viable.
- Riesgo de alucinación y sesgos: no evaluables por falta de información y de acceso al sistema.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/stealth-model/union-alpha
- Guía y presentación: https://union-alpha.com/
- Explicación del origen del sistema como Pareto 26.9: https://union-alpha.com/#pareto-rumour
- Alternativas sugeridas por el autor: https://union-alpha.com/#alternatives
- Resultados del sistema: https://stealthmodels.com/benchmarks/models/union-alpha
- Comparativa con GPT-6 Astra: https://stealthmodels.com/compare/gpt-6-astra-vs-union-alpha
- Sitio de Stealth Models: https://stealthmodels.com/
- StealthMark: https://stealthmark.ai/
- Página del sistema en StealthMark: https://stealthmark.ai/models/union-alpha
- Leaderboard de StealthMark (Space): https://huggingface.co/spaces/stealth-model/stealthmark
