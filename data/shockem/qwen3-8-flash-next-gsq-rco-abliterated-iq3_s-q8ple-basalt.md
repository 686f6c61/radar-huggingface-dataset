# Shockem/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt es un empaquetado en formato `.basalt` (motor Basalt, fork de Strata) de una variante "abliterated" del modelo MoE Qwen3.8-Flash-Next de Qwen. El autor, Shockem, combina los expertos enrutados en cuantización IQ3_S procedentes de una versión sin censura de SC117 (que a su vez injerta 144 tensores de escritura residual en el pack GSQ-RCO de ISTA-DASLab) con las secciones oficiales de MTP (drafter de decodificación especulativa), proyector de visión, tokenizador y tabla n-gram en Q8_0. El resultado es un único archivo de 105,7 GiB que integra todo lo necesario para servir el modelo con decodificación especulativa y visión.

La relevancia de este empaquetado es doble: por un lado, reduce el coste de despliegue al consolidar en un solo archivo las secciones que normalmente se distribuyen por separado (expertos, tabla n-gram, MTP, visión); por otro, aplica una ablación de rechazo ("abliterated") que elimina los comportamientos de negativa del modelo base. El autor reporta métricas medidas en una máquina con 3× RTX 5060 Ti de 16 GB: 14/14 en un arnés de pruebas, 1851 tok/s de prefill a 4k y 82,5/94,8 tok/s de decodificación en prosa/código, con una tasa de aceptación MTP de 0,62/0,65.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen3.8-Flash-Next; incluye MTP (multi-token prediction) y proyector de visión |
| Parametros totales | no disponible (el pack ocupa 105,7 GiB en disco; expertos enrutados 46,84 GiB en IQ3_S) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (expertos enrutados), Q8_0 (tabla n-gram), int8 (sección hc8 de hyper-conexiones) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0); el motor Basalt es MIT, los pesos no |
| Formato de pesos | `.basalt` versión 2 (motor Basalt 0.2.0; rechaza versión 1) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer de tipo mixture-of-experts. Este empaquetado no entrena un modelo nuevo: recombina pesos ya cuantizados. Los expertos enrutados provienen de SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF en IQ3_S, que a su vez injerta 144 tensores de escritura residual desde un GGUF sin censura sobre el pack GSQ-RCO de ISTA-DASLab, conservando las escalas GSQ. Las secciones de MTP (drafter auto-destilado), proyector de visión, perfil de expertos y tokenizador se copiaron desde el pack oficial Shockem/Qwen3.8-FN-GSQ-RCO-IQ3_S-Q8PLE-basalt mediante `convert.py --compat-bf16 --sections-from`.

La innovación técnica principal es la integración de una tabla n-gram (`per_layer_token_embd.weight`, forma `[160, 320001536]`, tipo Q8_0, 54.400.261.120 bytes) que sustituye a la tabla IQ4_NL original (26,8 GiB) por una Q8_0 copiada byte a byte del pack oficial. El archivo se migró de versión 1 a versión 2 con `basalt_v1_to_v2.py`, verificando el SHA-256 de cada sección; la sección `profile` se eliminó porque el motor la suministra en `data/profiles`, y se añadió la sección `hc8` (tabla int8 de hyper-conexiones) que antes el motor construía en cada arranque. El tamaño final es de 113.491.281.169 bytes (105,7 GiB), frente a los 112.780.347.059 bytes de la versión 1.

## Capacidades

- Generación de texto en prosa y código con decodificación especulativa mediante MTP.
- Razonamiento multi-paso y soporte de agentes (el autor reporta 14/14 en un arnés de pruebas "hard harness").
- Capacidades de visión gracias al proyector de visión incluido en el pack.
- Comportamiento "abliterated": se eliminan las negativas de rechazo del modelo base mediante la ablación de 144 tensores de escritura residual.
- Aceleración por tabla n-gram Q8_0 integrada en el archivo.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con múltiples GPUs consumer: el pack cabe en 3× RTX 5060 Ti de 16 GB con un presupuesto de 37 GiB de RAM para expertos, según las mediciones del autor, lo que permite servir el modelo sin infraestructura de datacenter.
- Generación de código asistida en IDE o pipelines de CI/CD: la decodificación de código alcanza 94,8 tok/s con MTP, adecuada para autocompletado y revisión de código en tiempo real.
- Inferencia con decodificación especulativa: el drafter MTP integrado con tasa de aceptación 0,62-0,65 reduce la latencia de generación frente a decodificación autoregresiva estándar.
- Tareas de visión: el proyector de visión incluido permite procesar imágenes junto con texto en el mismo archivo, útil para análisis de documentos o capturas.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar el efecto de la ablación de rechazo en el comportamiento del modelo, siempre que se respete la licencia.
- Evaluación de motores de inferencia: el pack sirve como banco de pruebas para comparar Basalt frente a otros motores (llama.cpp, vLLM) con las mismas cuantizaciones IQ3_S y Q8_0.

## Benchmarks y rendimiento

El autor reporta mediciones en una máquina con 3× RTX 5060 Ti de 16 GB, Basalt `--spec 8` y un presupuesto de 37 GiB de RAM para expertos:

| Metrica | Este pack | IQ3_S oficial (misma maquina) |
|---|---:|---:|
| Expertos solo en el archivo | 1,5 GiB (3%) | 1,3 GiB (3%) |
| Arnés de pruebas | 14/14 en 47 s | 14/14 |
| Prefill 4k | 1851 tok/s | no disponible |
| Decodificación prosa / código | 82,5 / 94,8 tok/s | 83,7 / 90,2 tok/s |
| Aceptación MTP prosa / código | 0,62 / 0,65 | ~0,61 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 105,7 GiB en disco; con un presupuesto de 37 GiB de RAM para expertos, el autor lo ejecuta en 3× RTX 5060 Ti de 16 GB (48 GB de VRAM total).
- GPU recomendadas: 3× RTX 5060 Ti 16 GB es la configuración medida; no se dispone de datos para A100, H100 u otras.
- Cabe en GPU consumer: sí, en configuración multi-GPU (3× RTX 5060 Ti 16 GB) según las mediciones del autor.
- Opciones de despliegue: motor Basalt 0.2.0 (formato `.basalt` v2); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill 4k a 1851 tok/s; decodificación 82,5 tok/s en prosa y 94,8 tok/s en código; arnés de 14 pruebas en 47 s.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|
| Este pack (Shockem) | `.basalt` v2 | IQ3_S + Q8_0 n-gram + int8 hc8 | qwen-community-1.0 | Abliterated, con MTP y visión integrados |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | GGUF | IQ3_S | Apache-2.0 según su card (el autor de este pack lo considera incompatible con pesos Qwen) | Fuente de los expertos abliterated |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | GGUF | IQ3_S | no disponible | Pack GSQ-RCO original sin ablación |
| Shockem/Qwen3.8-FN-GSQ-RCO-IQ3_S-Q8PLE-basalt | `.basalt` v1 | IQ3_S + Q8_0 n-gram | qwen-community-1.0 | Pack oficial sin ablación; fuente de MTP, visión y tokenizador |

## Limitaciones y advertencias

- La ablación de rechazo ("abliterated") elimina las negativas del modelo; no se ha evaluado formalmente como eval de rechazo, por lo que el comportamiento en dominios sensibles es incierto.
- La licencia Qwen Community License 1.0 impone restricciones para uso comercial; el motor Basalt es MIT, pero los pesos no.
- El autor señala que la card de SC117 declara Apache-2.0, lo que considera incompatible con pesos derivados de Qwen; este repo usa la licencia Qwen.
- El formato `.basalt` v2 solo lo lee Basalt 0.2.0; no es compatible con llama.cpp, vLLM ni otros motores sin conversión.
- La sección `profile` se eliminó en la migración a v2; el motor debe suministrarla desde `data/profiles`.
- La tabla n-gram Q8_0 ocupa 54,4 GB del archivo; el tamaño total de 105,7 GiB limita el despliegue a máquinas con almacenamiento y RAM suficientes.
- No hay datos publicados sobre sesgos, idiomas soportados ni longitud de contexto.
- El modelo base Qwen3.8-Flash-Next y los papers GSQ (arXiv:2604.18556) y RCO (arXiv:2605.00649) son referencias del autor; no se han verificado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Expertos abliterated (SC117): https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Pack GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Pack oficial Basalt (Shockem): https://huggingface.co/Shockem/Qwen3.8-FN-GSQ-RCO-IQ3_S-Q8PLE-basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork Strata: https://github.com/Niko1221/Strata
- Paper GSQ: arXiv:2604.18556
- Paper RCO: arXiv:2605.00649
