# tysirai/MGP-STR-Base-STR

## Resumen

MGP-STR-Base-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por tysirai bajo el identificador `tysirai/MGP-STR-Base-STR`. Se trata de un modelo de la familia MGP-STR (Multi-Granularity Prediction for Scene Text Recognition, referencia arXiv 2209.03592) en su variante Base, orientado a la tarea `image-to-text`: el modelo recibe una imagen recortada de una palabra o linea de texto y devuelve la transcripcion correspondiente.

El modelo cuenta con 147.952.305 parametros (metadatos del Hub) y un repositorio de 0,6 GB en formato safetensors, lo que lo situa en la gama de modelos de vision ligeros y desplegables en GPU de consumo. La model card declara que el entrenamiento se realizo sobre los conjuntos sinteticos MJSynth y SynthText, los habituales para preentrenamiento en reconocimiento de texto en escena, y reporta resultados en los benchmarks clasicos del area (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, TextZoom) ademas de los subconjuntos de Union14M-L.

Su relevancia practica radica en que ofrece exactitud competitiva en texto regular con una licencia Apache-2.0 permisiva y un tamano reducido, aunque los resultados en subconjuntos de Union14M-L (multi-oriented, curve, artistic) evidencian una brecha significativa frente a los benchmarks academicos clasicos, algo comun en modelos entrenados exclusivamente con datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia MGP-STR (referencia arXiv:2209.03592); detalles exactos de capas no disponibles |
| Parametros totales | 147.952.305 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto; secuencia generada de longitud acotada tipo palabra o linea, sin valor declarado) |
| Tipos de cuantizacion | No disponible (repositorio en safetensors; el autor no declara cuantizaciones GGUF/ONNX) |
| Idiomas soportados | No disponibles (datasets de entrenamiento sinteticos basados en alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-to-text |
| Tarea (autor) | str/recognition |
| Datasets de entrenamiento declarados | MJSynth, SynthText |
| Tamano del repositorio | 0,6 GB |
| Libreria | `tysirai` |

## Arquitectura y entrenamiento

El modelo sigue la aproximacion MGP-STR (Multi-Granularity Prediction for Scene Text Recognition), una familia de reconocedores de texto en escena que combina una vision transformer con un modulo de prediccion multi-granularidad para explotar la informacion a nivel de caracter, subpalabra y palabra. La model card no detalla el numero de capas, dimensiones de atencion ni la resolucion de entrada, por lo que esos extremos se consideran no disponibles.

El entrenamiento se declara con dos datasets sinteticos, MJSynth y SynthText, que constituyen el esquema habitual de preentrenamiento en STR: millones de imagenes renderizadas con variaciones de fuente, fondo y transformaciones geometricas. No hay indicacion en la informacion disponible de que se haya realizado ajuste fino con datos reales, ni de fases de RLHF o DPO, lo cual es coherente con una tarea discriminativa de imagen a texto. Tampoco consta informacion sobre la composicion exacta del dataset, el numero de tokens o pasos de entrenamiento.

## Capacidades

- Reconocimiento de texto en escena a nivel de palabra o linea sobre imagenes recortadas (tarea `str/recognition`).
- Generacion de transcripciones en alfabeto latino (inferida de los datasets MJSynth y SynthText; no se declara la lista de idiomas).
- Evaluada en los benchmarks clasicos de reconocimiento de texto en escena: IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y subconjuntos de Union14M-L.
- No dispone de soporte declarado de tool calling ni de function calling.
- No dispone de capacidades de agente, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades multimodales fuera de la lectura de texto: sin vision generalista (descripcion de imagenes), sin audio y sin generacion de texto libre.

## Casos de uso

- Digitalizacion de carteles y senaletica en interiores: el modelo transcribe recortes de palabras en fotografias con orientacion mayoritariamente horizontal; su rendimiento en IC13 (94,98 % de exactitud de palabra) lo hace adecuado para carteles de alta legibilidad.
- Lectura de matrículas, etiquetas y codigos de producto en lineas de produccion: con imagenes controladas y texto alfanumerico en horizontal, el 95-96 % de exactitud en SVT e IIIT5K permite una primera pasada automatica con revision humana de los casos de baja confianza.
- Extraccion de texto en capturas de pantalla y documentos escaneados: al recibir recortes de linea, se puede encadenar con un detector de texto (por ejemplo, una etapa de deteccion de cajas) para construir un pipeline OCR de dos etapas.
- Indexacion de imagenes en archivos y repositorios: procesar lotes de fotografias para obtener el texto visible y alimentar un buscador; el tamano de 148 M de parametros facilita el procesado por lotes en una sola GPU.
- Preprocesado para sistemas de asistencia a la accesibilidad: lectura en voz alta de rotulos en tiempo real desde un dispositivo movil o embebido, siempre que el texto aparezca en orientacion casi horizontal.
- Analisis de texto en escenas naturales con texto corto (SVTP, CUTE80): util para productos de realidad aumentada que necesitan leer nombres de calles o etiquetas con perspectiva moderada, aunque con margen de error relevante (90,23 % en SVTP y 89,24 % en CUTE80).
- Validacion de calidad en pipelines sinteticos: al estar entrenado con MJSynth y SynthText, sirve como linea base para medir la deriva entre el dominio sintetico y las imagenes reales del proyecto antes de invertir en ajuste fino.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`), run `e5c36836b559d024` del board `TysirAI str board 2026.6`.

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 96,17 | 98,69 |
| SVT | test | 95,67 | 98,41 |
| IC03 | test | 94,77 | 96,61 |
| IC13 | test | 94,98 | 96,82 |
| IC15 | test | 83,73 | 91,44 |
| SVTP | test | 90,23 | 94,95 |
| CUTE80 | test | 89,24 | 93,66 |
| SVHN | test | 64,82 | 65,76 |
| COCO-Text-V2 | valid | 67,47 | 79,70 |
| TextZoom | test | 91,05 | 95,29 |
| Union14M-L curve | benchmark_curve | 55,23 | 73,44 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 13,95 | 27,31 |
| Union14M-L artistic | benchmark_artistic | 52,89 | no disponible en la informacion proporcionada |

No se han publicado en la informacion disponible otros resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K), que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB de pesos (147,95 M de parametros x 4 bytes) mas activaciones; entorno de 1-2 GB para lotes pequenos.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB de pesos mas activaciones; inferior a 1 GB en total para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; las GPU de centro de datos (A100, H100, L4, T4) son utiles para procesado por lotes de alto volumen.
- GPU de consumo: cabe sin problema en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y en GPU integradas con 4 GB o mas, asi como en Apple Silicon.
- Opciones de despliegue: el repo esta en safetensors con `library_name: tysirai` y la model card no declara compatibilidad con vLLM, TGI, llama.cpp ni Ollama. El despliegue requerira cargar los pesos con la libreria `tysirai` o convertirlos a ONNX/TensorRT para produccion; los convertidores GGUF no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles; para una red de unos 148 M de parametros sobre imagen de palabra, en GPU moderna se espera inferencia en el orden de milisegundos por recorte, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Resultado representativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/MGP-STR-Base-STR | 147,95 M | imagen de palabra; sin ventana de contexto textual declarada | IIIT5K 96,17 % word accuracy; Union14M-L multi-oriented 13,95 % | Apache-2.0 | Hugging Face |
| Familia MGP-STR original (arXiv 2209.03592) | No disponible en esta ficha | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Paper arXiv |
| Otros reconocedores STR entrenados con MJSynth/SynthText | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos comparativos verificados de modelos alternativos de reconocimiento de texto en escena, por lo que la comparativa se limita a la referencia al articulo original de la familia MGP-STR.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado solo con datos sinteticos (MJSynth, SynthText), lo que provoca caidas fuertes en imagenes reales complejas, como se observa en Union14M-L multi-oriented (13,95 % de exactitud de palabra) y SVHN (64,82 %).
- Riesgo de alucinacion: en tareas de reconocimiento de texto, un modelo generativo puede producir palabras plausibles pero incorrectas cuando el texto es ambiguo, borroso o de baja resolucion; se recomienda incorporar umbrales de confianza.
- Limitacion de orientacion: la evaluacion en Union14M-L multi-oriented con 13,95 % de exactitud indica que el modelo no esta preparado para texto rotado o en angulos arbitrarios; se requiere una etapa de rectificacion o deteccion previa.
- Limitacion en texto artistico y curvo: 52,89 % en artistic y 55,23 % en curve, valores insuficientes para produccion sin revision humana en esos dominios.
- Restriccion de licencia: los pesos y el codigo se declaran Apache-2.0, permisiva para uso comercial; sin embargo, la model card indica que la licencia del dataset de entrenamiento es `unknown`, lo que conviene revisar antes de despliegues comerciales de alto riesgo.
- Idioma: no se declara cobertura linguistica; entrenar con MJSynth y SynthText sugiere alfabeto latino, pero la lista exacta de caracteres soportados no esta disponible, lo que impide garantizar soporte de acentos, diacriticos o alfabetos no latinos.
- Tarea restringida: no es un modelo de proposito general; no debe esperarse generacion de texto libre, razonamiento, codigo ni capacidades conversacionales.
- Verificacion de resultados: todos los benchmarks estan marcados como `verified: false` en la model card y proceden de un board propio del autor, por lo que deben tratarse como datos declarados, no auditados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MGP-STR-Base-STR
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Articulo de referencia MGP-STR: https://arxiv.org/abs/2209.03592
