# pebble-labs/Pebble-50M-Chat-beta

## Resumen

Pebble-50M-Chat-beta es un modelo de lenguaje conversacional de pequeno tamano (aproximadamente 49,3 millones de parametros) publicado por pebble-labs como un fork o redistribucion del modelo `bascilly-experimental/Pebble-50M-Chat-beta` de bascilly AI. Segun las etiquetas del repositorio, emplea una arquitectura basada en Mamba2 (modelo de espacio de estados, no un transformer clasico), lo que lo situa en la familia de arquitecturas lineales con coste de atencion reducido frente a los transformers tradicionales.

El modelo esta orientado a tareas de chat y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificacion. Su tamano reducido lo hace adecuado para experimentacion, despliegue en entornos con recursos muy limitados y prototipado rapido de asistentes conversacionales, aunque su capacidad queda muy lejos de los modelos de gran escala.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, la model card es practicamente vacia (solo una linea de atribucion a bascilly AI) y no se han publicado datos de entrenamiento, benchmarks ni idiomas soportados. La informacion disponible es, por tanto, muy escasa y muchas especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (modelo de espacio de estados, segun tags del repo) |
| Parametros totales | 49.334.448 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

La unica informacion sobre la arquitectura proviene de las etiquetas del repositorio, que incluyen `mamba2`, `pebble` y `bascilly-ai`. Mamba2 es una arquitectura de espacio de estados (state space model, SSM) que sustituye la atencion cuadratica de los transformers por una recurrencia estructurada con coste lineal en la longitud de secuencia. El repositorio incluye `custom_code`, lo que indica que la carga del modelo requiere codigo personalizado y no funciona con `AutoModel` estandar sin confiar en el codigo remoto del autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF, DPO o fine-tuning supervisado, ni sobre innovaciones tecnicas adicionales. La model card no aporta ningun detalle mas alla de la atribucion a bascilly AI y la mencion "LET IT RAIN pebbles". No se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto conversacional: el nombre del modelo ("Chat") y su pipeline orientado a dialogo sugieren capacidad de mantener conversaciones, aunque no hay documentacion que lo confirme con ejemplos.
- Razonamiento y codigo: no disponible; no hay evidencia publicada de capacidades especificas en matematicas, codigo o razonamiento multi-paso.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en el repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Dado su tamano (49M de parametros), es razonable esperar capacidades muy limitadas en tareas complejas, pero esto no esta documentado por el autor.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo cabe en cualquier GPU consumer e incluso en CPU, por lo que sirve para validar pipelines de chat antes de escalar a modelos mayores.
- Experimentacion con arquitecturas Mamba2: investigadores pueden estudiar el comportamiento de un SSM pequeno en tareas de dialogo y compararlo con transformers de tamano equivalente.
- Educacion y docencia: util para explicar el funcionamiento interno de modelos de espacio de estados y para ejercicios de fine-tuning con recursos minimos.
- Despliegue en dispositivos de borde: con 49M de parametros, es viable en Raspberry Pi, moviles o entornos embebidos para tareas de generacion de texto muy acotadas.
- Generacion de respuestas cortas en sistemas de FAQ: puede emplearse como clasificador o generador de respuestas plantilla en dominios restringidos, siempre con validacion humana.
- Base para fine-tuning especifico: al ser Apache 2.0 y pequeno, sirve como punto de partida para ajustar un modelo de dominio concreto (soporte, formularios, extraccion simple) con coste de entrenamiento bajo.
- Pruebas de infraestructura de inferencia: util para validar despliegues con llama.cpp, Ollama o vLLM en entornos de CI antes de pasar a modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 49,3M de parametros, en FP16 ocupa aproximadamente 0,1 GB de pesos; en cuantizacion de 8 bits alrededor de 0,05 GB. El coste real dependera del contexto y del codigo de inferencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: al requerir `custom_code` y arquitectura Mamba2, el soporte en llama.cpp, Ollama o vLLM no esta garantizado; habria que verificar la compatibilidad con la implementacion oficial de Mamba2. Transformers con `trust_remote_code=True` es la via mas probable.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-50M-Chat-beta | 49,3M | no disponible | Mamba2 | Apache 2.0 | Hugging Face (0 descargas) |
| Modelos de chat pequenos tipo TinyLlama | ~1,1B | 2.048 tokens | Transformer | Apache 2.0 | Amplia |
| Modelos de chat pequenos tipo SmolLM | 135M-1,7B | 2.048+ tokens | Transformer | Apache 2.0 | Amplia |

No se dispone de datos de rendimiento de Pebble-50M-Chat-beta que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Informacion practicamente inexistente: la model card no documenta entrenamiento, datos, idiomas ni evaluacion, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo elevado de alucinacion: con 49M de parametros, la capacidad de generar texto factual y coherente es muy limitada.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden identificar sesgos conocidos.
- Limitaciones de contexto e idioma: no se declaran, por lo que se desconoce su ventana efectiva y los idiomas en los que fue entrenado.
- Requiere `custom_code`: la carga del modelo implica ejecutar codigo del autor, lo que supone un riesgo de seguridad en entornos de produccion; conviene auditar el codigo antes de usarlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base pertenece a bascilly-experimental y conviene verificar la cadena de atribucion.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- No apto para produccion sin evaluacion previa: no hay evidencia de calidad suficiente para tareas criticas.

## Enlaces

- Hugging Face: https://huggingface.co/pebble-labs/Pebble-50M-Chat-beta
- Modelo base: https://huggingface.co/bascilly-experimental/Pebble-50M-Chat-beta
- No se han encontrado en la busqueda web enlaces relevantes al modelo; los resultados obtenidos corresponden al reloj Pebble y no guardan relacion con este modelo de IA.
