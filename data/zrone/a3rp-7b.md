# zrone/A3RP-7B

## Resumen

A3RP-7B es un modelo multimodal de tipo imagen-texto desarrollado por el usuario zrone, especializado en el análisis de diagramas de reacciones químicas. Está construido como un ajuste fino de Qwen2.5-VL-7B-Instruct y su tarea principal es convertir un diagrama de reacción química en una lista ordenada de flechas seguidas de reacciones, agrupando las cajas delimitadoras (bounding boxes) de reactivos, condiciones y productos de cada reacción.

El modelo resuelve un problema concreto de extracción de información científica: la digitalización estructurada de esquemas de reacción que aparecen en artículos y patentes. Para ello adapta el codificador visual y el modelo de lenguaje de Qwen2.5-VL-7B-Instruct a diagramas sintéticos y utiliza RxnScribe para el entrenamiento sobre diagramas reales. Incluye codificador visual, modelo de lenguaje, procesador y tokenizador.

Es relevante porque aplica un modelo de visión-lenguaje de propósito general de 7B parámetros a un dominio técnico muy específico (química orgánica) con una salida estructurada y verificable, publicada con licencia Apache 2.0 y acompañada de paper, código y dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen2.5-VL-7B-Instruct, ajuste fino) |
| Parametros totales | 8.292.166.656 (aproximadamente 8,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un codificador visual acoplado a un modelo de lenguaje transformer, con procesador y tokenizador propios. El checkpoint incluye todos estos componentes. El ajuste fino se realizó sobre el modelo base instructivo, adaptándolo a la tarea de parsing de diagramas de reacción química.

El entrenamiento combina diagramas sintéticos con diagramas reales anotados mediante RxnScribe. La salida del modelo es una lista ordenada de flechas seguida de reacciones, donde cada reacción agrupa las bounding boxes de reactivos, condiciones y productos. La inferencia recomendada utiliza una instrucción de auto-prompting de flechas y decodificación greedy; al decodificar directamente con Transformers es necesario fijar `skip_special_tokens=False` para conservar la estructura de la salida. No se dispone de datos sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Parsing de diagramas de reacciones químicas a partir de imágenes.
- Extracción de bounding boxes para reactivos, condiciones de reacción y productos.
- Generación de una lista ordenada de flechas y reacciones en coordenadas de imagen.
- Comprensión imagen-texto heredada de Qwen2.5-VL-7B-Instruct (aunque el ajuste fino está orientado a química).
- Conversación multimodal básica por herencia del modelo base.
- No se documenta soporte específico de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explícito ni capacidades de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de esquemas de reacción en artículos científicos: el modelo convierte figuras de publicaciones en estructuras JSON con flechas, reactivos, condiciones y productos, lo que permite indexar y buscar reacciones en bases de datos.
- Extracción de información en patentes químicas: procesar páginas escaneadas de patentes para recuperar rutas sintéticas y condiciones de reacción de forma estructurada.
- Construcción de bases de datos de reacciones: alimentar pipelines de quimioinformática con reacciones extraídas automáticamente de diagramas, reduciendo la anotación manual.
- Asistencia en revisión de literatura: localizar y comparar condiciones de reacción entre múltiples esquemas de un corpus de artículos.
- Integración en herramientas de ELN (cuadernos de laboratorio electrónicos): capturar diagramas dibujados o escaneados y convertirlos en entradas estructuradas.
- Preprocesado para modelos de predicción de reacciones: generar datasets etiquetados con bounding boxes y componentes que sirvan como entrada a modelos downstream de retrosíntesis o predicción de productos.
- Verificación de figuras en flujos editoriales: comprobar automáticamente que los esquemas de reacción de un manuscrito contienen los componentes esperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8,3B parámetros en precisión completa (fp16/bf16) se sitúa en torno a 16-17 GB, y en cuantización de 8 bits o 4 bits podría reducirse a rangos aproximados de 8-9 GB y 5-6 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, GPUs con 24 GB o más (por ejemplo, RTX 4090, A100, H100) son las candidatas habituales para precisión completa.
- Compatibilidad con GPU de consumo: probable en RTX 4090 (24 GB) en fp16/bf16; en GPUs de menor VRAM requeriría cuantización, no documentada.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference y endpoints compatibles según las etiquetas del Hub. El repositorio oficial de A3RP proporciona los comandos `python -m a3rp.predict` y `python -m a3rp.convert` para inferencia y conversión de coordenadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A3RP-7B | ~8,3B | no disponible | Parsing de diagramas de reacción química | Apache 2.0 | Hugging Face (zrone/A3RP-7B) |
| Qwen2.5-VL-7B-Instruct (modelo base) | ~8,3B | no disponible | Visión-lenguaje general | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |
| RxnScribe | no disponible | no disponible | Reconocimiento de reacciones en diagramas | no disponible | Repositorio académico |

A3RP-7B se diferencia de Qwen2.5-VL-7B-Instruct por estar ajustado específicamente a la tarea de parsing de reacciones, mientras que el modelo base es de propósito general. Frente a RxnScribe, A3RP-7B emplea un enfoque de visión-lenguaje con salida estructurada, aunque no se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: al ser un modelo generativo, puede producir componentes o bounding boxes incorrectos en diagramas ambiguos o de baja calidad; la salida debe validarse en producción.
- Limitaciones de contexto o idioma: no se documentan; el entrenamiento se centra en diagramas químicos y no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-VL-7B-Instruct y de RxnScribe utilizados en el entrenamiento.
- Caveat importante: al decodificar con Transformers directamente es necesario fijar `skip_special_tokens=False` para no perder la estructura de la salida; la inferencia recomendada usa decodificación greedy y la instrucción de auto-prompting de flechas.
- El modelo está orientado a diagramas de reacción química; su rendimiento fuera de ese dominio no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zrone/A3RP-7B
- Paper: https://arxiv.org/abs/2612.09038
- Código: https://github.com/ZroneWu/A3RP-Code
- Dataset: https://huggingface.co/datasets/zrone/A3RP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
