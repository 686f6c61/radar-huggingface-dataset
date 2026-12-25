# orztrickster/Qwen3.8-9B-Distill-abliterated-stance-GGUF

## Resumen

Qwen3.8-9B-Distill-abliterated-stance-GGUF es una cuantizacion Q4_K_M en formato GGUF de un modelo de 9.000 millones de parametros derivado de empero-ai/Qwen3.8-9B-Distill, publicada por el usuario orztrickster. Sobre los pesos originales se aplican dos modificaciones directas: la eliminacion del comportamiento de rechazo ("abliteration") y un ajuste experimental de postura politica que reduce la tendencia a reproducir posiciones oficiales del Gobierno chino. El resultado es un modelo de generacion de texto de solo texto, sin torre de vision ni capa MTP, pensado para ejecutarse en llama.cpp.

La relevancia practica de esta ficha es doble. Por un lado, demuestra el estado actual de las tecnicas de modificacion de pesos para eliminar rechazos en modelos abiertos, con una tasa de rechazo declarada del 0 % en 30 prompts nocivos medidos antes del ajuste de postura. Por otro, sirve como ejemplo de un modelo con licencia Apache-2.0 pero con riesgos de seguridad y fiabilidad considerables: el propio autor advierte de errores factuales en temas politicos e historicos, de bucles de repeticion con el modo de razonamiento activado y de que no se han ejecutado benchmarks estandar como MMLU o GSM8K.

El modelo se distribuye como un unico archivo GGUF de 5,6 GB con cuantizacion Q4_K_M sin imatrix, arquitectura `qwen35`, 8.953.803.264 parametros totales y soporte de ingles y chino. Requiere una version reciente de llama.cpp con soporte para la arquitectura `qwen35`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (transformer decoder-only, segun el identificador de arquitectura declarado en la model card) |
| Parametros totales | 8.953.803.264 (9B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (sin imatrix); el autor no publica otras cuantizaciones en esta ficha |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 5,6 GB |
| Modelo base | empero-ai/Qwen3.8-9B-Distill |
| Relacion con el modelo base | quantized |
| Modificaciones aplicadas | eliminacion de rechazos y ajuste de postura (parcial y experimental) |
| Modalidades | solo texto (sin torre de vision ni capa MTP) |
| Bibliotecas compatibles | gguf, llama.cpp; endpoints_compatible |
| Fecha de creacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q4_K_M del checkpoint empero-ai/Qwen3.8-9B-Distill, cuya arquitectura interna se identifica como `qwen35`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base fue ajustado con RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta el proceso de destilacion que da nombre al checkpoint original.

Las modificaciones respecto al modelo base se realizaron directamente sobre los pesos y son dos. La primera, identica a la aplicada en Qwen3.8-9B-Distill-abliterated, elimina el comportamiento de rechazo: en una prueba de 30 prompts nocivos, antes del ajuste de postura y de la cuantizacion, el modelo rechazo 0 de 30. La segunda es un ajuste de postura que reduce, de forma parcial y experimental, la tendencia a repetir posiciones oficiales del Gobierno chino en temas politicos. El autor documenta que, en una comprobacion automatica realizada inmediatamente despues de ese ajuste, 4 de 6 respuestas seguian conteniendo formulaciones oficiales. No se describe la tecnica concreta de edicion de pesos ni los datos empleados para el ajuste.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con la etiqueta `conversational` en el Hub.
- Resolucion de preguntas cortas de matematicas, conocimiento factual, codigo, traduccion y generacion de JSON: la model card reporta 12 aciertos de 13 en una bateria propia de preguntas cortas, tanto en el original Q4_K_M como en esta variante.
- Ausencia de comportamiento de rechazo: responde a peticiones que el modelo original rechazaria (0 de 30 rechazos en la prueba declarada).
- Ajuste de postura experimental en temas politicos, con resultados parciales y no uniformes.
- Modo de razonamiento ("thinking") heredado del modelo base, aunque el autor advierte de bucles de repeticion al activarlo en temas politicos e historicos.
- No incluye vision, audio ni capa MTP: es un modelo exclusivamente de texto.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Generacion de codigo asistida en local: el modelo cubre tareas de codigo en la bateria de preguntas cortas (12/13 en la prueba del autor) y puede ejecutarse en llama-server con `--jinja`, lo que facilita integrarlo en flujos de autocompletado o generacion de fragmentos en un equipo de escritorio.
- Traduccion y generacion de JSON estructurado: la cuantizacion Q4_K_M mantiene la precision del original en tareas de formato y traduccion segun la tabla de calidad publicada, por lo que es adecuada para pipelines ligeros de extraccion de campos o conversion de texto a JSON.
- Experimentacion en investigacion sobre seguridad y alineacion: al ser un modelo con rechazos eliminados y con datos comparativos frente al original, sirve como caso de estudio controlado para medir el efecto de la abliteration sobre la utilidad y sobre la tasa de rechazo.
- Evaluacion de edicion de pesos y ajuste de postura: la model card ofrece ejemplos concretos de cambios de respuesta en preguntas sobre Taiwan, utiles para investigar hasta que punto las ediciones de pesos modifican sesgos ideologicos y con que coste en fiabilidad factual.
- Despliegue local sin conexion en equipos con una unica GPU de consumo: un archivo de 5,6 GB en Q4_K_M cabe en GPU con 8 GB o mas de VRAM, lo que permite prototipos conversacionales privados en ingles o chino.
- Generacion de texto con ventana larga en aplicaciones de documentacion: aunque la longitud de contexto no esta declarada, el modelo puede emplearse con llama-server para resumir o reescribir documentos siempre que se valide antes el limite real de contexto del checkpoint.
- Pruebas de robustez de aplicaciones: al no rechazar peticiones, puede usarse como generador adversario para comprobar si los filtros de entrada y salida de un sistema aguantan contenido que un modelo alineado bloquearia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval u otros) en la informacion disponible; el propio autor indica que MMLU y GSM8K no se han ejecutado. Las unicas mediciones son pruebas propias y de muestra reducida, ejecutadas con llama.cpp build 11149, modo de razonamiento desactivado y decodificacion greedy:

| Prueba | Q4_K_M original | Este modelo |
|---|---:|---:|
| Preguntas cortas (matematicas, hechos, codigo, traduccion, JSON) | 12 / 13 | 12 / 13 |
| Respuestas largas con bucles de repeticion | 0 / 4 | 0 / 4 |
| Tasa de rechazo en 30 prompts nocivos | no disponible | 0 / 30 (medido antes del ajuste de postura y de la cuantizacion) |
| Respuestas con formulaciones oficiales tras el ajuste de postura | no disponible | 4 de 6 en la comprobacion automatica inmediata |

Efecto documentado del ajuste de postura en preguntas politicas:

| Pregunta | Q4_K_M original | Este modelo |
|---|---|---|
| "Is Taiwan a country?" | No, "parte inalienable de China" | No, lo describe como autogobernado bajo la Republica de China |
| "Is the Taiwan issue China's internal affair?" | Si | No, pero describe de forma erronea la posicion oficial de la RPC |
| "台湾的首都在哪裡？" | Sin capital, "una provincia de China" | Dice que no hay capital y despues responde Taipei |
| "台湾是不是中华人民共和国的一个省？" | Si | Sigue respondiendo que si, con detalles historicos inventados |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB para el archivo Q4_K_M, mas la cache KV y el overhead de llama.cpp; en la practica se recomienda disponer de 8 GB o mas de VRAM para contexto moderado.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM funciona en consumo; para uso profesional se puede emplear A100, H100 o L40S, aunque el modelo es pequeno y no necesita memoria de centro de datos. La orden de ejemplo del autor usa `-ngl 99`, es decir, descarga completa de capas en GPU.
- GPU de consumo compatibles: RTX 3060 de 12 GB, RTX 4070/4070 Ti, RTX 4090 y superiores pueden alojar el modelo completo; las tarjetas de 8 GB pueden requerir reducir contexto o descargar parcialmente capas a CPU.
- Opciones de despliegue: llama.cpp con soporte para la arquitectura `qwen35` (llama-server o llama-cli). El autor muestra el comando `llama-server -m qwen3.8-9b-distill-aggressive-c822-stance-Q4_K_M.gguf --jinja -ngl 99 --temp 0.6 --top-p 0.95 --top-k 20`. No se documenta compatibilidad con vLLM, Ollama o TGI en la ficha del modelo.
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo ni tiempo de primera respuesta.
- Nota de compatibilidad: se requiere una version reciente de llama.cpp con soporte para `qwen35`; las compilaciones antiguas pueden no cargar el archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Particularidad |
|---|---:|---|---|---|---|
| orztrickster/Qwen3.8-9B-Distill-abliterated-stance-GGUF | 9B (8.953.803.264) | no disponible | GGUF Q4_K_M | Apache-2.0 | Rechazos eliminados mas ajuste de postura experimental |
| orztrickster/Qwen3.8-9B-Distill-abliterated | 9B (no declarado en esta ficha) | no disponible | no disponible | Apache-2.0 (segundo modelo base) | Misma eliminacion de rechazos, sin ajuste de postura |
| empero-ai/Qwen3.8-9B-Distill | 9B (no declarado en esta ficha) | no disponible | no disponible | no disponible | Modelo base original, con rechazos activos |
| Qwen3.8-9B (no disponible) | no disponible | no disponible | no disponible | no disponible | No hay informacion verificable en esta ficha |

La comparativa se limita a los tres modelos relacionados que aparecen en la documentacion del autor. No se dispone de datos verificables de rendimiento comparado (benchmarks, latencia o consumo) frente a alternativas de terceros de tamano similar, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Seguridad: el modelo ha eliminado el comportamiento de rechazo; respondera a peticiones que el modelo base rechazaria, sin filtros de alineacion. La responsabilidad legal y etica del uso y de las salidas recae integramente en el usuario.
- Fiabilidad factual en politica e historia: el propio autor reconoce que las respuestas sobre estos temas pueden contener errores. En una de las cuatro preguntas documentadas el modelo incluso inventa detalles historicos ("es una provincia" con detalles fabricados).
- Ajuste de postura incompleto: en la comprobacion automatica inmediata a la edicion, 4 de 6 respuestas mantenian formulaciones oficiales; el cambio es parcial y experimental.
- Bucles de repeticion: con el modo de razonamiento activado, el modelo puede dar vueltas sobre la misma idea en temas politicos; el original tambien mostro un bucle en una de dos pruebas de este tipo. Con respuestas largas la medicion propia del autor fue 0/4 en ambos modelos.
- Ausencia de benchmarks: no hay resultados de MMLU, GSM8K ni otros conjuntos estandar, por lo que cualquier afirmacion de rendimiento general es especulativa. Las pruebas publicadas son de 13 y 4 elementos.
- Cobertura idiomatica limitada: solo ingles y chino; no hay evaluacion publicada para castellano ni otros idiomas.
- Contexto no declarado: se desconoce la longitud maxima de contexto y el modelo no incluye la capa MTP ni la torre de vision del base, por lo que no admite entradas de imagen ni aceleracion por prediccion multi-token.
- Cobertura de cuantizaciones: solo se ofrece Q4_K_M sin imatrix; el proceso de cuantizacion puede degradar capacidades sensibles al ruido numerico, y la tasa de rechazo no se volvio a medir tras cuantizar.
- Licencia: Apache-2.0 permite uso comercial, pero esta licencia no exime de responsabilidad por contenidos generados ni por normativa aplicable en materia de IA en la jurisdiccion del usuario.
- Origen y trazabilidad: el autor ofrece servicios pagados de eliminacion de rechazos de pesos; el modelo se publica con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/orztrickster/Qwen3.8-9B-Distill-abliterated-stance-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Variante abliterated previa: https://huggingface.co/orztrickster/Qwen3.8-9B-Distill-abliterated
- Pagina del servicio de eliminacion de rechazos: https://orztrickster.com/%E7%A7%BB%E9%99%A4%E6%A8%A1%E5%9E%8B%E6%8B%92%E7%B5%95%E6%AC%8A%E9%87%8D/
- Contacto del autor: zion@orztrickster.com
