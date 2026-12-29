# tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR

## Resumen

TPS-ResNet-BiLSTM-Attn-CS-STR es un modelo de reconocimiento de texto en escenas naturales (*scene text recognition*, STR) publicado por el usuario tysirai en Hugging Face. Su nombre describe la arquitectura completa: una red de prediccion de puntos de control (*Thin-Plate Spline*, TPS) que rectifica la imagen del texto, seguida de un extractor de caracteristicas ResNet, un codificador secuencial BiLSTM y un mecanismo de atencion (*attention*) para decodificar la secuencia de caracteres. El sufijo "CS" apunta a una variante orientada a reconocimiento de conjuntos de caracteres, aunque la model card no detalla la diferencia respecto a la version estandar.

El modelo resuelve la tarea de image-to-text sobre recortes de palabras en escenas reales: dada una imagen de una palabra, devuelve su transcripcion. Cuenta con 49.730.297 parametros en pesos safetensors y un repositorio de 0,2 GB, lo que lo situa en la categoria de modelos ligeros desplegables en GPU de consumo. La referencia arXiv:1904.01906 corresponde al articulo de Baek et al. "What Is Wrong With Scene Text Recognition Model Comparisons?", que propone el benchmark y las arquitecturas TPS-ResNet-BiLSTM-Attn.

Su relevancia actual reside en que ofrece pesos abiertos bajo Apache-2.0 con resultados publicados en el leaderboard del autor sobre diez conjuntos estandar (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2 y TextZoom) mas los subconjuntos dificiles de Union14M-L. Los resultados son solidos en texto horizontal bien recortado (90,7 % de precision por palabra en IIIT5K) y caen drasticamente en texto curvo, multi-orientado o artistico, lo que delimita con claridad su ambito de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS-ResNet-BiLSTM-Attn (rectificacion TPS + ResNet + BiLSTM + atencion) |
| Parametros totales | 49.730.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por imagen de palabra recortada; salida de hasta 25 caracteres segun el diseno habitual de la arquitectura) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datasets de evaluacion son en ingles) |
| Licencia | Apache-2.0 (codigo, pesos y metadatos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de cuatro etapas descrito en arXiv:1904.01906. Primero, un modulo TPS estima una transformacion tps y rectifica la imagen de entrada para corregir deformaciones geometricas y curvaturas. Segundo, un backbone ResNet extrae un mapa de caracteristicas visuales. Tercero, una BiLSTM bidireccional modela las dependencias secuenciales a lo largo del eje horizontal del mapa. Cuarto, un decodificador basado en atencion genera la cadena de caracteres paso a paso condicionada por el estado del decodificador y los vectores de contexto calculados sobre la salida de la BiLSTM.

Los datasets declarados en la model card son MJSynth y SynthText, dos corpus sinteticos generados por renderizado de texto sobre fondos naturales, que suman del orden de millones de recortes de palabras en ingles. La model card no detalla el numero exacto de imagenes usadas, la composicion final del dataset, la resolucion de entrada, la longitud de hiperparametros ni si se aplico ajuste fino sobre algun conjunto real. Tampoco se documenta el uso de tecnicas como RLHF o DPO, logicamente fuera del ambito de un modelo discriminativo de OCR. La innovacion tecnica diferencial es la rectificacion TPS previa al reconocimiento, que permite al modelo manejar texto con cierta curvatura o perspectiva sin necesidad de rectificacion manual.

## Capacidades

- Reconocimiento de texto en escenas naturales sobre recortes de palabras individuales: devuelve la transcripcion de una imagen de texto.
- Rectificacion implicita de deformaciones geometricas leves mediante el modulo TPS, util en texto curvado o con perspectiva moderada.
- Decodificacion por atencion con salida de secuencia de caracteres, sin necesidad de segmentacion previa por caracter.
- Rendimiento evaluado sobre texto horizontal de escenas y texto de documentos: 90,7 % de precision por palabra en IIIT5K y 92,33 % en IC13.
- No dispone de tool calling, function calling ni capacidad de agentes.
- No es un modelo generativo conversacional ni tiene modo de razonamiento o modo thinking.
- No dispone de capacidades multimodales mas alla de la lectura de imagen de texto ni de procesamiento de audio.
- Cobertura multilingue: no disponible; los benchmarks publicados son en ingles, por lo que el soporte de otros alfabetos no esta acreditado.

## Casos de uso

- Digitalizacion de carteles y rotulos comerciales: dado un recorte de palabra extraido por un detector, el modelo devuelve la transcripcion para indexar puntos de interes en bases de datos de mapas o inventarios de comercio local. Es adecuado porque su precision en texto horizontal de escena (IC03 92,61 %, IC13 92,33 %) cubre rotulacion convencional.
- Lectura automatizada de matriculas y placas de identificacion en condiciones controladas: con recortes rectificados y texto alfanumerico horizontal, la tasa de acierto por palabra supera el 90 %, suficiente para pipelines con verificacion humana posterior.
- Extraccion de campos en documentos escaneados (cabeceras, numeros de referencia, importes): el modelo rinde en texto impreso de documentos (TextZoom 86,94 % de precision por palabra) y sirve como lector de ultimo tramo cuando no se requiere OCR de pagina completa.
- Anonimizacion de texto visible en imagenes de redes sociales: se detectan y transcriben palabras sensibles (nombres, telefonos) para aplicar redaccion. El modelo ligeros de 50 M de parametros permite procesar lotes grandes en GPU de consumo.
- Control de calidad en lineas de envasado: lectura de codigos y etiquetas impresas para comprobar que el texto coincide con el esperado, comparando la salida del modelo con el patron. La baja huella de memoria (0,2 GB de pesos) permite despliegue en el propio borde.
- Enriquecimiento de datasets de vision: generacion automatica de etiquetas de texto para imagenes de escena en procesos de anotacion supervisada, con filtro por confianza y revision manual de los casos de baja puntuacion.
- Preprocesado para pipelines de RAG sobre documentos escaneados: extraccion de encabezados y pies con texto horizontal antes de pasar el documento completo a un OCR de mayor alcance.

## Benchmarks y rendimiento

Resultados declarados por el autor en el leaderboard "TysirAI str board 2026.6" (run 69672804d6d456a4), no verificados de forma independiente.

| Dataset | Split | Precision por palabra (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 90,70 | 96,85 |
| SVT | test | 86,71 | 95,19 |
| IC03 | test | 92,61 | 96,16 |
| IC13 | test | 92,33 | 96,83 |
| IC15 | test | 72,80 | 87,62 |
| SVTP | test | 77,83 | 90,35 |
| CUTE80 | test | 73,96 | 87,85 |
| SVHN | test | 62,47 | 64,17 |
| COCO-Text-V2 | valid | 59,67 | 74,86 |
| TextZoom | test | 86,94 | 92,82 |
| Union14M-L curve | benchmark_curve | 11,05 | 42,96 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 1,17 | 10,75 |
| Union14M-L artistic | benchmark_artistic | 34,44 | no disponible |

Los resultados muestran rendimiento competitivo en texto horizontal de escena y documento (superior al 86 % en IIIT5K, SVT, IC03, IC13 y TextZoom) y una caida fuerte en texto irregular: IC15 (72,80 %), SVTP (77,83 %), CUTE80 (73,96 %), y sobre todo en los subconjuntos dificiles de Union14M-L, donde el reconocimiento de texto curvo y multi-orientado es practicamente nulo. Esta dispersion es coherente con la arquitectura TPS-ResNet-BiLSTM-Attn de referencia, disenada para texto horizontal.

## Requisitos de hardware

- VRAM estimada para inferencia: con 49,73 M de parametros en precision completa (FP32), los pesos ocupan aproximadamente 200 MB; en FP16 unos 100 MB. La memoria total de inferencia con activaciones para un lote de recortes de 100x32 px se situa tipicamente entre 0,5 y 1 GB, aunque el dato exacto no esta publicado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. GPU de datacenter como A100, H100 o L40S no aportan ventaja a este tamano de modelo; el cuello de botella sera el preprocesado de imagenes. En consumo, valen RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con 4 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta actual y en CPU con tiempos de inferencia superiores.
- Opciones de despliegue: al ser pesos safetensors de PyTorch, se sirve con un script propio o con TorchServe. No se ofrece formato GGUF, por lo que llama.cpp u Ollama no son aplicables sin conversion previa. vLLM y TGI estan orientados a modelos de lenguaje y no soportan esta arquitectura sin adaptacion. La opcion natural es un microservicio Python (FastAPI + PyTorch) o ONNX Runtime tras exportacion.
- Latencia y throughput estimados: no disponibles. Con un modelo de 50 M de parametros, el procesamiento por lotes en GPU deberia alcanzar cientos o miles de imagenes por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Licencia | Disponibilidad | Resultado indicado en la ficha |
|---|---|---|---|---|---|
| TPS-ResNet-BiLSTM-Attn-CS-STR | 49,73 M | Salida por atencion de secuencia de caracteres, longitud no disponible | Apache-2.0 | Hugging Face | IIIT5K 90,70 %; IC13 92,33 %; IC15 72,80 % |
| TPS-ResNet-BiLSTM-Attn (original de arXiv:1904.01906) | no disponible | misma arquitectura de referencia | no disponible | repositorios de investigacion | Resultados comparables al modelo del autor, no verificados en esta ficha |
| CRNN (Shi et al.) | no disponible | CTC, longitud variable | no disponible | implementaciones abiertas en repositorios | Benchmark no disponible en la informacion; inferior en curvatura y perspectiva |
| Modelos STR basados en transformer (ABINet, PARSeq) | no disponible | secuencia de hasta 25 caracteres | no disponible | repositorios de investigacion | No disponible en la informacion proporcionada |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada. La referencia directa y verificable es el articulo arXiv:1904.01906, que evalua esta arquitectura en los mismos conjuntos de benchmark.

## Limitaciones y advertencias

- Rendimiento muy bajo en texto curvo (11,05 % en Union14M-L curve) y multi-orientado (1,17 %), por lo que no es adecuado para escenas reales con rotaciones fuertes, texto vertical o tipografias artisticas.
- El rendimiento en textofotografico sucio (SVHN 62,47 %, COCO-Text-V2 59,67 %) indica sensibilidad a ruido, baja resolucion y fondos complejos.
- Los resultados son declarados por el autor en su propio leaderboard (metrica "verified: false"); no hay evaluacion independiente en los datos proporcionados.
- La model card no especifica el idioma de entrenamiento ni los alfabetos cubiertos. Los datasets sinteticos MJSynth y SynthText estan dominados por texto en ingles; usar el modelo con alfabetos no latinos, digitos con formatos locales o caracteres acentuados es arriesgado sin evaluacion previa.
- El alcance es por palabra recortada: assumes un detector previo que aisle el texto; el modelo no localiza palabras en la imagen.
- La licencia Apache-2.0 cubre codigo y pesos, pero los datos de entrenamiento se marcan como "unknown"; conviene revisar la procedencia si se exige trazabilidad de datos.
- No es un modelo de lenguaje: no genera texto libre, no acepta prompts ni tiene capacidades de razonamiento. No usar como sustituto de OCR de documentos completos.
- Sesgos: no se documentan sesgos especificos. Por el dominio sintetico de entrenamiento, es esperable un sesgo hacia tipografias rotuladas limpias y hacia distribuciones de palabras del dataset sintetico.
- La descargabilidad de los conjuntos de evaluacion del autor (por ejemplo tysirai/IIIT5K-STR) y la reproducibilidad exacta de las ejecuciones no se pueden confirmar con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR
- Paper de referencia: https://arxiv.org/abs/1904.01906
- Leaderboard de resultados del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset MJSynth: https://huggingface.co/datasets/MJSynth
- Dataset SynthText: https://huggingface.co/datasets/SynthText
- Repositorio del benchmark STR original (clovaai/deep-text-recognition-benchmark): https://github.com/clovaai/deep-text-recognition-benchmark
