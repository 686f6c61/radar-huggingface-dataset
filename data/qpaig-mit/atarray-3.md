# qpaig-mit/AtArray-3

## Resumen

AtArray-3 es un adaptador LoRA de tipo *attention-only* desarrollado por MIT QPAIG, especializado en computacion cuantica con atomos neutros y fisica atomica, molecular y optica (AMO). Se construye sobre el modelo base thinkingmachines/Inkling-2-Mini, un MoE multimodal de 26,4B parametros, y anade 70,0M parametros entrenables con rango r = 128, lo que da un adaptador de 268 MB en formato safetensors gestionado con la libreria PEFT.

Su relevancia radica en que combina tres capacidades poco habituales en un adaptador ligero: sintesis verificable de pulsos Rydberg para compuertas CZ (80% en test ciego), interpretacion de graficas experimentales de laboratorio (81% en vision) y retencion sin regresion de capacidades generales (100% en el conjunto de retencion). El modelo esta pensado para flujos de investigacion asistida por IA que combinan busqueda bibliografica, ejecucion de codigo Python y razonamiento fisico con hasta 262K tokens de contexto en su despliegue.

La licencia Apache-2.0 y el formato de adaptador PEFT facilitan su integracion sobre el modelo base sin redistribuir pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA attention-only (r = 128) sobre MoE multimodal Inkling-2-Mini |
| Parametros totales | 70,0M entrenables en el adaptador (modelo base: 26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262K (segun despliegue en mit.nonlocally.org) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

AtArray-3 no es un modelo completo, sino un adaptador LoRA de atencion (r = 128, 70,0M parametros entrenables, 268 MB) aplicado sobre thinkingmachines/Inkling-2-Mini, un modelo MoE multimodal de 26,4B parametros. El adaptador hereda del modelo base la arquitectura transformer con mezcla de expertos y las capacidades de vision y texto.

El entrenamiento combino trazas de razonamiento generadas por el propio modelo base (*on-policy*) con refuerzo anclado por KL, segun describe la model card. El autor senala que se entreno exclusivamente con trazas de pensamiento del base para evitar la regresion en derivaciones cerradas que sufrio la version anterior (AtArray-2). La seleccion de checkpoint se realizo unicamente sobre particiones de desarrollo antes de una unica evaluacion ciega sobre los conjuntos de test. La model card menciona el uso de GRPO como tecnica de optimizacion por refuerzo, segun las etiquetas del repositorio.

## Capacidades

- Generacion de texto y razonamiento cientifico especializado en fisica AMO y atomos neutros.
- Sintesis de pulsos Rydberg para compuertas CZ con verificacion automatica (16/20 en test ciego).
- Derivaciones teoricas de fisica atomica sin acceso a herramientas ni formularios.
- Vision multimodal para interpretar graficas experimentales de laboratorio: histogramas de fluorescencia, bloqueo C6 de Rydberg, umbrales de QEC, oscilaciones de Rabi y layouts DPQA.
- Uso de herramientas (*tool calling*) con ejecucion de Python y busqueda bibliografica sobre un corpus arXiv de 4.889 articulos.
- Sintesis de investigacion combinando literatura y codigo, con cero citas arXiv fabricadas en las pruebas declaradas.
- Razonamiento multi-paso con etiquetas think heredadas del modelo base.
- Capacidades generales de fisica, codigo y matematicas conservadas tras el ajuste (100% en retencion).

## Casos de uso

- Diseno de pulsos Rydberg para compuertas CZ: el modelo genera secuencias de control verificables que se pueden simular y validar automaticamente, con una tasa de exito del 80% en el conjunto de estres ciego. Es adecuado porque el adaptador fue entrenado especificamente con recompensas verificables sobre este problema.
- Analisis de graficas experimentales en laboratorio: un investigador sube una captura de un histograma de fluorescencia o una curva de oscilacion de Rabi y el modelo extrae parametros y diagnosticos. La tasa de acierto varia por tipo de grafica (100% en histogramas de fluorescencia, 60% en layouts DPQA).
- Asistente de derivacion teorica en fisica atomica: el modelo resuelve derivaciones cerradas sin herramientas con un 80-90% de precision en conjuntos GPQA-Hard adaptados a AMO, util como apoyo en docencia o revision de calculos.
- Revision bibliografica asistida: combinando el corpus arXiv de 4.889 articulos con ejecucion de Python, el modelo sintetiza respuestas fundamentadas en literatura sin fabricar citas, lo que reduce el riesgo de referencias inventadas en informes.
- Prototipado de pipelines de control cuantico: integrado via PEFT sobre Inkling-2-Mini, el adaptador puede servir como componente de generacion de codigo en flujos de optimizacion de pulsos con validacion en bucle.
- Evaluacion de umbrales de correccion de errores cuanticos: el modelo interpreta graficas de umbrales QEC (80% de acierto declarado) y puede generar resumenes tecnicos para equipos de ingenieria.
- Generacion de codigo Python para analisis de datos de laboratorio: la retencion del 100% en tareas de codigo indica que el adaptador no degrada la capacidad de programacion del modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Capacidad (benchmark, test ciego) | Base (Inkling-2-Mini) | AtArray-2 | AtArray-3 | Ganancia |
|---|---:|---:|---:|---|
| Diseno inverso de pulsos Rydberg (Hard-StressTest-40, 20) | 0,0% | 50,0% | 80,0% | +80 pp vs base, +30 pp vs v2 |
| Derivaciones AMO cerradas (GPQA-Hard-v2, 20) | 85,0% | 40,0% | 80,0% | +40 pp vs v2 (paridad con base) |
| Canario AMO sin solapamiento (GPQA-Hard-v3, 20) | 100,0% | 15,0% | 90,0% | +75 pp vs v2 (paridad con base) |
| Retencion general: fisica, codigo y matematicas (Retention-60, 30) | 96,7% | 96,7% | 100,0% | +3,3 pp |
| Vision de graficas de laboratorio (Vision-100, 100) | 55,0% | 86,0% | 81,0% | +26 pp vs base, +15 pp vs v2 en DPQA |
| Sintesis literatura + Python (TwinBench-12, 6) | 100,0% | 100,0% | 100,0% | sin cambio |

Desglose de vision declarado en la model card: 100% en histogramas de fluorescencia, 95% en bloqueo C6 de Rydberg, 80% en umbrales QEC, 70% en oscilaciones de Rabi y 60% en layouts DPQA. El autor indica que los informes completos, intervalos de confianza y valores p de McNemar estan en eval_reports/locked_test_master_report.json del repositorio.

## Requisitos de hardware

- El adaptador LoRA ocupa 268 MB (repositorio de 0,6 GB); la VRAM real depende del modelo base Inkling-2-Mini de 26,4B parametros.
- Para inferencia en precision completa del base se necesitarian aproximadamente 53 GB en bf16 o 27 GB en int8, sin contar la cache KV para contextos largos.
- GPU recomendadas para el modelo base: A100 80GB o H100 para contexto largo; en consumer GPU solo cabria con cuantizacion agresiva del base (no se documentan cuantizaciones oficiales de este adaptador).
- Opciones de despliegue: PEFT con la libreria transformers para cargar el adaptador sobre el base; el despliegue publico usa un servicio propio en mit.nonlocally.org con hasta 262K de contexto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona que la sintesis con herramientas es 2,2 veces mas rapida que en AtArray-2, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AtArray-3 | LoRA de 70,0M sobre base de 26,4B | hasta 262K | Apache-2.0 | Especializado en atomos neutros y AMO; vision y tool calling |
| AtArray-2 | LoRA sobre el mismo base | no disponible | Apache-2.0 | Version anterior; menor rendimiento en pulsos Rydberg y regresion en derivaciones |
| Inkling-2-Mini (base) | 26,4B MoE multimodal | no disponible | no disponible | Modelo generalista; 0% en sintesis de pulsos Rydberg y 55% en vision de graficas |
| Modelos cientificos generalistas (p. ej. familia Qwen o Llama) | no disponible | no disponible | variable | No disponibles datos comparativos especificos para AMO en la informacion proporcionada |

## Limitaciones y advertencias

- Todos los benchmarks estan declarados por el autor con verified: false; no hay evaluacion independiente publicada.
- El modelo solo declara soporte de ingles; no se garantiza calidad en otros idiomas.
- El adaptador depende estrictamente del modelo base thinkingmachines/Inkling-2-Mini en la revision b85c3cfa615fc413cc9af3379f491b963f3b586a; cambios de base pueden romper la compatibilidad.
- Riesgo de alucinacion en citas y derivaciones fuera del dominio AMO; la model card solo reporta cero citas fabricadas en su propio conjunto TwinBench-12.
- El rendimiento en vision varia mucho por tipo de grafica (60% en layouts DPQA frente a 100% en histogramas de fluorescencia).
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia habituales (vLLM, llama.cpp, Ollama), lo que limita el despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema y la validacion comunitaria son minimos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qpaig-mit/AtArray-3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version anterior: https://huggingface.co/qpaig-mit/AtArray-2
- Coleccion Atom Array Models: https://huggingface.co/collections/qpaig-mit/atom-array-models
- Demo en vivo: https://mit.nonlocally.org
- Corpus arXiv de 4.889 articulos: https://huggingface.co/datasets/qpaig-mit/atarray-neutral-atom-arxiv-bm25
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
