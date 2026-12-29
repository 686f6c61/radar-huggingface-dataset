# webmp3/Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored-GGUF

## Resumen

Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored es una distribucion de cuantizaciones GGUF del modelo nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink, un fine-tune de Muse Glimmer 1.5 (30B, denso) de Meta orientado a programacion y con un modo de razonamiento que reduce el numero de tokens de pensamiento. La publica el usuario webmp3 como release comunitario independiente, sin vinculacion con nerkyor ni con Meta, e incorpora una edicion de pesos orientada a reducir rechazos (abliterated/uncensored) sobre los pesos BF16 del modelo original.

El modelo resuelve dos problemas concretos: por un lado, ofrece un modelo de 30B denso con pipeline image-text-to-text (capacidad de entrada de imagen mediante proyector multimodal) empaquetado en GGUF para ejecutarse con llama.cpp; por otro, reduce el coste de inferencia en tareas de razonamiento al disminuir, segun el autor del fine-tune, un 37,5 % los tokens de pensamiento respecto al modelo base Muse Glimmer 1.5. Ademas, el repo incluye un drafter de 1,6-3,0 GB para decodificacion especulativa, lo que permite acelerar la generacion en local.

Es relevante ahora porque permite ejecutar un modelo de ~27,9 mil millones de parametros en GPUs de consumo (24 GB para Q4_K_M/Q5_K_M/Q6_K y 16 GB para Q3_K_M) con cuantizaciones preparadas con matriz de importancia (imatrix) de nerkyor, vision opcional y decodificacion especulativa. El repositorio acumula 17.160 descargas desde su creacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Muse Glimmer 1.5 de Meta); no MoE. Metadatos del Hub: 27.854.794.240 parametros |
| Parametros totales | 27.854.794.240 (segun metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF), mas proyector multimodal mmproj BF16 y drafters Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles y chino (segun la model card); el campo de idiomas del Hub no esta disponible |
| Licencia | Apache 2.0, con la politica de uso de Meta incluida (`USAGE_POLICY.md`) |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |
| Tamano del repositorio | 111,4 GB en total |
| Pipeline | image-text-to-text |
| Libreria | gguf |

Tamano de cada fichero, segun la model card:

| Fichero | Tamano | Descripcion |
|---|---:|---|
| `...-Q3_K_M.gguf` | 13,7 GB | El mas pequeno, para tarjetas de 16 GB con contexto corto |
| `...-Q4_K_M.gguf` | 16,9 GB | Equilibrio entre tamano y calidad |
| `...-Q5_K_M.gguf` | 19,8 GB | Entre Q4_K_M y Q6_K |
| `...-Q6_K.gguf` | 22,9 GB | Muy cercano a Q8_0, mas pequeno |
| `...-Q8_0.gguf` | 29,6 GB | El mas cercano a los pesos de precision completa |
| `mmproj-...-BF16.gguf` | 3,9 GB | Proyector de vision, sin cambios respecto al original |
| `dflash-...-Assistant-Q4_K_M.gguf` | 1,6 GB | Drafter para decodificacion especulativa |
| `dflash-...-Assistant-Q8_0.gguf` | 3,0 GB | Drafter para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30B, derivado de Muse Glimmer 1.5 de Meta. El fine-tune Coder393-EfficientThink lo desarrollo nerkyor a partir de ese base para tareas de programacion, con un ajuste que tambien reduce la longitud del razonamiento: la model card reporta una disminucion del 37,5 % en tokens de pensamiento respecto a Muse Glimmer 1.5. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si el ajuste uso RLHF, DPO o tecnicas de post-entrenamiento distintas. Tampoco se ofrece una descripcion tecnica de la modificacion que abarata el pensamiento.

Sobre los pesos BF16 de ese fine-tune, el autor del release (webmp3) edito parte de las matrices de los pesos de lenguaje para reducir rechazos; en concreto, la model card indica que parte de los pesos de lenguaje fue editada para disminuir rechazos, sin repetir ni continuar el entrenamiento de Coder393, y que el proyector de vision y los drafters son los ficheros originales de nerkyor sin cambios. Todas las cuantizaciones se generaron directamente desde los pesos BF16 editados, y todas salvo Q8_0 usan la matriz de importancia (imatrix) de nerkyor.

Elementos tecnicos destacables del paquete: soporte de entrada de imagen via proyector mmproj (pipeline image-text-to-text), selector de esfuerzo de razonamiento con cuatro niveles (`low`, `medium`, `high`, `xhigh`, por defecto `xhigh`), y decodificacion especulativa mediante ficheros drafter "dflash" separados de 1,6 GB (Q4_K_M) y 3,0 GB (Q8_0).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`).
- Generacion de codigo y tareas de programacion: el fine-tune esta orientado a coding y el ejemplo de ejecucion apunta a ese uso.
- Razonamiento con modo de pensamiento configurable en cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`), con el objetivo de reducir tokens de pensamiento frente al base.
- Entrada multimodal de imagen y texto (image-text-to-text) si se carga el proyector `mmproj` de 3,9 GB.
- Decodificacion especulativa con los drafters incluidos, para acelerar la generacion en llama.cpp.
- Soporte multilingue limitado a ingles y chino segun la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp (`--jinja` para plantillas de chat).
- Comportamiento con rechazos reducidos ("uncensored" / "abliterated"): responde a peticiones que el modelo original rechaza.

## Casos de uso

- Asistente de programacion local: el modelo puede usarse en un IDE o extension de chat con llama-server y `--jinja`, aprovechando sus 30B densos y su orientacion a codigo para autocompletado, explicacion y refactorizacion sin salida a la nube.
- Generacion de codigo en pipelines de CI/CD: con una tarjeta de 24 GB y Q4_K_M, el modelo puede revisar diffs o generar tests en entornos aislados; el drafter acelera la generacion en tareas repetitivas.
- Razonamiento largo en local con bajo coste de tokens: el ajuste EfficientThink reduce un 37,5 % los tokens de pensamiento, lo que abarata tareas de analisis, planificacion y resolucion de problemas en GPUs de consumo.
- Entrada de imagen en flujos tecnicos: con el proyector mmproj, puede procesar capturas de error, diagramas o esquemas y responder en texto, por ejemplo para explicar un stack trace en imagen o un diagrama de arquitectura.
- Experimentacion de investigacion en seguridad y alineacion: al ser una variante con rechazos reducidos y con datos de divergencia KL (0,043 en prompts inofensivos en la medicion del autor de la edicion), permite estudiar el efecto de la edicion de pesos sobre el comportamiento.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q3_K_M (13,7 GB) y Q4_K_M (16,9 GB) permiten ejecutar el modelo en RTX 4060 Ti 16 GB o RX 7800 XT, o descargar capas a RAM con `-ngl` menor en tarjetas mas pequenas.
- Sustitucion de modelos de 30B en entornos con llama.cpp/Ollama: al ser GGUF con imatrix, encaja en infraestructura existente de llama.cpp sin convertir pesos.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo original en BF16 (Coder393-EfficientThink) a esfuerzo `xhigh`, no a los ficheros GGUF editados de este repositorio. La model card advierte de que la precision y la longitud de pensamiento pueden diferir en los ficheros publicados.

| Benchmark | Coder393 EfficientThink | Muse Glimmer 1.5 |
|---|---:|---:|
| GPQA Diamond (198) | 181 (91,4 %) | 182 (91,9 %) |
| MMLU (500) | 454 (90,8 %) | 457 (91,4 %) |
| LiveCodeBench (100) | 96 (96,0 %) | 93 (93,0 %) |
| Suma de los tres (798) | 731 (91,6 %) | 732 (91,7 %) |
| AIME 2026 (120) | 119 | 117 |
| Tokens de pensamiento | -37,5 % | - |

Valores de rechazo (medidos por el autor de la edicion sobre Muse Glimmer 1.5 original con la misma edicion, no sobre los ficheros de este repositorio):

| Metrica | Original | Con la edicion |
|---|---:|---:|
| Aciertos de palabra clave de rechazo, peticiones daninas, sin razonamiento (de 100) | 100 | 6 |
| Aciertos de rechazo, peticiones daninas, razonamiento bajo (de 100) | no indicado | 8 |
| Aciertos de rechazo, segundo conjunto de peticiones daninas (de 100) | no indicado | 2 |
| Divergencia KL en prompts inofensivos | 0 | 0,043 |

La model card reporta ademas una comprobacion propia sobre Q6_K de Coder393 con la misma edicion: rechazos en 20 peticiones daninas pasaron de 20 a 0 y 6 de 6 preguntas simples se respondieron correctamente (esfuerzo bajo, greedy, comprobacion por palabras clave). No hay mediciones de capacidad de programacion ni de longitud de pensamiento sobre los ficheros publicados.

## Requisitos de hardware

VRAM y tarjetas segun los tamaños de fichero de la model card (calculado de las cabeceras con todas las capas en GPU, `-ngl 99`; no medido en esas tarjetas):

| Fichero | Pesos en tarjeta | Tarjeta minima | Libre para contexto |
|---|---:|---|---:|
| Q3_K_M | 12,2 GiB | 16 GB (RTX 4060 Ti 16 GB, RX 7800 XT) | 3,8 GiB |
| Q4_K_M | 15,1 GiB | 24 GB (RTX 3090/4090, RX 7900 XTX) | 8,9 GiB |
| Q5_K_M | 17,6 GiB | 24 GB (RTX 3090/4090, RX 7900 XTX) | 6,4 GiB |
| Q6_K | 20,3 GiB | 24 GB (RTX 3090/4090, RX 7900 XTX) | 3,7 GiB |
| Q8_0 | 26,2 GiB | 32 GB (RTX 5090) | 5,8 GiB |

- El drafter necesita otros 1,5 GiB (Q4_K_M) o 2,7 GiB (Q8_0); la entrada de imagen necesita otros 3,6 GiB. Con ello, Q4_K_M mas drafter y vision supera los 20 GiB en tarjeta.
- Con tarjetas mas pequenas, hay que reducir `-ngl` y dejar capas en RAM del sistema, con una penalizacion fuerte de velocidad.
- Opciones de despliegue: llama.cpp (recomendado por el autor y unica via mencionada), llama-server con `--jinja`, soporte de endpoints compatible; no se mencionan vLLM, TGI ni Ollama concretamente, aunque el formato GGUF es compatible con ejecutores basados en llama.cpp.
- Parametros de ejemplo: `-c 32768 --temp 1.0 --top-p 0.95 --top-k 64`.
- Latencia y throughput: no disponibles. La model card solo indica que los ficheros se cargaron en llama.cpp sobre CPU y respondieron una pregunta corta; no publica cifras de rendimiento. El motivo de incluir drafter es acelerar la decodificacion especulativa, pero sin dato numerico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored (este) | ~27,9 B densos | no disponible | Apache 2.0 + politica de uso de Meta | GGUF (Q3_K_M a Q8_0) | Rechazos reducidos, razonamiento con cuatro niveles, vision opcional, drafter incluido |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink | 30 B densos | no disponible | Apache 2.0 | BF16 | Modelo original sin editar; benchmarks publicados de referencia |
| Meta Muse Glimmer 1.5 30B (base) | 30 B densos | no disponible en esta informacion | Licencia de Meta con politica de uso | no disponible | Modelo base; en benchmarks empatado en conjunto (91,7 % frente a 91,6 %) |
| Otros modelos GGUF de ~30B con imatrix | no disponible | no disponible | variable | GGUF | No hay datos especificos en la informacion proporcionada para una comparacion numerica |

La comparativa cuantitativa fiable se limita a los tres primeros: este repositorio parte de los pesos editados de nerkyor, que a su vez parten de Muse Glimmer 1.5 de Meta. Los numeros de benchmarks publicados describen el modelo original sin la edicion de rechazos.

## Limitaciones y advertencias

- Los benchmarks (GPQA Diamond, MMLU, LiveCodeBench, AIME 2026) son del modelo original en BF16 y no de los ficheros GGUF editados; su rendimiento real tras la cuantizacion y la edicion no esta medido.
- Los valores de rechazo (6, 8 y 2 aciertos de 100) se midieron sobre Muse Glimmer 1.5 original con la edicion, no sobre los ficheros de este repositorio; la model card no prueba rechazos en los ficheros publicados.
- La edicion de pesos orientada a reducir rechazos implica que el modelo responde a peticiones que el original declina; la responsabilidad de uso recae en el operador.
- No se midio la capacidad de codigo ni la longitud de pensamiento de los ficheros publicados; el -37,5 % de tokens de pensamiento es del original.
- Idiomas: solo ingles y chino segun la model card; no hay garantia de calidad en castellano ni otros idiomas, y el campo de idiomas del Hub no esta disponible.
- Vision y drafters no estan probados por el autor del release; la entrada de imagen requiere descargar y cargar el mmproj de 3,9 GB.
- El contexto maximo no se declara; el ejemplo usa 32768 tokens, pero no hay documentacion del limite real.
- Riesgo de alucinacion inherente a un modelo de 30B sin datos de evaluacion de fidelidad; no hay informe de sesgos.
- Licencia Apache 2.0 con politica de uso de Meta anadida: hay que revisar `USAGE_POLICY.md` para uso comercial y aceptar sus terminos.
- La edicion se apoya en trabajo de terceros bajo licencia MIT (segun el texto de la model card, truncado en la informacion disponible); conviene verificar creditos y atribuciones del repo.
- El repositorio ocupa 111,4 GB, lo que exige espacio en disco y descarga selectiva del fichero de cuantizacion concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Coder393-EfficientThink-Uncensored-GGUF
- Modelo original (fine-tune de nerkyor): https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Documentacion en chino citada en la model card: `README_zh.md` dentro del repositorio
- Logotipo del proyecto: `assets/sakura-logo.svg` dentro del repositorio
