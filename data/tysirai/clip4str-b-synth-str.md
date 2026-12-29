# tysirai/CLIP4STR-B-Synth-STR

## Resumen
CLIP4STR-B-Synth-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face, con pipeline `image-to-text`. Concreta una arquitectura CLIP4STR en variante base (sufijo B) entrenada sobre datos sinteticos (MJSynth y SynthText), con 158.256.318 parametros y un repositorio de 0,6 GB en formato safetensors. Su proposito es transcribir cadenas de texto contenidas en imagenes de escenas naturales, una tarea clave para digitalizacion documental, accesibilidad y pipelines de vision industrial.

El modelo se distribuye bajo licencia Apache-2.0 (tanto codigo como pesos segun la model card) y cuenta con 501 descargas y 0 likes en el momento de la consulta. Se ha publicado dentro del ecosistema de evaluacion TysirAI STR board 2026.6, que agrupa resultados sobre los principales benchmarks academicos de STR: IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y Union14M-L.

Su relevancia actual estriba en que combina el backbone de alineamiento imagen-texto CLIP con un decoder de reconocimiento para tareas STR, entrenado exclusivamente con datos sinteticos, lo que permite resultados competitivos en benchmarks limpios (hasta 96,97 % de precision por palabra en IIIT5K) sin depender de datasets reales anotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP4STR (variante base); no se detalla la topologia interna en la informacion disponible |
| Parametros totales | 158.256.318 |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible (modelo de vision, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); licencia de datos de entrenamiento desconocida |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Tarea | str/recognition (image-to-text) |
| Datasets de entrenamiento | MJSynth, SynthText |
| Libreria | tysirai |

## Arquitectura y entrenamiento
CLIP4STR integra un encoder visual basado en CLIP con un decoder de reconocimiento de secuencias para transcribir texto en imagenes. Segun la informacion disponible, la variante publicada es la base ("B") y fue entrenada sobre MJSynth y SynthText, dos datasets sinteticos ampliamente utilizados en STR. No se especifica en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en esta tarea).

La model card referencia el paper arXiv:2305.14014 como origen de la arquitectura; no se proporcionan detalles adicionales sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras en los metadatos disponibles. Tampoco se documenta el esquema de congelacion de capas ni el uso de heads auxiliares en STR的阶段.

## Capacidades
- Reconocimiento de texto en escenas naturales (STR) a partir de imagenes recortadas o de palabras individuales.
- Transcripcion de cadenas alfanumericas de una sola linea (word accuracy y 1 - NED como metricas).
- Funcionamiento en modo image-to-text puro; no hay soporte documentado de tool calling, function calling ni agentes.
- Capacidades multilingues: no disponibles segun los metadatos.
- Capacidades especiales (thinking mode, vision general, audio): no disponibles; el modelo esta especializado en STR.
- Entrenado sobre datos sinteticos, lo que favorece su uso en contextos academicos y como baseline reproducible.

## Casos de uso
- Digitalizacion de carteles y rotulos comerciales: captura de imagen y transcripcion de la cadena de texto contenida mediante CLIP4STR-B-Synth-STR, adecuado por su precision superior al 95 % en IIIT5K y datasets limpios.
- Sistemas de acceso a la informacion para bajo vision: extraccion de texto de fotografias de calle o documentos para su lectura sintetizada, gracias al rendimiento en SVT (94,44 %) y CUTE80 (94,44 %).
- Automatizacion de inventarios logisticos: lectura de etiquetas y numeros de serie impresos en cajas, con precision aceptable en texto curvo (curve: 70,98 %) pero con limitaciones en orientaciones multiples.
- Pipelines de reconocimiento de matricula o numeracion: aplicable a cadenas cortas alfanumericas impresas, siempre que la orientacion sea aproximadamente horizontal.
- Baseline de investigacion en STR: util para replicar resultados del TysirAI STR board 2026.6 y comparar frente a variantes con datos reales.
- Preprocesado en pipelines de OCR de documentos escaneados: transcripcion de encabezados, sellos y marcas textuales aisladas, integrante de un sistema mayor con un detector de texto.
- Extraccion de texto en imagenes de redes sociales o carteles artisticos: rendimiento moderado (artistic: 63,33 %) que permite filtrar candidatos para revision manual.

## Benchmarks y rendimiento
Datos declarados por el autor en la model card (run `b0cc1f594469db51` del TysirAI str board 2026.6; valores no verificados):

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 96,97 | 99,10 |
| SVT | test | 94,44 | 97,48 |
| IC03 | test | 95,32 | 96,91 |
| IC13 | test | 95,16 | 97,18 |
| IC15 | test | 83,82 | 92,24 |
| SVTP | test | 90,54 | 95,22 |
| CUTE80 | test | 94,44 | 97,48 |
| SVHN | test | 68,78 | 70,12 |
| COCO-Text-V2 | valid | 69,15 | 81,01 |
| TextZoom | test | 92,20 | 95,96 |
| Union14M-L curve | benchmark_curve | 70,98 | 87,44 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 26,00 | 39,99 |
| Union14M-L artistic | benchmark_artistic | 63,33 | no disponible |

Nota: la informacion proporcionada interrumpe el listado de resultados de Union14M-L artistic antes de publicar el valor 1 - NED; se indica como no disponible. Tampoco constan cifras para otros benchmarks habituales (HumanEval, GSM8K, MMLU) por no ser aplicables a esta tarea.

## Requisitos de hardware
- VRAM estimada: no publicada por el autor. Con 158.256.318 parametros en FP16 el modelo ronda los 0,32 GB solo en pesos (aprox. 316 MB), mas activaciones y memoria del encoder CLIP; 0,6 GB en disco es coherente con pesos safetensors en 16 bits.
- GPU recomendadas: no disponible en la informacion proporcionada. Para una inferencia agil de un modelo de este tamano serian suficientes GPU consumer de gama media o alta (por ejemplo RTX 3060/4070/4090) y, en general, cualquier GPU con al menos 2-4 GB de VRAM, aunque esta afirmacion es una estimacion y no un dato publicado.
- Cabida en GPU consumer: si, segun las estimaciones anteriores; no hay datos oficiales de consumo.
- Opciones de despliegue: no se detallan en la informacion disponible (no aparece soporte de vLLM, llama.cpp, Ollama ni TGI). La libreria asociada es `tysirai`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. El autor publica los resultados dentro del TysirAI STR board 2026.6, pero no se detallan otros modelos del tablero ni sus cifras. Como referencia categorial, los reconocedores STR sinteticos como los derivados de PARSeq, ABINet o TRBA se entrenan habitualmente sobre MJSynth y SynthText, pero no hay valores verificables en la informacion proporcionada para construir la comparativa.

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/CLIP4STR-B-Synth-STR | 158.256.318 | no disponible | 96,97 % | Apache-2.0 | Hugging Face, 501 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados. Al entrenarse solo con datos sinteticos (MJSynth, SynthText), es previsible una brecha de dominio frente a texto real en escenas complejas; el bajo rendimiento en Union14M-L multi-oriented (26,00 %) y SVHN (68,78 %) sugiere dificultades con orientaciones multiples, texto muy degradado o numerico complejo.
- Riesgo de alucinacion: en STR el riesgo se manifiesta como transcripciones incorrectas en caracteres individuales (1 - NED mide la distancia de edicion), especialmente en escenarios difusos o girados.
- Limitaciones de contexto e idioma: no hay informacion sobre idiomas soportados; los datasets de entrenamiento sinteticos suelen estar dominados por caracteres latinos en minusculas/mayusculas, por lo que idiomas no latinos o alfabetos distintos podrian no estar cubiertos.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0, permisiva para uso comercial. La model card indica explicitamente que la licencia de los datos de entrenamiento es desconocida (`training_data: unknown`), lo que puede suponer riesgo legal para algunos casos de produccion.
- Caveats para produccion: los resultados de benchmark no estan verificados (`verified: false`), el autor no documenta un harness de reproduccion fuera del tablero TysirAI, y no hay guia de cuantizacion ni de despliegue.
- La informacion disponible interrumpe el listado de resultados de Union14M-L artistic, por lo que el rendimiento en esa particion puede estar incompleto.

## Enlaces
- Hugging Face: https://huggingface.co/tysirai/CLIP4STR-B-Synth-STR
- Paper de la arquitectura: https://arxiv.org/abs/2305.14014
- Tablero de resultados STR-Leaderboard (run 2026.6): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Datasets de evaluacion referenciados: https://huggingface.co/datasets/tysirai/IIIT5K-STR, https://huggingface.co/datasets/tysirai/SVT-STR, https://huggingface.co/datasets/tysirai/IC03-STR, https://huggingface.co/datasets/tysirai/IC13-STR, https://huggingface.co/datasets/tysirai/IC15-STR, https://huggingface.co/datasets/tysirai/SVTP-STR, https://huggingface.co/datasets/tysirai/CUTE80-STR, https://huggingface.co/datasets/tysirai/SVHN-STR, https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR, https://huggingface.co/datasets/tysirai/TextZoom-STR, https://huggingface.co/datasets/tysirai/Union14M-L-STR
