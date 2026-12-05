# sujansharma2060/gemma-4-E2B-it-manual-abliterated

## Resumen

El modelo `sujansharma2060/gemma-4-E2B-it-manual-abliterated` es una variante modificada (abliterated) de un modelo de la familia Gemma 4, publicada por el usuario sujansharma2060 en Hugging Face. Por el identificador y las etiquetas, se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar imagenes y texto de entrada y generar texto, con un total de 5.104.297.539 parametros segun los pesos en safetensors. El sufijo "it" sugiere una version afinada para instrucciones (instruction-tuned) y "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir la tendencia del modelo a negarse a responder determinadas peticiones.

La model card publicada es la plantilla autogenerada por Hugging Face y no contiene informacion real sobre el modelo: no se especifican desarrolador, licencia, idiomas, datos de entrenamiento ni resultados de evaluacion. Por tanto, la mayor parte de los datos tecnicos de esta ficha deben considerarse no disponibles o inferidos a partir del identificador y de las etiquetas del repositorio, no confirmados por el autor.

El modelo es relevante principalmente como ejemplo de las practicas de "abliteration" sobre modelos abiertos: modificaciones de pesos que buscan eliminar el comportamiento de rechazo sin reentrenamiento completo. Al no existir documentacion tecnica, su uso en produccion exige una evaluacion propia y cautela sobre licencia, sesgos y calidad real del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4; detalles no disponibles |
| Parametros totales | 5.104.297.539 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 10,2 GB) |

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la model card. Por las etiquetas (`gemma4`, `image-text-to-text`) y el pipeline declarado, se trata de un modelo de la familia Gemma 4 con capacidad de procesar entradas de imagen y texto, presumiblemente con un codificador visual acoplado a un decoder de lenguaje de tipo transformer. El numero de parametros (aproximadamente 5,1 mil millones) es consistente con una variante de tamano medio dentro de la familia.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las tecnicas de alineacion aplicadas. El sufijo "abliterated" indica que se ha realizado una modificacion post-entrenamiento de los pesos para reducir las direcciones de activacion asociadas al rechazo de peticiones; sin embargo, el autor no documenta el metodo concreto, los datos utilizados ni el alcance de la modificacion. La model card no incluye ningun detalle sobre el procedimiento de entrenamiento ni sobre hiperparametros.

## Capacidades

- Generacion de texto conversacional, presumiblemente con soporte multi-turno por el sufijo "it".
- Procesamiento de imagenes y texto (pipeline image-text-to-text), lo que permite tareas de descripcion de imagenes y respuesta a preguntas visuales.
- Capacidad de razonamiento y codigo: no confirmada por documentacion del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo "thinking" u otras capacidades especiales: no disponible.
- Comportamiento "abliterated": se espera una reduccion de las negativas a responder, pero no esta cuantificado ni documentado.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo puede recibir imagenes y texto y generar respuestas, lo que permite construir demos de descripcion de imagenes o VQA en entornos de investigacion, siempre que se valide su calidad con datos propios.
- Investigacion sobre abliteration: util como objeto de estudio para comparar el comportamiento de rechazo y la calidad de respuesta frente al modelo base original, en trabajos de interpretabilidad y seguridad.
- Generacion de texto asistida en local: con 5,1 mil millones de parametros y pesos en safetensors, puede desplegarse en GPUs de gama alta para tareas de generacion de texto en entornos controlados.
- Experimentos de ajuste fino: al ser un checkpoint completo en transformers, sirve como punto de partida para fine-tuning supervisado en dominios concretos, previa verificacion de la licencia.
- Evaluacion de sesgos y seguridad: permite estudiar como la ablacion afecta a la tasa de respuestas daninas o sesgadas en comparacion con el modelo original.
- Docencia y formacion: ejemplo practico de publicacion de modelos derivados en Hugging Face y de los riesgos de falta de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 10-11 GB solo para los pesos, mas overhead de activaciones y del codificador visual; en la practica se recomiendan 16-24 GB.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas con herramientas como llama.cpp o AutoGPTQ a partir de los safetensors, con la perdida de calidad que ello implique.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia comoda en precision completa o media.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizacion a 8 bits, aunque no hay versiones cuantizadas oficiales.
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI si el modelo es compatible con ellos (no confirmado), llama.cpp/Ollama solo tras conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sujansharma2060/gemma-4-E2B-it-manual-abliterated | ~5,1 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Gemma 4 E2B it (modelo base presumible) | ~5,1 B (no confirmado) | no disponible | no disponible | no confirmado |
| Modelos abliterated de la comunidad (p. ej. variantes de Llama o Mistral) | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card autogenerada sin informacion real: no hay datos de entrenamiento, evaluacion, licencia ni idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue.
- Riesgo elevado de alucinacion: al no haber evaluacion publicada, no se conoce la fiabilidad factual del modelo.
- La abliteration puede degradar la calidad general y aumentar la probabilidad de respuestas inapropiadas o daninas; no se ha documentado el impacto.
- Sesgos desconocidos: sin informacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Sin garantias de soporte ni mantenimiento: repositorio con 0 descargas y 0 likes, actualizado una sola vez.
- Compatibilidad con tooling no confirmada: no hay garantia de que funcione con vLLM, TGI u otros servidores de inferencia.
- Uso en produccion desaconsejado sin una evaluacion propia exhaustiva de calidad, seguridad y licencia.

## Enlaces

- Hugging Face: https://huggingface.co/sujansharma2060/gemma-4-E2B-it-manual-abliterated
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
