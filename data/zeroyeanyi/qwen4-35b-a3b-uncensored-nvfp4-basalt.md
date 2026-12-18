# ZeroYeanyi/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un paquete de modelo en formato `.basalt` (un unico archivo de 41,11 GiB) creado por el usuario ZeroYeanyi para el motor de inferencia Basalt. Se obtiene por conversion del checkpoint `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 4.000 millones activos por token.

La propuesta principal es el rendimiento en hardware de gama consumer con poca VRAM: el autor reporta 150-200 tokens por segundo en una GPU NVIDIA Blackwell de 12 GB (RTX 5070 Ti Laptop) acompanada de 32 GB de RAM, gracias a que el paquete incluye pesos en NVFP4, una capa de borrador MTP para decodificacion especulativa y un codificador visual. La variante "Uncensored" implica que se han reducido o eliminado las capas de rechazo del modelo original, algo relevante para quien necesite respuestas sin filtros editoriales, pero tambien un riesgo importante en produccion.

El modelo esta orientado a generacion de texto en chino e ingles, con capacidad de vision opcional, y su licencia (DealignAI Community Model License v0.3) permite uso personal, de investigacion y comercial interno, pero exige un acuerdo separado con DealignAI para ofrecer inferencia alojada a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 40 capas, 256 expertos con 8 activos por token, PLE de ancho 128 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 4.000 millones (4B, segun el nombre A3B del checkpoint) |
| Longitud de contexto | Hasta 131.072 tokens (valor usado en el ejemplo de despliegue con `--max-context 131072`) |
| Tipos de cuantizacion | NVFP4 para pesos de expertos y KV cache; int8 para la cabeza de salida; FP8 para proyecciones |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | DealignAI Community Model License v0.3 (modelo base Qwen4-35B-A3B bajo Apache 2.0) |
| Formato de pesos | `.basalt` (archivo unico propietario del motor Basalt), con pesos NVFP4, GGUF interno para tensores residuales, capa MTP y torre de vision |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas y 256 expertos, de los cuales se activan 8 por token. El checkpoint original ha sido cuantizado a NVFP4 (formato de 4 bits con escalado por bloque disenado para las instrucciones FP4 de las GPU Blackwell, sm_120). El paquete `.basalt` no modifica los valores de los pesos: es una conversion de formato que reorganiza los tensores en secciones diferenciadas (dense, experts con su layout de bloques, tensores GGUF para el resto del modelo de lenguaje, cabeza int8 y proyecciones FP8).

El paquete anade dos componentes que no estan presentes en un GGUF convencional: una capa MTP (Multi-Token Prediction) usada como borrador para decodificacion especulativa, activada con `--spec 8`, y una torre de vision con su proyeccion, activable con `--vision dynamic`. La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en la documentacion consultada. La variante "Uncensored" procede de DealignAI, que en su model card original indica que se ha trabajado sobre el modelo Qwen4-35B-A3B oficial (Apache 2.0) para reducir los mecanismos de rechazo.

## Capacidades

- Generacion de texto en chino e ingles con contexto largo (hasta 131.072 tokens).
- Razonamiento de multiples pasos y conversaciones multi-turno extensas.
- Generacion y comprension de codigo (heredada de la familia Qwen4, aunque no hay benchmarks publicados para esta variante concreta).
- Capacidad de vision opcional: el paquete incluye torre de vision y proyeccion, activables mediante `--vision dynamic` en el motor Basalt (consume VRAM adicional).
- Decodificacion especulativa mediante capa MTP integrada (`--spec 8`), que acelera la generacion en el motor Basalt.
- Respuestas sin filtros editoriales gracias al ajuste "Uncensored" del checkpoint original.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion disponible; debe considerarse no disponible.

## Casos de uso

- Asistente de escritura bilingue chino-ingles en portatil con GPU de 12 GB: el modelo cabe en el presupuesto de VRAM indicado (pico de ~11 GiB) y ofrece 150-200 tok/s en hardware equivalente a una RTX 5070 Ti Laptop, lo que permite redaccion interactiva de articulos, correos y resumenes largos sin depender de la nube.
- Analisis de documentos extensos: con 131.072 tokens de contexto, puede procesar informes tecnicos, contratos o libros completos en una sola pasada para extraccion de datos, resumenes estructurados o preguntas y respuestas sobre el contenido.
- Investigacion sobre seguridad y alineamiento: al ser una variante "Uncensored", sirve para estudiar el comportamiento de modelos sin rechazo, comparar tasas de cumplimiento de peticiones sensibles y evaluar riesgos antes de desplegar variantes filtradas.
- Prototipado local de agentes conversacionales: la capa MTP integrada y el motor Basalt permiten iterar rapidamente sobre prompts y flujos multi-turno en una maquina de desarrollo, sin costes de API.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse completamente en local, es adecuado para equipos que no pueden enviar codigo propietario a servicios externos, con la advertencia de que no hay benchmarks publicados que confirmen su calidad en programacion.
- Transcripcion visual asistida (con `--vision dynamic` activado): descripcion de capturas, extraccion de texto de imagenes o analisis de diagramas en un flujo multimodal local, aceptando el coste adicional de VRAM.
- Evaluacion comparativa de cuantizaciones NVFP4 frente a GGUF: util para ingenieros que quieran medir el rendimiento real de FP4 en Blackwell frente a llama.cpp en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El autor solo publica mediciones de rendimiento de inferencia en su plataforma de pruebas:

| Metrica | Valor medido |
|---|---|
| Decode, salidas largas (6K+ tokens) | 155-165 tok/s |
| Decode, salidas medias (1K-3.500 tokens) | 170-195 tok/s |
| Decode, salidas cortas (<200 tokens) | 210-260 tok/s |
| Prefill | 200-900 tok/s (segun longitud del prompt) |
| VRAM pico | ~11 GiB |
| Memoria del proceso (RSS) | ~16,7 GiB |

Plataforma de prueba: RTX 5070 Ti Laptop (12 GB, core +200 MHz, memoria +1000 MHz), Intel Core Ultra 9 275HX, 32 GB DDR5-5600. El autor advierte que la velocidad de decode depende sobre todo del ancho de banda de memoria y de la CPU, no de la GPU, porque aproximadamente la mitad de los expertos residen en RAM y se calculan en CPU. En plataformas con memoria a 4800-5200 MT/s espera un 10-20 % menos; en CPU de bajo consumo (125H, 155H), hasta un 30-40 % menos.

## Requisitos de hardware

- VRAM: minimo 12 GB para el modo texto con `--expert-cache auto`; el pico medido es de ~11 GiB. Activar vision o abrir muchas aplicaciones que consuman VRAM puede impedir cargar todos los bloques de expertos y degradar gravemente la velocidad.
- RAM: al menos 32 GB; el proceso ocupa ~16,7 GiB de RSS en el escenario de prueba.
- GPU compatibles: solo NVIDIA Blackwell (sm_120), es decir, RTX 50 Series y DGX Spark. Las GPU Ampere y Ada (RTX 30 y 40) no pueden ejecutar este paquete porque Basalt depende de las instrucciones FP4 de Blackwell.
- CPU: el rendimiento depende fuertemente de la CPU y de la memoria; se recomienda memoria DDR5 a 5600 MT/s o superior con perfiles XMP activados.
- Despliegue: unicamente mediante el motor Basalt (licencia MIT), con el comando `basalt serve` documentado en la model card. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI con este formato `.basalt`.
- Latencia y throughput: segun las cifras del autor, 150-260 tok/s de decode y 200-900 tok/s de prefill en la plataforma de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt (este) | 35B totales / ~4B activos | 131.072 | `.basalt` (NVFP4) | DealignAI Community v0.3 | Solo Blackwell; 12 GB VRAM + 32 GB RAM; MTP y vision integrados |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B totales / ~4B activos | no disponible | Checkpoint NVFP4 | DealignAI Community v0.3 | Checkpoint de origen; requiere motor compatible con NVFP4 |
| Qwen/Qwen4-35B-A3B | 35B totales / ~4B activos | no disponible | Safetensors | Apache 2.0 | Modelo base oficial, sin ajuste "uncensored" |
| Versiones GGUF del mismo modelo (mencionadas por el autor) | 35B totales / ~4B activos | no disponible | GGUF | segun checkpoint de origen | Ejecutables con llama.cpp; el autor indica que son mas lentas que este paquete en Blackwell de 12 GB |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas de razonamiento o codigo frente a estos u otros modelos de tamano similar.

## Limitaciones y advertencias

- El ajuste "Uncensored" reduce los filtros de seguridad del modelo base; puede producir contenido sensible, ofensivo o inseguro y no es apto para aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones publicadas de fidelidad factual para esta variante.
- Cobertura linguistica limitada a chino e ingles; el rendimiento en castellano no esta documentado.
- Restriccion de hardware severa: requiere GPU NVIDIA Blackwell (sm_120); no funciona en Ampere ni Ada, lo que excluye la mayoria de GPU de generaciones anteriores.
- Restriccion de licencia: el uso comercial interno esta permitido, pero ofrecer inferencia alojada a terceros exige un acuerdo separado con DealignAI.
- Dependencia total del motor Basalt: el formato `.basalt` es propietario y no es portable a otros motores de inferencia.
- En entornos de 12 GB de VRAM, la apertura de otras aplicaciones que consuman GPU puede impedir cargar todos los expertos y provocar caidas drasticas de velocidad.
- El rendimiento depende criticamente de la memoria RAM y la CPU; en portatiles con memoria a 4800 MT/s o CPU de bajo consumo la velocidad puede reducirse entre un 10 % y un 40 %.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que no existe validacion independiente de la comunidad sobre la integridad o el comportamiento del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroYeanyi/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Checkpoint de origen: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia DealignAI Community v0.3: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://basalt.jgulfo.com
