# newmean-ai/pii-large

## Resumen

newmean-ai/pii-large es un modelo de etiquetado de tokens (token classification) orientado a la deteccion y enmascarado de informacion personal (PII) en texto multilingue. Lo desarrolla newmean-ai y forma parte del SDK open source newmean-pii, disponible para navegador (WebAssembly), Node.js, Python, iOS, Android, Flutter y Rust. Su proposito es identificar datos personales antes de que el texto llegue a un LLM de terceros (OpenAI, Anthropic, etc.), de modo que se pueda redactar en el propio dispositivo o en el navegador.

El modelo se presenta como la variante "large" de una familia de cuatro niveles (nano, small, medium y large) y cuenta con 24,4 millones de parametros, un peso de descarga de 15,5 MB en cuantizacion de 4 bits y soporte para 54 idiomas. Deriva de mMiniLMv2-L6-H384 con vocabulario XLM-R podado a 35.298 piezas, y se distribuye en formato ONNX cuantizado, con la licencia permisiva Apache-2.0, lo que lo hace apto para uso comercial.

Su relevancia actual radica en que cubre un hueco de privacidad en pipelines de LLM: la deteccion de PII en el borde (edge) con un modelo lo bastante pequeno para ejecutarse en WebAssembly, con 11 etiquetas a nivel de caracter y un enfoque de ventana deslizante de 256 tokens con stride de 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de mMiniLMv2-L6-H384 (6 capas, embeddings completos podados) |
| Parametros totales | 24,4 millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con stride de 64 (configuracion de ventana en `config.json`) |
| Tipos de cuantizacion | 4 bits en pesos y embeddings (`model_q4e.onnx`, 15,5 MB, por defecto); 4 bits en pesos (`model_q4.onnx`, 20,7 MB) |
| Idiomas soportados | 54: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, ga, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_q4e.onnx`, `model_q4.onnx`); tokenizador Unigram compacto (`tokenizer.web.json`, `tokenizer.json`) |
| Etiquetas de salida | 11 etiquetas (PERSON, EMAIL, PHONE, ADDRESS, ID_NUMBER, FINANCIAL, ORG, USERNAME, URL, DATE_OF_BIRTH, SECRET) con esquema BIO; personas y URLs llevan nivel (1 = identificacion directa, 2 = indirecta); las IP se aprenden como ID_NUMBER |
| Tamano del repositorio | 0,1 GB |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo parte de nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large, un transformer encoder de 6 capas, al que se le aplica un vocabulario XLM-R podado a las 35.298 piezas mas frecuentes en los datos de entrenamiento, ademas de podar los embeddings completos. El resultado son 24,4 millones de parametros, distribuidos en un unico fichero ONNX cuantizado a 4 bits. La entrada son `input_ids` y `attention_mask` y la salida son logits BIO para las etiquetas definidas en `config.json`, procesadas por ventanas de 256 tokens con stride de 64.

El entrenamiento se basa en destilacion a partir de dos modelos profesores privados mas grandes: mDeBERTa-v3-base y XLM-R-large, ambos afinados para la tarea. Los datos son aproximadamente 1,31 millones de textos sinteticos en 54 idiomas generados con modelos Claude a partir de unas directrices de etiquetado escritas; la version v1.1 anadio 240.498 textos adicionales. Segun la model card, la version v1.1 mejora de forma notable la tasa de falsos positivos sobre textos cortos (7,9 % de items sin PII enmascarados frente al 30,6 % de v1.0) y sobre encuestas (6,6 % de celdas sin PII frente al 24,9 %). No se informa de RLHF ni DPO.

## Capacidades

- Deteccion de PII por caracter en 54 idiomas con 11 etiquetas: PERSON, EMAIL, PHONE, ADDRESS, ID_NUMBER, FINANCIAL, ORG, USERNAME, URL, DATE_OF_BIRTH y SECRET.
- Distincion de nivel para personas y URLs (nivel 1 directo, nivel 2 indirecto) y aprendizaje de direcciones IP como ID_NUMBER.
- Redaccion mediante el SDK newmean-pii (API `createRedactor`, `redact`), con enmascarado y recuperacion de valores reales mediante un vault.
- Ejecucion en WebAssembly en navegador (onnxruntime-web o el motor propio del SDK) y en Node.js, Python, iOS, Android, Flutter y Rust.
- Funcionamiento en textos cortos y datos estructurados tipo encuestas o celdas de hoja de calculo, con un modo de tabla opcional (`context: "header"`).
- Capa opcional de patrones regex en el SDK (e-mail, URL, tarjeta/cuenta, telefono, numero de residente coreano), desactivada por defecto.
- No es un modelo generativo: no ofrece razonamiento, generacion de codigo, tool calling ni capacidades agente.

## Casos de uso

- Redaccion previa a llamadas a LLM de terceros: se ejecuta el modelo sobre el prompt del usuario antes de enviarlo a OpenAI o Anthropic, enmascarando nombres, correos o telefonos y reinsertando los valores originales en la respuesta con el vault. Es su proposito principal y encaja por su tamano reducido y su ejecucion local.
- Aplicaciones web en el navegador: mediante WebAssembly y el paquete `@newmean-ai/pii`, se redactan formularios y chats sin enviar datos a un servidor; el modelo de 15,5 MB es viable como activo descargable en front-end.
- Aplicaciones moviles nativas (iOS, Android, Flutter): el SDK cubre estas plataformas, lo que permite redactar transcripciones de voz, notas y mensajes antes de sincronizarlos con un backend o un asistente LLM.
- Procesamiento de registros y trazas (logs): la ventana de 256 tokens con stride de 64 permite recorrer ficheros de log largos y redactar IPs, correos, usuarios y numeros de identificacion antes de almacenarlos o analizarlos.
- Higiene de datos en hojas de calculo y encuestas: el modo de tabla con `context: "header"` reduce los falsos positivos y permite redactar exportaciones CSV o XLSX en lote, un escenario con resultados publicados (1,44 % de caracteres PII no enmascarados en 556 exportaciones).
- Extraccion de texto OCR y documentos escaneados: al detectar PII por caracter y no depender de estructura gramatical, puede aplicarse sobre texto extraido por OCR de facturas, DNI o correspondencia antes de almacenarlo.
- Cumplimiento normativo y auditoria: servir como filtro intermedio en pipelines de ingesta para marcar contenido que contenga datos personales o secretos (`SECRET`) y derivarlo a un flujo de revision.

## Benchmarks y rendimiento

Los resultados publicados en la model card se expresan en tasas de "miss" (porcentaje de caracteres de PII no enmascarados, cuanto menor, mejor) y "over" (porcentaje de caracteres no-PII enmascarados), con el modelo solo, sin la capa de patrones, usando el fichero por defecto en onnxruntime sobre CPU:

| Conjunto de evaluacion | Miss % / over % | Notas |
|---|---|---|
| newmean-pii-dataset (test publico, 54 idiomas, 17.058 filas) | 1,6 / 0,5 | F1 exacto 0,80; datos en distribucion |
| KDPII (coreano) | 9,6 / 1,7 | Externo |
| OpenPII 1.5M (30 idiomas) | 4,9 / 4,1 | Externo |
| Nemotron-PII (ingles) | 6,1 / 1,6 | Externo |
| Gretel finance (7 idiomas) | 21,4 / 5,5 | Externo |

Rendimiento adicional observado:

- Conjunto privado de 20.691 items cortos en 54 idiomas y 228 CSV de encuestas (v1.1): enmascara el 7,9 % de los items sin PII (v1.0: 30,6 %) y el 6,6 % de las celdas sin PII (v1.0: 24,9 %); detecta el 99,0 % de los nombres aislados.
- Con el SDK 1.2, los textos con emoji pasan de un 23,95 % enmascarado (solo modelo) a un 0,87 %.
- Velocidad en CPU de una VM Colab L4 (Xeon a 2,20 GHz): 88 ms por texto con un hilo y 23 ms con 12 hilos.

## Requisitos de hardware

- Inferencia en CPU: es el escenario de diseno. Con 15,5 MB de pesos cuantizados a 4 bits, funciona en CPU de escritorio y portatil; los datos publicados son de 23 a 88 ms por texto en un Xeon a 2,20 GHz.
- VRAM: no requiere GPU. No hay cifras de VRAM publicadas porque la inferencia objetivo es en CPU y WebAssembly.
- GPU recomendadas: no se especifican; cualquier GPU capaz de ejecutar onnxruntime acelerado puede servir, pero no es el caso de uso previsto.
- Consumer GPU: no aplica en la practica; cabe en cualquier dispositivo por su huella de 15,5-20,7 MB.
- Despliegue: onnxruntime (Python, Node.js), onnxruntime-web en navegador, el motor propio del SDK newmean-pii, y SDKs para iOS, Android, Flutter y Rust. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: 88 ms por texto con un hilo y 23 ms con 12 hilos en un Xeon a 2,20 GHz (Colab L4). No se publica throughput agregado (textos por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Descarga | Rendimiento (referencia) |
|---|---|---|---|---|---|
| newmean-ai/pii-large | 24,4 M (4 bits) | 54 | Apache-2.0 | 15,5 MB | Miss 1,6 % en su test publico; 4,9 % en OpenPII |
| Piiranha-v1 | 278 M (32 bits) | 6 | CC BY-NC-ND 4.0 (no comercial) | 1,1 GB | No disponible en la informacion facilitada |
| gliner-pii-edge | No disponible | No disponible | No disponible | 176 MB | Miss 19,6 % en el test publico de newmean-pii-dataset |

La model card incluye una comparativa directa con Piiranha-v1 y con gliner-pii-edge. Otras alternativas de la familia del mismo autor (newmean-pii-nano, small y medium) estan disponibles en Hugging Face como niveles de distinto tamano. Para las alternativas, los datos de arquitectura y benchmarks solo estan parcialmente presentes en la informacion proporcionada.

## Limitaciones y advertencias

- En el test publico de newmean-pii-dataset la evaluacion esta en distribucion (generado con el mismo diseno que el entrenamiento), lo que favorece al modelo; los conjuntos externos (KDPII, Nemotron-PII, Gretel finance) muestran tasas de miss superiores, hasta el 21,4 % en Gretel finance.
- Existe riesgo de falsos positivos: sobre el conjunto de test publico se enmascara el 0,5 % de caracteres no-PII, y en encuestas privadas se enmascara el 12,30 % de las celdas sin PII.
- Los conjuntos de evaluacion de v1.1 sobre textos cortos y encuestas son privados y sinteticos, por lo que su reproducibilidad externa no esta garantizada.
- En textos con emoji el modelo funciona mejor si estos se eliminan previamente (el SDK lo hace con el SDK 1.2), de modo que usar el modelo en crudo implica peor precision.
- El modelo no es generativo ni semantico: no razona sobre el contenido y puede fallar en PII implicita o en contextos estructurados poco frecuentes en el entrenamiento.
- Licencia Apache-2.0: sin restricciones para uso comercial, pero con las obligaciones habituales de atribucion y distribucion del aviso.
- La ventana de 256 tokens con stride de 64 implica riesgo de cortar entidades en los bordes de ventana; el SDK gestiona el solape.
- Los datos de entrenamiento son sinteticos generados con modelos Claude, lo que puede introducir sesgos propios de esos generadores y de las directrices de etiquetado.
- La deteccion de IP como ID_NUMBER o los niveles de persona/URL dependen de etiquetas definidas por el autor; conviene revisar `config.json` antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/newmean-ai/pii-large
- Variante media: https://huggingface.co/newmean-ai/pii-medium
- Variante small: https://huggingface.co/newmean-ai/pii-small
- Variante nano: https://huggingface.co/newmean-ai/pii-nano
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Repositorio del SDK: https://github.com/newmean-ai/pii
- Paquete npm: https://www.npmjs.com/package/@newmean-ai/pii
- Demo en navegador: https://pii.newmean.ai
- Dataset: https://huggingface.co/datasets/newmean-ai/pii-dataset
- Leaderboard: https://huggingface.co/spaces/newmean-ai/pii-leaderboard
- Informe tecnico: https://github.com/newmean-ai/pii/blob/main/docs/report/REPORT.md
