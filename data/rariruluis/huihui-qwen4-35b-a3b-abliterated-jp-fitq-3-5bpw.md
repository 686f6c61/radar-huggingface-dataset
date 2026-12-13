# rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw

## Resumen

Huihui Qwen4-35B-A3B Abliterated JP FITQ 3.5bpw es un ajuste fino en japones del checkpoint abliterado de Huihui sobre Qwen4-35B-A3B, empaquetado en el formato de cuantizacion FITQ 1.0 a 3,5 bits por peso. Lo publica el usuario rariruluis y parte del modelo base huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token. El modelo es solo texto, con una tabla de busqueda Engram de 4 bits y un bloque de prediccion multi-token (MTP).

El problema que aborda es doble: por un lado, adaptar al japones un modelo abliterado (con los rechazos eliminados) y, por otro, comprimirlo hasta 3,5 bpw sin perder fidelidad respecto al checkpoint BF16 de referencia. El resultado ocupa 25,359 GiB en disco, con 15,106 GiB de pesos en GPU y 9,835 GiB de Engram alojado en host, lo que permite desplegarlo en hardware mas modesto que el BF16 original.

Es relevante porque demuestra que la cuantizacion agresiva a 3,5 bpw mantiene una perplejidad practicamente identica al BF16 en texto japones (cambio del -0,238 % en el corpus de evaluacion) con una concordancia top-1 del 91,96 %. La licencia es Apache 2.0 y los idiomas declarados son japones e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con bloque de prediccion multi-token (MTP) y tabla Engram de 4 bits |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 a 3,5 bpw (tronco); int8row en embeddings de entrada; plain8 en cabeza de salida; packed4 en MTP; Engram a 4 bits |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (model.fitq, 27.229.019.392 bytes / 25,359 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B de parametros totales y 3B activos, al que se anade un bloque MTP y una tabla Engram de busqueda de 4 bits alojada en host (128 shards, 9,835 GiB incluyendo escalas). El ajuste fino se realizo sobre el checkpoint BF16 de Huihui y se cuantizo una sola vez directamente a FITQ 1.0. Se entrenaron 2.492 ejemplos (103.088 tokens supervisados, 78.086 de ellos en japones) durante tres epocas, actualizando solo nueve tensores: el experto compartido de la capa 39, su compuerta e inyeccion residual, el mezclador de hiperconexion final y 27.598 filas de lm_head. La funcion de perdida combino entropia cruzada con divergencia KL hacia el modelo de referencia.

Los datos de entrenamiento provienen de CohereForAI/aya_dataset, OpenAssistant/oasst1, SkelterLabsInc/JaQuAD y kunishou/databricks-dolly-15k-ja. La implementacion es independiente de la de Aikimi (que ajusto cada variante GGUF por separado): usa sus propios splits de datos, ejemplos originales, vocabulario y ajustes de optimizacion, y no reutiliza pesos GGUF ni FITQ previos. La evaluacion de fidelidad de cuantizacion empleo el corpus japones v4 de FITQ (11 conversaciones HelpSteer3 y 11 documentos de prosa FineWeb2), con activaciones A8, batch de 4 y limite de 4.096 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno en japones e ingles.
- Razonamiento y respuesta a instrucciones (el modo de razonamiento se desactivo en las evaluaciones de chat).
- Modelo abliterado: se han eliminado los mecanismos de rechazo del modelo base, lo que amplia el rango de respuestas generadas.
- Prediccion multi-token (MTP) para generacion mas rapida.
- Capacidad de continuacion de texto y extraccion de respuestas sobre documentos (evaluado con JaQuAD y JSQuAD).
- Supresion de caracteres chinos simplificados en contexto japones (probabilidad media del 0,0000392 % frente al 0,6171138 % del BF16 original).
- No se declara soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional en japones: el ajuste fino sobre Aya, OpenAssistant y Dolly-ja permite mantener dialogos multi-turno con registro natural en japones, con una perplejidad de 11,19 en el split de evaluacion japones.
- Generacion de texto en produccion con VRAM limitada: los 15,106 GiB de pesos en GPU permiten desplegar un MoE de 35B en una sola GPU de 24 GB, algo inviable con el BF16 original.
- Procesamiento de documentos japoneses: la baja tasa de caracteres chinos simplificados filtrados (0,0000392 %) lo hace adecuado para tareas de redaccion y correccion en japones donde la mezcla de grafias es un problema.
- Extraccion de respuestas sobre articulos (QA extractivo): evaluado con JaQuAD y JSQuAD, con perplejidad de 11,89 en JSQuAD, util para pipelines de pregunta-respuesta sobre corpus japoneses.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar la fidelidad de FITQ 1.0 a 3,5 bpw, con metricas publicadas de KL medio (0,03988 nats/token) y concordancia top-1 (91,96 %).
- Experimentacion con modelos sin rechazo: para estudios de seguridad, alineacion y comportamiento de modelos abliterados en japones.
- Despliegue en entornos con CPU y GPU combinadas: el diseno separa 9,835 GiB de Engram en host y 15,106 GiB en GPU, lo que permite repartir la carga entre ambos.

## Benchmarks y rendimiento

Evaluaciones comparativas del autor (mismas prompts y objetivos en todas las columnas):

| Evaluacion | Huihui BF16 | Japones BF16 | FITQ con t4 |
|---|---:|---:|---:|
| Japones, 84 ejemplos · PPL (menor es mejor) | 19,3364 | 11,1537 | 11,1897 |
| JSQuAD, 128 articulos · PPL (menor es mejor) | 14,2427 | 11,9977 | 11,8924 |
| Ingles, 20 ejemplos · PPL (menor es mejor) | 5,5440 | 4,8318 | 4,8577 |
| JCommonsenseQA · aciertos sobre 1.119 (mayor es mejor) | 1.022 | 1.037 | 1.028 |
| Probabilidad de token en caracter simplificado, japones 84 · % (menor es mejor) | 0,6171138 | 0,0000410 | 0,0000392 |

Fidelidad de cuantizacion sobre texto japones reservado (referencia: checkpoint BF16 japones):

| Subconjunto | Tokens | PPL BF16 | PPL FITQ | Cambio PPL | Concordancia top-1 | KL medio (nats/token) |
|---|---:|---:|---:|---:|---:|---:|
| Chat | 19.225 | 2,16735 | 2,16088 | -0,299 % | 95,10 % | 0,02248 |
| Prosa | 15.961 | 16,16467 | 16,13795 | -0,165 % | 88,17 % | 0,06083 |
| Global | 35.186 | 5,39229 | 5,37944 | -0,238 % | 91,96 % | 0,03988 |

La opcion top-1 del BF16 aparecio en el top-5 de FITQ el 99,74 % de las veces. El evaluador estandar, que usa Engram BF16 en ambas pasadas, reporto una PPL FITQ de 5,39036.

## Requisitos de hardware

- VRAM estimada: 15,106 GiB de pesos de texto en GPU, mas la cache KV y buffers de ejecucion (no cuantificados en la cifra). El Engram (9,835 GiB) se aloja en host.
- GPU recomendadas: no se especifican modelos concretos; por el tamano de pesos en GPU, encaja en tarjetas de 24 GB (RTX 4090, A10G, L4 de 24 GB) y en A100/H100 para mayor margen de cache y throughput.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas de VRAM, siempre que el Engram se mantenga en host.
- Opciones de despliegue: se requiere un runtime que soporte FITQ 1.0, Qwen4 MoE y busquedas Engram t4 en host; la implementacion de referencia es FITQ (github.com/Morrowmake/fitq). No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponibles. Las evaluaciones se realizaron con la implementacion de referencia FITQ a TP=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FITQ 3.5bpw) | 35B totales, 3B activos | no disponible | FITQ 1.0, 25,359 GiB | Apache 2.0 | Hugging Face |
| Huihui Qwen4-35B-A3B Abliterated JP FITQ 4.0bpw | 35B totales, 3B activos | no disponible | FITQ 1.0, 36,864 GiB (INT8 Engram) | Apache 2.0 | Hugging Face |
| Aikimi Huihui Qwen4-35B-A3B Abliterated JP GGUF (UD-IQ4_XS) | 35B totales, 3B activos | no disponible | GGUF, 29,836 GiB (dos ficheros) | Apache 2.0 | Hugging Face |
| Huihui Qwen4-35B-A3B Abliterated (BF16 base) | 35B totales, 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

El modelo es un 31,2 % mas pequeno que la release FITQ 4.0bpw y un 15,0 % mas pequeno que los dos ficheros UD-IQ4_XS de Aikimi combinados, aunque estas comparaciones de almacenamiento corresponden a ajustes finos distintos.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de rechazos puede producir respuestas no filtradas; requiere moderacion adicional en produccion.
- Solo texto: no soporta vision, audio ni otras modalidades.
- Idiomas limitados a japones e ingles; el rendimiento en otros idiomas no esta evaluado.
- La supresion de caracteres chinos simplificados puede afectar tambien a texto chino y a citas, segun advierte el autor.
- Requiere un runtime especifico (FITQ 1.0 con soporte de Qwen4 MoE y Engram t4 en host); no es directamente compatible con stacks habituales como llama.cpp o vLLM.
- El directorio debe mantenerse unido: la verificacion comprueba tokenizer, plantilla de chat, configuracion, licencia y estadisticas contra hashes en model.fitq.
- Las metricas publicadas son de perplejidad y concordancia de prediccion, no de calidad de escritura.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas al respecto.
- Sin descargas ni likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw
- README en japones: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/README_ja.md
- Ficheros del modelo: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/tree/main
- Evaluacion con Engram: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw/blob/main/eval-ja.json
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Release FITQ 4.0bpw: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw
- Model card de Aikimi (GGUF): https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF
- Write-up de Aikimi: https://note.com/aikimi/n/n41d67a9760a5
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Corpus de evaluacion FITQ v4: https://github.com/Morrowmake/fitq/blob/794c838a678cc720d5cd69ebc80cf7ae52c1b2d7/fitq/text/default_eval.jsonl.gz
