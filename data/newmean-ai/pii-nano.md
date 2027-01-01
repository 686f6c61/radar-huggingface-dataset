# newmean-ai/pii-nano

## Resumen
`newmean-ai/pii-nano` es un modelo de etiquetado de tokens (token classification) orientado a la deteccion y el enmascarado de informacion personal (PII) en texto multilingue. Lo desarrolla newmean-ai como pieza central del SDK open source newmean-pii, que ofrece paquetes para navegador y Node.js, Python, iOS, Android, Flutter y Rust. Su proposito es limpiar PII antes de que el texto llegue a un LLM externo (OpenAI, Anthropic o cualquier API), ejecutandose integramente en el navegador o en el dispositivo del usuario mediante WebAssembly.

Se trata del tier `nano` de una familia de cuatro modelos. Con 3,1 millones de parametros y apenas 2,6 MB de descarga en pesos de 4 bits, cubre 54 idiomas y 11 etiquetas a nivel de caracter (PERSON, EMAIL, PHONE, ADDRESS, ID_NUMBER, FINANCIAL, ORG, USERNAME, URL, DATE_OF_BIRTH y SECRET). Su relevancia actual radica en que es una alternativa con licencia Apache-2.0 a detectores de PII como Piiranha, que es CC BY-NC-ND 4.0 y, por tanto, no admite uso comercial.

La arquitectura parte de mMiniLMv2-L6-H384 (destilado de XLM-R Large) con el vocabulario XLM-R podado a 35.298 piezas, y exporta a ONNX con ventana de 256 tokens y paso (stride) de 64.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (una capa compartida aplicada 4 veces), embeddings de rango 32; base mMiniLMv2-L6-H384 |
| Parametros totales | 3,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 256 tokens, stride 64 |
| Tipos de cuantizacion | 4 bits en pesos y embeddings (`model_q4e.onnx`, 2,1 MB); 4 bits en pesos (`model_q4.onnx`, 2,6 MB, opcion por defecto del SDK) |
| Idiomas soportados | 54: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, ga, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con tokenizador Unigram compacto `tokenizer.web.json` y `tokenizer.json`) |

## Arquitectura y entrenamiento
El modelo aplica una unica capa transformer cuatro veces sobre embeddings de rango 32, lo que da 3,1 millones de parametros. Parte de `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large`, con el vocabulario de XLM-R reducido a las 35.298 piezas que aparecen en los datos de entrenamiento. Se destilo a partir de dos modelos maestros privados mas grandes (mDeBERTa-v3-base y XLM-R-large) afinados para esta tarea de etiquetado de tokens.

Los datos de entrenamiento proceden de unos 1,31 millones de textos sinteticos en 54 idiomas generados con modelos Claude a partir de una guia de etiquetado escrita. El modelo devuelve logits BIO para las 11 etiquetas definidas en `config.json`; las entidades de tipo persona y URL incluyen ademas un nivel (1 = identificacion directa, 2 = indirecta), y las direcciones IP se aprenden bajo la etiqueta ID_NUMBER. El SDK incorpora una capa opcional de expresiones regulares (correo, URL, tarjeta/cuenta, telefono, numero de residente coreano) desactivada por defecto.

## Capacidades
- Deteccion de PII a nivel de caracter con 11 etiquetas: PERSON, EMAIL, PHONE, ADDRESS, ID_NUMBER, FINANCIAL, ORG, USERNAME, URL, DATE_OF_BIRTH y SECRET.
- Etiqutado BIO para una tarea de token classification, apto para enmascarado de spans.
- Niveles de sensibilidad en personas y URLs (1 = identificador directo, 2 = indirecto).
- Direcciones IP tratadas como ID_NUMBER.
- Multilingue: 54 idiomas con alfabetos latino, cirlilico, arabe, hebreo, devanagari, thai, cuneiforme coreano y caracteres chinos y japoneses.
- Ejecucion local en navegador via WebAssembly (onnxruntime-web o el motor propio del SDK) y en dispositivo.
- Integrable mediante SDK en JavaScript/Node.js, Python, iOS, Android, Flutter y Rust.
- Uso directo con onnxruntime: entradas `input_ids` y `attention_mask`, ventanas de 256 tokens con stride 64, salida de logits BIO.
- Capa opcional de patrones en el SDK para correo, URL, tarjeta/cuenta, telefono y numero de residente coreano.
- Modo tabla con contexto de cabecera (`context: "header"`) para CSV y exportaciones de encuestas.

## Casos de uso
- Enmascarado previo a llamadas a APIs de LLM: el SDK pasa el texto del usuario por el modelo local y sustituye los spans de PII antes de enviar la peticion a OpenAI o Anthropic; con vault se recuperan despues los valores reales en la respuesta.
- Extension de navegador o widget web en atencion al cliente: dado su tamano de 2,6 MB, se descarga una vez, verifica SHA-256 y se ejecuta en WebAssembly sin enviar datos a terceros, cubriendo conversaciones multi-turno en cualquiera de los 54 idiomas.
- Redaccion de documentos regulatorios (RGPD): procesado local en el dispositivo de formularios, correos y logs en Python o Node.js antes de almacenarlos, con etiquetado diferenciado de nivel 1 y 2 para decidir el nivel de anonimizacion.
- Procesamiento de logs y JSON en pipelines backend: el modelo clasifica celdas individuales y cadenas cortas, con un modo tabla con cabecera que reduce sustancialmente la tasa de falsos positivos en exportaciones de encuestas.
- Transcripciones de voz y texto OCR: la model card indica que el modelo esta entrenado especificamente para entradas reales como transcripciones y OCR, por lo que puede insertarse en la salida de ASR u OCR antes de persistirla.
- Apps moviles iOS/Android y Flutter que reciben datos personales: el SDK ofrece paquetes nativos para ejecutar la deteccion en el dispositivo, sin necesidad de un servidor o conexion.
- Preprocesado de datasets de investigacion: filtrado de PII en corpus de texto libre antes de compartirlos o publicarlos.

## Benchmarks y rendimiento
Todas las metricas son del modelo solo (sin capa de patrones), con el archivo por defecto y onnxruntime sobre CPU. **Miss** = porcentaje de caracteres de PII sin enmascarar (menor es mejor); **over** = porcentaje de caracteres no PII enmascarados.

| Conjunto | Miss % / Over % | Notas |
|---|---|---|
| newmean-pii-dataset (test publico, 54 idiomas, 17.058 filas) | 2,9 / 1,5 | F1 exacto 0,65; ventaja in-distribution |
| KDPII (coreano) | 9,5 / 4,1 | |
| OpenPII 1,5M (30 idiomas) | 5,0 / 6,2 | |
| Nemotron-PII (ingles) | 9,9 / 2,3 | |
| Gretel finance (7 idiomas) | 21,4 / 7,6 | |

- Comparacion en test publico: el mejor detector publico comparable (gliner-pii-edge, 176 MB) tiene un 19,6 % de miss frente al 2,9 % de este modelo.
- Textos cortos y encuestas (v1.1): sobre un conjunto privado de 20.691 items cortos en 54 idiomas y 228 CSV de encuestas, enmascara el 11,1 % de items sin PII (vs. 39,3 % en v1.0); en modo celda el 9,9 % (vs. 32,5 %); encuentra el 96,7 % de nombres escritos solos.
- Con SDK 1.2: los textos con emoji pasan de un 26,33 % de miss (modelo solo) a un 1,00 %; el modo tabla con `context: "header"` tiene un 1,58 % de miss en 556 exportaciones de encuestas y formularios (vs. 6,13 % en modo tabla solo), y enmascara el 27,34 % de sus celdas sin PII.
- Velocidad en CPU de una VM Colab L4 (Xeon a 2,20 GHz, onnxruntime): 59 ms por texto con un hilo, 16 ms con 12 hilos.

## Requisitos de hardware
- VRAM: practicamente nula. Son 3,1 M de parametros en 4 bits (2,1-2,6 MB), por lo que cabe en cualquier equipo con CPU generica o en el propio navegador.
- GPU: no recomendadas ni necesarias; el despliegue de referencia es onnxruntime sobre CPU. Una GPU solo es util si se ejecuta en batch masivo.
- Consumer GPU: no aplica por el tamano; funciona incluso sin GPU.
- Opciones de despliegue: onnxruntime-web o el motor WebAssembly propio del SDK, onnxruntime nativo, paquetes `@newmean-ai/pii` (JS/Node), Python, iOS, Android, Flutter y Rust.
- Latencia y throughput: 59 ms por texto con un hilo y 16 ms con 12 hilos en un Xeon a 2,20 GHz.

## Comparativa con modelos similares
| Modelo | Parametros | Descarga | Idiomas | Licencia | Sistema de medida |
|---|---|---|---|---|---|
| newmean-pii-nano | 3,1 M | 2,6 MB | 54 | Apache-2.0 | modelo solo, 11 etiquetas |
| newmean-pii-small / medium / large | No disponible | No disponible | 54 (familia) | Apache-2.0 | mismo sistema de etiquetas |
| Piiranha-v1 | 278 M | 1,1 GB | 6 | CC BY-NC-ND 4.0 (no comercial) | no disponible |
| gliner-pii-edge | 176 M (tamano de archivo) | 176 MB (tamano de archivo) | No disponible | No disponible | miss 19,6 % en test publico de newmean |

La model card senala que Piiranha-v1 es la alternativa con la que se compara directamente: el modelo aqui descrito admite uso comercial, cubre 54 idiomas y pesa 2,6 MB frente a 1,1 GB. El unico otro detector publico con dato comparable que aparece citado es gliner-pii-edge, con un 19,6 % de miss en el test publico. Los resultados detallados por etiqueta e idioma estan en el informe tecnico y en el leaderboard citados en enlaces.

## Limitaciones y advertencias
- Riesgo de alucinacion o error: el modelo puede enmascarar texto que no es PII (tasa de over) y dejar PII sin enmascarar (tasa de miss). En dominios financieros y financieros multilingues la tasa de miss sube al 21,4 % (Gretel finance), por lo que no garantiza un anonimizado completo.
- Textos cortos y encuestas: el modelo mejora mucho en v1.1 respecto a v1.0, pero sobre conjuntos privados generados, lo que limita la verificacion independiente; enmascara aun un 11,1 % de items sin PII.
- Ventaja in-distribution: el test publico de newmean-pii-dataset comparte diseno con los datos de entrenamiento; los resultados externos son la referencia mas fiable.
- Ventana de 256 tokens con stride 64: entidades que crucen ventanas o textos muy largos requieren el modo de ventana deslizante del SDK; no es un modelo para documentos extensos sin segmentar.
- Etiquetas: las direcciones IP se clasifican como ID_NUMBER y las etiquetas de persona y URL incluyen nivel 1/2; quien consuma las salidas debe mapear esas etiquetas a sus propios sustituidores.
- Capa de patrones: es opcional y esta desactivada por defecto; la calidad del enmascarado de correos, URLs, tarjetas y telefonos depende de activarla.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero conviene verificar los terminos de los conjuntos de evaluacion externos (OpenPII, Nemotron-PII, KDPII, Gretel finance) antes de usarlos en comparativas publicas.
- La model card indica que parte del material (conjuntos de evaluacion v1.1 y SDK 1.2) es privado y sintetico, sin publicar; los resultados no son reproducibles de forma independiente con esos datos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/newmean-ai/pii-nano
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Familia: https://huggingface.co/newmean-ai/pii-small, https://huggingface.co/newmean-ai/pii-medium, https://huggingface.co/newmean-ai/pii-large
- SDK y codigo: https://github.com/newmean-ai/pii
- Paquete npm: https://www.npmjs.com/package/@newmean-ai/pii
- Demo en navegador: https://pii.newmean.ai
- Leaderboard de detectores de PII: https://huggingface.co/spaces/newmean-ai/pii-leaderboard
- Informe tecnico: https://github.com/newmean-ai/pii/blob/main/docs/report/REPORT.md
- Dataset: https://huggingface.co/datasets/newmean-ai/pii-dataset
