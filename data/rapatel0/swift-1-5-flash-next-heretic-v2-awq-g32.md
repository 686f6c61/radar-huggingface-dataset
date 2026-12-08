# rapatel0/Swift-1.5-Flash-Next-Heretic-v2-AWQ-g32

## Resumen

Swift-1.5-Flash-Next-Heretic-v2-AWQ-g32 es una cuantizacion de 4 bits del modelo jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic, publicada por el usuario rapatel0 en Hugging Face. Se trata de un derivado de la familia Qwen (segun el tag interno `qwen4_exp`) sometido a un proceso de "abliteracion" o "des-hermanamiento" (heretic), una tecnica de fine-tuning que elimina selectivamente la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo ante peticiones que normalmente bloquearia. El resultado se ha cuantizado con AWQ en grupos de 32 para reducir el peso de los pesos originales.

El modelo se distribuye unicamente en formato cuantizado de 4 bits (AWQ, con tags que tambien mencionan GPTQ), lo que sugiere que el autor genero los pesos con una herramienta de cuantizacion post-entrenamiento y los subio sin publicar la version completa en fp16/bf16. El repositorio ocupa 137,1 GB, un tamano considerable para una cuantizacion de 4 bits, lo que apunta a un modelo de base de gran escala (probablemente en el rango de decenas o centenares de miles de millones de parametros, aunque el dato exacto no se especifica).

La relevancia de esta ficha es limitada pero real: se trata de un modelo derivado, con cero descargas y cero likes en el momento de la consulta, acceso restringido (gated) y una licencia compuesta (swift-open-license-1.0 y qwen-community-license-1.0) que impone condiciones adicionales. Es un ejemplo tipico de publicacion de la comunidad sobre un modelo base de terceros, sin model card detallada ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen, tag `qwen4_exp`); detalles exactos no disponibles |
| Parametros totales | no disponible (repo de 137,1 GB en 4 bits, tamano de base no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits AWQ con group size 32 (tag `awq`, `gptq`, `4-bit`) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0-and-qwen-community-license-1.0 |
| Formato de pesos | safetensors (cuantizado AWQ) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder-only de la familia Qwen, segun el tag `qwen4_exp` y el nombre del modelo base (jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic). No se dispone de informacion sobre el numero de capas, dimension del modelo, numero de cabezas de atencion ni mecanismos de atencion especificos (si usa atencion lineal, sliding window o atencion completa). Tampoco se documenta el numero de tokens de entrenamiento ni la composicion del dataset.

El proceso de "heretic" (abliteracion) aplicado por el autor del modelo base consiste en identificar la direccion de activacion asociada al comportamiento de rechazo y restarla de las activaciones durante el fine-tuning, de modo que el modelo pierde parte de su alineamiento de seguridad. Esta tecnica se aplica tipicamente con un conjunto de datos de calibracion y un objetivo de perdida que penaliza las respuestas de rechazo, pero los detalles concretos de este modelo no estan publicados. La cuantizacion AWQ con group size 32 fue aplicada por rapatel0 sobre los pesos resultantes; no se indica si se uso calibracion con un dataset especifico ni la herramienta exacta (AutoAWQ, llm-awq u otra).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible, pero plausible dado el linaje Qwen; no se documenta.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Efecto de la abliteracion: se espera una reduccion de las negativas del modelo ante peticiones que el modelo base rechazaria, aunque el grado exacto no esta cuantificado.

## Casos de uso

- Experimentacion en investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazo y a la calidad de las respuestas en comparacion con el modelo base, util para trabajos academicos sobre robustez de salvaguardas.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas sensibles donde el modelo base podria negarse; adecuado por la reduccion de rechazos, aunque requiere revision humana.
- Prototipado de chatbots conversacionales: el pipeline de text-generation y la naturaleza conversacional permiten integrarlo en demos de atencion al cliente o asistentes, siempre que se acepte la licencia y se anada una capa de moderacion propia.
- Evaluacion comparativa de cuantizaciones: al ser una version AWQ g32, sirve para medir la perdida de calidad frente a los pesos originales en tareas de generacion libre, util para equipos que estudian tecnicas de cuantizacion.
- Generacion de datos sinteticos para fine-tuning: puede emplearse para producir corpus de texto diverso en pipelines de destilacion o aumento de datos, con filtrado posterior de calidad y seguridad.
- Despliegue en infraestructura con VRAM limitada: la cuantizacion de 4 bits reduce el footprint frente a fp16, lo que permite servir el modelo en GPUs de gama alta consumer o en nodos con menos memoria, aunque el tamano del repo (137,1 GB) sugiere que sigue requiriendo hardware considerable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo de 137,1 GB en 4 bits sugiere que los pesos ocupan del orden de esa cifra, por lo que se necesitan multiples GPUs o nodos con memoria agregada muy superior a la de una sola GPU consumer.
- GPU recomendadas: no disponible; por el tamano, cabe esperar A100/H100 de 80 GB en configuraciones multi-GPU o GPUs con NVLink, pero no esta confirmado.
- Cabe en consumer GPU: improbable en una sola RTX 4090 (24 GB) o similar dado el tamano del repo; no confirmado.
- Opciones de despliegue: al ser AWQ, es compatible con vLLM, AutoAWQ y potencialmente con llama.cpp si se convierte a GGUF (no confirmado). TGI no soporta AWQ de forma nativa en todas las versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Flash-Next-Heretic-v2-AWQ-g32 (este) | no disponible | no disponible | AWQ 4 bits g32 | swift-open-1.0 + qwen-community-1.0 | Gated, 0 descargas |
| jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic (base) | no disponible | no disponible | sin cuantizar (presumiblemente) | no disponible | publico |
| Qwen oficial (familia) | variable | variable | multiple | qwen-community-1.0 | publico |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina parte del alineamiento de seguridad: el modelo puede generar contenido que el modelo base rechazaria, lo que exige moderacion externa en cualquier despliegue publico.
- Riesgo elevado de alucinacion: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la fidelidad factual.
- Ausencia de model card detallada: no se documentan datos de entrenamiento, idiomas, contexto ni limitaciones conocidas.
- Licencia compuesta restrictiva: la swift-open-license-1.0 y la qwen-community-license-1.0 imponen condiciones que deben revisarse antes de uso comercial; el acceso esta restringido (gated) y requiere aceptar terminos en Hugging Face.
- Modelo derivado de terceros: la calidad y el comportamiento dependen enteramente del modelo base jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic, cuyas garantias no estan verificadas.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni validacion por la comunidad.
- La cuantizacion AWQ g32 puede degradar la calidad frente a los pesos originales, especialmente en tareas de razonamiento y codigo; no se han publicado evaluaciones de esta degradacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapatel0/Swift-1.5-Flash-Next-Heretic-v2-AWQ-g32
- Modelo base: https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
