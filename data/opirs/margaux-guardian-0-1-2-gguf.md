# opirs/Margaux-Guardian-0.1.2-GGUF

## Resumen

Margaux Guardian 0.1.2 es un modelo de lenguaje especializado en ciberseguridad desarrollado por OPIRS (operado por SILPION LIMITED) y construido sobre Google DeepMind Gemma 4 E2B. Resuelve tareas de clasificacion y analisis de seguridad: identificar debilidades CWE a partir de CVE o avisos, evaluar extractos de logs y trabajos programados en busca de amenazas, y responder consultas de seguridad en lenguaje natural.

La version publicada en este repositorio es la cuantizacion GGUF del modelo base `opirs/Margaux-Guardian-0.1.2`, pensada para ejecutarse en Ollama, llama.cpp y LM Studio. El modelo tiene 4.647.450.147 parametros (aproximadamente 4,6 mil millones) y es de solo texto. Su relevancia actual reside en que ofrece un asistente de seguridad local y ligero, con licencia Apache 2.0, que puede desplegarse en equipos de analistas sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (no se detalla mas) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, 3,4 GB), Q8_0 (8 bits, 5,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Google DeepMind Gemma 4 E2B, del que hereda la arquitectura base, aunque la model card no detalla capas, atencion ni configuracion interna. Los parametros totales registrados en el Hub son 4.647.450.147. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Como innovacion operativa, el repositorio incluye un archivo llamado `system` que Ollama carga junto al modelo: contiene los nombres de MITRE para las 200 debilidades CWE que estuvieron detras del 97% de las vulnerabilidades con debilidad asignada en 2026. Segun la model card, con ese archivo el modelo Q4_K_M acerto el nombre de 102 de 113 debilidades comunes (90%), frente a 76 sin el (67%). Otros motores pueden usar el mismo archivo como system prompt. El modelo soporta modo de razonamiento paso a paso mediante etiquetas think, desactivable con `--think=false` en Ollama.

## Capacidades

- Generacion de texto y analisis de seguridad en lenguaje natural.
- Identificacion de debilidades CWE a partir de CVE o avisos de seguridad.
- Evaluacion de extractos de logs y trabajos programados para detectar amenazas o compromisos, con veredictos THREAT, SUSPICIOUS o CLEAN.
- Razonamiento paso a paso opcional mediante etiquetas think.
- Capacidad conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No dispone de vision, audio ni otras modalidades: es un modelo de solo texto.
- No se indica soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Triaje de CVE: pegar un CVE o un aviso de seguridad y pedir que identifique la debilidad CWE asociada y que pasos comprobar primero. El modelo esta afinado para este flujo y el archivo `system` mejora la precision de nombres CWE (90% en el Q4_K_M).
- Analisis de logs: introducir un extracto de log y solicitar un veredicto THREAT, SUSPICIOUS o CLEAN; util en triaje de primera linea de un SOC, siempre con revision humana.
- Revision de trabajos programados (cron, tareas planificadas): pegar la definicion del job y preguntar si muestra indicios de compromiso o comportamiento anomalo.
- Consultas de seguridad en lenguaje natural: un analista junior puede preguntar por conceptos, controles o remediaciones sin salir del entorno local.
- Asistente local para equipos con requisitos de confidencialidad: al ejecutarse con Ollama o llama.cpp sobre GGUF, los datos de incidentes no salen de la maquina del analista.
- Enriquecimiento de alertas en pipelines internos: usar el modelo como paso de clasificacion de avisos antes de escalarlos a un analista humano, aprovechando que cabe en hardware de consumo en cuantizacion Q4_K_M.
- Formacion y documentacion: generar explicaciones de debilidades CWE para guias internas de seguridad, verificando siempre los nombres en cwe.mitre.org.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion presente en la model card es la tasa de acierto en nombres CWE: 102 de 113 debilidades comunes (90%) con el archivo `system` en Q4_K_M, frente a 76 de 113 (67%) sin el.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB para Q4_K_M y 5,0 GB para Q8_0, mas el overhead de contexto y del runtime.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 6-8 GB de VRAM o mas deberia poder ejecutar ambas cuantizaciones.
- Cabe en GPU consumer: si, en tarjetas con al menos 6 GB para Q4_K_M y 8 GB para Q8_0 (estimacion basada en el tamano de los archivos).
- Opciones de despliegue: Ollama (`ollama run hf.co/opirs/Margaux-Guardian-0.1.2-GGUF:Q4_K_M --think=false`), llama.cpp (`llama-server -hf opirs/Margaux-Guardian-0.1.2-GGUF:Q4_K_M --jinja`) y LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo deriva de Gemma 4 E2B (Google DeepMind) y comparte su tamano aproximado de 4,6 mil millones de parametros, pero no hay cifras publicadas para comparar rendimiento, contexto o licencia frente a alternativas de seguridad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Margaux Guardian 0.1.2 (GGUF) | 4.647.450.147 | no disponible | Apache 2.0 | Hugging Face, Ollama, llama.cpp, LM Studio |
| Gemma 4 E2B | no disponible | no disponible | no disponible | no disponible |
| Alternativas de seguridad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: la model card advierte de que, para un CWE que no este en la lista de 200 debilidades, debe verificarse el nombre en cwe.mitre.org antes de confiar en el.
- El modelo lee lo que se le entrega y no vigila un sistema por si mismo; su juicio debe ser revisado por una persona antes de actuar.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; la model card esta en ingles y no documenta comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- En produccion, la cuantizacion Q4_K_M pierde precision frente al modelo completo; la model card indica que Q8_0 es la mas cercana al modelo original.
- El modelo es de solo texto: no procesa imagenes, audio ni otras modalidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/opirs/Margaux-Guardian-0.1.2-GGUF
- Modelo base: https://huggingface.co/opirs/Margaux-Guardian-0.1.2
- Sitio del autor: https://opirs.org
- Rankings y resultados: https://opirs.org/rankings.html
- Mitre CWE: https://cwe.mitre.org
