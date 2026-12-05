# NeosQ/Qwen4-35B-A3B-Uncensored-oQe-MLX

## Resumen

Qwen4-35B-A3B-Uncensored-oQe-MLX es una cuantizacion en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" del Qwen4-35B-A3B de Alibaba. El autor de esta conversion es NeosQ, que emplea la herramienta oMLX v0.8.5 y su modo de cuantizacion mixta oQe para generar tres niveles de compresion (4, 6 y 8 bits) orientados a Apple Silicon. El modelo base es un transformer con arquitectura MoE de 35 000 millones de parametros totales y 3 000 millones activos por token, con capacidad multimodal image-text-to-text y una ventana de contexto de 1 048 576 tokens.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de gran contexto, un proceso de "abliteracion" que elimina el comportamiento de rechazo del modelo original (el autor del modelo base reporta una reduccion de 97/100 a 2/100 en tasa de rechazo) y una cuantizacion mixta con preservacion del cabezal MTP (multi-token prediction) para decodificacion especulativa. Todo ello empaquetado para ejecutarse en Macs con memoria unificada de 48 GB en adelante.

El repositorio ocupa 5,0 GB y contiene tres subdirectorios de pesos (oQ4e-mtp, oQ6e-mtp, oQ8e-mtp) que van de 32,8 GiB a 57,8 GiB en disco. La licencia es Apache 2.0, heredada del Qwen4-35B-A3B original. No se han publicado resultados de benchmarks estandar en la informacion disponible; el autor solo aporta mediciones de velocidad de decodificacion en hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion GDN, hiperconexiones y cabezal MTP; torre visual para image-text-to-text |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) por token |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | MLX mixta oQe en 4, 6 y 8 bits (grupos g32, g64, g128 segun componente); pesos en safetensors |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con codigo Python personalizado para tokenizador y plantilla de chat |
| Tamano del repositorio | 5,0 GB (metadatos); pesos por nivel: 32,8 / 45,4 / 57,8 GiB |
| Expertos por capa | 256, en 40 capas (31 488 expertos totales) |
| Cabezal MTP | Si, preservado en 8 bits en las tres variantes |
| Torre visual | Si, 333 tensores en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 40 capas y 256 expertos enrutados por capa, de los cuales solo se activa una fraccion por token, resultando en 3 000 millones de parametros activos sobre 35 000 millones totales. Incorpora proyecciones de atencion GDN (probablemente una variante de atencion lineal o gated), un mecanismo de hiperconexiones con mezcladores dedicados, expertos compartidos y un cabezal de prediccion multi-token (MTP) que actua como decodificador especulativo nativo. La torre visual, compuesta por 333 tensores, habilita la entrada de imagenes junto con texto.

El proceso de cuantizacion de NeosQ no es uniforme: asigna bits segun la sensibilidad medida por capa y refina los parametros de escala y sesgo mediante minimos cuadrados ponderados por una imatrix generada con 1024 muestras de 512 tokens del dataset oqe_code_multilingual. Se cubrieron 31 476 de los 31 488 expertos (99,96 %) y se realizo una ronda final de reajuste de 722 tensores orientada al error de salida de capa, con reducciones del error de Hessian del 8,8 %, 10,1 % y 10,7 % para las variantes de 4, 6 y 8 bits respectivamente. Los tensores de enrutamiento se mantienen en BF16 en las tres variantes para no degradar la seleccion de expertos. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino, con modo de razonamiento configurable mediante `reasoning_effort` (off, low, high, xhigh).
- Razonamiento multi-paso y modo "thinking" nativo, desactivable por peticion.
- Generacion de codigo y texto estructurado, con soporte para contextos de al menos 16 000 tokens en las pruebas del autor.
- Entrada multimodal image-text-to-text: la torre visual procesa imagenes (verificada con PNG de 16x16 en las pruebas de validacion).
- Decodificacion especulativa mediante cabezal MTP, con profundidad ajustable (`mtp_fixed_depth`), que acelera la generacion en tareas predecibles como codigo.
- Capacidad de contexto largo: 1 048 576 tokens declarados, con tablas n-gram de 12,8 GB integradas para mejorar la coherencia en ventanas extensas.
- Comportamiento "uncensored": el proceso de abliteracion elimina la mayor parte de los rechazos del modelo original (segun el autor del modelo base, de 97/100 a 2/100).
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistencia de programacion en local sobre Apple Silicon: con 16 000 tokens de codigo como contexto y MTP en profundidad 2, el modelo alcanza 165,7 tok/s en un M5 Max de 128 GB, lo que lo hace viable para autocompletado y generacion de modulos con tests en un flujo de trabajo de escritorio.
- Generacion de documentacion tecnica y textos largos: la ventana de 1 048 576 tokens permite procesar repositorios completos o manuales extensos sin truncar; se recomienda desactivar MTP en tareas de escritura libre, donde el autor mide hasta un 23 % de penalizacion con profundidad 3.
- Analisis de imagenes y texto combinados: la torre visual en BF16 permite describir capturas, diagramas o interfaces y generar documentacion o respuestas a partir de ellas, con la ventaja de ejecucion completamente local.
- Prototipado de agentes conversacionales sin censura para investigacion: util para estudiar comportamiento de modelos ante peticiones sensibles en entornos controlados, con la advertencia de que la abliteracion reduce los rechazos y exige capas de proteccion propias.
- Procesamiento de corpus bilingues ingles-chino: el soporte nativo de ambos idiomas y el contexto largo lo hacen adecuado para traduccion, resumen y extraccion de informacion en documentos mixtos.
- Despliegue de un servidor OpenAI-compatible local: mediante `omlx serve` se expone un endpoint `/v1/chat/completions` que permite integrar el modelo en herramientas existentes sin depender de la nube, con control de costes y privacidad.
- Investigacion sobre cuantizacion mixta: el repositorio incluye el informe de calibracion (`oq_imatrix_report.json`) con el detalle de 785 matrices, lo que permite reproducir y auditar el proceso de cuantizacion para estudios academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente aporta mediciones de velocidad de decodificacion realizadas en un Mac Studio con Apple M5 Max de 128 GB, macOS 27 y oMLX v0.8.5, con salidas de 1499 tokens y tabla n-gram en memoria:

| Variante | Tarea | MTP off | Profundidad 2 | Profundidad 3 |
|---|---|---:|---:|---:|
| oQ4e-mtp | Redaccion en chino, temp. 0,7 | 130,7 | 127,0 | 116,5 |
| oQ4e-mtp | Codigo con 16k tokens de contexto, temp. 0,2 | 118,4 | 165,7 | 160,2 |
| oQ6e-mtp | Redaccion en chino, temp. 0,7 | 112,4 | 100,8 | 86,8 |
| oQ6e-mtp | Codigo con 16k tokens de contexto, temp. 0,2 | 94,4 | 121,5 | 129,9 |
| oQ8e-mtp | Redaccion en chino, temp. 0,7 | 103,7 | 101,2 | 81,6 |
| oQ8e-mtp | Codigo con 16k tokens de contexto, temp. 0,2 | 90,8 | 123,6 | 107,9 |

Unidades en tok/s. El autor advierte que son mediciones unicas (sin mediana de varias ejecuciones, con ±5-8 % de ruido) y que las 18 pruebas alcanzaron el limite de 1500 tokens (`finish_reason=length`). La tasa de acierto del borrador MTP fue del 62-76 % en codigo (aceleracion de 1,19-1,40x) y del 42-48 % en escritura libre en chino (penalizacion de 0,77-0,98x).

## Requisitos de hardware

- Memoria unificada estimada: 33,2 GB (oQ4e), 45,6 GB (oQ6e) y 58,0 GB (oQ8e) en regimen estacionario, segun el autor.
- Macs recomendados: 48-64 GB para oQ4e, 64-96 GB para oQ6e y 128 GB para oQ8e.
- Solo se ha validado en Apple Silicon (M5 Max, 128 GB); no hay datos de rendimiento en M3/M4 ni en maquinas de 64 GB.
- No aplica a GPU NVIDIA/AMD: el formato es MLX, no GGUF ni safetensors generico de PyTorch.
- Opciones de despliegue: oMLX v0.8.5 o superior (obligatorio, con Trust Remote Code activado); los paquetes estandar `mlx-lm` y `mlx-vlm` no son compatibles con el cabezal MTP de este repositorio.
- Ahorro de memoria: la tabla n-gram de 12,8 GB puede dejarse en disco mediante la funcion "SSD N-gram offload" de oMLX, reduciendo el consumo residente en aproximadamente 12 GB.
- Throughput de referencia: 90-166 tok/s en M5 Max segun variante, tarea y profundidad MTP (ver tabla anterior). No hay datos de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQe-MLX (este) | 35B totales, 3B activos | 1 048 576 | Apache 2.0 | MLX, Apple Silicon | Cuantizacion mixta con MTP, abliterated |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | 1 048 576 | Apache 2.0 | BF16, safetensors | Modelo base sin cuantizar; requiere ~70 GB en BF16 |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 1 048 576 | Apache 2.0 | safetensors, multiple | Modelo original con rechazos intactos |
| Alternativas MLX de la misma categoria | no disponible | no disponible | no disponible | MLX | No se dispone de datos de otros modelos comparables en MLX en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas; la comparacion se limita a parametros, contexto, licencia y plataforma.

## Limitaciones y advertencias

- Los pesos han sido sometidos a abliteracion: el modelo responde a peticiones que el original rechazaria. Es responsabilidad del desplegador anadir capas de proteccion y filtros de salida antes de exponerlo a usuarios finales.
- La cuantizacion degrada el efecto de la abliteracion, especialmente en 4 bits. El autor recomienda oQ8e si la ausencia de rechazos es prioritaria sobre la velocidad, pero advierte que no se ha medido la tasa de rechazo tras cuantizar.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad factual en la informacion disponible.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo Python del repositorio; conviene auditar los archivos `*_qwen4.py` y `qwen4_detector.py` antes de usarlo en produccion.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la responsabilidad legal sobre el contenido generado sin censura recae en el operador.
- Las mediciones de velocidad son unicas y con ruido del ±5-8 %; no deben tomarse como valores de referencia para planificacion de capacidad.
- Solo validado en M5 Max de 128 GB; el comportamiento en maquinas de 64 GB o en generaciones anteriores de Apple Silicon no esta caracterizado.
- La tabla n-gram de 12,8 GB incrementa el consumo de memoria si no se usa el offload a SSD.
- La variante de 4 bits es mas sensible a los parametros de muestreo; a temperaturas altas el autor observa mayor deriva que en 8 bits.
- El cabezal MTP esta fijado en 8 bits en las tres variantes, por lo que aumentar bits no mejora la precision del borrador especulativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeosQ/Qwen4-35B-A3B-Uncensored-oQe-MLX
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Model card del modelo base con detalles de la abliteracion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored (seccion de la model card)
- Informe de calibracion incluido en el repositorio: `oQ4e-mtp/oq_imatrix_report.json`
- Model card upstream incluida en el paquete: `README-upstream-qwen.md`
