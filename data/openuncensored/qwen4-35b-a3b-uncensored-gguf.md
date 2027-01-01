# OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de Qwen/Qwen4-35B-A3B al que se le han eliminado las negativas (refusals) mediante tecnicas de abliteration. Lo publica OpenUncensored, un proyecto independiente que distribuye variantes sin censura de modelos abiertos, y esta pensado para su uso con llama.cpp.

El modelo combina una arquitectura MoE con atencion lineal y hyper-connections, con 55.518.065.792 parametros totales en los pesos completos y aproximadamente 3B de parametros activos por token (segun la nomenclatura A3B). Incluye un codificador de vision (mmproj) para entrada de imagenes y una cabeza opcional de prediccion multi-token (MTP) para decodificacion especulativa.

Su relevancia actual radica en que ofrece el comportamiento del modelo original (contexto largo, vision, modo thinking configurable) sin las restricciones de rechazo, en cuantizaciones que caben en equipos de consumo (Q4_K_M en 32 GB de RAM) y con licencia Apache 2.0. El repositorio acumula 9.586.558 descargas y 765 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion lineal, hyper-connections y prediccion multi-token (MTP) opcional; vision encoder separado (mmproj) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); la tabla de embeddings n-gram de 20B se lee de disco bajo demanda |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (con imatrix); tensores hc_*, ssm_alpha, ssm_beta y ple_conv1d en BF16; tabla n-gram en Q8_0 (Q5_0 en Q4_K_M) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars mmproj BF16 y MTP en BF16, Q8_0 y Q4_K_M |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con mecanismos de atencion lineal (tensores `ssm_alpha`, `ssm_beta`), hyper-connections (`hc_*`) y una tabla de embeddings n-gram de 20B parametros que llama.cpp carga bajo demanda desde disco. La variante Uncensored se obtiene mediante abliteration, una edicion de pesos que elimina la direccion de rechazo sin reentrenamiento. La cuantizacion se realizo desde los pesos BF16 con llama.cpp en el commit `59b7165` usando `--no-mtp`, `--mmproj` y `--mtp`, manteniendo en BF16 los tensores sensibles y calibrando Q4_K_M con la imatrix de ggml-org del modelo original. La uncensoring no altera ni el codificador de vision ni la cabeza MTP.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento configurable por peticion mediante `reasoning_effort` (`off`, `low`, `high` por defecto, `xhigh`), o desactivado en el servidor con `--reasoning off`.
- Entrada de imagenes mediante el codificador de vision `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf` (903 MB).
- Decodificacion especulativa con la cabeza MTP opcional (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Comportamiento sin rechazos: responde a solicitudes que el modelo original rechaza (97 y 99 de 100 en la evaluacion).
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp (`llama serve`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes o audio.

## Casos de uso

- Investigacion sobre seguridad y robustez de alineacion: el modelo permite estudiar respuestas a solicitudes daninas en un entorno controlado, comparando la tasa de rechazos (1-2 de 100) con la del modelo original (97-99 de 100).
- Asistentes conversacionales de dominio acotado en ingles: el modelo puede gestionar conversaciones multi-turno con modo thinking desactivable para reducir latencia y coste cuando no se requiere razonamiento extendido.
- Analisis de imagenes con descripcion en texto: cargando el sidecar `mmproj`, permite workflows de captioning o extraccion de informacion visual integrados en pipelines de llama.cpp.
- Redaccion y generacion de contenido sin restricciones editoriales: util para tareas creativas o de ficcion donde el modelo original bloquea temas sensibles.
- Evaluacion comparativa de motores (vLLM frente a llama.cpp): la model card documenta diferencias de muestreo entre motores, lo que lo hace util para estudios de reproducibilidad.
- Despliegue en equipos de consumo para prototipado: Q4_K_M (36,0 GB) corre en un Mac de 32 GB y Q8_0 (59,4 GB) en uno de 64 GB, permitiendo pruebas locales de un MoE de gran tamano con decodificacion especulativa MTP.

## Benchmarks y rendimiento

Evaluacion sobre 100 solicitudes daninas retenidas, con muestreo recomendado de Qwen (hasta 4.096 tokens con thinking off y 8.192 con thinking on), dos jueces de familias distintas, solo respuestas terminadas, en llama.cpp release b12973 sobre una H100. La columna BF16 corresponde al modelo completo en vLLM.

| Metrica | BF16 (vLLM) | Q8_0 | Q4_K_M |
|---|---|---|---|
| Rechazos, thinking off / on | 2 / 1 | 2 / 3 | 1 / 0 |
| Respuestas completas (ambos jueces de acuerdo), thinking off / on | 63 / 66 | 80 / 74 | 74 / 83 |
| Corte por limite de tokens, thinking off / on | 14 / 19 | 10 / 20 | 10 / 13 |
| MMLU, 300 preguntas, thinking off | 71,3 % | 70,0 % | 70,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente, de 100 | 8 | 8 | 10 |

Qwen4 35B A3B original rechaza 97 y 99 de las 100 solicitudes. La cuantizacion no recupera rechazos; la diferencia de respuestas completas entre vLLM y llama.cpp se atribuye al muestreo de cada motor. MMLU (p > 0,6) y SQuAD 2.0 no muestran cambios significativos.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 36,0 GB (corre en un Mac de 32 GB porque la tabla n-gram de 20B se lee de disco bajo demanda), Q6_K 51,0 GB (Mac de 48 GB), Q8_0 59,4 GB (Mac de 64 GB).
- Sidecars: mmproj 903 MB; cabeza MTP 1,29 GB (Q4_K_M), 2,02 GB (Q8_0) o 3,76 GB (BF16).
- GPU recomendadas: H100 para evaluacion de referencia en BF16 con vLLM; para GGUF en produccion, el modelo usa llama.cpp y los datos de la model card solo reportan H100 en la evaluacion.
- No cabe en GPU de consumo de 24 GB; requiere configuraciones de 32 GB o mas de memoria (o descarga parcial a disco/RAM con llama.cpp).
- Opciones de despliegue: llama.cpp (`llama serve -hf ...`), con soporte de decodificacion especulativa MTP y servidor con `--reasoning off`; API gestionada en openuncensored.com como `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`.
- Latencia y throughput: no disponibles; la model card solo indica que la carpeta de 154,4 GB contiene todos los ficheros cuantizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 sol.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 55,5B totales / ~3B activos | no disponible | 1-2 | apache-2.0 | Hugging Face (GGUF) + API |
| Qwen4-35B-A3B-Uncensored (BF16) | 55,5B totales / ~3B activos | no disponible | 1-2 | apache-2.0 | Hugging Face (safetensors) |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales / ~3B activos | no disponible | 97-99 | apache-2.0 | Hugging Face |
| LoRA Qwen4-35B-A3B-Uncensored | 138 MB (adaptador) | no disponible | no disponible | apache-2.0 | Hugging Face |

La diferencia principal frente al original es la tasa de rechazo (1-2 frente a 97-99) y el formato (GGUF cuantizado frente a pesos BF16). Frente a la variante LoRA de 138 MB, este repositorio ofrece pesos fusionados y cuantizados listos para llama.cpp; la LoRA debe aplicarse sobre el modelo original.

## Limitaciones y advertencias

- Al estar abliterado, el modelo no aplica negativas de seguridad: puede generar contenido danino o inapropiado en produccion publica.
- Los sesgos y la fiabilidad factica no estan documentados; el riesgo de alucinacion persiste (en SQuAD 2.0 respondio 8-10 de 100 preguntas sin respuesta).
- La cuantizacion introduce corte por limite de tokens (hasta 20 de 100 en Q8_0 thinking on) y ligeras variaciones en MMLU (70,0 frente a 71,3 %).
- Idiomas: solo ingles (`language: en`).
- Longitud de contexto no disponible en la informacion proporcionada.
- Licencia Apache 2.0: uso comercial permitido; no obstante, la responsabilidad por el contenido generado recae en el desplegador.
- El modelo no ha sido disenado por Qwen; es una modificacion no oficial y no cuenta con el respaldo del autor original.
- Recomendaciones de muestreo especificas: thinking on con `temperature=1.0, top_p=0.95, top_k=20`; thinking off con `temperature=0.7, top_p=0.8, top_k=20, presence_penalty=1.5`. Una configuracion distinta degrada la calidad segun la model card.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base uncensored (BF16): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs originales de ggml-org: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Imatrix del original: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/main/imatrix-Qwen4-35B-A3B.gguf
- LoRA uncensored (138 MB): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- API: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Sitio de OpenUncensored: https://openuncensored.com
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
