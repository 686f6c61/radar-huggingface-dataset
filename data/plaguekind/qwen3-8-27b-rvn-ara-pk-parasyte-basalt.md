# Plaguekind/Qwen3.8-27b-RVN-ARA-PK-Parasyte-basalt

## Resumen

Qwen3.8-27b-RVN-ARA-PK-Parasyte-basalt es un paquete de pesos cuantizados en formato propietario basalt, publicado por el usuario Plaguekind, que empaqueta el modelo denso-hibrido Qwen3.8-27B de Qwen en su variante heretic-abliterated de la linea RVN. El paquete integra en un unico fichero el modelo de lenguaje, una torre de vision afinada denominada Parasyte Eye (V2) y una cabeza de decodificacion especulativa DFlash2, con una ventana de contexto de 262.144 tokens. Resuelve el problema de desplegar un modelo multimodal de 27.000 millones de parametros con contexto largo en una sola GPU de consumo, evitando el sidecar de vision y el segundo modelo borrador que normalmente exigen este tipo de configuraciones.

La relevancia actual del paquete es fundamentalmente practica: demuestra una ruta de empaquetado todo-en-uno sobre el motor basalt v0.5.5, con cuantizacion NVFP4 selectiva (las proyecciones sensibles a precision conservan sus niveles, mientras la masa FFN reside en el cuerpo NVFP4) y verificacion byte a byte de la torre de vision injertada (334 tensores clip). El autor reporta cifras de decodificacion de 250-350 t/s en prosa libre y cerca de 500 t/s en texto estructurado sobre una RTX 5090 de 32 GB.

Se distribuye en dos builds del mismo pack: la original, con LM head en NVFP4, y la variante -Mix, con LM head FP8 E4M3 por fila. La licencia declarada es apache-2.0, heredada de la cadena base. El modelo base es Qwen/Qwen3.8-27B, de arquitectura qwen3.5 con 48 capas GDN y 16 capas de atencion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso-hibrido (qwen3.5-arch): 48 capas GDN + 16 capas de atencion completa; torre de vision ViT + merger |
| Parametros totales | 27.321 B (modelo de lenguaje) + 461 M (torre de vision, 333 tensores BF16) + ~1 B (cabeza especulativa DFlash2) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (KV en NVFP4) |
| Tipos de cuantizacion | NVFP4 (cuerpo FFN y LM head en build original); FP8 E4M3 por fila (LM head en build -Mix); BF16 en embeddings y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | basalt (formato propietario del motor basalt; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso-hibrido de la familia qwen3.5 que combina 48 capas GDN (Gated DeltaNet) con 16 capas de atencion completa, lo que reduce el coste de atencion en contextos largos. Sobre esa base, la linea RVN aplica un proceso heretic-abliterated para eliminar los rechazos del alineamiento original; el paquete parte de la exportacion F16 en safetensors de esa variante y se convierte con el conversor basalt 0.5.5 en disposicion NVFP4. El presupuesto de precision se asigna de forma selectiva: atencion, estado SSM, normalizaciones, embedding y LM head conservan sus niveles de mayor precision, mientras la masa FFN se cuantiza en NVFP4. La torre de vision Parasyte-V2 se injerta copiando sus tensores en plano y verificandolos byte a byte (334/334), con manejo del offset `data_start` que corrige el fallo de las primeras versiones (salidas degeneradas tipo "!!!!").

El paquete incorpora una cabeza especulativa DFlash2 de aproximadamente 1.000 millones de parametros, en NVFP4 y alineada con el modelo principal, que se sirve desde el mismo fichero sin necesidad de cargar un segundo modelo. El autor no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO sobre esta variante. La construccion se realizo el 24 de noviembre de 2026, supero una auditoria de 77 puntos y fue verificada en servicio; la variante -Mix se construyo el 26 de noviembre de 2026 con verificacion 81/81 byte-exact.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 262.144 tokens.
- Procesamiento nativo de entradas de texto, imagen y video mediante la torre de vision integrada, sin mmproj externo.
- Vision afinada para mantener el registro en escenas de accion y contenido NSFW, con lectura de anatomia, pose, vestimenta, marcas de agua y texto pequeno; el autor afirma que los anclajes fuera de distribucion (animales, vehiculos, personajes, texto impreso y logotipos) se conservan intactos.
- Decodificacion especulativa integrada con aceptacion de borrador de aproximadamente el 50 %, que acelera especialmente la generacion de texto estructurado y llamadas a herramientas.
- Capa de gramatica activada por defecto en el motor basalt, que mantiene valida la salida estructurada con coste declarado inferior al microsegundo por ventana.
- Servidor compatible con la API de OpenAI en `/v1` (chat completions, imagenes via `image_url`).
- No se documentan capacidades especificas de tool calling, razonamiento multi-paso, agentes ni audio mas alla de lo anterior.

## Casos de uso

- Analisis de imagenes y video en local: el paquete sirve entradas visuales de forma nativa desde un solo fichero, lo que permite montar un pipeline de inspeccion de imagenes o fotogramas de video en una unica GPU de 32 GB sin orquestar un segundo modelo de vision.
- Generacion de texto estructurado y JSON: la combinacion de la cabeza DFlash2 (aceptacion cercana al 50 % en tramos repetitivos) y la capa de gramatica produce cerca de 500 t/s en texto estructurado, adecuado para rellenar esquemas, extraer entidades o generar respuestas de API validas.
- Documentos largos y conversaciones multi-turno: con 262.144 tokens de contexto y KV en NVFP4, el modelo puede mantener el hilo de conversaciones extensas o procesar contratos, informes y transcripciones completas sin truncar.
- Procesamiento de contenido para adultos o creativo sin filtros: la variante heretic-abliterated elimina los rechazos del alineamiento, y la torre Parasyte mantiene el registro en escenas de accion y NSFW, lo que encaja en herramientas de escritura creativa o catalogacion de contenido para adultos.
- Asistente local con API compatible con OpenAI: apuntando cualquier front end compatible a `http://127.0.0.1:8080/v1` se obtiene un servidor de chat con vision en una estacion de trabajo con RTX 5090, util para prototipado y demos sin dependencia de la nube.
- Lectura de texto en imagen y marcas de agua: la torre de vision esta afinada para leer texto pequeno, logotipos y marcas de agua, lo que sirve para moderacion de contenido, verificacion de procedencia o extraccion de datos de capturas y documentos escaneados.
- Investigacion sobre cuantizacion y decodificacion especulativa: el paquete documenta recetas de empaquetado, verificacion byte a byte y metricas de aceptacion del borrador, y puede usarse como referencia para estudiar el equilibrio entre precision y velocidad en NVFP4.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia, no resultados de benchmarks academicos. Se recogen a continuacion las cifras declaradas, medidas sobre una RTX 5090 de 32 GB (LACT, mem-only +4000 / 400 W) con el motor basalt v0.5.5:

| Metrica | Valor |
|---|---|
| Decodificacion en prosa libre | 250-350 t/s |
| Decodificacion en texto estructurado / tool-call | ~500 t/s |
| Aceptacion del borrador (DFlash2) | ~50 % |
| Prefill en frio, contexto corto | 12-15k tok/s |
| Prefill en frio, contexto largo | 7-10k tok/s (minimo medido de 7,1k en re-prefill en frio de 126k tras vaciado de cache) |
| Contexto | 262.144 tokens |
| VRAM del motor | ~23,9 GB (original) / ~24,5 GB (Mix) con KV NVFP4 a 262k |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23,9 GB para el build original y 24,5 GB para el build -Mix con la configuracion de KV NVFP4 a 262k, lo que deja entre 8 y 8,5 GB de margen en una tarjeta de 32 GB.
- GPU recomendada: RTX 5090 de 32 GB, unica tarjeta sobre la que el autor reporta las mediciones; no se documentan resultados en A100, H100 ni otras GPU.
- Cabe en GPU de consumo de 32 GB; no se documenta su comportamiento en tarjetas de 24 GB o menos.
- Opciones de despliegue: exclusivamente el motor basalt v0.5.5 o superior mediante `basalt --serve`; no es compatible con llama.cpp, LM Studio, vLLM ni TGI.
- Latencia y throughput: 250-350 t/s en prosa libre y ~500 t/s en texto estructurado segun las mediciones del autor; el prefill en frio se situa entre 12-15k tok/s en contexto corto y 7-10k tok/s en contexto largo, con las vueltas con prefijo cacheado evitando el prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27b-RVN-ARA-PK-Parasyte-basalt | 27,3 B + 461 M vision + ~1 B borrador | 262.144 | basalt (solo motor basalt) | apache-2.0 | Hugging Face, 151 descargas |
| Qwen/Qwen3.8-27B (base) | 27 B | no disponible | safetensors (transformers) | no disponible | Hugging Face |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27 B | no disponible | GGUF (llama.cpp) | no disponible | Hugging Face |
| Qwen3.8-27B-Parasyte-Eye-GGUF | torre de vision 461 M | no disponible | GGUF | no disponible | Hugging Face |

La comparativa se limita a la cadena de modelos de la que deriva el paquete; no se dispone de datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El formato basalt es propietario y solo lo carga el motor basalt v0.5.5 o superior; no funciona en llama.cpp, LM Studio, vLLM ni TGI, lo que limita la portabilidad y ata el despliegue a una unica herramienta.
- El modelo deriva de una variante heretic-abliterated sin filtros de seguridad; puede generar contenido NSFW, ofensivo o danino sin rechazo, y el autor lo marca como no apto para todas las audiencias.
- No se documentan sesgos conocidos ni evaluaciones de alucinacion; al tratarse de un ajuste sin alineamiento, el riesgo de respuestas erroneas o inapropiadas en produccion es mayor que en el modelo base.
- La torre de vision es un fine-tune acotado a mantener el registro en escenas de accion y NSFW; su comportamiento en dominios muy alejados de los anclajes verificados no esta medido de forma independiente.
- Las cifras de rendimiento proceden de una unica configuracion de hardware (RTX 5090, LACT, overclock de memoria) y del propio autor; no hay verificacion externa.
- No se documentan los idiomas soportados; no hay garantia de calidad multilingue.
- La licencia apache-2.0 se hereda de la cadena base, pero la cadena incluye ajustes heretic-abliterated y vision de terceros; conviene revisar las condiciones de cada eslabon antes de un uso comercial.
- El paquete incluye una direccion de donacion en Monero y un enlace a una pagina de micromecenazgo en la model card; no afecta al uso del modelo, pero conviene tenerlo en cuenta al citar la fuente.

## Enlaces

- Hugging Face: https://huggingface.co/Plaguekind/Qwen3.8-27b-RVN-ARA-PK-Parasyte-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Linea heretic-abliterated de origen: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Torre de vision Parasyte Eye (V1/V2): https://huggingface.co/Plaguekind/Qwen3.8-27B-Parasyte-Eye-GGUF
- Pagina de apoyo del autor: https://throne.com/plaguekind/item/073bace1-2e1a-4492-95e6-024b4da6459b
