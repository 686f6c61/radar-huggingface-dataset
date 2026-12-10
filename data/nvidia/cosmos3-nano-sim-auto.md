# nvidia/Cosmos3-Nano-Sim-Auto

## Resumen

Cosmos3-Nano-Sim-Auto es un modelo generativo de simulación de conducción desarrollado por NVIDIA dentro de la familia Cosmos3, orientada a Physical AI. Se trata de una variante destilada de forma causal a partir de Cosmos3-Nano-Transfer-Auto, que a su vez deriva de Cosmos3-Nano mediante post-entrenamiento sobre datos de conducción multi-sensor que incluyen LiDAR. Su función es generar, en tiempo real y en bucle cerrado, vídeos sincronizados de hasta 11 cámaras (incluidas vistas ojo de pez de 200 grados) junto con observaciones LiDAR alineadas espacial y temporalmente, condicionadas por un prompt de texto y por controles de World Scenario Map (WSM) que codifican la trayectoria y el estado de la escena.

El modelo resuelve un problema concreto de la evaluación de políticas de conducción autónoma: la necesidad de un simulador reactivo que responda a las acciones del agente (o de un humano al volante) sin depender de grabaciones reales. Al generar el vídeo en pequeños fragmentos de latentes condicionados por historia cacheada y por los controles WSM entrantes, las observaciones posteriores reflejan las entradas de conducción actualizadas, lo que permite cerrar el bucle percepción-acción. La arquitectura es un transformer con Mixture-of-Transformers (MoT) y 15.157.324.096 parámetros según los pesos en safetensors (la model card indica 16B de parámetros entrenables).

Es relevante ahora porque combina generación multi-cámara y LiDAR en una sola tirada, con consistencia espacio-temporal, lo que habilita la evaluación de stacks de percepción multi-sensor y de políticas de conducción dentro del mismo rollout. La licencia OpenMDW1.1 permite uso comercial y no comercial, lo que facilita su adopción en pipelines industriales de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT); variante causal-destilada |
| Parametros totales | 15.157.324.096 (safetensors); 16B indicados en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (generación por fragmentos de latentes con historia cacheada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye en dos etapas sobre Cosmos3-Nano. Primero, un post-entrenamiento sobre datos de conducción multi-sensor, incluido LiDAR, que produce Cosmos3-Nano-Transfer-Auto. Después, una destilación causal que da lugar a un modelo de pocos pasos capaz de generar vídeo en fragmentos pequeños de fotogramas latentes, condicionado por la historia cacheada y por los controles WSM entrantes. La historia cacheada aporta contexto temporal entre fragmentos, y las cámaras y el LiDAR se generan de forma conjunta para mantener consistencia espacial y temporal. La arquitectura de red es Mixture-of-Transformers, desarrollada con el Cosmos Framework.

La entrada combina texto (descripción de escena: clima, iluminación, hora del día, y la configuración de cámaras), controles de cámara WSM en forma de vídeos MP4 renderizados con estructura de escena, marcas de carril y cuboides de objetos, controles LiDAR preparados como secuencias de range-maps alineadas con el mapa HD, y opcionalmente una imagen RGB inicial y un barrido LiDAR medido inicial. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de vídeo multi-cámara sincronizado de hasta 11 vistas, con soporte para configuraciones estándar y ojo de pez de 200 grados (conjunto Hyperion 8.1: front-wide 120°, front-tele 30°, cross-left/right 120°, rear-left/right 70°, rear-tele 30° y front/left/right/rear fisheye 200°).
- Generación conjunta de observaciones LiDAR de 128 haces, convertibles a nubes de puntos 3D, alineadas espacial y temporalmente con las cámaras.
- Simulación en bucle cerrado: el modelo responde a controles WSM actualizados procedentes de una política de conducción autónoma o de una interfaz humana con volante.
- Condicionamiento por texto para escena, clima, iluminación y hora del día, además de la configuración de cámaras.
- Condicionamiento RGB inicial opcional, extraído directamente o del primer fotograma de cada vídeo de cámara.
- Condicionamiento LiDAR medido opcional, limitado a un único barrido inicial en la ruta de inferencia causal actual.
- Generación en pocos pasos gracias a la destilación causal, con throughput dependiente de hardware y configuración.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de conducción en bucle cerrado: el modelo recibe las acciones de la política convertidas a controles WSM y devuelve observaciones multi-cámara y LiDAR coherentes, permitiendo medir el comportamiento de la política ante escenarios sintéticos sin grabar datos reales.
- Verificación de stacks de percepción multi-sensor: al generar cámaras y LiDAR alineados, un equipo puede comprobar si su pipeline de fusión de sensores detecta y sigue objetos correctamente bajo condiciones controladas de clima y luz.
- Generación de datos sintéticos etiquetados: los controles WSM incluyen cuboides de objetos y marcas de carril, de modo que las imágenes generadas pueden acompañarse de ground truth geométrico para entrenamiento o aumento de datasets.
- Pruebas de regresión de sistemas ADAS: escenarios reproducibles definidos por prompt y mapa WSM permiten repetir exactamente la misma situación para comparar versiones de software.
- Simulación interactiva con conductor humano: mediante la interfaz de volante, un ingeniero puede explorar respuestas del modelo a maniobras en tiempo real, útil para análisis de casos límite.
- Validación de configuraciones de sensores: al soportar de 1 a 11 vistas y LiDAR de 128 haces, se puede estudiar el impacto de distintas rigs de cámara antes de invertir en hardware físico.
- Adaptación a rigs personalizados: la model card indica que, para un rig no estándar, debe post-entrenarse primero Transfer-Auto con la skill correspondiente, lo que abre la puerta a simuladores específicos por fabricante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 32,4 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos en precisión original.
- GPU recomendadas: no disponible; la model card solo indica que el throughput de inferencia depende del hardware y de la configuración de generación.
- ¿Cabe en GPU de consumo? No disponible; con 15,16B de parámetros, una carga en FP16 requeriría del orden de 30 GB solo para pesos, por lo que no encajaría en GPUs de consumo de 24 GB sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: la librería indicada es `cosmos` y se referencia el Cosmos Framework y una skill de inferencia en GitHub; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Sim-Auto | 15,16B (safetensors) | no disponible | Simulación de conducción multi-cámara + LiDAR, destilación causal | OpenMDW1.1 | Hugging Face, GitHub |
| Cosmos3-Nano-Transfer-Auto | no disponible | no disponible | Post-entrenamiento multi-sensor con LiDAR, base del anterior | no disponible | Hugging Face |
| Cosmos3-Nano | no disponible | no disponible | Modelo base de la familia Cosmos3 | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El condicionamiento LiDAR medido solo admite un barrido inicial en la ruta de inferencia causal actual; no se soportan prefijos medidos más largos.
- El modelo está especializado en conducción: no es un modelo de propósito general y no se documentan capacidades de texto, código, matemáticas ni visión general.
- Para rigs de cámara personalizados es necesario post-entrenar Transfer-Auto previamente; no funciona directamente con configuraciones arbitrarias.
- No se han publicado datos sobre sesgos, tasas de alucinación visual, cobertura idiomática ni evaluación de fidelidad física de las escenas generadas.
- El rendimiento en tiempo real no está garantizado: depende del hardware y de la configuración de generación.
- La licencia OpenMDW1.1 permite uso comercial, pero conviene revisar sus términos completos antes de integrar el modelo en productos.
- Al ser una variante destilada de pocos pasos, la calidad de los fotogramas generados puede diferir de la del modelo no destilado; no se aportan métricas comparativas.

## Enlaces

- [Hugging Face: nvidia/Cosmos3-Nano-Sim-Auto](https://huggingface.co/nvidia/Cosmos3-Nano-Sim-Auto)
- [Colección Cosmos3](https://huggingface.co/collections/nvidia/cosmos3)
- [Ejemplos Cosmos3](https://huggingface.co/collections/nvidia/cosmos3-examples)
- [Repositorio de código Cosmos](https://github.com/nvidia/cosmos)
- [Cosmos Framework](https://github.com/NVIDIA/cosmos-framework)
- [Informe técnico](https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf)
- [Sitio web del proyecto](https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/)
- [Skill de inferencia Sim-Auto](https://github.com/NVIDIA/cosmos/blob/main/skills/cosmos3-inference-simulation-auto/SKILL.md#sim-auto)
- [Cosmos3-Nano](https://huggingface.co/nvidia/Cosmos3-Nano)
- [Cosmos3-Nano-Transfer-Auto](https://huggingface.co/nvidia/Cosmos3-Nano-Transfer-Auto)
- [Licencia OpenMDW1.1](https://openmdw.ai/license/1-1/)
