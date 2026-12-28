# ngtongsheng/pii-sense

## Resumen
pii-sense es un modelo de clasificación de tokens (token-classification) especializado en detección de información personal identificable (PII) en texto libre. Lo desarrolla el usuario ngtongsheng y está afinado a partir del modelo base multilingüe jhu-clsp/mmBERT-base, una arquitectura ModernBERT orientada a idiomas de baja disponibilidad de recursos. El modelo identifica 20 categorías de datos personales —nombres, correos, teléfonos, direcciones, tarjetas, IBAN, identificadores nacionales específicos de Malasia, Hong Kong, China continental y Tailandia, entre otros— con el objetivo de permitir revisión o redacción (redaction) antes de compartir texto sensible.

La relevancia actual reside en su enfoque de despliegue local y sin conexión: se distribuye en formato ONNX con un wheel de Python que solo requiere `numpy`, `onnxruntime`, `pydantic` y `tokenizers`, sin dependencia de PyTorch. Cubre inglés, malayo, chino, cantonés y tailandés, un conjunto poco común en herramientas de anonimización. El autor advierte explícitamente de que el modelo no detecta todo y no debe usarse como única salvaguarda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (base: jhu-clsp/mmBERT-base), encoder para token-classification |
| Parametros totales | no disponible (modelo base mmBERT-base; no se indica el recuento en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en fp32; no se listan variantes cuantizadas) |
| Idiomas soportados | en (inglés), ms (malayo), zh (chino), yue (cantonés), th (tailandés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, ~1,2 GB en fp32); tokenizer en `tokenizer.json` (~34 MB); wheel Python `pii_sense-0.1.0-py3-none-any.whl` |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT, y se ha afinado como tarea de etiquetado de secuencias (token classification) con 20 etiquetas: `PERSON`, `EMAIL`, `PHONE`, `ADDRESS`, `DATE_OF_BIRTH`, `CREDIT_CARD`, `BANK_ACCOUNT`, `IP_ADDRESS`, `URL`, `USERNAME`, `PASSWORD`, `PASSPORT`, `DRIVER_LICENSE`, `TAX_ID`, `VEHICLE_PLATE`, `MY_NRIC`, `HKID`, `CN_RESIDENT_ID`, `TH_NATIONAL_ID` y `NATIONAL_ID_OTHER`. Los nombres de empresa quedan excluidos por definición.

El entrenamiento se realizó sobre siete conjuntos de datos sintéticos y corpus publicados: ai4privacy/pii-masking-openpii-1.5m, nvidia/Nemotron-PII, gretelai/synthetic_pii_finance_multilingual, Wismut/nym-pii-multilingual-data, CheezOne/pii-synthetic-chinese-japanese-korean-english, pythainlp/thainer-corpus-v2.2 y DuckerMaster/Thai-PII-Synthetic. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (en una tarea de etiquetado supervisado no serían el mecanismo habitual). Tampoco se describe ninguna innovación técnica específica más allá del uso de ModernBERT y la exportación a ONNX. El autor indica que parte de sus datos de evaluación propios ("own gold") provienen del mismo generador que los datos de entrenamiento, lo que sesga al alza las métricas correspondientes.

## Capacidades
- Detección de PII con 20 etiquetas en texto UTF-8 plano.
- Tres comandos de línea de órdenes: `check` (booleano `{"pii": true/false}`), `extract` (lista JSON con etiqueta, texto, offsets y puntuación) y `redact` (sustituye cada hallazgo por su etiqueta, p. ej. `[PERSON]`).
- Soporte multilingüe para inglés, malayo, chino, cantonés y tailandés.
- Ejecución 100 % local en CPU mediante ONNX Runtime, sin envío de datos por red.
- Soporte de entrada por fichero o por `stdin` (con salvedades en PowerShell 5.1 con texto no inglés).
- Códigos de salida definidos: `check` devuelve 0 si no hay hallazgos y 1 si los hay; `extract` y `redact` devuelven 0; todo error devuelve 2 ("no comprobado").
- No incluye tool calling, modo de razonamiento ni capacidades de visión o audio: es un modelo de etiquetado, no generativo.
- Reconocimiento de identificadores nacionales por país específico (MY_NRIC, HKID, CN_RESIDENT_ID, TH_NATIONAL_ID, NATIONAL_ID_OTHER).

## Casos de uso
- Anonimización previa a compartir texto con terceros: `redact` sustituye nombres, correos y números por etiquetas antes de enviar un documento a un proveedor externo, manteniendo el resto del texto intacto.
- Cumplimiento de RGPD/PDPA en pipelines de ingesta: el modelo puede actuar como filtro previo en un ETL que procesa correos o tickets y marcar registros con PII para su tratamiento o exclusión.
- Bloqueo de fugas en registros de depuración: detectar contraseñas, tokens de API, claves de recuperación y `PASSWORD` en logs antes de enviarlos a sistemas de agregación.
- Preprocesado de datos para entrenamiento de modelos: localizar y enmascarar PII en corpus antes de usarlos en modelos secundarios, con `extract` para obtener offsets precisos.
- Atención al cliente multilingüe en el sudeste asiático: el modelo cubre malayo, tailandés, chino y cantonés, lo que permite anonimizar conversaciones antes de análisis interno o escalada.
- Revisión de formularios y documentos fiscales: detectar `TAX_ID`, `BANK_ACCOUNT`, `PASSPORT` y `DRIVER_LICENSE` en ficheros de texto extraído antes de su archivo o intercambio.
- Clasificación rápida de bandejas de entrada: usar `check` sobre cada correo entrante para decidir si contiene PII y debe pasar a un flujo seguro.

## Benchmarks y rendimiento
El autor publica métricas estrictas (un hallazgo solo cuenta si coinciden inicio, fin y etiqueta) y las compara con `fastino/gliner2-privacy-filter-PII-multi` y `openai/privacy-filter`:

| Modelo | F1 en benchmarks públicos | Recall en benchmarks públicos | F1 con gold propio | Recall con gold propio |
|---|---:|---:|---:|---:|
| pii-sense | 0,757 | 0,929 | 0,872 | 0,962 |
| GLiNER2-PII | 0,512 | 0,636 | 0,559 | 0,626 |
| OpenAI Privacy Filter | 0,395 | 0,446 | 0,364 | 0,402 |

| Modelo | F1 sin SPY | Recall sin SPY |
|---|---:|---:|
| pii-sense | 0,873 | 0,908 |
| GLiNER2-PII | 0,568 | 0,605 |
| OpenAI Privacy Filter | 0,399 | 0,350 |

Recall por idioma (pii-sense):

| Idioma | Recall | Medido en |
|---|---:|---|
| Inglés | 0,9631 | benchmarks públicos |
| Malayo | 0,9770 | ai4privacy y gold propio |
| Chino | 0,9506 | solo ai4privacy |
| Cantonés | 0,9959 | solo gold propio |
| Tailandés | 0,9935 | solo gold propio |

Advertencias del propio autor sobre estas cifras: la columna "con gold propio" se basa en datos generados por el mismo generador que el entrenamiento y, por tanto, favorece a pii-sense; las columnas públicas son la comparación más justa. SPY etiqueta una sola persona por texto, por lo que encontrar a todas penaliza la precisión. Los modelos comparados se construyeron para listas de etiquetas distintas, lo que puede restar puntos en esta evaluación. El recall en chino (0,9506) apenas supera el umbral de 0,95 que fijó el autor para publicar el modelo.

## Requisitos de hardware
- Memoria en disco: `model.onnx` ~1,2 GB en fp32 y `tokenizer.json` ~34 MB, lo que supone un repositorio de 1,3 GB.
- La ejecución es en CPU con ONNX Runtime; no se publica requisito de VRAM.
- Al tratarse de un encoder de tipo base y ejecutarse en fp32, cabe en memoria principal de un portátil estándar con varios GB de RAM; el modelo completo se mantiene cargado en memoria durante la inferencia.
- Despliegue: paquete Python `pii_sense-0.1.0-py3-none-any.whl` que depende de `numpy`, `onnxruntime`, `pydantic` y `tokenizers`. No requiere PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (orientados a modelos generativos).
- Latencia y throughput: no disponible.
- El wheel requiere Python 3.12 o superior.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | F1 público | Recall público | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| pii-sense | ModernBERT token-classification ONNX | en, ms, zh, yue, th | 0,757 | 0,929 | Apache-2.0 | HF (`ngtongsheng/pii-sense`) |
| GLiNER2-PII (`fastino/gliner2-privacy-filter-PII-multi`) | no disponible en la ficha | no disponible | 0,512 | 0,636 | no disponible | HF |
| OpenAI Privacy Filter (`openai/privacy-filter`) | no disponible en la ficha | no disponible | 0,395 | 0,446 | no disponible | HF |

El autor advierte de que los modelos comparados están entrenados para listas de etiquetas distintas, por lo que la comparación no es completamente equivalente. No se publican sus recuentos de parámetros, contextos ni licencias en la información disponible.

## Limitaciones y advertencias
- El autor declara explícitamente que el modelo no detecta todo y que no debe usarse como única salvaguarda.
- Falsos positivos en códigos y números largos: uno o dos caracteres de facturas, números de seguimiento o cadenas de fecha pueden marcarse aislados.
- Confusión entre tipos de identificador: un código o número desnudo puede recibir la etiqueta de ID equivocada, y un código aleatorio puede dividirse en fragmentos con etiquetas distintas.
- Se omiten algunos valores, como nombres cortos de lugar o números de habitación en formularios.
- Algunas palabras comunes se marcan erróneamente como `PERSON`.
- El recall en chino (0,9506) está justo por encima del umbral fijado; los datos de cantonés y tailandés provienen solo del gold propio generado por el mismo sistema que los datos de entrenamiento, por lo que las cifras de esos idiomas están sesgadas al alza.
- Solo procesa texto UTF-8 plano: no lee ficheros de Word ni PDF.
- No se documentan sesgos por género, etnia o idioma más allá de lo expuesto.
- El riesgo de alucinación en sentido estricto es reducido (es un modelo de extracción, no generativo), pero persiste el riesgo de falsos positivos y falsos negativos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y avisos de licencia.
- El código de salida 2 indica error de ejecución y debe tratarse como "no comprobado", nunca como texto limpio.
- En PowerShell 5.1 los caracteres no ingleses se convierten en `?` al usar tuberías, por lo que se recomienda pasar un fichero.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ngtongsheng/pii-sense
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo comparado GLiNER2-PII: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Modelo comparado OpenAI Privacy Filter: https://huggingface.co/openai/privacy-filter
- Datasets citados: ai4privacy/pii-masking-openpii-1.5m, nvidia/Nemotron-PII, gretelai/synthetic_pii_finance_multilingual, Wismut/nym-pii-multilingual-data, CheezOne/pii-synthetic-chinese-japanese-korean-english, pythainlp/thainer-corpus-v2.2, DuckerMaster/Thai-PII-Synthetic (todos en Hugging Face)
