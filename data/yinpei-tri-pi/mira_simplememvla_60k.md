# yinpei-tri-pi/mira_simplememvla_60k

## Resumen

SimpleMemVLA RoboMME es un modelo de visión-lenguaje-acción (VLA) orientado a robótica, publicado por el usuario yinpei-tri-pi en Hugging Face. El repositorio no contiene un modelo final, sino instantáneas de evaluación de una ejecución de entrenamiento planificada de 60.000 pasos sobre el conjunto RoboMME; en el momento de la consulta están disponibles los checkpoints de 20.000, 30.000 y 40.000 pasos, y los de 50.000 y 60.000 se añadirán más adelante. El nombre "SimpleMemVLA" sugiere un componente de memoria para el contexto histórico de demostraciones, aunque la model card no detalla la arquitectura interna.

La relevancia del artefacto es acotada: se trata de pesos intermedios pensados para evaluación con el código del evaluador RoboMME de SimpleMemVLA, no para despliegue en producción ni para reanudar el entrenamiento de forma exacta. La model card indica explícitamente que los estados de optimizador, scheduler, Trainer y RNG se han omitido de forma intencionada. El repositorio ocupa 63,5 GB y se distribuye bajo licencia Apache 2.0.

No se dispone de información sobre el número de parámetros, la longitud de contexto, los idiomas soportados ni los resultados de benchmarks. Cualquier evaluación rigurosa requiere ejecutar el evaluador específico del proyecto con cada checkpoint y su `stats.json` correspondiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje-acción, VLA) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por checkpoint) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Por el nombre y el propósito (RoboMME, evaluación de acciones) se trata de un modelo de visión-lenguaje-acción, pero no se confirma si usa un transformer denso, una variante con mezcla de expertos o un esquema híbrido. Tampoco se detalla el mecanismo de memoria que sugiere el nombre "SimpleMemVLA".

Los datos de entrenamiento indican una ejecución de 60.000 pasos con 32 GPUs, batch por dispositivo de 16 y acumulación de gradientes de 1, lo que da un batch global de 512. Las demostraciones en vídeo se usan como contexto histórico y no como objetivos de acción. No se especifica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Cada checkpoint incluye `model.safetensors`, `config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` y `stats.json`, además de un `evaluation_manifest.json` con tamaños y SHA-256 de cada archivo.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales y contexto histórico, según el propósito declarado del modelo.
- Procesamiento de demostraciones en vídeo como contexto de memoria, no como objetivos de acción.
- Integración con el evaluador RoboMME de SimpleMemVLA mediante el directorio de checkpoint.
- Normalización de entradas y desnormalización de acciones usando el `stats.json` propio de cada snapshot.
- Soporte de tokenizer y plantilla de chat (`chat_template.jinja`) incluidos en cada checkpoint.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento extendido.

## Casos de uso

- Evaluación comparativa de checkpoints intermedios: ejecutar el evaluador RoboMME sobre los snapshots de 20.000, 30.000 y 40.000 pasos para medir la evolución del rendimiento a lo largo del entrenamiento.
- Investigación en modelos VLA: usar los pesos como referencia para estudiar el efecto del contexto histórico de demostraciones en la predicción de acciones.
- Reproducción de experimentos: descargar patrones concretos con `snapshot_download` y validar la integridad de los archivos con el `evaluation_manifest.json`.
- Análisis de normalización: comparar el impacto de usar el `stats.json` correcto frente a estadísticas de otro checkpoint, tal como advierte la model card.
- Desarrollo de pipelines de evaluación: integrar los checkpoints en el código del evaluador SimpleMemVLA para pruebas automatizadas de regresión.
- Estudio de dinámica de entrenamiento: analizar la diferencia entre snapshots a 10.000 pasos de distancia para detectar cuándo se estabiliza la política aprendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (63,5 GB) incluye tres checkpoints completos, por lo que el peso de un único snapshot es sustancialmente menor, pero no se indica la cifra exacta.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 32 GPUs, lo que sugiere hardware de clase centro de datos (A100/H100), pero no se confirma el modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el uso previsto es el evaluador RoboMME de SimpleMemVLA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Los checkpoints son instantáneas de evaluación, no un modelo final; los de 50.000 y 60.000 pasos aún no están publicados.
- No se incluyen estados de optimizador, scheduler, Trainer ni RNG, por lo que no es posible reanudar el entrenamiento de forma exacta.
- Es obligatorio usar el `stats.json` del mismo snapshot para normalizar entradas y desnormalizar acciones; sustituirlo por el de otro checkpoint o por el oficial puede invalidar los resultados.
- El tokenizer y los archivos del processor deben permanecer junto a la configuración del checkpoint.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática ni limitaciones de contexto.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentación sobre el modelo y de benchmarks hace desaconsejable su uso en producción sin una evaluación propia.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yinpei-tri-pi/mira_simplememvla_60k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
