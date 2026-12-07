# nvidia/Cosmos3-Nano-Sim-Auto

## Resumen

Cosmos3-Nano-Sim-Auto es un modelo generativo de simulación de conducción desarrollado por NVIDIA dentro de la familia Cosmos3, orientada a Physical AI. Se trata de una variante destilada de forma causal de Cosmos3-Nano-Transfer-Auto, que a su vez deriva de Cosmos3-Nano tras un post-entrenamiento con datos de conducción multisensor que incluyen LiDAR. Su función es generar, en tiempo real y en bucle cerrado, vídeos sincronizados de hasta 11 cámaras (estándar y ojo de pez) junto con observaciones LiDAR alineadas espacial y temporalmente, condicionadas por un prompt de texto y por controles de World Scenario Map (WSM).

El modelo resuelve un problema concreto de la conducción autónoma: evaluar y verificar políticas de conducción en entornos simulados donde las observaciones posteriores deben reflejar las acciones del agente (o de un humano con volante). Para ello genera vídeo en pequeños fragmentos de fotogramas latentes condicionados por historial en caché y por los controles WSM entrantes, lo que permite una respuesta interactiva paso a paso.

Arquitectura de tipo Transformer con Mixture-of-Transformers (MoT) y aproximadamente 16B parámetros declarados (15.157.324.096 según los pesos en safetensors, es decir, unos 15,2B). Se distribuye bajo licencia OpenMDW1.1 y está disponible para uso comercial o no comercial. Su relevancia actual radica en que unifica cámara y LiDAR en un mismo rollout, algo poco habitual en modelos de simulación de conducción de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT); variante destilada causal |
| Parametros totales | 15.157.324.096 (~15,2B; la model card declara 16B entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generacion por fragmentos de fotogramas latentes con historial en cache) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de texto para descripcion de escena) |
| Licencia | OpenMDW1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (libreria cosmos / diffusers) |

## Arquitectura y entrenamiento

El modelo emplea una red Transformer con Mixture-of-Transformers, lo que permite procesar y generar de forma conjunta modalidades distintas (vídeo de cámara y LiDAR) dentro de una misma arquitectura. Se obtiene en dos etapas: primero un post-entrenamiento sobre datos de conducción multisensor, incluido LiDAR, que produce Cosmos3-Nano-Transfer-Auto; después una destilación causal que lo convierte en un modelo de pocos pasos que genera vídeo en fragmentos de fotogramas latentes condicionados por el historial en caché y por los controles WSM entrantes. Ese historial en caché aporta contexto temporal entre fragmentos y es lo que habilita la generación interactiva en bucle cerrado.

La generación conjunta de vistas de cámara y LiDAR busca consistencia espacial y temporal entre sensores. Los controles WSM se obtienen mediante un renderizador que transforma las entradas de conducción (de una política de vehículo autónomo o de una interfaz humana con volante) en controles de escena. El modelo admite de 1 a 11 vistas de cámara (conjunto Hyperion 8.1: frontal amplia 120°, frontal tele 30°, cruce izquierda/derecha 120°, trasera izquierda/derecha 70°, trasera tele 30° y ojo de pez frontal/izquierda/derecha/trasera 200°) y LiDAR rotativo de 128 haces. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, y tampoco se menciona el uso de RLHF o DPO.

## Capacidades

- Generación de vídeo multivista sincronizado de hasta 11 cámaras, incluidas vistas de ojo de pez de 200°.
- Generación conjunta de observaciones LiDAR alineadas espacial y temporalmente con las cámaras, convertibles a nubes de puntos 3D.
- Simulación interactiva en bucle cerrado: las observaciones posteriores reflejan los controles de conducción actualizados.
- Condicionamiento por prompt de texto (clima, iluminación, hora del día y configuración de cámara).
- Condicionamiento por World Scenario Map (WSM): vídeos MP4 renderizados con estructura de escena, marcas de carril y cuboides de objetos, uno por vista.
- Condicionamiento inicial opcional por imagen RGB y por un barrido LiDAR medido (un único barrido inicial en la ruta de inferencia causal actual).
- Generación de datos sintéticos multisensor sincronizados para entrenamiento y validación.
- No se documentan en la información disponible capacidades de tool calling, agentes, matemáticas o audio.

## Casos de uso

- Evaluación de políticas de conducción en bucle cerrado: el modelo recibe los controles generados por la política del vehículo autónomo a través del renderizador WSM y devuelve observaciones coherentes con esos controles, lo que permite medir el comportamiento de la política en escenarios simulados sin riesgo real.
- Verificación de pilas de percepción multisensor: al generar cámara y LiDAR alineados en el mismo rollout, se puede comprobar si un stack de percepción fusionada detecta correctamente objetos y carriles bajo condiciones controladas.
- Generación de datos sintéticos etiquetados: producción de secuencias sincronizadas de 11 cámaras y LiDAR para aumentar datasets de entrenamiento con condiciones de clima, iluminación y hora del día especificadas por texto.
- Pruebas de regresión de sistemas ADAS: reproducción determinista de escenarios concretos definidos por WSM para comparar versiones de software de conducción asistida antes de desplegarlas.
- Simulación con conductor humano en el bucle: la interfaz de volante humano alimenta el renderizador WSM, y el modelo genera la respuesta visual y LiDAR en tiempo real para estudios de interacción o validación de HMI.
- Prototipado de configuraciones de sensores: selección de subconjuntos de vistas (de 1 a 11) para estudiar el impacto de la disposición de cámaras y del LiDAR de 128 haces en tareas posteriores de percepción.
- Evaluación de robustez ante condiciones adversas: variación del prompt de texto para generar escenarios de lluvia, noche o deslumbramiento y medir la degradación de la política o del stack de percepción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~15,2B parámetros en safetensors, los pesos en precisión de 16 bits ocupan del orden de 30 GB, por lo que la inferencia requiere GPUs de centro de datos con al menos 40-80 GB de memoria; el repositorio ocupa 32,4 GB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño de pesos, se sitúan en la gama A100/H100 o superiores. No se confirma compatibilidad con GPUs de consumo.
- Cabeza en GPU de consumo: no disponible; el tamaño de pesos hace improbable su ejecución en GPUs consumer de 24 GB sin cuantización, y no se documentan tipos de cuantización.
- Opciones de despliegue: el modelo se usa a través del Cosmos Framework (repositorio nvidia/cosmos) y de la skill de inferencia cosmos3-inference-simulation-auto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un modelo generativo de vídeo/LiDAR.
- Latencia y throughput: la model card indica que el rendimiento de inferencia depende del hardware y de la configuración de generación; no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Sim-Auto | ~15,2B (16B declarados) | no disponible | Simulacion de conduccion interactiva, video multivista + LiDAR | OpenMDW1.1 | Hugging Face |
| Cosmos3-Nano-Transfer-Auto | no disponible | no disponible | Post-entrenamiento en conduccion multisensor con LiDAR (modelo base del anterior) | OpenMDW1.1 | Hugging Face |
| Cosmos3-Nano | no disponible | no disponible | Modelo base de la familia Cosmos3 | OpenMDW1.1 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a linaje, enfoque y licencia.

## Limitaciones y advertencias

- La ruta de inferencia causal actual solo admite un barrido LiDAR medido inicial; no se soportan prefijos medidos más largos.
- Para adaptar el modelo a una configuración de sensores distinta de la soportada (Hyperion 8.1 y LiDAR de 128 haces) es necesario reentrenar primero Transfer-Auto; no es configurable de forma directa.
- El condicionamiento LiDAR exige controles de mapa HD en el formato de archivo o tensor de mapas de rango soportado; entradas mal formateadas no son válidas.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática; la entrada de texto se limita a descripciones de escena.
- El uso comercial está permitido según la model card, pero la licencia OpenMDW1.1 debe revisarse para obligaciones concretas de atribución y redistribución.
- El modelo es específico de simulación de conducción; no es un modelo de propósito general y no debe emplearse para generación de texto, código u otras tareas.
- No se publican cifras de latencia ni de throughput, lo que dificulta planificar despliegues en tiempo real sin pruebas propias.
- La fecha de creación del repositorio y la de publicación declarada (20/10/2026) deben tratarse con cautela si se integran en pipelines con control de versiones.

## Enlaces

- [Hugging Face: nvidia/Cosmos3-Nano-Sim-Auto](https://huggingface.co/nvidia/Cosmos3-Nano-Sim-Auto)
- [Colección Cosmos3](https://huggingface.co/collections/nvidia/cosmos3)
- [Colección Cosmos3 Examples](https://huggingface.co/collections/nvidia/cosmos3-examples)
- [Código en GitHub: nvidia/cosmos](https://github.com/nvidia/cosmos)
- [Cosmos Framework](https://github.com/NVIDIA/cosmos-framework)
- [Skill de inferencia Cosmos3-Nano-Sim-Auto](https://github.com/NVIDIA/cosmos-framework/blob/main/.agents/skills/cosmos3-inference-simulation-auto/SKILL.md#sim-auto)
- [Informe técnico](https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf)
- [Sitio web del proyecto](https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/)
- [Modelo base Cosmos3-Nano](https://huggingface.co/nvidia/Cosmos3-Nano)
- [Modelo intermedio Cosmos3-Nano-Transfer-Auto](https://huggingface.co/nvidia/Cosmos3-Nano-Transfer-Auto)
- [Licencia OpenMDW1.1](https://openmdw.ai/license/1-1/)
