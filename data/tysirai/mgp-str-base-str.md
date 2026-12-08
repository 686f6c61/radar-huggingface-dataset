# tysirai/MGP-STR-Base-STR

## Resumen

MGP-STR-Base-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Con 147.952.305 parametros, esta disenado para la tarea image-to-text: dada una imagen que contiene texto (un rotulo, una senal, una matricula, un cartel), el modelo devuelve la cadena de caracteres correspondiente. Se distribuye bajo licencia Apache-2.0 tanto para codigo como para pesos, lo que facilita su integracion en productos comerciales.

El modelo se ha entrenado sobre los datasets sinteticos MJSynth y SynthText, el enfoque clasico en el campo del STR para generar volumen de datos sin necesidad de anotacion manual costosa. El autor declara resultados en el leaderboard propio "TysirAI str board 2026.3" sobre un conjunto amplio de benchmarks estandar del area (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L).

Es relevante porque cubre una necesidad concreta y muy demandada en pipelines de digitalizacion documental, lectura de matricula y analisis de imagenes urbanas, con un tamano de pesos contenido (repo de 0.6 GB) que permite despliegue en hardware modesto. No obstante, la informacion publica sobre arquitectura interna, datos de entrenamiento y proceso de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, image-to-text) |
| Parametros totales | 147.952.305 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `str/recognition` y la tarea `image-to-text`. Por el nombre "MGP-STR" y el tag `arxiv:2209.03592`, cabe inferir que se trata de una variante de un modelo de reconocimiento de texto en escena, pero no se proporciona informacion explicita sobre el backbone visual, el decodificador ni el mecanismo de atencion empleado. El tamano de 147,9 millones de parametros es consistente con un modelo base de vision-lenguaje para STR, pero no se confirma en la documentacion.

El entrenamiento se realizo sobre MJSynth y SynthText, dos datasets sinteticos ampliamente utilizados en la literatura de STR. No se especifica el numero de tokens, la composicion exacta del dataset, si hubo etapas de ajuste fino supervisado sobre datos reales, ni si se aplicaron tecnicas de RLHF/DPO (poco probables en esta tarea). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en escena: convierte una imagen con texto en la cadena de caracteres correspondiente (tarea image-to-text).
- Reconocimiento de palabras en condiciones controladas: precision superior al 94 % en word accuracy en benchmarks como IIIT5K, SVT, IC03 e IC13.
- Manejo de texto en escenas naturales con cierta variabilidad: resultados razonables en SVTP (90,23 %) y TextZoom (91,05 %).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los benchmarks reportados son en ingles.
- Capacidades especiales: no se documentan modos de pensamiento, vision general, audio ni otras modalidades.

## Casos de uso

- Digitalizacion de documentos y facturas: el modelo puede leer lineas de texto impresas en escaneos y fotografias, devolviendo la transcripcion para su posterior procesamiento con OCR o extraccion de entidades. Su alta precision en IIIT5K (96,17 %) lo hace adecuado para documentos con texto limpio.
- Lectura de matriculas y senales de trafico: en escenarios controlados de camara fija y texto horizontal, el modelo puede transcribir matriculas y rotulos viales; su rendimiento cae en escenas complejas (IC15 83,73 %), por lo que conviene combinarlo con deteccion previa de la region de texto.
- Analisis de imagenes urbanas y carteleria: para inventariar rotulos comerciales, senales y paneles en fotografias callejeras, el modelo ofrece una base solida en texto horizontal, con limitaciones en orientaciones multiples.
- Automatizacion de archivo y catalogacion: transcripcion masiva de portadas, etiquetas y fichas fisicas a partir de fotografias, reduciendo la intervencion manual en procesos de digitalizacion de fondos.
- Extraccion de texto en aplicaciones de accesibilidad: lectura en voz alta de texto presente en imagenes capturadas por el usuario (carteles, menus, documentos), integrable en apps moviles por su tamano contenido (0,6 GB).
- Preprocesamiento para pipelines de NLP: servir como etapa OCR ligera antes de un modelo de lenguaje que estructure la informacion extraida (por ejemplo, convertir una foto de recibo en datos JSON).
- Verificacion de calidad en impresion: comparar el texto impreso en etiquetas y embalajes con el texto esperado, usando la transcripcion del modelo como referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el leaderboard "TysirAI str board 2026.3" (run e5c36836b559d024). Todos los valores son no verificados (`verified: false`).

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 96,17 | 98,69 |
| SVT | 95,67 | 98,41 |
| IC03 | 94,77 | 96,61 |
| IC13 | 94,98 | 96,82 |
| IC15 | 83,73 | 91,44 |
| SVTP | 90,23 | 94,95 |
| CUTE80 | 89,24 | 93,66 |
| SVHN | 64,82 | 65,76 |
| COCO-Text-V2 (valid) | 67,47 | 79,70 |
| TextZoom | 91,05 | 95,29 |
| Union14M-L curve | 55,23 | 73,44 |
| Union14M-L multi-oriented | 13,95 | 27,31 |
| Union14M-L artistic | 52,89 | 79,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~148 M de parametros, en FP32 ocupa aproximadamente 0,6 GB de pesos; en FP16 unos 0,3 GB. Con overhead de activaciones, es esperable que quepa en menos de 1-2 GB de VRAM, aunque no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter (A100, H100) aunque no las aproveche.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU para cargas moderadas.
- Opciones de despliegue: no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de vision, el despliegue habitual seria via la libreria `tysirai` indicada en la model card o mediante un wrapper propio sobre safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el campo del STR cuenta con familias como PARSeq, ABINet o SVTR, pero no se aportan sus cifras en esta ficha para no inventar datos.

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MGP-STR-Base-STR | 147,9 M | no aplica | 96,17 | Apache-2.0 | Hugging Face |
| Alternativas STR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento cae drasticamente en texto multi-orientado (13,95 % en Union14M-L multi-oriented) y en escenas artisticas o curvas, por lo que no es adecuado para entornos no controlados sin preprocesado.
- Precision baja en SVHN (64,82 %) y COCO-Text-V2 (67,47 %), lo que sugiere dificultades con texto en escenas muy variadas y con digitos en contextos naturales.
- Entrenado sobre datasets sinteticos (MJSynth, SynthText); el salto a dominios reales puede degradar el rendimiento si no se hace ajuste fino.
- No se documentan sesgos conocidos, pero al ser un modelo de OCR puede heredar sesgos de los datasets sinteticos en cuanto a tipografias y alfabetos.
- Riesgo de alucinacion: en OCR, el modelo puede "inventar" caracteres en imagenes borrosas o con ruido; conviene validar la salida con umbrales de confianza.
- Idiomas soportados no documentados; los benchmarks son en ingles, por lo que el soporte para castellano o alfabetos no latinos no esta garantizado.
- Licencia Apache-2.0 para codigo y pesos, pero los datos de entrenamiento figuran como "unknown", lo que puede ser un caveat en auditorias de cumplimiento.
- Resultados de benchmarks no verificados por terceros (`verified: false`); deben tomarse como declaraciones del autor.
- La model card no documenta el proceso de entrenamiento ni la arquitectura, lo que dificulta la reproducibilidad y el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MGP-STR-Base-STR
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia (arxiv:2209.03592): https://arxiv.org/abs/2209.03592
