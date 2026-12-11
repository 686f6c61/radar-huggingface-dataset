# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantizacion extrema del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs. Se trata de un empaquetado de precision mixta en formato propio (STQ, "Sushi Tensor Quantization") que reduce los pesos del modelo base a una media de 2,25 bits por peso, con el objetivo de hacer viable la inferencia de un modelo MoE de gran tamano en equipos Apple Silicon con memoria unificada de 16-24 GB. El paquete completo ocupa 50,25 GiB en disco, pero solo 12,106 GiB corresponden a pesos residentes en GPU y 9,215 GB a shards de expertos enrutados que se cargan bajo demanda.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura Qwen4, que combina atencion densa, capas DeltaNet y expertos compartidos, ademas de una torre de vision y un borrador MTP (multi-token prediction) para decodificacion especulativa. El nombre comercial indica 35B de parametros totales y 3B activos por token, aunque el recuento real de safetensors es de 27.413.622.163 parametros. La cuantizacion preserva la columna vertebral del lenguaje, la torre de vision, el borrador MTP y una tabla n-gram por capa en BF16 sin perdida.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion agresiva (Full-Hessian LDLQ por experto, refit ponderado por Hessiano y alineacion KL de extremo a extremo) que permite ejecutar modelos MoE multimodales en hardware de consumo; por otro, sirve como referencia de las perdidas de calidad que implica bajar de 4 a 2,25 bits por peso, con divergencia KL media de 0,1307 frente a 0,0443 en la variante de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion densa, DeltaNet, expertos compartidos, torre de vision y borrador MTP |
| Parametros totales | 27.413.622.163 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 2,25 bpw: PAIR1 mixto K=1,5 a 3,5 en expertos enrutados, SPEC1 K=6,0 en atencion densa/DeltaNet/expertos compartidos/PLE, 8-bit group_size=64 affine en embeddings, LM head, router y proyecciones pequenas, BF16/FP32 en normas, conv1d y torre de vision, BF16 sin perdida en tabla n-gram |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-trunk, trunk-stq, layer-0..39, mtp-0, ngram-00000..00010) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, descrita por el autor como disenada para inferencia eficiente y con capacidad multimodal (pipeline image-text-to-text). Combina capas de atencion densa con capas DeltaNet, expertos compartidos y expertos enrutados mediante un router, lo que configura un MoE de alta esparsidad. Incluye ademas una torre de vision para entrada de imagenes y un borrador MTP que habilita decodificacion especulativa multi-token. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce en la informacion disponible.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. Los expertos enrutados se cuantizan con Full-Hessian LDLQ exacto por experto (ventana 16, variante pair1-w16-v1) y una asignacion global asimetrica de presupuesto de bits mediante MCKP sobre 5-6 grupos, con anchos K entre 1,5 y 3,5. Las capas densas, DeltaNet, expertos compartidos y proyecciones PLE usan SPEC1 con K=6,0. Embeddings, LM head, router y proyecciones pequenas se mantienen en 8 bits con group_size=64 y Block-OBS con Hessiano completo. El borrador MTP usa PAIR1 K=4,0 con 64 expertos. Tras la cuantizacion se aplica un refit ponderado por Hessiano (svh) y una alineacion de escala KL de extremo a extremo contra las log-probabilidades BF16 exactas de PyTorch sobre WikiText-2, chat reservado y fragmentos reservados de coreano y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline image-text-to-text y la evaluacion en chat reservado.
- Procesamiento de imagenes y texto combinados (torre de vision incluida en el paquete).
- Razonamiento y generacion de codigo: la evaluacion incluye fragmentos reservados de codigo.
- Soporte multilingue, con evaluacion explicita en coreano ademas del ingles.
- Decodificacion especulativa mediante el borrador MTP incluido (mtp-0.safetensors).
- Tabla n-gram por capa en BF16 que puede aprovecharse para acelerar la generacion.
- Capacidad de ejecucion en Apple Silicon mediante el runtime sushi.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el paquete esta pensado para equipos Apple Silicon de 16-24 GB, con 12,1 GiB de pesos residentes en GPU y el resto transmitido desde disco, lo que permite ejecutar un MoE multimodal en un portatil de gama alta.
- Prototipado de asistentes multimodales sin GPU dedicada: la torre de vision incluida permite experimentar con entrada de imagen y texto en un unico equipo, usando `sushi serve` como servidor local.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar las variantes de 4, 3 y 2,25 bpw del mismo modelo base con las metricas KL y top-1 publicadas para estudiar el compromiso entre tamano y fidelidad.
- Generacion de codigo en entornos con recursos restringidos: la evaluacion incluye fragmentos de codigo reservados y el modelo conserva el 80,66% de acuerdo top-1 en ese dominio, suficiente para tareas de autocompletado o generacion asistida no criticas.
- Procesamiento de texto multilingue (ingles y coreano): util para pipelines de traduccion o resumen en esos idiomas en hardware de consumo, con la advertencia de la perdida de calidad respecto a BF16.
- Docencia y demostraciones de arquitecturas MoE: el paquete incluye todos los modulos (lenguaje, vision, MTP, n-gram) sin omisiones, lo que permite inspeccionar el comportamiento de un MoE real en un equipo personal.
- Despliegue de chat conversacional de baja latencia en local: el borrador MTP y la tabla n-gram estan disenados para acelerar la decodificacion, adecuado para asistentes personales offline.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a las log-probabilidades BF16 exactas, no benchmarks de tareas estandar como MMLU o HumanEval.

| Variante | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Reservado KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| Xylolabs 2,25bpw (este modelo) | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

El prompt estandar-4 arroja una KL de 0,099739 y un 85,87% de acuerdo top-1 para esta variante de 2,25 bpw. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,106 GiB de pesos residentes en GPU, mas 9,215 GB de shards de expertos enrutados transmitidos bajo demanda y 40,6 GiB de tabla n-gram transmitida desde disco.
- Hardware objetivo: Apple Silicon con memoria unificada de 16-24 GB.
- No esta pensado para GPUs NVIDIA discretas: el runtime requerido es sushi, especifico de macOS sobre Apple Silicon.
- Almacenamiento: 50,25 GiB para el repositorio completo.
- Despliegue: `huggingface-cli download` seguido de `sushi serve ./Qwen4-35B-A3B-Sushi-STQ-2.25bpw`; requiere sushi (beamivalice/sushi) con soporte Qwen4 STQ PAIR1/SPEC1, probado con sushi 1.9.2.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato STQ; esos runtimes sirven para el modelo base en BF16 o cuantizaciones estandar.
- Latencia y throughput: no disponibles; la transmision desde disco de la tabla n-gram y los shards de expertos condiciona el rendimiento segun el almacenamiento del equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 27,4B reales (35B nominales, ~3B activos) | no disponible | STQ 2,25 bpw, solo Apple Silicon | Apache 2.0 | Hugging Face, 115 descargas |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | mismo base | no disponible | STQ 3 bpw | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-4bpw | mismo base | no disponible | STQ 4 bpw | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | mismo base | no disponible | BF16 safetensors, compatible con Transformers, vLLM, SGLang, TokenSpeed | Apache 2.0 | Hugging Face y Qwen Cloud |

La comparativa mas directa es con las otras variantes del mismo cuantizador: a menor numero de bits, menor huella de memoria pero mayor divergencia KL (0,1307 frente a 0,0443 de la variante de 4 bpw). Frente al modelo base, esta version sacrifica fidelidad a cambio de ejecutarse en hardware mucho mas modesto. No se dispone de datos de benchmarks de tareas para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- Perdida de calidad medible: el acuerdo top-1 cae al 80,66% en el conjunto reservado y al 83,91% en WikiText-2, frente a mas del 88% en la variante de 4 bpw; no es adecuado para tareas que exijan alta fidelidad.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva a 2,25 bits por peso; conviene validar las salidas en produccion.
- Dependencia de un runtime no estandar (sushi) y de macOS sobre Apple Silicon; no hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- El rendimiento depende del almacenamiento: 40,6 GiB de tabla n-gram y 9,2 GB de shards se transmiten desde disco, lo que puede introducir latencia si el SSD es lento.
- Idiomas no declarados en los metadatos; la evaluacion solo cubre ingles, coreano y codigo, por lo que el comportamiento en castellano no esta verificado.
- Longitud de contexto no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad tras la cuantizacion; el modelo base tambien es Apache 2.0.
- Repositorio con 0 likes y 115 descargas: ecosistema pequeno, poca validacion independiente y posible falta de soporte a largo plazo.
- El recuento real de parametros (27,4B) difiere del nominal (35B), lo que puede afectar a estimaciones de memoria y coste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4 bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Variante 3 bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
