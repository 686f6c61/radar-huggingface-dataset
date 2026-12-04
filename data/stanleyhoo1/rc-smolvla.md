# Stanleyhoo1/rc-smolvla

## Resumen

rc-smolvla es una política robótica de tipo VLA (vision-language-action) publicada por el usuario Stanleyhoo1 en Hugging Face. Se trata de un fine-tuning de `lerobot/smolvla_base`, el modelo base de SmolVLA desarrollado por Hugging Face en el ecosistema LeRobot, entrenado sobre el dataset `w3joe/reality-check-dataset` y, según la model card, sobre demostraciones simuladas propias cuando se entrena con la opción `--sim`. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para control de robots manipuladores a partir de instrucciones en lenguaje natural y observaciones visuales.

La arquitectura subyacente es SmolVLA, un modelo compacto que combina un backbone de visión-lenguaje SmolVLM2-500M-Video-Instruct (aproximadamente 500 millones de parámetros) con un cabezal de acción que genera comandos motores. El repositorio incluye dos directorios: `policy/`, con el checkpoint entrenado, y `smolvlm/`, con la configuración y el tokenizer del VLM base. El tamaño total del repositorio es de 0,9 GB, coherente con un modelo de este orden de magnitud en precisión de 16 bits.

Su relevancia es acotada: se publica como un experimento de fine-tuning reproducible sobre LeRobot, con cero descargas y cero likes en el momento de la consulta, y sin documentación adicional sobre hiperparámetros, número de pasos de entrenamiento, composición del dataset o métricas de éxito en tareas reales. Es un artefacto útil para quien quiera inspeccionar un pipeline de entrenamiento de SmolVLA, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (backbone SmolVLM2-500M-Video-Instruct + cabezal de acción) |
| Parametros totales | no disponible (el VLM base ronda los 500 M; el total de la política no se especifica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint en `policy/`; config y tokenizer en `smolvlm/`) |

## Arquitectura y entrenamiento

SmolVLA es una política de visión-lenguaje-acción que toma como entrada imágenes de cámara e instrucciones de texto, y produce secuencias de acciones para un robot manipulador. El backbone es SmolVLM2-500M-Video-Instruct, un modelo de visión-lenguaje compacto orientado a vídeo, sobre el que se añade un cabezal de acción entrenado de forma supervisada con pares observación-acción procedentes de demostraciones. El repositorio separa explícitamente el checkpoint de la política (`policy/`) de la configuración y el tokenizer del VLM (`smolvlm/`), lo que permite reconstruir el modelo con la librería LeRobot.

El entrenamiento parte de `lerobot/smolvla_base` y se realiza un fine-tuning sobre `w3joe/reality-check-dataset` (licencia MIT), complementado con demostraciones simuladas propias si se activa la bandera `--sim`. No se documentan en la model card el número de tokens o frames de entrenamiento, la composición del dataset, el número de pasos, la tasa de aprendizaje, ni si se aplicaron técnicas de RLHF o DPO (en robótica VLA lo habitual es imitación supervisada, pero no se confirma). Tampoco se describen innovaciones técnicas adicionales más allá de las propias de SmolVLA.

## Capacidades

- Control de robots manipuladores a partir de instrucciones en lenguaje natural e imágenes de cámara, generando acciones de bajo nivel.
- Procesamiento de entrada visual, incluyendo potencialmente vídeo, gracias al backbone SmolVLM2-500M-Video-Instruct.
- Fine-tuning específico sobre el dataset `reality-check-dataset`, orientado a tareas de manipulación concretas no detalladas.
- Soporte de entrenamiento con demostraciones simuladas adicionales mediante la opción `--sim`.
- Integración con la librería LeRobot para carga, evaluación y despliegue.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento explícitos.

## Casos de uso

- Investigación en políticas VLA: sirve como punto de partida reproducible para estudiar cómo un fine-tuning sobre un dataset pequeño modifica el comportamiento de `smolvla_base`, cargando `policy/` y `smolvlm/` desde LeRobot.
- Evaluación de pipelines de entrenamiento en simulación: la opción `--sim` permite comparar el efecto de añadir demostraciones simuladas frente a entrenar solo con datos reales del dataset MIT.
- Prototipado de manipulación robótica en laboratorio: el modelo puede desplegarse en un brazo robotizado compatible con LeRobot para probar instrucciones en lenguaje natural sobre tareas acotadas.
- Reproducción de experimentos académicos: al estar todo el checkpoint y la configuración en el repositorio, un grupo de investigación puede auditar el fine-tuning y reentrenar con sus propios datos.
- Base para destilación o adaptación a dominios específicos: al ser un modelo de ~500 M de parámetros en el backbone, es viable reentrenarlo en una sola GPU consumer para tareas de manipulación concretas.
- Docencia en robótica con IA: permite mostrar de extremo a extremo el flujo de datos (cámaras, instrucciones, acciones) con un modelo ligero y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con un backbone de ~500 M de parámetros y pesos safetensors, la inferencia en fp16 requiere del orden de 1-2 GB de VRAM, más el overhead de activaciones y buffers de imagen.
- GPU recomendadas: no se especifican. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar el modelo; una RTX 3060, RTX 4060 o RTX 4090 son opciones razonables para inferencia.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del backbone, aunque no hay confirmación del autor.
- Opciones de despliegue: LeRobot (librería declarada), con carga desde el directorio `/weights`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para políticas VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanleyhoo1/rc-smolvla | no disponible (backbone ~500 M) | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | ~500 M (backbone) | no disponible | Apache-2.0 | Hugging Face, modelo base oficial |
| Otros VLA de LeRobot (p. ej. pi0, ACT) | no disponible en esta consulta | no disponible | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de métricas: no hay tasas de éxito, curvas de entrenamiento ni evaluaciones en robot real, por lo que no puede validarse su calidad.
- Documentación mínima: la model card no detalla hiperparámetros, composición del dataset ni número de demostraciones, lo que dificulta la reproducibilidad.
- Riesgo de sobreajuste al dataset `reality-check-dataset`: al ser un fine-tuning sobre un conjunto concreto, es probable que generalice mal a otras tareas, morfologías de robot o entornos de iluminación distintos.
- Sin información sobre sesgos: no se documentan sesgos de género, raza u otros en las instrucciones o en las demostraciones.
- Riesgo de alucinación y acciones erráticas: como toda política VLA, puede generar comandos motores incorrectos ante entradas fuera de distribución, con riesgo físico en un robot real.
- Licencia Apache-2.0 permisiva para uso comercial, pero el dataset de entrenamiento es MIT y las demostraciones simuladas propias no tienen licencia declarada por separado.
- Sin garantías de mantenimiento: el repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo día, lo que sugiere un experimento puntual sin soporte posterior.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide planificar su uso con instrucciones largas o multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stanleyhoo1/rc-smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/w3joe/reality-check-dataset
- VLM base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Librería LeRobot: https://github.com/huggingface/lerobot
