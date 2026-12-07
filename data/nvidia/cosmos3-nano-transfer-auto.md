# nvidia/Cosmos3-Nano-Transfer-Auto

## Resumen

Cosmos3-Nano-Transfer-Auto es un modelo de generacion de video y LiDAR sinteticos desarrollado por NVIDIA dentro de su familia Cosmos3, orientada a Physical AI (percepcion y conduccion autonoma). Se trata de un checkpoint post-entrenado a partir del modelo base Cosmos3-Nano, especializado en generar de forma sincronizada hasta 11 vistas de camara (incluyendo camaras estandar y fisheye) junto con observaciones LiDAR de 128 haces, condicionado por un prompt de texto, controles World Scenario Map (WSM) por vista y controles LiDAR alineados.

El modelo resuelve el problema de la generacion de datos sinteticos a escala para entrenamiento y evaluacion de sistemas de conduccion autonoma: permite regenerar un mismo escenario de conduccion con variaciones controladas de apariencia (meteorologia, iluminacion, hora del dia) manteniendo la estructura de la escena (senales, semaforos, marcas viales, cuboides de objetos). Emplea una arquitectura de tipo Mixture-of-Transformers (MoT) con generacion bidireccional en el tiempo, lo que lo hace adecuado para generacion por lotes y como punto de partida para la destilacion causal hacia Cosmos3-Nano-Sim-Auto, que anade simulacion en bucle cerrado.

Con aproximadamente 15.160 millones de parametros en pesos safetensors (16B segun la model card) y un repositorio de 34,5 GB, el modelo esta publicado bajo licencia OpenMDW1.1 y NVIDIA lo declara listo para uso comercial y no comercial. Su relevancia actual radica en que cubre una modalidad poco comun en modelos abiertos: generacion conjunta y sincronizada de multiples sensores para automocion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT) |
| Parametros totales | 15.157.324.096 (aprox. 16B segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada de texto es un prompt de escena; la model card no detalla idiomas) |
| Licencia | OpenMDW1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (libreria cosmos / diffusers) |

## Arquitectura y entrenamiento

El modelo se basa en un Transformer con arquitectura Mixture-of-Transformers (MoT), derivado de Cosmos3-Nano mediante post-entrenamiento sobre datos de conduccion multi-sensor, incluyendo LiDAR. El proceso de generacion denoisa conjuntamente la secuencia completa de multiples vistas con contexto temporal bidireccional, condicionado por el prompt de texto, los controles de camara WSM y, cuando se solicita salida LiDAR, los controles LiDAR alineados. La generacion bidireccional esta pensada para produccion de datos sinteticos por lotes; el mismo checkpoint sirve como fuente para destilar una variante causal (Cosmos3-Nano-Sim-Auto) orientada a simulacion en bucle cerrado.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se especifica que el modelo fue desarrollado con el Cosmos Framework y que soporta configuraciones de camara de 1 a 11 vistas (conjunto Hyperion 8.1: frontal gran angular de 120 grados, frontal tele de 30 grados, cruzadas izquierda/derecha de 120 grados, traseras izquierda/derecha de 70 grados, trasera tele de 30 grados y fisheye frontal/izquierda/derecha/trasera de 200 grados) junto con LiDAR rotacional de 128 haces. La adaptacion a otras configuraciones de sensores requiere post-entrenamiento adicional.

## Capacidades

- Generacion de video multi-vista sincronizado: hasta 11 vistas de camara simultaneas y coherentes entre si.
- Generacion de observaciones LiDAR: mapas de rango con canales de rango, intensidad y validez, alineados con las vistas de camara.
- Condicionamiento por texto: control de atributos de apariencia como meteorologia, iluminacion y hora del dia.
- Condicionamiento estructural mediante World Scenario Map (WSM): senales de trafico, semaforos, marcas viales y cuboides de objetos por vista.
- Condicionamiento inicial opcional: imagen RGB inicial por camara y barrido LiDAR medido inicial.
- Regeneracion controlada de escenarios: mismo escenario con variaciones de apariencia a escala.
- Generacion bidireccional en el tiempo, adecuada para sintesis por lotes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni comprension de audio.

## Casos de uso

- Generacion de datos sinteticos para percepcion autonoma: producir lotes de secuencias multi-camara y LiDAR etiquetadas de forma consistente para entrenar detectores, segmentadores y modelos de prediccion, aprovechando la sincronizacion entre sensores.
- Aumento de datos con variaciones controladas: regenerar un escenario capturado en condiciones diurnas con lluvia, niebla o luz nocturna manteniendo la geometria de la escena mediante los controles WSM.
- Evaluacion de robustez de modelos de conduccion: crear conjuntos de prueba con condiciones adversas o poco frecuentes (hora dorada, lluvia intensa, deslumbramiento) para medir la degradacion de sistemas de percepcion.
- Simulacion de escenarios de trafico concretos: definir senales, semaforos y trayectorias de objetos en el WSM y generar las vistas de camara correspondientes para validar reglas de comportamiento.
- Prototipado de pipelines multi-sensor: generar pares video-LiDAR alineados para desarrollar y depurar algoritmos de fusion de sensores sin necesidad de campanas de captura reales.
- Generacion de contenido para validacion de sistemas ADAS en laboratorio: producir clips con configuraciones de camara especificas (por ejemplo, fisheye de 200 grados) para probar modulos de vision con geometria no estandar.
- Base para simulacion en bucle cerrado: servir como checkpoint fuente para la destilacion causal hacia Cosmos3-Nano-Sim-Auto, habilitando simulacion interactiva con las mismas modalidades de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo de aproximadamente 15.160 millones de parametros en precision de 16 bits requiere del orden de 30 GB solo para los pesos, mas memoria para activaciones y el decodificador de video; en cuantizacion de 8 bits el peso se reduce a unos 15 GB, pero el modelo no documenta cuantizaciones soportadas.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo no cabe en GPUs de consumo de 24 GB en 16 bits; requiere GPUs de centro de datos (A100, H100, H200) o configuraciones multi-GPU.
- Cabe en consumer GPU: no en 16 bits; en cuantizaciones agresivas no documentadas, posiblemente en GPUs de 32 GB o mas, sin garantia del autor.
- Opciones de despliegue: el modelo usa la libreria `cosmos` y se integra con el Cosmos Framework; la model card enlaza una skill de inferencia especifica. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son frameworks orientados a LLM, no a generacion de video multi-sensor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Transfer-Auto | aprox. 16B | no disponible | Video multi-vista + LiDAR | OpenMDW1.1 | Hugging Face (nvidia) |
| Cosmos3-Nano | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (nvidia) |
| Cosmos3-Nano-Sim-Auto | no disponible en la informacion | no disponible | Video multi-vista + LiDAR (causal, bucle cerrado) | no disponible en la informacion | Hugging Face (nvidia) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con datos de conduccion, puede reproducir sesgos geograficos, climaticos y de composicion de escena presentes en dichos datos.
- Riesgo de alucinacion: como modelo generativo, puede producir elementos de escena plausibles pero inexistentes (vehiculos, senales o geometria incoherente), lo que exige validacion antes de usar los datos sinteticos como ground truth.
- Limitaciones de configuracion de sensores: solo soporta los rigs documentados (1 a 11 vistas del conjunto Hyperion 8.1 y LiDAR de 128 haces); otras configuraciones requieren post-entrenamiento.
- Limitaciones de idioma: la model card no especifica idiomas soportados para el prompt de texto.
- Restricciones de licencia: OpenMDW1.1; NVIDIA declara uso comercial y no comercial permitido, pero conviene revisar los terminos completos de la licencia antes de un despliegue en produccion.
- Generacion bidireccional: este checkpoint no esta disenado para simulacion interactiva en bucle cerrado; para ello debe usarse la variante causal Cosmos3-Nano-Sim-Auto.
- Requisitos de infraestructura: el tamano del modelo y la generacion de video multi-vista implican costes de computo y memoria elevados, no aptos para entornos de GPU de consumo.
- Ausencia de datos de benchmarks: no hay metricas publicas de calidad de generacion en la informacion disponible, lo que dificulta la comparacion objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano-Transfer-Auto
- Coleccion Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Codigo (GitHub): https://github.com/nvidia/cosmos
- Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- Skill de inferencia (Transfer-Auto): https://github.com/NVIDIA/cosmos-framework/blob/main/.agents/skills/cosmos3-inference-simulation-auto/SKILL.md#transfer-auto
- Guia de renderizado WSM: https://github.com/NVIDIA/cosmos-framework/blob/main/.agents/skills/cosmos3-inference-simulation-auto/SKILL.md#render-wsm-controls-from-your-own-scene
- Informe tecnico: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf
- Sitio web del proyecto: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/
- Licencia OpenMDW1.1: https://openmdw.ai/license/1-1/
- Modelo base Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
