# ngtongsheng/pii-sense

## Resumen

pii-sense (renombrado a rredact en su model card) es un modelo de clasificacion de tokens para deteccion de informacion personal identificable (PII) en texto. Lo desarrolla el usuario ngtongsheng y esta afinado a partir de jhu-clsp/mmBERT-base, un modelo basado en ModernBERT de la Universidad Johns Hopkins. Su proposito es localizar datos personales como nombres, telefonos, correos, numeros de identificacion nacional o credenciales antes de que el texto se comparta.

El modelo cubre 20 etiquetas de PII especificas, incluyendo identificadores nacionales de Malasia (MY_NRIC), Hong Kong (HKID), China continental (CN_RESIDENT_ID) y Tailandia (TH_NATIONAL_ID). Soporta cinco idiomas: ingles, malayo, chino, cantonés y tai, y se distribuye en formato ONNX con un paquete Python que ejecuta la inferencia en CPU sin necesidad de GPU ni de PyTorch.

Su relevancia actual radica en que ofrece una alternativa local, sin envio de datos por red, para tareas de redaccion y cumplimiento de privacidad, con resultados publicados frente a GLiNER2-PII y el Privacy Filter de OpenAI, aunque el propio autor advierte que las metricas publicadas estan infladas por solapamiento de fuentes entre entrenamiento y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, via jhu-clsp/mmBERT-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en fp32, ~1,2 GB en ONNX) |
| Idiomas soportados | en, ms, zh, yue, th |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model.onnx) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/mmBERT-base para token-classification, es decir, un encoder tipo ModernBERT adaptado a etiquetado de secuencias de PII. Se exporta a ONNX y se ejecuta mediante onnxruntime sobre CPU, con dependencias limitadas a numpy, onnxruntime, pydantic y tokenizers. No se distribuye en safetensors ni en GGUF, y la model card no detalla el numero de parametros del backbone ni el regimen de entrenamiento (tokens, epocas, learning rate o uso de RLHF/DPO), por lo que esos datos se consideran no disponibles.

Los datos de entrenamiento provienen de siete datasets publicos: ai4privacy/pii-masking-openpii-1.5m, nvidia/Nemotron-PII, gretelai/synthetic_pii_finance_multilingual, Wismut/nym-pii-multilingual-data, CheezOne/pii-synthetic-chinese-japanese-korean-english, pythainlp/thainer-corpus-v2.2 y DuckerMaster/Thai-PII-Synthetic. La model card indica que se eliminaron filas de entrenamiento cuyo texto coincidia con filas de test, pero tambien reconoce que varios conjuntos de evaluacion comparten fuente con los datos de entrenamiento, lo que afecta a la interpretacion de las metricas.

## Capacidades

- Deteccion de 20 categorias de PII: PERSON, EMAIL, PHONE, ADDRESS, DATE_OF_BIRTH, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, URL, USERNAME, PASSWORD, PASSPORT, DRIVER_LICENSE, TAX_ID, VEHICLE_PLATE, MY_NRIC, HKID, CN_RESIDENT_ID, TH_NATIONAL_ID y NATIONAL_ID_OTHER.
- Modo `check`: devuelve un booleano `{"pii": true/false}` con codigos de salida 0 (limpio) y 1 (encontrado), adecuado para pipelines automatizados.
- Modo `extract`: devuelve una lista JSON con etiqueta, texto, posicion de inicio, posicion de fin y puntuacion de cada hallazgo.
- Modo `redact`: sustituye cada hallazgo por su etiqueta entre corchetes (por ejemplo, `[PERSON]`).
- Multilingue en ingles, malayo, chino, cantonés y tai.
- Ejecucion exclusivamente local en CPU, sin trafico de red ni dependencia de PyTorch.
- No realiza deteccion de nombres de empresa ni de fechas distintas de la fecha de nacimiento.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Redaccion previa a compartir textos con terceros: el comando `redact` reemplaza nombres, telefonos y direcciones por etiquetas antes de exportar u enviar un documento, lo que encaja en flujos de desensibilizacion de informes internos.
- Cumplimiento de privacidad en ingesta de datos: el modo `check` con codigo de salida 1 permite filtrar automaticamente registros que contengan PII antes de almacenarlos en un data lake o de incorporarlos a un conjunto de entrenamiento.
- Procesamiento de atencion al cliente multilingue en Asia-Pacifica: al cubrir malayo, chino, cantonés y tai, puede aplicarse a transcripciones de chat o correo procedentes de esas regiones para localizar identificadores nacionales (MY_NRIC, HKID, CN_RESIDENT_ID, TH_NATIONAL_ID).
- Auditoria de documentos financieros: detecta numeros de tarjeta, cuentas bancarias/IBAN y numeros de identificacion fiscal (TAX_ID) en extractos y formularios antes de compartirlos con auditores externos.
- Deteccion de credenciales filtradas: la etiqueta PASSWORD cubre contrasenas, PIN, claves API, tokens de acceso y codigos de recuperacion, lo que permite analizar logs o tickets de soporte en busca de secretos expuestos.
- Analisis forense en maquinas sin GPU: al ejecutarse en CPU con ONNX, es utilizable en estaciones de trabajo de analistas donde no hay acelerador disponible y donde los datos no pueden salir del equipo.
- Preprocesado para anonimizacion en pipelines de RGPD/LGPD locales: sirve como primera capa de deteccion antes de un revisor humano, aprovechando el alto recall reportado (0,971 en SPY).

## Benchmarks y rendimiento

El autor publica metricas strict (inicio, fin y etiqueta correctos) frente a `fastino/gliner2-privacy-filter-PII-multi` (GLiNER2-PII) y `openai/privacy-filter`:

| Modelo | F1 en benchmarks publicos | Recall en benchmarks publicos | F1 con gold propio | Recall con gold propio |
|---|---:|---:|---:|---:|
| rredact (pii-sense) | 0,757 | 0,929 | 0,872 | 0,962 |
| GLiNER2-PII | 0,512 | 0,636 | 0,559 | 0,626 |
| OpenAI Privacy Filter | 0,395 | 0,446 | 0,364 | 0,402 |

Resultados sobre SPY (unico test sin fuente compartida con el entrenamiento):

| Modelo | F1 en SPY | Recall en SPY |
|---|---:|---:|
| rredact (pii-sense) | 0,526 | 0,971 |
| GLiNER2-PII | 0,400 | 0,699 |
| OpenAI Privacy Filter | 0,386 | 0,639 |

Advertencias del autor sobre estas cifras: el conjunto "public benchmarks" promedia ai4privacy, PIIBench y SPY; en PIIBench, 1.272 de 1.480 spans puntuados (86 %) provienen de Nemotron-PII y Gretel, presentes en entrenamiento. El gold propio (malayo, cantonés y tai, entre 198 y 199 textos por idioma) proviene del mismo generador que los datos de entrenamiento. La model card tambien indica que solo se comparo con dos modelos y que existen modelos mas fuertes no evaluados.

## Requisitos de hardware

- Inferencia en CPU: el modelo ONNX ocupa aproximadamente 1,2 GB en fp32 y se mantiene en memoria mientras se ejecuta; no requiere GPU.
- VRAM estimada: no disponible para GPU; el autor no publica requisitos en CUDA.
- GPU recomendadas: no aplica segun la documentacion; el diseno esta orientado a CPU. No se mencionan A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible como requisito, aunque en principio el archivo ONNX de 1,2 GB podria cargarse en GPU usando onnxruntime-gpu; el autor no lo documenta.
- Opciones de despliegue: paquete Python `pii_sense-0.1.0-py3-none-any.whl` con onnxruntime, comandos CLI `check`, `extract` y `redact`. No se documentan vLLM, llama.cpp, Ollama ni TGI, coherente con el formato ONNX y la tarea de clasificacion de tokens.
- Latencia y throughput: no publicados.
- Requisito de entorno: Python 3.12 o superior; en PowerShell 5.1 se recomienda pasar archivo en lugar de tuberia por problemas de codificacion.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | F1 publico | F1 SPY | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pii-sense / rredact | ModernBERT ONNX | no disponible | 0,757 | 0,526 | apache-2.0 | Hugging Face (repo propio) |
| fastino/gliner2-privacy-filter-PII-multi | GLiNER2 | no disponible | 0,512 | 0,400 | no disponible | Hugging Face |
| openai/privacy-filter | no disponible | no disponible | 0,395 | 0,386 | no disponible | Hugging Face |

Datos de parametros y contexto de los modelos comparables no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: "no lo detecta todo; no lo use como unica salvaguarda".
- Las metricas publicadas estan probablemente infladas porque la mayoria de los conjuntos de test comparten fuente con los datos de entrenamiento (ai4privacy, PIIBench, gold propio).
- En SPY, el F1 baja a 0,526 porque SPY etiqueta una persona por texto y el modelo tiene alto recall con menor precision.
- Solo se ha comparado con dos modelos; pueden existir alternativas mas solventes no evaluadas.
- No detecta nombres de empresa como PII ni fechas distintas de la fecha de nacimiento.
- Solo procesa texto UTF-8 plano; no lee archivos Word ni PDF.
- Cobertura limitada a cinco idiomas (en, ms, zh, yue, th); no hay evidencia de rendimiento en otros.
- Riesgo de alucinacion no documentado; en clasificacion de tokens se manifiesta como falsos positivos, lo que en el modo `check` puede bloquear textos limpios.
- Licencia Apache 2.0, permisiva para uso comercial, pero la ausencia de guarantees oficiales de calidad en dominios fuera de los datasets de entrenamiento desaconseja su uso como unico control de cumplimiento normativo.
- Requisito de Python 3.12+ y empaquetado como wheel local; no esta publicado en PyPI.
- Nota de compatibilidad: el paquete conserva el nombre `pii_sense` aunque la app se llame Redact.

## Enlaces

- Hugging Face: https://huggingface.co/ngtongsheng/pii-sense
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Wismut/nym-pii-multilingual-data: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
- CheezOne/pii-synthetic-chinese-japanese-korean-english: https://huggingface.co/datasets/CheezOne/pii-synthetic-chinese-japanese-korean-english
- pythainlp/thainer-corpus-v2.2: https://huggingface.co/datasets/pythainlp/thainer-corpus-v2.2
- DuckerMaster/Thai-PII-Synthetic: https://huggingface.co/datasets/DuckerMaster/Thai-PII-Synthetic
- fastino/gliner2-privacy-filter-PII-multi: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- openai/privacy-filter: https://huggingface.co/openai/privacy-filter
