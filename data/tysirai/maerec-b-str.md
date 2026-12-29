# tysirai/MAERec-B-STR

## Resumen
MAERec-B-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por tysirai, orientado a la tarea image-to-text: recibe una imagen recortada de una palabra o linea de texto y devuelve la transcripcion. Forma parte de la familia de modelos de reconocimiento de texto de tysirai y sigue la estela del trabajo MAERec (arXiv:2307.08723), un enfoque de reconocimiento de texto en escena basado en arquitectura transformer con atencion y aprendizaje auto-supervisado.

Con aproximadamente 142 millones de parametros y un repositorio de 0,6 GB en formato safetensors, el modelo tiene un tamano contenido que lo hace viable en GPU de consumo y en despliegues de alto rendimiento. Su relevancia actual radica en que ofrece resultados competitivos en los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom) y en los subconjuntos dificiles de Union14M-L, con metricas de exactitud por palabra y 1 - NED por encima del 97 % en los conjuntos limpios.

El modelo se distribuye bajo licencia MIT (codigo y pesos), lo que facilita su integracion en productos comerciales. Las lenguas soportadas no estan declaradas en la metadata del Hub; por los datasets de evaluacion utilizados (mayoritariamente en ingles) cabe esperar un enfoque principal hacia texto latino/ingles, aunque esto no se especifica de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; familia MAERec (transformer con atencion para reconocimiento de texto en escena) segun el paper asociado arXiv:2307.08723 |
| Parametros totales | 142.265.182 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion del Hub (pesos en safetensors, sin variantes GGUF declaradas) |
| Idiomas soportados | No disponible (evaluado principalmente en datasets de texto latino/ingles) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: desconocidos |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La informacion proporcionada identifica el modelo con la etiqueta `str/recognition` y la arquitectura MAERec referenciada por el arXiv 2307.08723. Se trata de un modelo de reconocimiento de texto en escena de tipo image-to-text con 142,3 millones de parametros, pensado para procesar recortes de texto en imagen y producir la cadena de caracteres correspondiente. No se detalla en la model card la configuracion exacta de capas, dimensionalidad de la atencion ni el mecanismo de decodificacion empleado.

El entrenamiento se asocia al dataset Union14M-L, el conjunto de gran escala de reconocimiento de texto en escena que da nombre al paper de referencia. La model card no documenta el numero de tokens, la composicion exacta del dataset ni si se aplicaron fases de ajuste como RLHF o DPO (no son procedimientos habituales en este tipo de modelos de vision, pero no se confirman). Tampoco se declaran innovaciones tecnicas adicionales como decodificacion especulativa. La evaluacion publicada se agrupa bajo el nombre "TysirAI str board 2026.6" (run 64faceb52e2554b5), lo que indica un pipeline propio de evaluacion del autor.

## Capacidades
- Reconocimiento de texto en escena (scene text recognition) a partir de imagenes recortadas, con salida directa de la cadena reconocida (image-to-text).
- Evaluado en escenarios complejos: texto curvado, multi-orientacion y artistico (subconjuntos de Union14M-L), ademas de datasets clasicos como SVTP, CUTE80, SVHN y TextZoom.
- Manejo de texto con variaciones de escala y resolucion: evaluado en TextZoom con 95,17 % de word accuracy.
- Reconocimiento en imagenes naturales: evaluado en COCO-Text-V2 con 83,12 % de word accuracy.
- Salida evaluada tanto por exactitud exacta de palabra (word accuracy) como por distancia de edicion normalizada (1 - NED).
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking en la informacion disponible.

## Casos de uso
- Digitalizacion de documentos y formularios: recortar campos de texto de escaneos o fotos y transcribirlos con el modelo; su 98,37 % de word accuracy en IIIT5K lo hace adecuado para texto impreso limpio.
- Lectura de matriculas, etiquetas y carteles en imagenes de calle: su rendimiento en IC15 (89,17 %), SVTP (94,11 %) y CUTE80 (98,96 %) lo orienta a texto en escena no controlado.
- Extraccion de texto en capturas y fotos de pantalla: el modelo procesa recortes de palabras o lineas, util para pipelines de OCR ligero en aplicaciones moviles con inferencia en GPU de consumo.
- Reconocimiento de texto en imagenes con diferentes resoluciones: el resultado de 95,17 % en TextZoom permite usarlo en flujos donde las imagenes llegan a escalas heterogeneas.
- Analisis de imagenes de redes sociales o contenido web: 83,12 % de word accuracy en COCO-Text-V2, util como primera pasada en pipelines de moderacion o indexado de imagenes con texto.
- Reconocimiento de texto artistico o estilizado: 87,22 % en el benchmark artistic de Union14M-L, aplicable a carteles, logos o tipografias no estandar, con revision humana posterior.
- OCR de numero o texto en escenas con orientacion variable: 90,14 % en el benchmark multi-oriented de Union14M-L, adecuado para imagenes donde el texto no esta alineado horizontalmente.
- Componente de un pipeline OCR completo: al ser un reconocedor de recortes, se combina con un detector de texto previo para construir sistemas de lectura de documentos o escenas.

## Benchmarks y rendimiento
Todos los resultados siguientes son los declarados por el autor en la model card (model-index), no verificados de forma independiente, y provienen de la ejecucion "TysirAI str board 2026.6, run 64faceb52e2554b5".

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 98,37 | 99,63 |
| SVT | test | 97,53 | 99,45 |
| IC03 | test | 97,21 | 98,58 |
| IC13 | test | 98,54 | 99,43 |
| IC15 | test | 89,17 | 96,19 |
| SVTP | test | 94,11 | 98,06 |
| CUTE80 | test | 98,96 | 99,15 |
| SVHN | test | 87,96 | 88,52 |
| COCO-Text-V2 | valid | 83,12 | 92,13 |
| TextZoom | test | 95,17 | 97,71 |
| Union14M-L benchmark curve | benchmark_curve | 93,32 | 97,62 |
| Union14M-L benchmark multi-oriented | benchmark_multi_oriented | 90,14 | 95,46 |
| Union14M-L benchmark artistic | benchmark_artistic | 87,22 | 96,47 |

El resto de subconjuntos de Union14M-L no aparece completo en la informacion proporcionada. No se han publicado en la informacion disponible resultados frente a modelos de referencia (MMLU, HumanEval, GSM8K u otros no aplican a esta tarea).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 142,3 millones de parametros y pesos en safetensors, la huella en precision de 16 bits seria del orden de 0,3-0,6 GB, pero este calculo no lo confirma el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: no se indica compatibilidad explicita; por el tamano del modelo (142,3 M de parametros, repo de 0,6 GB) cabe esperar que quepa en GPU de consumo, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: el modelo usa la libreria `tysirai` (library_name declarado), con pesos en safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tarea y pipeline soportados en el Hub: image-to-text, etiqueta `str/recognition` y `hosted`.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye resultados de modelos comparables de reconocimiento de texto en escena (como PARSeq, ABINet o TrOCR) en los mismos datasets, por lo que no se puede establecer una comparativa numerica fiable. Como referencia estructural, la familia MAERec citada en el paper arXiv:2307.08723 es el punto de partida declarado, pero no se aportan cifras de otros modelos.

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento cae de forma notable en escenarios no controlados: 87,96 % en SVHN, 83,12 % en COCO-Text-V2 y 87,22 % en texto artistico de Union14M-L.
- No hay informacion sobre los datos de entrenamiento (`training_data: unknown` en la model card), lo que impide auditar sesgos o posibles filtraciones de los conjuntos de evaluacion.
- No se declaran los idiomas soportados; el uso con alfabetos no latinos no esta respaldado por datos.
- Es un modelo de reconocimiento de recortes de texto, no de deteccion: en imagenes completas requiere un detector previo de cajas de texto.
- No se documentan limites de longitud de entrada, resolucion de imagen esperada ni comportamiento con texto muy pequeno o curvas extremas.
- Licencia MIT para codigo y pesos: permite uso comercial y modificacion, pero la procedencia de los datos de entrenamiento no esta confirmada.
- No hay datos sobre riesgo de alucinacion en sentido generativo, pero al ser un modelo de reconocimiento puede producir transcripciones erroneas en texto degradado; se recomienda umbral de confianza o revision humana en aplicaciones criticas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/MAERec-B-STR
- Paper de referencia: https://arxiv.org/abs/2307.08723
- Dataset de entrenamiento citado: https://huggingface.co/datasets/Union14M-L
- Resultados del tablero de evaluacion: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
