# tysirai/VGG-CTC-STR

## Resumen

VGG-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai. Se trata de un modelo pequeno, de solo 5,57 millones de parametros, que combina un backbone convolucional de tipo VGG con una cabeza de decodificacion CTC (Connectionist Temporal Classification) para transcribir directamente imagenes de texto a cadenas de caracteres sin necesidad de un modulo de atencion ni de un decodificador autorregresivo. El modelo esta pensado para la tarea de image-to-text aplicada a recortes de palabras en escenas naturales.

El modelo se distribuye con licencia Apache-2.0 tanto para el codigo como para los pesos, y se ha entrenado sobre los datasets sinteticos MJSynth y SynthText, que son el estandar habitual para preentrenar reconocedores de texto antes de un ajuste fino supervisado. Su interes practico radica en su reducido coste computacional: con apenas 5,5 millones de parametros puede ejecutarse en CPU o en GPUs de gama baja, lo que lo hace util como componente ligero dentro de pipelines de OCR o como linea base para experimentacion.

El autor mantiene un leaderboard propio (TysirAI str board 2026.3) en el que se reportan resultados sobre multiples benchmarks publicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los benchmarks de Union14M-L). Los resultados son heterogeneos: buenos en escenas controladas y claramente limitados en escenas no curvadas, artisticas o muy desordenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo VGG con cabeza de decodificacion CTC |
| Parametros totales | 5.570.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con licencia desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema clasico de reconocimiento de texto en escena basado en CNN + CTC: un extractor de caracteristicas convolucional con estructura tipo VGG procesa la imagen de entrada y produce una secuencia de mapas de caracteristicas que se aplanan en el eje vertical; a continuacion, una capa recurrente o lineal proyecta cada columna en una distribucion sobre el vocabulario de caracteres, y la funcion de perdida CTC alinea la secuencia de salida con la transcripcion objetivo sin requerir segmentacion caracter a caracter. Este diseno permite entrenar de extremo a extremo y decodificar con un simple argmax seguido de colapso de repeticiones y eliminacion de blancos.

El entrenamiento se realizo sobre MJSynth y SynthText, dos corpus sinteticos generados por renderizado de texto sobre fondos naturales, que suman millones de recortes de palabras en ingles. No se dispone de informacion sobre el numero exacto de tokens o imagenes vistas, la composicion detallada del dataset, ni sobre si se aplico ajuste fino supervisado posterior, RLHF o aumentacion de datos especifica. La model card no documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en escena (image-to-text): transcribe recortes de palabras en imagenes naturales a cadenas de caracteres.
- Decodificacion CTC: produce secuencias de longitud variable sin necesidad de un decodificador autorregresivo separado.
- Entrenamiento sobre texto sintetico: generaliza razonablemente a dominios controlados (documentos, senalizacion, escenas frontales).
- No soporta tool calling ni function calling: es un modelo puramente visual, no un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el entrenamiento con MJSynth y SynthText sugiere un sesgo fuerte hacia el alfabeto latino en ingles.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la transcripcion de texto.

## Casos de uso

- Digitalizacion de senalizacion y rotulos: el modelo puede transcribir recortes de palabras en fotografias de carteles o paneles frontales, donde sus resultados en IC03 (81,53 % de word accuracy) e IC13 (81,55 %) son competitivos para su tamano.
- Preprocesado en pipelines de OCR documental: al ser un modelo de 5,5 M de parametros, puede actuar como primer filtro rapido sobre regiones candidatas antes de invocar un OCR mas pesado, reduciendo coste computacional.
- Lectura de matricula o codigos en entornos controlados: su buen rendimiento en IIIT5K (76,47 %) lo hace util para recortes de palabras bien recortados y con orientacion frontal.
- Linea base para investigacion en STR: sirve como referencia minima reproducible para comparar arquitecturas CNN+CTC frente a enfoques con atencion o transformers visuales.
- Prototipado en dispositivos de borde: con 5,5 M de parametros y pesos en safetensors, cabe en CPU y en GPUs integradas, lo que permite desplegarlo en sistemas embebidos o moviles para tareas de lectura de texto simple.
- Extraccion de texto en capturas de pantalla o interfaces: para recortes de palabras en ingles con fondo limpio, el modelo puede integrarse en herramientas de accesibilidad o automatizacion de UI.
- Analisis de imagenes de calle con texto frontal: util en tareas de inventario urbano (lectura de nombres de comercios, numeros de portal) siempre que las palabras esten razonablemente alineadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el leaderboard TysirAI str board 2026.3 (run 7d048789f386102d). Ninguno de los resultados esta verificado de forma independiente (`verified: false`).

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K (test) | 76,47 | 91,23 |
| SVT (test) | 75,43 | 90,54 |
| IC03 (test) | 81,53 | 90,36 |
| IC13 (test) | 81,55 | 91,53 |
| IC15 (test) | 52,62 | 77,62 |
| SVTP (test) | 56,59 | 81,99 |
| CUTE80 (test) | 51,39 | 76,76 |
| SVHN (test) | 42,44 | 44,58 |
| COCO-Text-V2 (valid) | 39,98 | 62,77 |
| TextZoom (test) | 71,84 | 85,17 |
| Union14M-L curve | 2,39 | 28,59 |
| Union14M-L multi-oriented | 0,29 | 5,74 |
| Union14M-L artistic | 15,44 | 62,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,57 M de parametros, aproximadamente 22 MB de pesos en precision completa); en fp16 o int8 el consumo es aun menor.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo puede ejecutarse en CPU sin problema. Para lotes grandes, una RTX 3060 o superior es mas que suficiente.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una GPU integrada, y en la mayoria de CPUs modernas.
- Opciones de despliegue: al no seguir la API de transformers, la integracion depende de la libreria propia `tysirai` indicada en la model card. Tambien puede exportarse a ONNX o TorchScript para servirlo con runtimes genericos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Word accuracy IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/VGG-CTC-STR | 5,57 M | imagen de recorte de palabra | 76,47 % | Apache-2.0 | Hugging Face |
| CRNN (Shi et al., 2015) | ~8-9 M | imagen de recorte de palabra | ~78-82 % (segun variante) | variable | Implementaciones publicas |
| Rosetta (Borisyuk et al., 2018) | ~40 M | imagen de recorte de palabra | ~80-84 % (segun variante) | variable | Implementaciones publicas |
| SATRN (Lee et al., 2019) | ~50-60 M | imagen de recorte de palabra | ~88-92 % (segun variante) | variable | Implementaciones publicas |

Nota: los valores de los modelos comparables son rangos orientativos procedentes de la literatura publica y no se han extraido de la informacion proporcionada en esta ficha; deben tomarse con cautela. No se dispone de una comparativa oficial del autor frente a estos modelos.

## Limitaciones y advertencias

- Rendimiento muy bajo en escenas no curvadas, multi-orientadas y artisticas: Union14M-L multi-oriented alcanza solo un 0,29 % de word accuracy y curve un 2,39 %, lo que indica que el modelo no esta disenado para texto curvado o rotado de forma agresiva.
- Bajo rendimiento en escenas naturales desordenadas: IC15 (52,62 %), SVTP (56,59 %) y CUTE80 (51,39 %) muestran una brecha clara frente a escenas controladas.
- SVHN y COCO-Text-V2 presentan resultados muy flojos (42,44 % y 39,98 %), lo que sugiere poca robustez ante texto en contextos muy variados o con ruido.
- Sesgo de dominio: entrenado solo con MJSynth y SynthText, ambos sinteticos y centrados en ingles; es probable que falle con alfabetos no latinos, caracteres especiales o tipografias no representadas.
- Riesgo de alucinacion de caracteres: como cualquier modelo CTC, puede producir transcripciones plausibles pero incorrectas en imagenes de baja calidad o con texto parcialmente ocluido.
- Licencia de los datos de entrenamiento desconocida: aunque los pesos y el codigo son Apache-2.0, la model card indica `training_data: unknown`, lo que conviene revisar antes de un uso comercial en produccion.
- Resultados no verificados: todos los benchmarks del model-index tienen `verified: false` y proceden del leaderboard del propio autor, por lo que no han sido validados por terceros.
- No es un modelo de lenguaje: no soporta generacion de texto libre, tool calling, agentes ni razonamiento; su unico uso es la transcripcion de texto en imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/VGG-CTC-STR
- Leaderboard de resultados del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia CTC (Graves et al., 2006): https://arxiv.org/abs/1904.01906 (referencia citada en los tags del modelo)
- Dataset MJSynth: no disponible enlace directo en la informacion proporcionada
- Dataset SynthText: no disponible enlace directo en la informacion proporcionada
