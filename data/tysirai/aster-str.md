# tysirai/ASTER-STR

## Resumen

ASTER-STR es un modelo de reconocimiento de texto en escena (*scene text recognition*, STR) publicado por el usuario tysirai en Hugging Face. La tarea declarada en el Hub es `image-to-text` dentro del subtipo `str/recognition`: recibe una imagen recortada que contiene una palabra y devuelve la transcripcion textual correspondiente. El modelo cuenta con 21.086.601 parametros y un repositorio de 0,1 GB, lo que lo situa en la liga de los reconocedores ligeros desplegables en hardware modesto.

La relevancia del modelo reside en que el autor publica resultados en doce conjuntos de evaluacion del ecosistema STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y tres subconjuntos de Union14M-L) bajo un mismo protocolo y con dos metricas complementarias: exactitud por palabra y 1 - NED (distancia de edicion normalizada). Los datos estan registrados en el `model-index` de la model card, aunque marcados como no verificados (`verified: false`) y generados por el tablero propio del autor (TysirAI str board 2026.6, ejecucion c64afcbf28a9c874).

El modelo se distribuye con licencia MIT tanto para codigo como para pesos, en formato safetensors, y la model card indica que fue entrenado sobre MJSynth y SynthText, dos corpus sinteticos clasicos del campo. No se dispone de informacion sobre idiomas soportados ni sobre la arquitectura interna mas alla de lo indicado en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no especificada en la model card; tarea `str/recognition`) |
| Parametros totales | 21.086.601 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo imagen-a-texto de palabra recortada; no aplica una ventana de contexto textual documentada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos); licencia del dataset de entrenamiento: desconocida |
| Formato de pesos | safetensors |

Metadatos adicionales: ID `tysirai/ASTER-STR`, libreria `tysirai`, tipo `hosted`, version `v1`, 606 descargas, 0 likes, creado el 2026-12-04 y actualizado el 2026-12-29. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. Los metadatos del Hub indican la tarea `str/recognition` dentro del pipeline `image-to-text`, y el nombre del modelo sugiere una implementacion del paradigma ASTER (reconocimiento de texto en escena con rectificacion y modelo de secuencia), pero la model card no confirma ni describe componentes concretos (encoder, rectificador, modulo de atencion, decodificador CTC o attention). No se documenta longitud de contexto, ventana de caracteres, resolucion de entrada ni estrategia de decodificacion.

En cuanto al entrenamiento, la model card declara como datasets MJSynth y SynthText, ambos corpus de texto sintetico renderizado sobre fondos reales, muy utilizados para preentrenar reconocedores STR. No se indica el numero de tokens, el numero de imagenes, la composicion exacta del dataset, la existencia de fases de ajuste fino supervisado sobre datos reales, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, beam search, etc.).

## Capacidades

- Reconocimiento de texto en escena sobre recortes de palabra: la tarea declarada es `str/recognition` con pipeline `image-to-text`.
- Transcripcion de palabras en condiciones controladas: los resultados declarados alcanzan 93,0 de exactitud por palabra en IIIT5K y 91,14 en IC13.
- Evaluacion con doble metrica: el autor reporta exactitud por palabra y 1 - NED, lo que permite medir tanto coincidencia exacta como calidad parcial de la transcripcion.
- Inferencia ligera: con 21,1 millones de parametros y 0,1 GB de repositorio, el modelo es adecuado para entornos con recursos limitados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta declarado).
- Capacidad de thinking mode, vision general, audio u otras: no disponible. La vision se limita a la entrada de imagen propia de la tarea STR.

## Casos de uso

- Digitalizacion de carteles y rotulos comerciales: el modelo puede transcribir recortes de palabras obtenidos tras un detector de texto para alimentar un indice de busqueda; su tamano de 21,1 M de parametros permite ejecutarlo en CPU o en GPU de gama baja dentro de un pipeline OCR completo.
- Lectura de matriculas y codigos en imagenes de trafico: con 91,14 de exactitud en IC13 y 87,48 en SVT, es apto para escenarios de texto alfanumerico relativamente limpio, siempre que se combine con un detector y se valide en el dominio concreto.
- Enriquecimiento de catalogos de productos: transcripcion de etiquetas, precios y nombres en fotografias de estanterias o productos, usando los recortes de palabra como entrada del modelo.
- Procesamiento de documentos escaneados con texto impreso: como paso de reconocimiento sobre lineas o palabras segmentadas previamente, aprovechando la metrica 1 - NED (97,55 en IIIT5K) para decidir si una lectura requiere revision humana.
- Modulo de reconocimiento en aplicaciones moviles o embebidas: el reducido numero de parametros y el formato safetensors de 0,1 GB facilitan el despliegue en dispositivos con memoria limitada para tareas de lectura puntual de texto.
- Generacion de datos de entrenamiento y evaluacion: el modelo puede usarse como baseline o etiquetador automatico sobre recortes sinteticos (MJSynth, SynthText) para medir la calidad de otros reconocedores en el mismo protocolo del tablero TysirAI.
- Filtrado de texto en imagenes de redes sociales: transcripcion de palabras superpuestas en memes o miniaturas, aceptando que en dominios muy ruidosos (COCO-Text-V2, SVHN) la exactitud declarada cae hasta el 52,37 y el 54,03 respectivamente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (todos con `verified: false`; fuente: TysirAI str board 2026.6, ejecucion c64afcbf28a9c874, `https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6`).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 93,00 | 97,55 |
| SVT | test | 87,48 | 94,74 |
| IC03 | test | 89,37 | 93,94 |
| IC13 | test | 91,14 | 95,43 |
| IC15 | test | 73,86 | 87,17 |
| SVTP | test | 77,98 | 89,77 |
| CUTE80 | test | 81,25 | 90,90 |
| SVHN | test | 54,03 | 54,39 |
| COCO-Text-V2 | valid | 52,37 | 69,00 |
| TextZoom | test | 85,52 | 91,70 |
| Union14M-L (curve) | benchmark_curve | 29,88 | 62,41 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 10,15 | 25,02 |
| Union14M-L (artistic) | benchmark_artistic | 25,67 | 64,92 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (por ejemplo MMLU, HumanEval o GSM8K no aplican a esta tarea). Los datos anteriores son los unicos proporcionados por el autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 21.086.601 parametros, en precision completa (FP32) los pesos ocupan aproximadamente 84 MB; en FP16/BF16, unos 42 MB. La VRAM total depende del tamano de las imagenes de entrada y del framework, pero el modelo cabe con holgura en cualquier GPU con 2 GB o mas.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamano, el modelo puede ejecutarse en GPU de datacenter (A100, H100) sin aprovechar su capacidad, y es mas razonable en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, o incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en iGPU modernas, dado el tamano de pesos inferior a 100 MB.
- Opciones de despliegue: la libreria declarada es `tysirai` (no estandar); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. El formato safetensors permite cargarlo con frameworks de Python habituales si el codigo de inferencia esta disponible.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (mismos parametros, misma tarea o mismo protocolo de evaluacion). No es posible construir una comparativa con cifras fiables sin inventar datos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ASTER-STR | 21.086.601 | no disponible | Ver tabla de benchmarks (no verificado) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse sobre datos sinteticos (MJSynth, SynthText) es previsible un sesgo hacia tipografias y fondos sinteticos, aunque el autor no lo declara.
- Riesgo de alucinacion: en tareas STR el riesgo se manifiesta como transcripciones incorrectas o sustituciones de caracteres; la metrica 1 - NED (por debajo de la exactitud en todos los conjuntos) indica que parte de las salidas son parcialmente correctas, no exactas.
- Limitaciones de dominio: el rendimiento cae de forma marcada en Union14M-L multi-oriented (10,15 de exactitud por palabra), artistic (25,67), curve (29,88), SVHN (54,03) y COCO-Text-V2 (52,37). El modelo no parece robusto ante texto rotado, curvo, artistico o en escenas muy ruidosas.
- Limitaciones de contexto o idioma: no se declara que idiomas soporta el modelo; los datasets de entrenamiento y evaluacion son mayoritariamente de alfabeto latino, por lo que no hay evidencia de soporte multilingue.
- Restricciones de licencia: la licencia MIT cubre codigo y pesos, pero la licencia de los datos de entrenamiento figura como desconocida, lo que puede afectar a usos comerciales que requieran trazabilidad completa del dataset.
- Caveat de produccion: todos los resultados del `model-index` estan marcados como `verified: false` y proceden del tablero del propio autor, no de una evaluacion independiente. No se documenta la arquitectura ni el codigo de inferencia, y la libreria `tysirai` no es un framework estandar, lo que puede complicar la integracion y el mantenimiento.
- No se dispone de informacion sobre latencia, throughput ni requisitos minimos verificados, por lo que cualquier dimensionamiento en produccion debe medirse directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ASTER-STR
- Resultados del tablero TysirAI (fuente de los benchmarks): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Datasets de evaluacion referenciados en el model-index (todos bajo el espacio de nombres tysirai): `tysirai/IIIT5K-STR`, `tysirai/SVT-STR`, `tysirai/IC03-STR`, `tysirai/IC13-STR`, `tysirai/IC15-STR`, `tysirai/SVTP-STR`, `tysirai/CUTE80-STR`, `tysirai/SVHN-STR`, `tysirai/COCO-Text-V2-STR`, `tysirai/TextZoom-STR`, `tysirai/Union14M-L-STR`
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
