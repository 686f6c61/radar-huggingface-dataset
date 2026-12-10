# nvidia/Cosmos3-Nano-Transfer-Auto

## Resumen

Cosmos3-Nano-Transfer-Auto es un modelo generativo de NVIDIA especializado en la síntesis de datos multi-sensor para conducción autónoma. Se trata de una variante post-entrenada del modelo base Cosmos3-Nano, desarrollada dentro de la familia de modelos de ejemplo Cosmos3, que genera de forma sincronizada vídeo multi-cámara (hasta 11 vistas, incluyendo cámaras estándar y ojo de pez de 200°) y observaciones LiDAR de 128 haces a partir de un prompt de texto, controles de World Scenario Map (WSM) por vista y controles LiDAR alineados.

El modelo resuelve un problema concreto de la IA física: la generación a escala de datos sintéticos de conducción realistas y controlados. Permite regenerar un mismo escenario con variaciones de apariencia (clima, iluminación, hora del día) manteniendo la estructura de la escena (señales, semáforos, marcas viales, cuboides de objetos), lo que resulta útil para entrenar y evaluar modelos de percepción y conducción. Emplea una arquitectura Transformer con Mixture-of-Transformers (MoT) y unos 16B parámetros entrenables (15.157.324.096 según los pesos en safetensors).

Es relevante ahora porque actúa como checkpoint fuente para la destilación causal hacia Cosmos3-Nano-Sim-Auto, que ofrece simulación en bucle cerrado con las mismas modalidades de salida. Usa generación bidireccional, adecuada para generación por lotes, y está publicado bajo licencia OpenMDW1.1 con uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT) |
| Parametros totales | 16B (entrenables, según model card); 15.157.324.096 en safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (repo de 34,5 GB) |

## Arquitectura y entrenamiento

Cosmos3-Nano-Transfer-Auto deriva de Cosmos3-Nano mediante post-entrenamiento sobre datos de conducción multi-sensor, incluyendo LiDAR. La arquitectura es un Transformer con Mixture-of-Transformers (MoT) que denoisa conjuntamente toda la secuencia multi-vista con contexto temporal bidireccional, condicionado por el prompt de texto, los controles de cámara WSM y los controles LiDAR alineados cuando se solicita salida LiDAR. El modelo se desarrolló con el Cosmos Framework.

La generación bidireccional lo orienta a la producción de datos sintéticos por lotes más que a la inferencia interactiva en tiempo real; para simulación en bucle cerrado existe la variante destilada causal Cosmos3-Nano-Sim-Auto. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Los soportes de cámara cubiertos son de 1 a 11 vistas (conjunto Hyperion 8.1: frontal gran angular 120°, frontal tele 30°, cruce izquierda/derecha 120°, trasera izquierda/derecha 70°, trasera tele 30° y ojo de pez frontal/izquierda/derecha/trasera 200°) junto con LiDAR rotatorio de 128 haces; la adaptación a otras configuraciones requiere post-entrenamiento adicional.

## Capacidades

- Generación de vídeo multi-vista sincronizado para hasta 11 cámaras, incluyendo vistas estándar y ojo de pez de 200°.
- Generación de observaciones LiDAR de 128 haces alineadas con las vistas de cámara.
- Condicionamiento por texto para atributos de apariencia: clima, iluminación y hora del día.
- Condicionamiento estructural mediante World Scenario Map (WSM): señales de tráfico, semáforos, marcas viales y cuboides de objetos por vista.
- Condicionamiento RGB inicial opcional (imágenes iniciales sincronizadas o primer fotograma de cada vídeo).
- Condicionamiento LiDAR medido opcional (barrido inicial en representación rango/intensidad).
- Regeneración controlada de un mismo escenario con variaciones de apariencia a escala.
- Salida en MP4 por vista de cámara y salida LiDAR en formatos de mapa de rango soportados.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Generación de datos sintéticos de percepción a escala: producir lotes de vídeo multi-cámara y LiDAR etiquetados a partir de escenarios WSM para ampliar datasets de entrenamiento de detectores y segmentadores, aprovechando la generación bidireccional por lotes.
- Aumento de datos con variaciones controladas: regenerar un mismo escenario cambiando clima, iluminación y hora del día mediante el prompt de texto, manteniendo la geometría de la escena para aislar el efecto de la apariencia en el rendimiento de un modelo.
- Evaluación de robustez de modelos de conducción: crear condiciones adversas (lluvia, nocturnidad, deslumbramiento) sobre escenarios conocidos para medir la degradación de la percepción.
- Simulación de tráfico con estructura editable: usar los controles WSM (semáforos, señales, cuboides de objetos) para introducir eventos concretos y comprobar cómo responde un sistema de percepción.
- Generación de datos LiDAR alineados con cámara: producir pares cámara-LiDAR coherentes para entrenar modelos de fusión multi-sensor y de profundidad, con la opción de partir de un barrido LiDAR medido.
- Prototipado de nuevas configuraciones de sensores: aunque la adaptación a otros rigs requiere post-entrenamiento, el modelo permite explorar variantes dentro del conjunto de 1 a 11 vistas soportado (Hyperion 8.1).
- Base para simulación en bucle cerrado: servir como checkpoint fuente para la destilación causal hacia Cosmos3-Nano-Sim-Auto en pipelines de simulación interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 15,16 mil millones de parámetros en safetensors y un repo de 34,5 GB, la inferencia en precisión nativa requiere aceleradores de gama alta; las estimaciones por cuantización no están documentadas.
- GPU recomendadas: no disponible de forma explícita; por el tamaño y la carga de generación de vídeo multi-vista, se requiere hardware de centro de datos (familias A100/H100 de NVIDIA) como mínimo razonable, sin cifras confirmadas por el autor.
- ¿Cabe en GPU de consumo? No hay datos publicados que lo confirmen; el tamaño del modelo y la generación de hasta 11 vistas de vídeo más LiDAR hacen improbable su ejecución cómoda en GPU de consumo.
- Opciones de despliegue: el modelo usa la librería `cosmos`; la model card remite a la skill de inferencia del repositorio GitHub de NVIDIA Cosmos para el arranque. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Transfer-Auto | 16B entrenables (15,16B en safetensors) | no disponible | Texto, vídeo multi-vista (hasta 11), LiDAR | OpenMDW1.1 | Hugging Face, GitHub |
| Cosmos3-Nano | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Cosmos3-Nano-Sim-Auto | no disponible | no disponible | Vídeo multi-vista y multi-sensor (destilación causal) | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en escenas de conducción; su uso fuera de ese dominio no está respaldado por la model card.
- La adaptación a configuraciones de cámara distintas del conjunto soportado (1 a 11 vistas, Hyperion 8.1) y a LiDAR distinto de 128 haces requiere post-entrenamiento adicional.
- La generación es bidireccional, orientada a lotes; no está pensada para interactividad en tiempo real (para ello existe la variante causal Sim-Auto).
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de fidelidad física de las escenas generadas.
- No se especifican idiomas soportados para el prompt de texto.
- Licencia OpenMDW1.1: la model card indica que el modelo está listo para uso comercial y no comercial, pero conviene revisar los términos completos de la licencia antes de integrarlo en producción.
- La información de benchmarks, cuantización y requisitos de hardware es escasa; cualquier despliegue en producción debería validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano-Transfer-Auto
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código: https://github.com/nvidia/cosmos
- Informe técnico: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf
- Sitio web: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/
- Skill de inferencia: https://github.com/NVIDIA/cosmos/blob/main/skills/cosmos3-inference-simulation-auto/SKILL.md#transfer-auto
- Guía de renderizado WSM: https://github.com/NVIDIA/cosmos/blob/main/skills/cosmos3-inference-simulation-auto/SKILL.md#render-wsm-controls-from-your-own-scene
- Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- Licencia OpenMDW1.1: https://openmdw.ai/license/1-1/
- Modelo base Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
