# zp2130/qwen3-30m-tinystories-final

## Resumen

Qwen3-30M TinyStories Pretrained (FP16) es un modelo de generacion de texto de muy pequeno tamano (aproximadamente 34,7 millones de parametros) derivado de la arquitectura Qwen3 y ajustado sobre el conjunto de datos TinyStories. Lo publica el usuario zp2130 en Hugging Face, tomando como base el modelo Mostafa8Mehrabi/qwen3-30m-fp16, y se distribuye bajo licencia Apache 2.0 en formato safetensors y fp16.

El modelo esta disenado para generar historias infantiles sencillas y contenido apto para ninos, un caso de uso habitual en investigacion sobre modelos de lenguaje de escala reducida. Su interes practico radica en que cabe en cualquier GPU de consumo e incluso en CPU, lo que permite experimentar con generacion de texto, fine-tuning y despliegue local sin apenas recursos.

La informacion publicada es escasa: no se detallan la longitud de contexto, los idiomas soportados ni resultados de benchmarks. La model card documenta unicamente la perdida final de entrenamiento (1,5244) y de validacion (1,5602) tras 3 epocas en precision FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia Qwen) |
| Parametros totales | 34.677.920 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer de la familia Qwen3 en una variante de 30 millones de parametros, heredada del modelo base Mostafa8Mehrabi/qwen3-30m-fp16. No se han publicado detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni innovaciones tecnicas especificas.

El entrenamiento se realizo en un entorno de notebook con precision FP16, sobre el dataset TinyStories (historias infantiles sencillas), durante 3 epocas, con un tamano de lote de 128, una tasa de aprendizaje de 5e-05, longitud maxima de 512 tokens y 8 procesos. La perdida final de entrenamiento fue de 1,5244 y la de validacion de 1,5602. No se documenta el numero total de tokens de entrenamiento (el campo de muestras aparece como -1) ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto en dominio restringido: historias infantiles y relatos sencillos.
- Generacion de contenido apto para ninos, segun la model card.
- Aplicaciones educativas y de escritura creativa basica.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- No se documentan capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Generacion de cuentos infantiles: el modelo produce relatos cortos y sencillos aptos para ninos, aprovechando su entrenamiento especifico en TinyStories.
- Prototipado y experimentacion educativa: por su tamano (34,7 M de parametros) y su licencia Apache 2.0, es adecuado para ensenar conceptos de generacion de texto y fine-tuning en cursos o talleres.
- Despliegue en entornos con recursos limitados: cabe en CPU o en GPUs de consumo, lo que permite ejecutar inferencia local sin infraestructura dedicada.
- Generacion de datos sinteticos simples: puede utilizarse para crear corpus de historias cortas en tareas de investigacion sobre modelos pequenos.
- Pruebas de pipelines de transformers y text-generation-inference: el modelo es compatible con la libreria transformers y con endpoints, por lo que sirve para validar integraciones.
- Base para fine-tuning posterior: al ser un modelo base preentrenado en FP16, puede ajustarse a dominios concretos con conjuntos de datos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 1,5244 |
| Perdida final de validacion | 1,5602 |
| Epocas | 3 |
| Precision | FP16 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (34,7 M de parametros), aproximadamente 70 MB solo de pesos.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 4090, A100 o H100; el modelo es sobredimensionado para estas tarjetas y puede ejecutarse en GPUs de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base es Mostafa8Mehrabi/qwen3-30m-fp16, del que este es un fine-tuning sobre TinyStories.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zp2130/qwen3-30m-tinystories-final | 34,7 M | no disponible | Apache 2.0 | Hugging Face |
| Mostafa8Mehrabi/qwen3-30m-fp16 (base) | ~30 M | no disponible | no disponible | Hugging Face |
| Mostafa8Mehrabi/qwen3-30m-tinystories-checkpoints | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse en TinyStories, el modelo esta sesgado hacia un registro narrativo infantil y vocabulario simple.
- Riesgo de alucinacion: alto en tareas fuera de dominio; no es fiable para hechos, codigo, matematicas ni conocimiento general.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada (el entrenamiento uso max_length de 512) y los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset TinyStories.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, no se han publicado benchmarks y la model card contiene una discrepancia entre el ID del repositorio y el ejemplo de uso (que referencia a Mostafa8Mehrabi/qwen3-30m-tinystories-final). No se recomienda su uso en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zp2130/qwen3-30m-tinystories-final
- Modelo base: https://huggingface.co/Mostafa8Mehrabi/qwen3-30m-fp16
- Checkpoints de entrenamiento: https://huggingface.co/Mostafa8Mehrabi/qwen3-30m-tinystories-checkpoints
