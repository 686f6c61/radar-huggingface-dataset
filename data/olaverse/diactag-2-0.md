# olaverse/diactag-2.0

## Resumen

diactag-2.0 es un modelo de restauracion de diacriticos, marcas tonales y vocales arabes (tashkil) desarrollado por olaverse. A diferencia de los enfoques generativos, no produce texto nuevo: clasifica cada caracter de la entrada y le anade las marcas correspondientes, de modo que los caracteres base se copian literalmente y nunca se predicen. Esto garantiza por construccion que la salida sea siempre la entrada con marcas anadidas, eliminando el riesgo de corrupcion del texto original.

El modelo cubre 11 idiomas: yoruba, igbo, hausa, vietnamita, polaco, turco, portugues, espanol, frances, italiano y arabe. La version 2.0 mantiene la precision de diactag-1.0 en sus diez idiomas originales y anade diacritizacion completa del arabe, incluyendo un modo sin terminaciones de caso (i'rab) para el vocabulario parcial que usa el arabe moderno. Segun la model card, en benchmarks de arabe estandar moderno se situa segundo de cinco diacritizadores abiertos evaluados.

Tecnicamente es un transformer bidireccional a nivel de caracter de 37,9 millones de parametros (12 capas, 512 de dimension oculta, 8 cabezas, RoPE, SwiGLU, RMSNorm), con cabezas separadas de forma y tono, mas una cabeza de identificacion de idioma y otra de caracteres enmascarados usada en entrenamiento. Incluye exportacion ONNX int8 de 38,6 MB y funciona de forma nativa en CPU, lo que lo hace adecuado para preprocesado ligero en pipelines de NLP de bajo recurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional a nivel de caracter con cabezas por caracter de SHAPE y TONE (mas cabezas de language-ID y caracteres enmascarados en entrenamiento); 12 capas, 512 hidden, 8 cabezas, RoPE, SwiGLU, RMSNorm |
| Parametros totales | 37,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | longitud de entrada arbitraria mediante ventanas deslizantes de 384 caracteres con stride 256 |
| Tipos de cuantizacion | fp32 (ONNX) e int8 (ONNX) |
| Idiomas soportados | yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`ckpt_final.pt`, 151,6 MB), ONNX fp32 (`diactag.onnx`, 152,1 MB), ONNX int8 (`diactag.int8.onnx`, 38,6 MB); ficheros auxiliares `labels.json`, `calibration.json`, `lexicon.json`, `density_floors.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer bidireccional que opera sobre secuencias de caracteres en lugar de tokens subword. Cada posicion recibe dos predicciones independientes: una clase de forma (18 clases) y una clase de tono (15 clases), sobre un espacio de etiquetas versionado (spec 2.0.0) de 986 caracteres. La legalidad de cada combinacion forma-tono se enmascara por idioma, lo que restringe el espacio de salida a las marcas validas de cada lengua. El modelo incorpora una cabeza de deteccion de idioma que permite omitir el parametro de lengua en inferencia.

El procesamiento de entradas largas se resuelve con ventanas deslizantes de 384 caracteres y stride de 256, de modo que la longitud de entrada no esta limitada por una ventana fija. La inferencia admite umbral de confianza minima (`min_confidence`) para dejar sin modificar caracteres dudosos, respeto de marcas ya presentes (`respect_existing`, activado por defecto) y reranking con lexico (`lexicon_mode="rerank"`). Para arabe existe un modo `case_endings=False` que elimina vocal, tanwin y sukun de la ultima letra de cada palabra conservando la shadda. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el codigo de entrenamiento e inferencia esta incluido en el repositorio (`code/`, `notebooks/`).

## Capacidades

- Restauracion de diacriticos y marcas tonales en 11 idiomas mediante clasificacion por caracter, sin generacion de texto.
- Diacritizacion completa de arabe con tashkil: fatḥa, ḍamma, kasra, sukun, tanwin y shadda.
- Modo de arabe sin terminaciones de caso (`case_endings=False`) para vocabulacion parcial.
- Deteccion automatica de idioma integrada (cabeza propia), con salida de etiqueta y probabilidad.
- Garantia de no corrupcion: los caracteres base se copian, nunca se predicen; la model card reporta compliance 1.0000 en todos los benchmarks por construccion.
- Umbral de confianza por caracter (`min_confidence`) y respeto de marcas existentes (`respect_existing`).
- Reranking con lexico (`lexicon.json`) para mejorar la precision en palabras conocidas.
- Procesamiento por lotes (`restore_batch()`) y salida de detalles por caracter con confianza (`return_details=True`).
- Ejecucion en CPU mediante backend ONNX int8, con latencia aproximada de 8 ms por frase tipica en un portatil.
- No soporta tool calling, function calling, agentes, vision ni audio; es una tarea de etiquetado de tokens.

## Casos de uso

- Preprocesado de corpus de bajo recurso: restaurar diacriticos en textos yoruba, igbo o hausa antes de entrenar modelos de traduccion o TTS, aprovechando que la salida conserva exactamente los caracteres originales.
- Vocabulacion de texto arabe para TTS: el modo `case_endings=True` produce vocalizacion completa apta para sintesis de voz, y el modo `case_endings=False` sirve para texto moderno parcialmente vocalizado.
- Normalizacion de entradas de usuario en buscadores y motores de recuperacion: anadir marcas a consultas sin diacriticos para mejorar la coincidencia lexica, con umbral de confianza para no alterar terminos dudosos.
- Ensenanza de idiomas: generar material didactico vocalizado de arabe, yoruba o vietnamita a partir de texto plano, con deteccion automatica de idioma para lotes multilingues.
- Procesado por lotes en CPU: desplegar el ONNX int8 en servidores sin GPU para diacritizar grandes volumenes de texto con latencia de milisegundos por frase.
- Pipelines de NLP multilingues: usar la cabeza de deteccion de idioma como paso previo para enrutar texto a los modelos especificos de cada lengua.
- Correccion y enriquecimiento editorial: reranking con lexico para fijar la grafia de palabras frecuentes en portugues, espanol, frances o italiano antes de publicar.

## Benchmarks y rendimiento

La model card menciona que diactag-2.0 mantiene la misma precision que diactag-1.0 en sus diez idiomas originales, medida en el mismo benchmark, y que en benchmarks de arabe estandar moderno ocupa el segundo puesto de cinco diacritizadores abiertos evaluados. Sin embargo, no se incluyen cifras numericas de MMLU, HumanEval, GSM8K ni de las metricas propias de diacritizacion en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint PyTorch ocupa 151,6 MB; la inferencia en fp32 requiere aproximadamente 0,2-0,5 GB de VRAM, y el ONNX int8 unos 40 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo no necesita A100 ni H100. Funciona en RTX 4090, RTX 3060 y GPUs integradas.
- Cabe en cualquier GPU de consumo e incluso en CPU pura: el backend ONNX int8 restaura una frase tipica en unos 8 ms en un portatil.
- Opciones de despliegue: PyTorch nativo con el codigo del repositorio, ONNX Runtime (fp32 o int8), la libreria `olaverse` (v0.4.0+, con extras `[deeplearning]` y `[onnx]`) y la API hospedada de Olaverse (`POST /v1/diacritize`).
- Latencia y throughput: aproximadamente 8 ms por frase tipica con ONNX int8 en CPU; no se publican cifras de throughput por lotes ni de latencia en GPU.

## Comparativa con modelos similares

La model card situa a diactag-2.0 segundo de cinco diacritizadores abiertos de arabe, pero no identifica cuales son esos cinco modelos ni aporta sus cifras. No se dispone de datos suficientes para construir una comparativa con parametros, contexto, rendimiento y licencia de alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diactag-2.0 | 37,9 M | ventanas de 384 caracteres, longitud arbitraria | segundo de cinco diacritizadores abiertos de arabe (sin cifras) | Apache 2.0 | Hugging Face, ONNX, API |
| Alternativas de diacritizacion abiertas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre los 11 idiomas declarados; no hay soporte para otras lenguas ni para variantes dialectales del arabe mas alla del estandar moderno.
- Las letras hamza (أ إ آ ؤ ئ) son ortografia, no diacriticos: el modelo nunca las anade ni las elimina, por lo que la entrada debe usarlas correctamente.
- El modo `case_endings=False` elimina la vocal de la ultima letra de cada palabra; no debe usarse cuando se necesite vocalizacion completa para TTS o texto clasico.
- La deteccion automatica de idioma puede fallar en textos muy cortos o mezclados; en produccion conviene pasar la lengua explicitamente.
- El umbral `min_confidence` deja caracteres sin marcar, lo que puede producir una salida parcialmente diacritizada si se configura de forma agresiva.
- No se detallan en la model card los sesgos del dataset de entrenamiento ni el volumen y composicion de los datos, lo que limita la evaluacion de riesgos de sesgo.
- Al ser un modelo de clasificacion por caracter, no genera texto libre ni razona; no es adecuado para tareas generativas.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni auditorias de calidad por idioma mas alla de las afirmaciones de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/diactag-2.0
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentacion de la API de diacriticos: https://docs.olaverselab.com/api/diacritics/
- Libreria olaverse: https://olaverse-labs.github.io/olaverse/
