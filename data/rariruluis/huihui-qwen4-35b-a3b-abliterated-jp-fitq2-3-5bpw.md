# rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw

## Resumen

Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw es una cuantizacion en formato FITQ 2.0 a 3,5 bits por peso (bpw) de un ajuste fino en japones del checkpoint abliterated de Huihui sobre Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal con un total de 26.205.347.975 parametros segun los metadatos del Hub y 3B de parametros activos por token, segun la nomenclatura A3B del nombre. Lo publica el usuario rariruluis y esta pensado para conversacion y generacion de texto e imagen-texto en japones e ingles.

El modelo parte de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, al que se aplico un ajuste fino para japones sobre datos reconstruidos (aya_dataset, oasst1, JaQuAD y databricks-dolly-15k-ja) y se cuantizo directamente al formato FITQ 2.0. Frente a su predecesor FITQ 1.0, agrupa los pesos en un manifiesto fitq_manifest.json con 18 shards safetensors, almacena la tabla Engram del host en BF16 exacto (38,148 GiB) en lugar de 4 bits, incluye el codificador de vision en BF16 (0,893 GB) y anade paralelismo tensorial nativo con TP=1, 2 y 4.

Es relevante ahora por dos motivos: por un lado, demuestra el estado del arte en cuantizacion extremadamente agresiva con formatos alternativos a GGUF; por otro, advierte de una brecha practica importante, ya que el autor indica que no lo ha ejecutado en un runtime de inferencia real, solo lo ha medido con la implementacion de referencia de FITQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer de mezcla de expertos, tag qwen4_moe) multimodal texto-imagen |
| Parametros totales | 26.205.347.975 (metadatos del Hub) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre; no disponible como cifra oficial separada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw; tabla Engram en BF16 exacto; cabezal de salida en plain8; MTP en fq6; codificador de vision en BF16 exacto |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | fitq_manifest.json + 18 shards safetensors (58,629 GB en disco; pesos de texto en GPU: 14,986 GiB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de la familia Qwen4 con 26,2B de parametros totales y 3B activos por token, con capacidad de vision integrada (pipeline image-text-to-text) y un componente Engram almacenado en el host en precision BF16 exacta (38,148 GiB), lo que explica que el repo pese 58,6 GB aunque los pesos de texto en GPU ocupen solo 14,986 GiB. El checkpoint base huihui-ai/Huihui-Qwen4-35B-A3B-abliterated deriva de Qwen4-35B-A3B y ha sido "abliterated", tecnica que elimina direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo a peticiones sensibles.

Sobre ese checkpoint, el autor aplico un ajuste fino para japones sobre datos reconstruidos a partir de CohereForAI/aya_dataset, OpenAssistant/oasst1, SkelterLabsInc/JaQuAD y kunishou/databricks-dolly-15k-ja, y cuantizo el resultado en un solo paso directamente a FITQ 2.0 a 3,5 bpw. El ajuste incluyo una penalizacion sobre caracteres simplificados chinos, que en la evaluacion BF16 reduce su probabilidad en textos japoneses de 0,5159% a 0,0000587%. El autor no indica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si utilizo RLHF, DPO u otra tecnica de alineamiento posterior.

## Capacidades

- Generacion de texto y conversacion multi-turno en japones e ingles.
- Razonamiento y respuesta a preguntas en japones, medido con JCommonsenseQA y JSQuAD.
- Comprension de imagenes (pipeline image-text-to-text) mediante codificador de vision BF16 incluido en el repo.
- Redaccion en japones con penalizacion de caracteres simplificados chinos.
- Capacidad de prediccion de token con cabezal de salida quantizado a 8 bits (plain8) y MTP en fq6.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Capacidades de agente y multi-step reasoning: no disponible como funcion dedicada.
- Modo thinking: no disponible.
- Audio: no disponible.

## Casos de uso

- Completado y continuacion de texto en japones: el modelo se puede usar para generar parrafos de prosa o chat en japones; en la evaluacion BF16 la perplejidad en japones pasa de 16,2739 a 9,8954 tras el ajuste fino, lo que indica una mejora sustancial de la fluidez.
- Resumen y respuesta a preguntas sobre textos japoneses (QA de noticias o documentos): JSQuAD se uso en la evaluacion y la perplejidad baja de 12,5869 a 10,4648, por lo que el modelo es util para pipelines de extraccion de informacion en japones.
- Asistente conversacional bilingue ja/en con baja huella en GPU: los pesos de texto ocupan 14,986 GiB, por lo que cabe en una GPU de 24 GB con margen para el codificador de vision y KV cache, a coste de requerir un runtime que lea FITQ 2.0.
- Evaluacion comparativa de formatos de cuantizacion: el repo incluye el manifiesto, 18 shards y el informe verification.txt, lo que permite reproducir las metricas de fidelidad de FITQ frente a BF16 (PPL +0,13% en el conjunto incluido, 94,56% de acuerdo top-1).
- Despliegue en nodos con paralelismo tensorial: el formato soporta TP=1, 2 y 4 nativos, por lo que encaja en inferencia distribuida sobre dos o cuatro GPU A100/H100 con un runtime compatible con Qwen4 MoE en FITQ 2.0.
- Prototipos de investigacion sobre modelos "abliterated": sirve para estudiar el efecto de la eliminacion de rechazos en conteos de seguridad y red teaming, siempre que el investigador asuma los riesgos de licencia y sesgo descritos abajo.

## Benchmarks y rendimiento

Metricas proporcionadas por el autor (modelo BF16, mismo prompt y target para ambas columnas):

| Evaluacion | Huihui BF16 | Japones BF16 |
|---|---:|---:|
| Japones, 84 ejemplos · PPL (menor mejor) | 16,2739 | 9,8954 |
| JSQuAD, 128 articulos · PPL (menor mejor) | 12,5869 | 10,4648 |
| Ingles, 20 ejemplos · PPL (menor mejor) | 6,8840 | 5,8693 |
| JCommonsenseQA · aciertos de 1.119 (mayor mejor) | 1.007 | 1.024 |
| Tokens con caracter simplificado chino, japones 84 · % (menor mejor) | 0,5159 | 0,0000587 |

Fidelidad de la cuantizacion FITQ 2.0 frente al BF16 ajustado (A8, batch 1):

| Conjunto | Documentos | Tokens | BF16 PPL | FITQ PPL | Cambio PPL | Acuerdo top-1 | KL media (nats/token) |
|---|---:|---:|---:|---:|---:|---:|---:|
| FITQ held-out, 8 dominios | 84 | 94.347 | 2,398 | 2,401 | +0,13% | 94,56% | 0,03027 |
| Japones | 22 | 35.186 | 5,417 | 5,423 | +0,10% | 92,33% | 0,03909 |
| – chat | 11 | 19.225 | 2,188 | 2,188 | +0,01% | 95,50% | 0,02111 |
| – prosa | 11 | 15.961 | 16,142 | 16,177 | +0,21% | 88,52% | 0,06075 |

No se han publicado resultados de benchmarks sobre los pesos cuantizados del tipo MMLU, HumanEval o GSM8K; las metricas anteriores se midieron sobre el BF16 o con la implementacion de referencia FITQ.

## Requisitos de hardware

- Pesos de texto en GPU: 14,986 GiB (frente a 15,106 GiB en FITQ 1.0); cabe en una GPU consumer de 24 GB como la RTX 4090 o 3090, dejando unos 9 GB para KV cache y activaciones.
- Tabla Engram: 38,148 GiB en BF16 exacto en host (RAM), no se carga en GPU. Es el principal salto de requisitos de memoria respecto a FITQ 1.0 (que usaba 9,835 GiB en 4 bits).
- Codificador de vision: 0,893 GB en BF16 incluido en el repo, cargable en la misma GPU.
- GPU recomendadas: RTX 4090 / L40S para un solo nodo; A100 80 GB o H100 80 GB para servido en produccion y soporte de TP=2 o TP=4.
- Opciones de despliegue: requiere un runtime que lea carpetas FITQ 2.0 para Qwen4 MoE; el autor no ha verificado compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con el build de TensorFold de la release 1.0 (dirigido a FITQ 1.0). La herramienta oficial es `hf download` + `fitq verify`.
- Latencia y throughput: no disponibles; el autor no ha ejecutado el checkpoint en un runtime de inferencia, solo la implementacion de referencia FITQ.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw (este) | 26,2B totales / 3B activos | no disponible | PPL ja 9,8954 BF16; fidelidad FITQ +0,13% | apache-2.0 | repo 58,6 GB, 0 descargas, 0 likes |
| Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw (FITQ 1.0) | 26,2B totales / 3B activos | no disponible | PPL ja comparables; 91,96% top-1 frente a su BF16 en el conjunto ja | apache-2.0 (heredada) | 27,229 GB en disco, formato `model.fitq` |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (base) | 26,2B totales / 3B activos | no disponible | PPL ja 16,2739 en la referencia del autor | apache-2.0 (heredada) | checkpoint BF16 base |
| rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw (checkpoint BF16 intermedio) | 26,2B totales / 3B activos | no disponible | PPL ja 9,8954 | apache-2.0 (heredada) | perdido, no se conservo |

No se dispone de comparacion cuantitativa con modelos japoneses de tamano similar (Swallow, ELYZA, Sarashina, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que el checkpoint no se ha probado en un runtime de inferencia; solo se ejecuto `fitq verify` y `fitq eval` con la implementacion de referencia FITQ. El uso en produccion sin un runtime FITQ 2.0 compatible para Qwen4 MoE no es posible.
- Las metricas de rendimiento se midieron sobre BF16; no se remidieron sobre los pesos cuantizados con tareas de evaluacion, solo fidelidad de prediccion (PPL, KL, acuerdo top-1).
- El autor no conservo el checkpoint BF16 que genero la release 1.0 y reconstruyo los datos, por lo que los numeros no son directamente comparables entre ambas releases.
- Generacion libre con tres prompts japoneses muestra ambos direcciones: la penalizacion elimina caracteres simplificados, pero en un prompt de 100-150 caracteres el modelo ajustado se detuvo a 62 caracteres sin la frase final solicitada; con tres prompts no se puede concluir nada firme.
- Persisten palabras chinas escritas con caracteres compartidos con el japones ("知道した" despues, "清嗓子した" y "声音" antes), porque la penalizacion solo ataca caracteres simplificados.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad; como en cualquier modelo cuantizado a 3,5 bpw, la fidelidad es relativa (88,52% de acuerdo top-1 en prosa).
- Sesgos: el proceso "abliterated" elimina direcciones de rechazo en las activaciones, lo que incrementa el riesgo de generar contenido sensible, sesgado o ilegal que un modelo alineado rechazaria. La licencia Apache 2.0 no exime de las obligaciones legales y eticas de uso.
- El modelo hereda la licencia apache-2.0 del base, pero el autor original de Qwen4 impone condiciones de uso adicionales que pueden estar ligadas al checkpoint base; no se ha verificado su cumplimiento.
- Contexto, soporte de function calling y modulo de agente no estan documentados, por lo que no conviene asumirlos.
- Requiere 38,148 GiB de RAM en host para la tabla Engram, un coste de memoria significativo en servidores modestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw
- README en japones: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/blob/main/README_ja.md
- Archivos del repo: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/tree/main
- Informe de verificacion: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/blob/main/verification.txt
- Release FITQ 1.0: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw
- Checkpoint base Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/ab982bc91941d8fb1404683ba9e8d3baef3ebe39
- Repositorio FITQ (commit 2.0): https://github.com/Morrowmake/fitq/tree/89054defccbbf3528b0dfc81fb4bc19e6ebd53eb
- Corpus de evaluacion FITQ v4: https://github.com/Morrowmake/fitq/blob/794c838a678cc720d5cd69ebc80cf7ae52c1b2d7/fitq/text/default_eval.jsonl.gz
- Registro de entrenamiento y seleccion: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/blob/main/training.json
- Generaciones antes del ajuste: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/blob/main/generation/gen-base.json
- Generaciones despues del ajuste: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/blob/main/generation/gen-tuned.json
