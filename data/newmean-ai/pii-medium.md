# newmean-ai/pii-medium

## Resumen

newmean-pii-medium es un modelo de etiquetado de tokens (token classification) especializado en la deteccion y enmascarado de informacion personal identificable (PII) en texto multilingue. Lo desarrolla newmean-ai y forma parte de la familia de cuatro tiers (nano, small, medium, large) del SDK open source newmean-pii, disponible para navegador, Node.js, Python, iOS, Android, Flutter y Rust. Su proposito es claro: detectar datos personales antes de que el texto salga hacia un LLM externo, ya sea en el navegador o en el propio dispositivo.

El modelo parte de mMiniLMv2-L6-H384 (destilado de XLM-R Large por nreimers) y se ha destilado a su vez desde dos profesores privados mas grandes (mDeBERTa-v3-base y XLM-R-large) afinados para esta tarea. Con 17,7 millones de parametros y un fichero ONNX de 11,3 MB en cuantizacion de 4 bits, cubre 54 idiomas y 11 etiquetas de PII a nivel de caracter (PERSON, EMAIL, PHONE, ADDRESS, ID_NUMBER, FINANCIAL, ORG, USERNAME, URL, DATE_OF_BIRTH, SECRET), con niveles de identificacion 1 y 2 para personas y URLs.

Su relevancia actual radica en la combinacion de licencia Apache-2.0, tamano minimo para ejecucion en WebAssembly y cobertura multilingue amplia, lo que lo posiciona como alternativa comercial a detectores de PII mas pesados y con licencias restrictivas como Piiranha-v1 (CC BY-NC-ND 4.0, 278M parametros, 1,1 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de mMiniLMv2-L6-H384 (destilado de XLM-R Large); 6 capas, embeddings de rango 192 |
| Parametros totales | 17,7 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con stride de 64 (configuracion de inferencia del SDK) |
| Tipos de cuantizacion | Pesos 4-bit (`model_q4e.onnx`: 4-bit pesos y embeddings, 11,3 MB; `model_q4.onnx`: 4-bit pesos, 14,0 MB) |
| Idiomas soportados | 54 (ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, ga, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con tokenizer Unigram en `tokenizer.web.json` y `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 6 capas con embeddings de rango 192, obtenido a partir de mMiniLMv2-L6-H384 con el vocabulario de XLM-R podado a las 35.298 piezas presentes en los datos de entrenamiento. El proceso de destilacion se hizo desde dos modelos profesores privados de mayor tamano (mDeBERTa-v3-base y XLM-R-large) afinados especificamente para la deteccion de PII. La salida son logits BIO a nivel de caracter para las 11 etiquetas definidas en `config.json`, lo que permite delimitar exactamente los tramos de texto que deben enmascararse.

Los datos de entrenamiento consisten en aproximadamente 1,31 millones de textos sinteticos en 54 idiomas generados con modelos Claude a partir de una guia de etiquetado escrita. La version 1.1 anadio 240.498 textos adicionales centrados en textos cortos y encuestas. No se reporta uso de RLHF ni DPO; se trata de un afinamiento supervisado clasico sobre datos sinteticos. Entre las innovaciones destacables del ecosistema estan el enrutado por patrones opcional del SDK (correo, URL, tarjeta/cuenta, telefono, numero de residente coreano) y un modo tabla con contexto de cabecera que reduce los fallos de enmascarado en exportaciones de encuestas y formularios.

## Capacidades

- Deteccion de PII a nivel de caracter con 11 etiquetas: PERSON, EMAIL, PHONE, ADDRESS, ID_NUMBER, FINANCIAL, ORG, USERNAME, URL, DATE_OF_BIRTH y SECRET.
- Niveles de identificacion (1 = identificacion directa, 2 = indirecta) para personas y URLs.
- Direcciones IP aprendidas como ID_NUMBER.
- Procesamiento multiplataforma: navegador via WebAssembly (onnxruntime-web o motor propio del SDK), Node.js, Python, iOS, Android, Flutter y Rust.
- Entrada robusta a formatos reales: formularios, chats, celdas de hojas de calculo, logs, JSON, texto OCR, correos y transcripciones de voz.
- Modo tabla con `context: "header"` para exportaciones de encuestas y formularios.
- Capa opcional de patrones regex en el SDK (desactivada por defecto).
- Enmascarado reversible mediante vault: el SDK permite recuperar los valores originales en la respuesta del modelo.
- Cobertura en 54 idiomas, incluidos idiomas con escrituras no latinas (arabe, bengali, devanagari, coreano, japones, tailandes, chino, etc.).
- No soporta generacion de texto, razonamiento, codigo ni tool calling; su tarea es exclusivamente la clasificacion de tokens.

## Casos de uso

- Pasarela de privacidad previa a LLMs: interceptar prompts antes de enviarlos a OpenAI, Anthropic o cualquier API externa, enmascarando PII y restaurando los valores reales en la respuesta mediante el vault del SDK. Adecuado por su tamano minimo (11,3 MB) y su ejecucion local.
- Procesamiento de formularios y encuestas en el navegador: usar el modo tabla con contexto de cabecera para detectar PII celda a celda en exportaciones CSV (556 exportaciones, 1,93 % de caracteres PII sin enmascarar en las pruebas reportadas).
- Enmascarado de registros y logs antes de enviarlos a sistemas de observabilidad: el modelo esta entrenado para logs y JSON y puede ejecutarse en un sidecar o en la propia aplicacion movil sin salida de datos.
- Transcripciones de voz y atencion al cliente: detectar nombres, telefonos y direcciones en transcripciones de llamadas antes de almacenarlas o analizarlas con otros modelos.
- Extraccion de texto OCR en aplicaciones moviles (iOS, Android, Flutter): el modelo corre en el dispositivo a traves de los bindings del SDK, evitando enviar documentos escaneados a la nube.
- Anonimizacion de conjuntos de datos para investigacion: enmascarar PII en corpus multilingues antes de compartirlos o publicarlos, gracias a la licencia Apache-2.0 y a la cobertura de 54 idiomas.
- Proteccion de correos electronicos en clientes de correo o gateways: deteccion de direcciones, telefonos y datos financieros en mensajes entrantes o salientes en entornos empresariales.
- Cumplimiento de RGPD en aplicaciones web: enmascarar PII en el cliente antes de cualquier llamada de red, con un modelo de 11,3 MB que se descarga una sola vez y verifica SHA-256.

## Benchmarks y rendimiento

Resultados del modelo en solitario (sin capa de patrones), fichero por defecto, onnxruntime sobre CPU. "Miss" es el porcentaje de caracteres PII que quedan sin enmascarar (menor es mejor); "over" es el porcentaje de caracteres no PII que resultan enmascarados.

| Conjunto | Miss % / over % |
|---|---|
| newmean-pii-dataset (test publico, 54 idiomas, 17.058 filas) | 1,9 / 0,6 (F1 exacto 0,77) |
| KDPII (coreano) | 11,5 / 1,6 |
| OpenPII 1.5M (30 idiomas) | 6,3 / 4,3 |
| Nemotron-PII (ingles) | 7,7 / 0,9 |
| Gretel finance (7 idiomas) | 21,5 / 5,4 |

Otros datos reportados:

- En un conjunto privado de 20.691 items cortos en 54 idiomas y 228 CSV de encuestas (v1.1): enmascara el 7,8 % de los items sin PII (frente al 30,6 % en v1.0) y encuentra el 97,5 % de los nombres escritos solos.
- Con SDK 1.2, los textos con emoji enmascarados caen del 14,89 % (solo modelo) al 0,78 %.
- Modo tabla con `context: "header"`: 1,93 % de caracteres PII sin enmascarar en 556 exportaciones (frente al 7,93 % en modo tabla sin cabecera).
- Comparativa publicada: el detector publico mas cercano de los ocho comparados (gliner-pii-edge, 176 MB) deja sin enmascarar el 19,6 % en el test publico.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo ocupa 11,3 MB en disco con `model_q4e.onnx` y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; el SDK esta disenado para ejecucion en CPU y WebAssembly.
- Cabe en cualquier dispositivo consumer, incluidos navegadores moviles y microcontroladores con WebAssembly.
- Opciones de despliegue: onnxruntime-web, motor propio del SDK newmean-pii, onnxruntime para Python, Node.js, iOS, Android, Flutter y Rust. No se mencionan vLLM, llama.cpp ni TGI (no aplican a un modelo de token classification ONNX).
- Latencia y throughput reportados: en CPU de una VM Colab L4 (Xeon a 2,20 GHz, onnxruntime), 88 ms por texto con un hilo y 23 ms con 12 hilos sobre los textos del test publico.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tamano de descarga | Licencia | Rendimiento (miss % en test publico) |
|---|---|---|---|---|---|
| newmean-pii-medium | 17,7 M (4-bit) | 54 | 11,3 MB | Apache-2.0 | 1,9 (in-distribution) |
| Piiranha-v1 | 278 M (32-bit) | 6 | 1,1 GB | CC BY-NC-ND 4.0 | no disponible en la informacion |
| gliner-pii-edge | no disponible | no disponible | 176 MB | no disponible | 19,6 |
| newmean-pii-large / small / nano | no disponible en la informacion | 54 | no disponible | Apache-2.0 | no disponible |

La comparativa reportada por el autor subraya tres diferencias clave frente a Piiranha-v1: licencia permisiva para uso comercial, cobertura de 54 idiomas frente a 6 y un tamano de descarga 97 veces menor.

## Limitaciones y advertencias

- Riesgo de alucinacion en sentido estricto bajo (es un clasificador de tokens), pero si falsos positivos y falsos negativos: en el test publico se enmascara un 0,6 % de caracteres no PII y en Gretel finance se deja sin enmascarar un 21,5 % de PII.
- Ventaja in-distribution: el test publico se genero con el mismo diseno y guia que los datos de entrenamiento, por lo que los resultados externos (KDPII, OpenPII, Nemotron-PII, Gretel) son mas representativos en produccion.
- Los conjuntos privados de items cortos y de encuestas son sinteticos y no publicados, lo que limita la verificacion independiente.
- La deteccion se realiza en ventanas de 256 tokens con stride de 64; entidades que crucen ventanas pueden fragmentarse o perderse.
- El modelo no cubre generacion, razonamiento ni tool calling: debe combinarse con otros componentes si se necesita una pasarela completa de privacidad.
- Los benchmarks reportados son sobre CPU con onnxruntime; no se han publicado resultados en GPU ni en WebAssembly.
- Licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo se distribuye sin garantias y sin compromisos de soporte.
- No se han publicado analisis de sesgos por idioma o por etiqueta en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/newmean-ai/pii-medium
- Repositorio del SDK: https://github.com/newmean-ai/pii
- Paquete npm: https://www.npmjs.com/package/@newmean-ai/pii
- Demo en navegador: https://pii.newmean.ai
- Dataset de evaluacion: https://huggingface.co/datasets/newmean-ai/pii-dataset
- Leaderboard: https://huggingface.co/spaces/newmean-ai/pii-leaderboard
- Informe tecnico: https://github.com/newmean-ai/pii/blob/main/docs/report/REPORT.md
- Tiers relacionados: https://huggingface.co/newmean-ai/pii-large, https://huggingface.co/newmean-ai/pii-small, https://huggingface.co/newmean-ai/pii-nano
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
