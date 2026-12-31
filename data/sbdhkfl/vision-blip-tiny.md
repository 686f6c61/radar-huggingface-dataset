# sbdhkfl/vision-blip-tiny

## Resumen

Vision BLIP Tiny es un adaptador LoRA publicado por el usuario sbdhkfl sobre el modelo base Salesforce/blip-image-captioning-base, orientado a la generacion de descripciones de imagenes (image-to-text). Forma parte del proyecto Laptop AI Suite, una coleccion de diez modelos pequenos entrenados en un portatil con Intel i7-1260P, 16 GB de RAM y sin GPU CUDA, por lo que su diseno prioriza la inferencia en CPU.

El adaptador se ha ajustado con un conjunto sintetico muy reducido de 44 imagenes (de 48 generadas) con formas geometricas, colores y conteos, durante 24 pasos y con un batch size de 2. El resultado es un modelo de demostracion que conserva parcialmente la capacidad general de BLIP para describir imagenes, adaptandose a la vez al dominio sintetico de razonamiento visual elemental.

Su relevancia es limitada pero util como ejemplo reproducible de fine-tuning con PEFT/LoRA en recursos muy modestos: el repositorio ocupa 0,0 GB, se carga mediante peft y transformers y la licencia BSD-3-Clause permite uso comercial. No obstante, el entrenamiento tan corto y el tamano del dataset implican un rendimiento pobre fuera del dominio sintetico, como se observa en las propias muestras de evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre BLIP base (transformer vision-language) |
| Parametros totales | No disponible (depende del modelo base Salesforce/blip-image-captioning-base mas el adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tarea de image captioning; el ejemplo usa max_new_tokens=24) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las muestras de evaluacion estan en ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Salesforce/blip-image-captioning-base, un modelo de vision-lenguaje basado en transformers que combina un codificador de imagenes con un decodificador de texto para generar leyendas. Al tratarse de un adaptador PEFT, no se almacenan los pesos completos del modelo base: es necesario cargar primero el BLIP base y despues aplicar el adaptador con `PeftModel.from_pretrained`.

El entrenamiento se realizo sobre un dataset sintetico de captions de formas, conteo y color (48 imagenes, 44 filas de entrenamiento), con 24 pasos, batch size de 2, una perdida final de 0,3193 y un tiempo de entrenamiento de 260,7 segundos en CPU. El autor indica que el modelo conserva la capacidad general de BLIP mientras se adapta al conjunto sintetico de razonamiento visual, aunque lo califica explicitamente como demo-scale. No se documentan fases de RLHF, DPO ni otros procesos de alineacion.

## Capacidades

- Generacion de descripciones de imagenes (image captioning) en ingles mediante el pipeline image-to-text.
- Reconocimiento elemental de formas geometricas (triangulos, cuadrados), colores y conteos en el dominio sintetico de entrenamiento.
- Conservacion parcial de las capacidades generales de captioning heredadas de BLIP base.
- Inferencia en CPU gracias al tamano reducido del adaptador y del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision avanzada, audio ni modo thinking.
- Capacidades multilingues no disponibles.

## Casos de uso

- Prototipado de pipelines de image captioning en portatiles sin GPU: el adaptador se carga sobre BLIP base con PEFT y permite generar leyendas en CPU con un coste de memoria bajo.
- Educacion y demostraciones de fine-tuning con LoRA: el repositorio incluye codigo, generadores de datos, metricas y muestras de evaluacion, lo que sirve para ensenar el flujo completo de entrenamiento PEFT en recursos limitados.
- Clasificacion y descripcion de imagenes sinteticas de formas geometricas: util en tareas de vision basica, como contar figuras o identificar colores en imagenes generadas por programas.
- Generacion de texto alternativo basico para imagenes en entornos de bajos recursos: puede emplearse como punto de partida para describir imagenes sencillas sin depender de GPUs.
- Evaluacion comparativa de adaptadores LoRA: sirve como referencia para medir el impacto de un fine-tuning corto (24 pasos) frente al modelo base en tareas acotadas.
- Integracion en prototipos de accesibilidad o documentacion automatica: puede generar leyendas preliminares que despues se revisan manualmente, siempre con expectativas limitadas por el dominio de entrenamiento.
- Experimentacion academica sobre sobreajuste en datasets pequenos: las muestras de evaluacion del propio autor muestran errores de conteo, lo que lo convierte en un caso de estudio de los limites de entrenar con 44 imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye cuatro muestras de evaluacion cualitativa:

| Referencia | Prediccion |
|---|---|
| a picture of three red triangles on a black background | a picture of two red triangles on a black background |
| a picture of three red squares on a white background | a picture of two red squares on a white background |
| a picture of one yellow triangle on a gray background | a picture of two yellow triangles on a gray background |
| a picture of two red triangles on a black background | a picture of two red triangles on a black background |

Solo una de las cuatro muestras coincide exactamente con la referencia; los errores se concentran en el conteo de objetos.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un adaptador LoRA sobre BLIP base, los requisitos son los del modelo base mas el pequeno adaptador; el autor indica que el entrenamiento se hizo en CPU (Intel i7-1260P, 16 GB de RAM) sin GPU CUDA.
- GPU recomendadas: no disponibles. El modelo esta pensado para ejecucion en CPU; cualquier GPU consumer con memoria suficiente para BLIP base puede ejecutarlo, pero no se documentan configuraciones concretas.
- Cabe en consumer GPU: si, al ser un modelo de la categoria "tiny" y "cpu-friendly" segun sus etiquetas; no se especifica que GPU consumer concreta.
- Opciones de despliegue: transformers junto con peft (flujo documentado en la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato temporal es el tiempo de entrenamiento (260,7 segundos en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision BLIP Tiny (sbdhkfl/vision-blip-tiny) | Adaptador LoRA sobre BLIP base (tamano exacto no disponible) | No disponible | Sin benchmarks publicados; 1 de 4 muestras exactas en evaluacion cualitativa | BSD-3-Clause | Hugging Face, 0 descargas, 0 likes |
| Salesforce/blip-image-captioning-base | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| Otros modelos de image captioning | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenado con solo 44 imagenes sinteticas y 24 pasos: el rendimiento fuera del dominio de formas, colores y conteos es incierto y el propio autor lo califica como demo-scale.
- Las muestras de evaluacion muestran errores sistematicos en el conteo de objetos (predice "two" cuando hay "three" o "one").
- Riesgo de alucinacion en descripciones de imagenes fuera del dominio de entrenamiento, heredado del modelo base y agravado por el ajuste tan corto.
- Idiomas soportados no documentados; las unicas muestras disponibles estan en ingles.
- No se documentan sesgos especificos, pero al derivar de BLIP base puede heredar los sesgos del modelo original.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso, pero debe revisarse el cumplimiento de la licencia del modelo base Salesforce/blip-image-captioning-base.
- Para produccion se recomienda validar el modelo en el dominio concreto de aplicacion y considerar el uso directo de BLIP base o de adaptadores entrenados con datasets mayores.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbdhkfl/vision-blip-tiny
- Repositorio del proyecto Laptop AI Suite (codigo, datos, metricas y evaluacion): https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/Salesforce/blip-image-captioning-base
