# vanch007/Muse-Glimmer-1.5-30B-Uncensored-oQ4e

## Resumen

Muse-Glimmer 1.5 30B Uncensored oQ4e es una cuantizacion de 4 bits en formato oMLX oQ4e del checkpoint OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez deriva del modelo base Muse-Glimmer 1.5 30B de Meta. El autor de la cuantizacion es vanch007, y el resultado es un checkpoint multimodal de tipo image-text-to-text preparado para ejecutarse en Apple Silicon mediante la libreria MLX y el servidor oMLX.

El modelo conserva la torre de vision del checkpoint original y se distribuye en 5 shards safetensors con un total de 20,56 GB, lo que permite ejecutar un modelo de 30B en memoria unificada de equipos Mac de gama alta. La cuantizacion emplea precision mixta con grupo de tamano 64 y calibracion sobre 128 muestras de 512 tokens del conjunto oqe_code_multilingual.

Su relevancia actual radica en que ofrece una via practica de despliegue local en Apple Silicon de un modelo multimodal de 30B con licencia Apache 2.0, con soporte de niveles de esfuerzo de razonamiento y aceleracion mediante un drafter DFlash-2 independiente. El checkpoint esta marcado como uncensored, lo que implica que el ajuste del modelo base ha reducido las restricciones de rechazo, con las implicaciones de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text con torre de vision; detalles de la arquitectura base no especificados) |
| Parametros totales | 30B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oMLX oQ4e, 4 bits, precision mixta, grupo de 64, calibracion oqe_code_multilingual (128 muestras de 512 tokens) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,56 GB), libreria mlx |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer 1.5 30B de Meta: no se especifica si emplea transformer denso, MoE u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es que el modelo es multimodal: procesa imagen y texto como entrada y genera texto, y la cuantizacion oQ4e ha retenido la torre de vision completa.

El proceso de cuantizacion, realizado por vanch007 con el cuantizador oMLX oQ en su variante mejorada, uso BF16 como dtype de punto flotante y refinamiento adicional. El repositorio incluye un `config.json` y un `oq_imatrix_report.json` que describen la precision por modulo y los resultados de calibracion. El checkpoint fuente fue modificado por este proceso de cuantizacion. Ademas, el modelo acepta valores de `reasoning_effort` (low, medium, high y xhigh) y se ha probado con aceleracion DFlash-2 usando un drafter separado de 8 bits con tamano de bloque 8 y verificacion adaptativa.

## Capacidades

- Generacion de texto conversacional multi-turno en formato image-text-to-text.
- Comprension de imagenes combinada con texto: el pipeline declarado es image-text-to-text y la torre de vision se conserva en la cuantizacion.
- Control del esfuerzo de razonamiento mediante el parametro `reasoning_effort` con cuatro niveles: low, medium, high y xhigh.
- Modo de razonamiento con presupuesto de tokens configurable (el benchmark del autor usa thinking budget de 96).
- Generacion de codigo y artefactos estructurados: el benchmark local del autor consistio en generar escenas de arte voxel que se renderizaron y verificaron en navegador.
- Aceleracion de decodificacion mediante decodificacion especulativa con el drafter DFlash-2 (bloque 8, verificacion adaptativa).
- Variante uncensored: el ajuste del checkpoint OpenUncensored reduce los rechazos del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el conjunto de calibracion se denomina oqe_code_multilingual, pero no se documentan los idiomas soportados.

## Casos de uso

- Generacion de arte y escenas 3D en local: el propio autor valida el modelo generando 16 escenas de arte voxel que se renderizan y verifican automaticamente en navegador. El modelo es adecuado porque produce codigo o descripciones estructuradas que un motor de render interpreta, y la cuantizacion de 4 bits permite ejecutarlo en un Mac con memoria unificada.
- Asistentes multimodales en Apple Silicon: al conservar la torre de vision y ejecutarse con oMLX, puede integrarse en aplicaciones de escritorio para Mac que necesiten describir imagenes o responder preguntas sobre capturas y documentos, sin depender de la nube.
- Prototipado de pipelines de vision-lenguaje: investigadores que quieran evaluar un modelo de 30B multimodal en local pueden usar este checkpoint como sustituto cuantizado del modelo original, con una perdida de precision acotada por la calibracion de precision mixta.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar el coste computacional por peticion, desde respuestas rapidas en nivel low hasta razonamiento profundo en xhigh, util en entornos con presupuesto de latencia variable.
- Generacion de codigo asistida con contexto visual: el pipeline image-text-to-text permite pasar capturas de interfaz o diagramas junto con instrucciones para generar codigo, algo aplicable a herramientas de desarrollo en local.
- Despliegue de servidor local con API compatible: oMLX expone el modelo como servidor HTTP (puerto configurable), lo que permite servir el modelo a otras aplicaciones locales mediante una API, util para equipos que trabajan con datos sensibles que no deben salir de la maquina.
- Evaluacion de decodificacion especulativa: el modelo sirve como banco de pruebas para medir el impacto del drafter DFlash-2 en velocidad de decodificacion sobre Apple Silicon, con metricas publicadas de referencia (mediana de 41,29 tok/s en el benchmark del autor).

## Benchmarks y rendimiento

El autor publica un benchmark local propio, no estandar, ejecutado en un Apple M3 Max con 128 GB de memoria unificada, con DFlash-2 activo, una peticion cada vez y el benchmark Voxel Art Benchmark (fixed-engine, 16 escenas):

| Metrica | Resultado |
|---|---:|
| Escenas superadas | 16/16 |
| Voxeles renderizados | 84.188 |
| Tokens de salida en primera generacion | 86.978 |
| Velocidad mediana de decodificacion (primera generacion) | 41,29 tok/s |
| Rango de velocidad de decodificacion | 34,98-43,61 tok/s |
| Errores de navegador | 0 |

Muestreo empleado: temperatura 0,6, top-p 0,95, top-k 20, reasoning effort low, thinking budget 96, max output 10.000 tokens. El autor advierte que estas mediciones son especificas de la carga de trabajo y que el rendimiento real depende del hardware, la longitud de contexto y el muestreo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 20,56 GB en 5 shards safetensors; en Apple Silicon se carga en memoria unificada. El autor lo probo en un Apple M3 Max con 128 GB de memoria unificada. No se indica un minimo oficial de memoria; por el tamano del checkpoint, se necesita al menos algo mas de 20,6 GB de memoria disponible para los pesos, mas overhead de ejecucion y cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada (el autor valida M3 Max de 128 GB). No hay datos de ejecucion en GPU NVIDIA u otras plataformas, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA porque el checkpoint es MLX.
- Opciones de despliegue: oMLX (probado con la version 0.8.7), mediante `omlx serve --model-dir ./models --port 8000`; descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Aceleracion opcional: drafter DFlash-2 independiente (kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit), bloque 8, verificacion adaptativa.
- Latencia y throughput: mediana de 41,29 tok/s y rango de 34,98-43,61 tok/s en el benchmark del autor sobre M3 Max con DFlash-2 activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B Uncensored oQ4e (este) | 30B (no verificado) | no disponible | MLX oQ4e, safetensors, 20,56 GB | Apache 2.0 | Hugging Face, 916 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (no verificado) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face (checkpoint fuente) |
| Meta Muse-Glimmer 1.5 30B | 30B (no verificado) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face (modelo base) |
| kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit | no disponible | no disponible | MLX 8 bits (drafter) | no disponible | Hugging Face (drafter independiente) |

No se dispone de datos de rendimiento ni de contexto de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El checkpoint esta marcado como uncensored: el ajuste del modelo base reduce los rechazos, por lo que puede generar contenido que otros modelos bloquearian. Requiere politicas de moderacion propias si se usa en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o tasas de alucinacion en la informacion disponible.
- La cuantizacion de 4 bits introduce perdida de precision respecto al checkpoint original; el autor incluye un informe de calibracion, pero no se publican metricas comparativas de calidad frente al modelo sin cuantizar.
- El recuento de parametros de 30B no esta verificado y no debe inferirse de los pesos ni usarse para estimar VRAM.
- El formato es exclusivo de MLX: no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue a entornos Apple Silicon.
- No se documentan idiomas soportados ni longitud de contexto; ambos son datos necesarios para planificar aplicaciones en produccion.
- La licencia Apache 2.0 se hereda del checkpoint fuente; la atribucion corresponde a Meta (modelo original) y a OpenUncensored (ajuste), segun la model card.
- El benchmark publicado es propio del autor, de una sola carga de trabajo (arte voxel) y con una configuracion de muestreo concreta; no es representativo del rendimiento general.
- El drafter DFlash-2 necesario para la aceleracion se distribuye por separado y su licencia no esta indicada en la informacion disponible.
- El checkpoint fuente fue modificado por el proceso de cuantizacion; el comportamiento puede diferir del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Checkpoint fuente: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit
- oMLX (servidor): https://github.com/jundot/omlx
- Voxel Art Benchmark: https://github.com/ivanfioravanti/voxel-art-benchmark
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X (Twitter): https://x.com/vanchYe
