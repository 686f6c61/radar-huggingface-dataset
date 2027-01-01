# newmean-ai/pii-small

## Resumen

newmean-pii-small es un modelo de etiquetado de tokens (token classification) especializado en deteccion y enmascarado de informacion personal (PII) en texto multilingue. Lo desarrolla newmean-ai como nivel "small" de una familia de cuatro modelos (nano, small, medium y large) que sirven de motor al SDK open source newmean-pii, disponible para navegador, Node.js, Python, iOS, Android, Flutter y Rust. Su objetivo es detectar datos personales antes de que el texto salga del dispositivo o llegue a un LLM externo (OpenAI, Anthropic o cualquiera), de modo que el usuario pueda redactar la informacion sensible y, con un vault, recuperar los valores reales en la respuesta del modelo.

El modelo parte de mMiniLMv2-L6-H384 (destilado de XLM-R Large) con el vocabulario podado a 35.298 piezas, y se distribuye en ONNX con pesos cuantizados a 4 bits: 9,6 millones de parametros y 7,1 MB de descarga en su variante por defecto. Cubre 54 idiomas y 11 etiquetas a nivel de caracter (PERSON, EMAIL, PHONE, ADDRESS, ID_NUMBER, FINANCIAL, ORG, USERNAME, URL, DATE_OF_BIRTH y SECRET), con niveles de identificacion 1 y 2 para personas y URLs. Su relevancia ahora radica en la combinacion de licencia Apache-2.0, tamano minimo y cobertura linguistica amplia, frente a alternativas como Piiranha-v1, con licencia CC BY-NC-ND 4.0, 6 idiomas y 278 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (mMiniLMv2-L6-H384, 4 capas, embeddings de rango 64) |
| Parametros totales | 9,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con stride de 64 |
| Tipos de cuantizacion | ONNX con pesos en 4 bits (q4 y q4e con embeddings tambien en 4 bits) |
| Idiomas soportados | 54: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, ga, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4.onnx, model_q4e.onnx); tokenizador en tokenizer.json y tokenizer.web.json |
| Pipeline | token-classification (etiquetado BIO a nivel de caracter) |
| Biblioteca | onnx (compatible con onnxruntime-web y onnxruntime) |
| Modelo base | nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas con embeddings de rango 64, derivado de mMiniLMv2-L6-H384 y con el vocabulario de XLM-R podado a las 35.298 piezas que aparecen en los datos de entrenamiento. Realiza etiquetado de secuencias a nivel de caracter con esquema BIO, procesando el texto en ventanas de 256 tokens con un stride de 64, y devuelve logits por tag definidos en config.json.

Se destilo a partir de dos modelos profesor privados de mayor tamano (mDeBERTa-v3-base y XLM-R-large) ajustados especificamente para la tarea de deteccion de PII. El conjunto de entrenamiento consta de aproximadamente 1,31 millones de textos sinteticos en 54 idiomas generados con modelos Claude a partir de una guia de etiquetado escrita; la version v1.1 anadio 240.498 textos cortos adicionales. No se menciona el uso de RLHF ni DPO, algo coherente con una tarea de etiquetado supervisado.

## Capacidades

- Deteccion de PII con 11 etiquetas a nivel de caracter: PERSON, EMAIL, PHONE, ADDRESS, ID_NUMBER, FINANCIAL, ORG, USERNAME, URL, DATE_OF_BIRTH y SECRET.
- Clasificacion de personas y URLs por nivel de identificacion (1 = identificacion directa, 2 = indirecta).
- Aprendizaje de direcciones IP dentro de la etiqueta ID_NUMBER.
- Cobertura multilingue de 54 idiomas, incluidos espanol, catalan, euskera (no listado), arabe, hindi, coreano, japones y chino.
- Funcionamiento sobre texto real y ruidoso: formularios, chats, celdas de hoja de calculo, logs, JSON, texto OCR, correos electronicos y transcripciones de voz.
- Ejecucion en navegador mediante WebAssembly (onnxruntime-web o el motor propio del SDK).
- Capa opcional de patrones en el SDK (correo, URL, tarjeta/cuenta, telefono, numero de residente coreano), desactivada por defecto.
- Soporte de modo tabla con contexto de cabecera en el SDK para exportaciones de encuestas y formularios.
- No dispone de generacion de texto, razonamiento, tool calling ni capacidades de vision o audio: es exclusivamente un clasificador de tokens.

## Casos de uso

- Enmascarado previo al envio a LLMs: el modelo redacta nombres, telefonos, correos y numeros de identificacion antes de que el prompt salga hacia OpenAI, Anthropic o un modelo propio, de modo que la consulta llega sin datos personales. Con un vault, el SDK restaura los valores reales en la respuesta.
- Redaccion en el navegador sin backend: al ejecutarse en WebAssembly con 7,1 MB de descarga, puede integrarse en una extension o formulario web para ofuscar PII antes de enviar datos a un servidor, reduciendo el riesgo de exposicion en transito.
- Saneado de logs y telemetria: procesa registros con JSON o texto plano para enmascarar correos, IPs y numeros de telefono antes de almacenarlos o enviarlos a un sistema de observabilidad, con un coste de 16-59 ms por texto en CPU.
- Anonimizacion de exportaciones de encuestas y formularios: el modo tabla con contexto de cabecera del SDK reduce la tasa de omision al 1,72 % en 556 exportaciones de encuestas y formularios en 54 idiomas, frente al 6,65 % del modo tabla sin cabecera.
- Tratamiento de datos para investigacion clinica o financiera: la etiqueta FINANCIAL y la de ID_NUMBER permiten redactar numeros de cuenta y documentos de identidad en conjuntos de datos antes de compartirlos con terceros, cumpliendo requisitos de minimizacion de datos.
- Cumplimiento en atencion al cliente: en chats multipartido o correos entrantes, el modelo detecta y enmascara datos del cliente antes de pasar el hilo a un asistente LLM, manteniendo trazabilidad mediante el vault de valores.
- Preprocesado de texto OCR o transcripciones de voz: acepta texto de OCR y transcripciones, por lo que puede limpiar documentos escaneados o grabaciones transcritas antes de su indexacion en un sistema RAG.
- Filtrado en pipelines de datos de entrenamiento: deteccion de PII en corpus antes de entrenar o publicar modelos, con la ventaja de su licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados solo del modelo (sin capa de patrones), fichero por defecto, onnxruntime en CPU. "Miss" es la proporcion de caracteres de PII que quedan sin enmascarar (menor es mejor) y "over" la proporcion de caracteres no PII enmascarados.

| Conjunto de evaluacion | Miss % / Over % |
|---|---|
| newmean-pii-dataset (test publico, 54 idiomas, 17.058 filas) | 2,4 / 1,0 (F1 exacto 0,72) |
| KDPII (coreano) | 10,0 / 2,5 |
| OpenPII 1.5M (30 idiomas) | 5,6 / 5,3 |
| Nemotron-PII (ingles) | 8,4 / 0,9 |
| Gretel finance (7 idiomas) | 22,3 / 5,8 |

Datos adicionales de la model card:

| Escenario | Resultado |
|---|---|
| Textos cortos y encuestas (v1.1, conjunto privado de 20.691 items en 54 idiomas) | Enmascara el 9,4 % de items sin PII (v1.0: 36,8 %) y encuentra el 97,0 % de nombres aislados |
| Modo tabla con contexto de cabecera (SDK 1.2, 556 exportaciones) | 1,72 % de miss en caracteres de PII (6,65 % en modo tabla sin cabecera); 19,03 % de celdas sin PII enmascaradas |
| Efecto de emoji (SDK 1.2) | Los textos con emoji enmascarados caen del 20,57 % al 0,89 % |

Nota del autor: el test publico de newmean-pii-dataset se genera con el mismo diseno y guia que los datos de entrenamiento, por lo que existe ventaja in-distribution; los conjuntos externos no se usaron en entrenamiento. El detector publico mas cercano de los ocho comparados (gliner-pii-edge, 176 MB) omite el 19,6 % en el test publico.

## Requisitos de hardware

- Inferencia en CPU: el modelo corre en CPU sin GPU. En una VM Colab L4 (Xeon a 2,20 GHz) con onnxruntime tarda 59 ms por texto con un hilo y 16 ms con 12 hilos, sobre los textos del test publico.
- VRAM estimada: practicamente nula; el modelo pesa 6,2-7,1 MB en disco y se ejecuta en memoria RAM. No se publican requisitos de VRAM concretos.
- GPU recomendadas: no se especifican; cualquier CPU moderna es suficiente y no se documentan cifras en GPU.
- Cabe en GPU de consumo y en dispositivos moviles: si, por su tamano de 9,6 M de parametros y 4 bits, y el SDK ofrece paquetes para iOS, Android y Flutter.
- Opciones de despliegue: onnxruntime-web (WebAssembly en navegador), onnxruntime en servidor, y el motor propio del SDK newmean-pii (`@newmean-ai/pii` para navegador y Node.js, con paquetes para Python, iOS, Android, Flutter y Rust). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion de tokens.
- Latencia y throughput: 16 ms por texto con 12 hilos y 59 ms con uno en la configuracion citada; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Descarga | Notas |
|---|---|---|---|---|---|
| newmean-pii-small | 9,6 M (4 bits) | 54 | Apache-2.0 | 7,1 MB | Foco en enmascarado en navegador y dispositivo |
| Piiranha-v1 | 278 M (32 bits) | 6 | CC BY-NC-ND 4.0 (no comercial) | 1,1 GB | Restringido a uso no comercial; sin modificaciones |
| gliner-pii-edge | no disponible (fichero de 176 MB) | no disponible | no disponible | 176 MB | Omitia el 19,6 % de PII en el test publico del autor |
| newmean-pii-nano | no disponible | 54 | Apache-2.0 | no disponible | Nivel inferior de la misma familia |
| newmean-pii-medium / large | no disponible | 54 | Apache-2.0 | no disponible | Niveles superiores de la misma familia |

No se dispone de datos de parametros de gliner-pii-edge ni de los niveles nano, medium y large en la informacion proporcionada; la comparativa de rendimiento completa esta en el leaderboard enlazado.

## Limitaciones y advertencias

- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: en el test publico omite el 2,4 % de los caracteres de PII y enmascara el 1,0 % de caracteres no PII; en conjuntos externos las cifras empeoran, hasta un 22,3 % de miss en Gretel finance (7 idiomas) y un 10,0 % en KDPII (coreano).
- Ventaja in-distribution: el test publico comparte diseno con los datos de entrenamiento, por lo que las cifras publicadas son optimistas respecto a dominios no vistos.
- Sesgos linguisticos: el entrenamiento es 100 % sintetico (generado con modelos Claude), lo que puede no reflejar la distribucion de PII en textos reales de produccion ni formatos locales de cada pais.
- Limitacion de contexto: procesa ventanas de 256 tokens con stride de 64; entidades que crucen los limites de ventana o sean muy largas pueden fragmentarse.
- Las pruebas sobre textos cortos y encuestas son sobre conjuntos privados y sinteticos, no verificables de forma independiente.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones relevantes, pero la model card no detalla obligaciones adicionales del SDK; revisar la licencia del SDK newmean-pii antes de integrarlo.
- El modelo solo clasifica tokens: no genera texto ni razona; para el flujo completo de redaccion y restauracion hace falta el SDK y, si se quiere recuperar los datos originales, un vault.
- La capa de patrones del SDK esta desactivada por defecto; sin ella, correos, URLs o tarjetas poco frecuentes en entrenamiento pueden escaparse.
- No se publican resultados por etiqueta ni por idioma en la informacion disponible; hay que consultar el informe tecnico y el leaderboard para detalles.

## Enlaces

- Hugging Face: https://huggingface.co/newmean-ai/pii
- Repositorio del SDK: https://github.com/newmean-ai/pii
- Paquete npm: https://www.npmjs.com/package/@newmean-ai/pii
- Demo en navegador: https://pii.newmean.ai
- Leaderboard: https://huggingface.co/spaces/newmean-ai/pii-leaderboard
- Informe tecnico: https://github.com/newmean-ai/pii/blob/main/docs/report/REPORT.md
- Dataset: https://huggingface.co/datasets/newmean-ai/pii-dataset
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Otros niveles de la familia: https://huggingface.co/newmean-ai/pii-nano, https://huggingface.co/newmean-ai/pii-medium, https://huggingface.co/newmean-ai/pii-large
