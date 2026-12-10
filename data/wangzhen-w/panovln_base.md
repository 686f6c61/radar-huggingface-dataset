# wangzhen-w/PanoVLN_base

## Resumen

PanoVLN_base es un checkpoint de política de navegación visión-lenguaje (Vision-and-Language Navigation, VLN) desarrollado por wangzhen-w. El modelo recibe instrucciones en lenguaje natural junto con observaciones RGB de 360 grados y predice secuencias de 18 acciones de navegación, lo que lo convierte en un componente de planificación motora para agentes embodied que operan en entornos panorámicos. Combina un backbone Qwen3.5-4B con características geométricas extraídas por PanoVGGT, un extractor de geometría de escenas panorámicas.

La relevancia del modelo reside en su enfoque de ejecución guiada por confianza: en lugar de ejecutar ciegamente una secuencia completa de acciones, el modelo selecciona dinámicamente cuántas acciones ejecutar antes de volver a observar y replanificar. Esto reduce la acumulación de errores en trayectorias largas, un problema clásico en VLN. El checkpoint tiene 5.977.992.192 parámetros (aproximadamente 5,98 mil millones) en formato safetensors, con un repositorio de 12 GB.

Se distribuye bajo licencia Matterport Academic Use, lo que restringe su uso a fines académicos. El modelo está etiquetado como image-text-to-text y es compatible con transformers, aunque su pipeline real es la predicción de acciones de navegación, no la generación de texto libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-4B + características geométricas PanoVGGT) |
| Parámetros totales | 5.977.992.192 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Matterport Academic Use (matterport-academic-use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PanoVLN combina un backbone de lenguaje y visión Qwen3.5-4B con PanoVGGT, un módulo que extrae características geométricas de observaciones panorámicas RGB de 360 grados. La salida del modelo es una secuencia de 18 acciones de navegación, lo que sugiere un cabezal de predicción de acciones discretas o continuas sobre el espacio de movimiento del agente. La innovación principal es el mecanismo de ejecución guiada por confianza, que decide cuántas de las 18 acciones predichas ejecutar antes de detenerse a observar de nuevo y replanificar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El paper asociado (arXiv:2609.34759) y el repositorio de GitHub son las fuentes indicadas para detalles de entrenamiento y evaluación, pero los datos concretos no están incluidos en la información proporcionada.

## Capacidades

- Navegación guiada por instrucciones en lenguaje natural a partir de observaciones RGB panorámicas de 360 grados.
- Predicción de secuencias de 18 acciones de navegación por paso de planificación.
- Ejecución guiada por confianza: selección adaptativa del número de acciones a ejecutar antes de reobservar.
- Extracción de características geométricas de escenas mediante PanoVGGT.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Integración con la librería transformers.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso

- Navegación en simulación para investigación en VLN: el modelo puede evaluarse en entornos simulados panorámicos para reproducir experimentos del paper y comparar políticas de navegación.
- Robots de servicio en interiores: un agente móvil con cámara de 360 grados podría recibir instrucciones como "ve a la cocina y busca la mesa" y generar trayectorias accionables, gracias a la predicción de secuencias de acciones y la replanificación por confianza.
- Navegación asistida en interiores para personas con movilidad reducida: el modelo podría interpretar instrucciones verbales y generar comandos de movimiento en un entorno controlado, siempre con supervisión humana.
- Evaluación de políticas embodied: el checkpoint sirve como baseline para comparar arquitecturas de VLN en benchmarks académicos, dado su diseño específico para experimentos de simulación y mundo real.
- Investigación en geometría y percepción panorámica: la combinación con PanoVGGT permite estudiar cómo las características geométricas mejoran la toma de decisiones de navegación.
- Desarrollo de sistemas de inspección autónoma: un robot equipado con cámara panorámica podría recibir instrucciones de recorrido y ejecutar secuencias de movimiento con replanificación frecuente para evitar errores acumulados.
- Prototipado de interfaces instrucción-acción: el modelo puede integrarse en pipelines de investigación que traduzcan lenguaje natural en comandos de movimiento para plataformas robóticas experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 5,98 mil millones de parámetros, en precisión completa (fp32) requeriría alrededor de 24 GB; en fp16/bf16, unos 12 GB; en cuantización de 8 bits, aproximadamente 6-7 GB; en 4 bits, alrededor de 3-4 GB. Estas cifras son estimaciones generales y no han sido verificadas para este checkpoint.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia en precisión completa y experimentos de investigación; RTX 4090 (24 GB) para fp16; GPUs consumer con 8-12 GB para cuantizaciones de 8 o 4 bits.
- Cabe en GPU consumer: sí, en configuraciones cuantizadas, aunque la carga del módulo PanoVGGT y el procesamiento de imágenes panorámicas pueden incrementar los requisitos de memoria.
- Opciones de despliegue: transformers (librería indicada en la model card); no se ha documentado soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni comparaciones con otras políticas de VLN en la información disponible.

## Limitaciones y advertencias

- Licencia Matterport Academic Use: restringe el uso a fines académicos; no se permite uso comercial sin autorización expresa.
- El modelo está diseñado para experimentos de navegación en simulación y mundo real; no se ha documentado su robustez fuera de los entornos de entrenamiento.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas.
- La longitud de contexto no está documentada, lo que dificulta planificar instrucciones largas o conversaciones multi-turno.
- El checkpoint tiene solo 19 descargas y 0 likes, lo que sugiere una validación comunitaria muy limitada.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible verificar su rendimiento frente a alternativas.
- La dependencia de PanoVGGT y de observaciones panorámicas de 360 grados limita su uso a plataformas con ese tipo de sensor.
- No se ha documentado soporte para tool calling ni agentes genéricos, por lo que no debe asumirse fuera del ámbito de navegación.

## Enlaces

- Hugging Face: https://huggingface.co/wangzhen-w/PanoVLN_base
- Paper: https://huggingface.co/papers/2609.34759
- Página del proyecto: https://wangzhen-w.github.io/PanoVLN/
- GitHub: https://github.com/wangzhen-w/PanoVLN
- Licencia: https://matterport.com/legal/matterport-end-user-license-agreement-academic-use-model-data
