# tysirai/ABINet-Synth-STR

## Resumen

ABINet-Synth-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Se presenta como un "rebuild" de la arquitectura ABINet (Autonomous, Bidirectional and Iterative Language Modeling for Scene Text Recognition, arXiv:2103.06495), entrenado sobre los conjuntos sinteticos MJSynth y SynthText, y con WikiText-103 declarado como fuente adicional de datos de lenguaje. La tarea es image-to-text: dada una imagen recortada con una palabra, devuelve la cadena de texto correspondiente.

El modelo es relevante para quienes necesitan un componente OCR de palabra aislada que pueda evaluarse de forma reproducible: incluye resultados declarados en diez benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom) y en los subconjuntos de dificultad de Union14M-L, todos ellos con metricas de word accuracy y 1-NED, y con enlaces a un leaderboard propio (TysirAI str board 2026.6).

La informacion publicada es escasa en lo relativo a arquitectura concreta, numero de parametros, cuantizaciones y formato de pesos: la model card no los detalla y el repositorio ocupa 0.0 GB, por lo que estos datos se marcan como "no disponible". Registra 1.353 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ABINet (reconocimiento de texto en escena con modelado linguistico bidireccional iterativo); detalles concretos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | unknown (codigo: unknown, pesos: unknown, datos de entrenamiento: unknown) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El nombre del modelo apunta a ABINet, un sistema de reconocimiento de texto en escena que combina un modulo de prediccion visual con un modulo de modelado linguistico bidireccional que opera de forma iterativa (el articulo de referencia es arXiv:2103.06495). La model card no especifica la configuracion exacta empleada, ni el numero de capas, dimensiones, vocabulario o parametros totales, ni si se trata de una reimplementacion fiel o de una variante simplificada.

En cuanto al entrenamiento, la model card declara como datasets MJSynth y SynthText (datos sinteticos habituales en STR) y WikiText-103, presumiblemente como corpus de texto para el modulo linguistico o para la etapa de preentrenamiento del modelo de lenguaje. No se documenta el numero de tokens, la composicion exacta del dataset, el uso de RLHF/DPO ni detalles del regimen de entrenamiento (epocas, aumento de datos, resolucion de entrada). El autor etiqueta el artefacto como "rebuild" de la version v1 del modelo.

## Capacidades

- Reconocimiento de texto en escena a nivel de palabra: convierte una imagen recortada con texto en una cadena, con un pipeline declarado de image-to-text.
- Evaluado en diez benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom) mas cuatro subconjuntos de dificultad de Union14M-L (curve, multi-oriented, artistic y otros).
- Rendimiento especialmente solido en texto regular en escena (IIIT5K: 96,4 de word accuracy; SVT: 94,44), con degradacion marcada en texto multi-orientado (14,1 de word accuracy en Union14M-L multi-oriented).
- No hay evidencia de soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta soporte multilingue; los benchmarks son en su totalidad de alfabeto latino en ingles.
- No hay indicios de modo "thinking", vision general, audio ni capacidades generativas fuera del reconocimiento de palabras.

## Casos de uso

- Digitalizacion de letreros y carteles fotografíados: el modelo reconoce palabras recortadas de escenas reales (IIIT5K, SVT, IC13, TextZoom) con una word accuracy superior al 92 %, idoneo para extraer texto de senales, placas o cartelería en un pipeline de OCR por deteccion de cajas mas recorte mas reconocimiento.
- Lectura de documentos con fotografias de baja calidad: TextZoom (89,8 de word accuracy) cubre texto superresuelto o zoomado, escenario habitual en capturas de movil de folletos y tickets.
- Indexacion de marcas y logotipos en catalogos: SVT y CUTE80 (89,58) son conjuntos centrados en texto breve y cropped, que encajan en tareas de extraccion de nombres comerciales en imagenes de producto.
- Reconocimiento de texto curvo en envases y objetos: el subconjunto curve de Union14M-L (60,92 de word accuracy; 1-NED de 84,53) da una referencia realista para pegatinas y etiquetas deformadas; util como linea base antes de entrenar un modelo especifico.
- Evaluacion comparativa de sistemas OCR: los resultados declarados en el leaderboard TysirAI str board 2026.6 permiten replicar la comparativa con otros modelos STR y decidir si el modelo sirve para un caso concreto.
- Filtrado y anonimizado de texto en imagenes para moderacion: al operar sobre recortes de palabra con latencia baja tipica de los reconocedores STR, puede integrarse en pipelines que detectan contenido sensible en imagenes subidas por usuarios.
- Procesamiento en entornos con recursos limitados: un modelo STR de este tipo suele ser ligero comparado con un modelo de vision-lenguaje, por lo que es candidato para inferencia en CPU o GPU consumer, aunque el autor no publica requisitos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, segun el model-index; fuente: TysirAI str board 2026.6, run 91b2515aaa4b644c):

| Dataset (split) | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K (test) | 96,4 | 98,85 |
| SVT (test) | 94,44 | 98,12 |
| IC03 (test) | 92,61 | 95,06 |
| IC13 (test) | 93,52 | 95,82 |
| IC15 (test) | 82,09 | 91,61 |
| SVTP (test) | 89,3 | 94,56 |
| CUTE80 (test) | 89,58 | 95,59 |
| SVHN (test) | 62,28 | 63,34 |
| COCO-Text-V2 (valid) | 65,44 | 79,29 |
| TextZoom (test) | 89,8 | 94,69 |
| Union14M-L curve (benchmark) | 60,92 | 84,53 |
| Union14M-L multi-oriented (benchmark) | 14,1 | 32,66 |
| Union14M-L artistic (benchmark) | 47,56 | 1-NED: dato no disponible en el extracto |

No hay datos de MMLU, HumanEval ni GSM8K: el modelo no es de lenguaje general y no se han publicado esas metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica numero de parametros ni requisitos; el repositorio ocupa 0.0 GB en Hugging Face, lo que sugiere un artefacto pequeño o cargado de forma externa.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU consumer: no confirmada por el autor; por la naturaleza de los modelos STR de este tipo cabe esperar que quepa en GPUs consumer, pero no hay dato verificado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La libreria declarada es `tysirai`, lo que implica una carga especifica mediante su propio codigo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos propios para modelos comparables en la informacion proporcionada; la comparativa queda limitada a lo que declara el autor en su leaderboard, sin cifras verificadas de terceros.

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ABINet-Synth-STR | STR (image-to-text) | no disponible | no disponible | unknown | Hugging Face, 1.353 descargas |
| Alternativas STR del leaderboard TysirAI | STR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia desconocida: la model card declara "unknown" tanto para codigo como para pesos y datos de entrenamiento; no hay base legal clara para uso comercial en produccion sin aclaracion del autor.
- Los resultados de benchmarks estan marcados como no verificados en el model-index y provienen del leaderboard del propio autor; deben tratarse como declaraciones, no como evaluaciones independientes.
- Degradacion severa en texto multi-orientado (14,1 de word accuracy en Union14M-L multi-oriented): no apto para escenas con rotaciones fuertes o texto en vertical.
- Rendimiento bajo en texto artistico (47,56) y en dominios alejados del sintetico (SVHN 62,28; COCO-Text-V2 65,44), lo que refleja el sesgo de entrenamiento con MJSynth y SynthText.
- Idiomas soportados no documentados; los benchmarks son de alfabeto latino en ingles, por lo que no hay evidencia de soporte para castellano ni otros alfabetos.
- No hay informacion sobre sesgos, alucinacion linguistica del modulo de lenguaje, ni sobre el formato de pesos, lo que dificulta replicar la inferencia.
- El repositorio vacio (0.0 GB) puede implicar dependencias ocultas o codigo de carga especifico de la libreria `tysirai`, con riesgo de rotura en entornos de produccion.
- No hay garantia de mantenimiento: el modelo se actualizo por ultima vez el 2026-12-29 y no tiene likes ni incidencias documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ABINet-Synth-STR
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia ABINet: https://arxiv.org/abs/2103.06495
- Datasets declarados: MJSynth, SynthText, WikiText-103 (enlaces no proporcionados en la informacion disponible)
- Repositorios, demos y blogs adicionales: no disponibles en la informacion proporcionada.
