# void-mckenzie/Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt es un empaquetado de pesos cuantizados del modelo Qwen4-35B-A3B de Alibaba Qwen, preparado por el usuario void-mckenzie para el motor de inferencia local Basalt sobre GPUs NVIDIA Blackwell. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, según la nomenclatura A3B del nombre. Este repositorio no entrena ni modifica el modelo: reempaqueta el checkpoint EXL3 de 6.08 bits por peso de turboderp junto con las secciones densas, la torre de vision y la tabla PLE del pack oficial NVFP4 de jesdga.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de cuantizacion de muy bajo nivel (6 bits por peso en los expertos) que busca un equilibrio entre velocidad de inferencia y error de cuantizacion en hardware de consumo. Por otro, ilustra el ecosistema emergente de formatos propietarios de motores de inferencia (en este caso `.basalt`) que fragmentan la distribucion de modelos respecto a los formatos GGUF o safetensors habituales.

El pack ocupa 48,6 GiB en disco, incluye una tabla PLE (n-gram) en Q8_0 de 20,3 GiB y esta publicado bajo licencia Apache-2.0. El modelo solo es utilizable con el motor Basalt 0.7.2 o superior y no es compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con hyper-connections y torre de vision; empaquetado para motor Basalt |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 256.000 tokens segun el comando de ejemplo (`--max-context 256000`) |
| Tipos de cuantizacion | Expertos EXL3 a 6,08 bpw (tipo 172, trellis mul1 con `suh`/`svh` en fp16); tensores densos en Q6_K; embedding de tokens en Q8_0; hyper-connections en `hc8`; tabla PLE en Q8_0 |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la convencion de nombres de Qwen. La model card menciona componentes especificos: expertos en formato EXL3, expertos compartidos (shared experts), hyper-connections (una variante de conexiones residuales), torre de vision y una tabla PLE (n-gram embedding) de gran tamano. Tambien se cita un drafter de decodificacion especulativa denominado DFlash 2, que actua como mecanismo de aceleracion por defecto en el motor Basalt.

Este repositorio no contiene entrenamiento nuevo. El autor parte del checkpoint EXL3 6.08 bpw de turboderp (rama `6.08bpw_h6_ng8`, generada con ExLlamaV3 1.7.0, codebook mul1, autocalibrada) y del pack oficial NVFP4 de jesdga. Los expertos se copian byte a byte desde el checkpoint EXL3; los tensores densos, expertos compartidos, hyper-connections, cabeza y embeddings se descomprimen del formato EXL3 y se vuelven a guardar en Q6_K, Q8_0 y `hc8`. La tabla PLE se toma del pack base parcheado a Q8_0 (`convert.py --ple-q q8_0`). No se incluye drafter MTP: el pack base es `--one-copy` y sus hyper-connections solo existen como copia FP8 que no se traslada, por lo que el conversor omite esa capa.

La innovacion tecnica principal es el uso de decodificacion especulativa DFlash 2 y una tabla PLE de n-gramas de 20,3 GiB que actua como memoria de recuperacion de secuencias, ademas del esquema de cuantizacion mixta (6 bits en expertos, 6-8 bits en tensores densos) orientado a reducir el error de cuantizacion a costa de velocidad frente al pack NVFP4 oficial.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen4-35B-A3B.
- Capacidades de vision: el pack incluye la torre de vision del modelo base y el flag de vision activado en el comando de ejemplo.
- Soporte de contexto largo: hasta 256.000 tokens configurados en el ejemplo de ejecucion.
- Decodificacion especulativa mediante drafter DFlash 2, con tasas de aceptacion medidas del 63,4% en conversacion, 93,8% en salida estructurada y 61,8% en prosa.
- Protocolo de chat y tokenizer heredados del pack oficial NVFP4 de jesdga.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la model card.
- Modo thinking explicito: no mencionado en la model card.

## Casos de uso

- Inferencia local en GPU de consumo: el pack esta disenado para ejecutarse en tarjetas de 16 GB como la RTX 5060 Ti, con los expertos residiendo mayoritariamente en RAM del sistema y la tabla PLE transmitiendose desde disco o RAM. Adecuado para desarrolladores que quieren probar un MoE de 35B sin acceso a GPUs de centro de datos.
- Generacion de salida estructurada (JSON, XML): la tasa de aceptacion del 93,8% del drafter en modo estructurado indica un rendimiento especialmente bueno en este tipo de tareas, util para pipelines de extraccion de datos o generacion de APIs.
- Procesamiento de documentos largos con vision: la ventana de 256.000 tokens y la torre de vision permiten analizar contratos, informes o documentacion tecnica extensa en una sola pasada.
- Asistentes conversacionales multi-turno: el contexto largo y el rendimiento en conversacion (125 t/s de decodificacion) lo hacen viable para chat interactivo local.
- Investigacion en cuantizacion: el pack sirve como referencia reproducible para estudiar el equilibrio entre bpw, KLD y velocidad en un MoE de 35B, con cifras de KLD 0,0321 y top-1 92,5% publicadas.
- Evaluacion comparativa de motores de inferencia: util para comparar Basalt frente a ExLlamaV3 o llama.cpp en el mismo modelo base, dado que el checkpoint original de turboderp esta disponible por separado.
- Prototipado de agentes con contexto largo: aunque el soporte de tool calling no esta confirmado, el contexto de 256.000 tokens permite mantener historiales de agente extensos en local.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad y velocidad, aunque advierte que las cifras de KLD no son comparables entre si por usar referencias distintas.

| Metrica | Valor | Notas |
|---|---|---|
| KLD (wikitext, 100 chunks) | 0,0321 ± 0,0021 | Base de referencia: Unsloth Q8_0 GGUF |
| Top-1 agreement | ~92,5% | Ruta con tabla Q8_0 |
| Prompt processing (pp16384) | 4.490 t/s | RTX 5060 Ti 16 GB a 180 W |
| Decodificacion conversacion | 125 t/s (63,4% aceptacion) | Mismo equipo |
| Decodificacion estructurada | 286 t/s (93,8% aceptacion) | Mismo equipo |
| Decodificacion prosa | 121 t/s (61,8% aceptacion) | Mismo equipo |
| Memoria cargada | 25,5 GiB | READY en 16 s |

Comparacion con el pack NVFP4 oficial en el mismo equipo: 5.815 t/s en pp16384, 159 t/s en conversacion, 368 t/s en estructurado y 135 t/s en prosa. El autor indica que el pack EXL3 sacrifica aproximadamente un 20% de velocidad a cambio de reducir a la mitad el error de cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,5 GiB cargados en total, aunque en una GPU de 16 GB la mayor parte de los expertos reside en RAM del sistema. La tabla PLE de 20,3 GiB puede residir en disco (streaming) o en RAM con `--ple-io ram`.
- GPU recomendadas: el autor ha medido en una RTX 5060 Ti de 16 GB (arquitectura Blackwell). El motor Basalt esta orientado a NVIDIA Blackwell; no se documenta soporte para otras arquitecturas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con suficiente RAM del sistema, a costa de velocidad por el intercambio de expertos.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.2 o superior. No es compatible con llama.cpp, vLLM, TGI ni Ollama, al usar formato `.basalt`.
- Latencia y throughput: 4.490 t/s en prompt processing, 121-286 t/s en decodificacion segun el tipo de salida, con 16 s de tiempo de carga en el equipo de referencia.
- Comando de ejemplo: `basalt serve --model Qwen4-35B-A3B-EXL3-6.08.basalt --kv int8 --max-context 256000`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt (este) | 35B totales / 3B activos | Hasta 256.000 | EXL3 6,08 bpw + Q6_K/Q8_0 | Apache-2.0 | Solo motor Basalt |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | BF16 | Apache-2.0 | safetensors, transformers |
| turboderp/Qwen4-35B-A3B-exl3 | 35B totales / 3B activos | No disponible | EXL3 6,08 bpw | Apache-2.0 | ExLlamaV3 |
| jesdga/Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales / 3B activos | No disponible | NVFP4 | Apache-2.0 | Motor Basalt |

El pack EXL3 ofrece mejor fidelidad de cuantizacion que el NVFP4 oficial (KLD 0,0321 frente a 0,072, aunque las cifras no son estrictamente comparables por usar referencias distintas) a cambio de un 20% menos de velocidad. Frente al checkpoint EXL3 original de turboderp, este pack anade la tabla PLE Q8_0 y el empaquetado para Basalt. Frente al modelo original en BF16, reduce drasticamente el espacio en disco y permite ejecucion en hardware de consumo.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con el motor Basalt 0.7.2 o superior. No es utilizable con llama.cpp, vLLM, Ollama ni transformers.
- Requiere GPU NVIDIA Blackwell: el motor Basalt esta orientado a esta arquitectura; no se documenta soporte para GPUs AMD, Intel o generaciones anteriores de NVIDIA.
- Sin drafter MTP: el pack omite la capa MTP del modelo base, por lo que la decodificacion especulativa depende exclusivamente de DFlash 2.
- Tabla PLE de gran tamano: 20,3 GiB que deben transmitirse desde disco o cargarse en RAM, lo que exige recursos de almacenamiento y memoria considerables.
- Riesgo de alucinacion: no cuantificado en la model card; el KLD de 0,0321 indica cierta degradacion respecto a la referencia Q8_0.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no especificados en la model card, aunque se heredan los del modelo base.
- Uso comercial: permitido bajo Apache-2.0, pero la practica utilidad depende de la disponibilidad del motor Basalt y de su propia licencia, no detallada aqui.
- Cifras de KLD no comparables entre packs: el autor advierte explicitamente que las metricas de wikitext no son equiparables a las del suite de calidad del pack NVFP4.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/void-mckenzie/Qwen4-35B-A3B-EXL3-6.08-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint EXL3 de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Pack oficial NVFP4 de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de precision de Basalt para Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md#exl3-packs
