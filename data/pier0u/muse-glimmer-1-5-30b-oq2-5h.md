# pier0u/Muse-Glimmer-1.5-30B-oQ2.5h

## Resumen
Muse-Glimmer-1.5-30B-oQ2.5h es una cuantizacion comunitaria, no oficial, del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario pier0u en Hugging Face. Se trata de un empaquetado en formato MLX con cuantizacion trellis de tipo oQh en nivel 2.5 (etiquetado como oQ2.5h), generado con el cuantizador oQh de oMLX a partir de los pesos BF16 originales. El artefacto ocupa 14,28 GiB en disco, se reparte en 4 shards con 2.688 tensores y contiene 416 modulos trellis sobre un backbone de 52 capas con atencion densa con compuerta.

La relevancia de este paquete radica en su posicionamiento como la variante orientada a velocidad dentro de la familia de cuantizaciones del mismo modelo base. Frente a su hermano oQ4h bf16, decodifica a 25,1 tok/s a 16k de contexto en un M2 Max de 96 GiB, aproximadamente un 47 % mas rapido, a costa de una calidad situada en la clase QAD-INT4 en KL y no en la clase oQ4h. Incluye la torre de vision sin cuantizar en bfloat16, a diferencia de otros paquetes de la familia cuyo modulo de vision presenta defectos de generacion.

El modelo base subyacente es un VLM (vision-language model) de Meta con licencia Apache-2.0, orientado a tareas de image-text-to-text. Este repositorio admite unicamente oMLX sobre Apple Silicon, ya que los kernels trellis de oQh son exclusivos de Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer de atencion densa con compuerta (gated attention), 52 capas, con torre de vision multimodal |
| Parametros totales | 30B segun el nombre del modelo base; el recuento del repositorio no esta verificado y no se infiere tamano a partir de el |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; se reportan mediciones de prefill a 8k, 32k y 96k, lo que indica soporte al menos hasta 96k |
| Tipos de cuantizacion | Trellis v2 oQh nivel 2.5 (oQ2.5h), precision mixta, tamano de grupo 64, rotaciones Hadamard, calibracion imatrix; 3,17 bpw medidos sobre los 416 lineales trellis (objetivo medio ~3,1 bpw, tope duro 3,3) |
| Idiomas soportados | no disponible en la ficha; el set de calibracion se denomina `oqe_code_multilingual` |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors sobre libreria MLX; 4 shards, 2.688 tensores, codigos trellis en uint32 y escalas en float32; torre de vision, adaptador y proyeccion en bfloat16 |

## Arquitectura y entrenamiento
El modelo base es un VLM con backbone de atencion densa con compuerta (gated attention) compuesto por 52 capas. Cada capa tiene ocho lineales cuantizados en el paquete: `self_attn.{q,k,v}_proj`, la compuerta de atencion `self_attn.gate_proj`, `self_attn.o_proj`, `mlp.down_proj` y `mlp.{gate,up}_proj`. El paquete aplica roles de productor oQh por capa: las proyecciones q, k, v y la compuerta de atencion leen la entrada preatencion (rol `"in"`, con un vector de signo compartido); `o_proj` y `down_proj` son de rol `"own"`; y `gate_proj` y `up_proj` del MLP leen el residual postatencion (rol `"post"`).

La cuantizacion se genero con `quantize_oq_streaming(hadamard=True, oq_level=2.5, dtype="bfloat16", stream_calibration=True)` sobre la revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` del repositorio fuente BF16 (12 shards, 59,58 GB). La calibracion empleo el conjunto imatrix incluido en oMLX (`oqe_code_multilingual`), con 128 muestras de 512 tokens, adaptativa y con semilla fija. El plan de nivel 2.5 selecciona por capa la tasa mas alta de la escalera trellis que permite su presupuesto; la distribucion final de codigos es t3 ×362, t3.5 ×13 y t4 ×41. El inventario de tensores incluye 1.664 tensores trellis, `lm_head` y `embed_tokens` empaquetados con escalas y sesgos en bfloat16, 809 tensores de torre de vision, adaptador y proyeccion en bfloat16, y 209 tensores de normas y pasos directos en bfloat16. No se incluyen tensores MTP; la ruta de decodificacion especulativa corresponde al drafter DFlash-2 independiente de Meta (`-assistant`).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto y comprension de imagenes en tareas image-text-to-text (pipeline `image-text-to-text`).
- Razonamiento multimodal, dado el formato de entrada imagen-texto del modelo base; el paquete incluye torre de vision operativa en bfloat16.
- Conversacion multi-turno (etiqueta `conversational`).
- Razonamiento con niveles de esfuerzo configurables: el autor reporta mediciones a esfuerzo bajo y alto en el modo de razonamiento.
- Soporte de decodificacion especulativa mediante el drafter DFlash-2 de Meta, aunque las pruebas del autor muestran que ambos drafters pierden rendimiento con este paquete.
- Capacidades multilingues: no documentadas de forma explicita en la ficha; el conjunto de calibracion sugiere cobertura de codigo y varios idiomas, pero no se confirma.
- Tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de imagenes en local sobre Apple Silicon: el paquete integra la torre de vision sin cuantizar en bfloat16, por lo que permite describir, clasificar o extraer informacion de imagenes sin recurrir a servicios en la nube, siempre que el equipo disponga de GPU Apple con memoria suficiente.
- Prototipado rapido de aplicaciones VLM en Mac: la decodificacion de 25,1 tok/s a 16k de contexto y un prefill comparable al hermano bf16 (156,5 tok/s a 8k) lo hacen adecuado para ciclos de desarrollo interactivos donde la latencia de respuesta importa mas que la fidelidad de la cuantizacion.
- Procesamiento de documentos largos con contexto de 96k: el modelo mantiene un prefill de 133,6 tok/s a 96k, lo que permite resumir, extraer entidades o responder preguntas sobre documentos extensos acompanados de imagenes en una sola pasada.
- Atencion al cliente automatizada en despliegue local: el formato conversacional y la ventana larga permiten mantener dialogos multi-turno con historial extenso sin salir del dispositivo, algo relevante en escenarios con requisitos de privacidad de datos.
- Asistentes de codigo y tareas tecnicas multilingues: la calibracion se realizo sobre un conjunto que incluye codigo y multilingue, y el modelo conserva una top-1 del 93,4 % en la evaluacion de retencion, suficiente para autocompletado o explicacion de codigo en herramientas de escritorio.
- Evaluacion comparativa de esquemas de cuantizacion: la ficha documenta KL (0,0271), top-1 (93,4 %) y bpw (3,17) frente a otros paquetes de la familia, lo que lo convierte en un artefacto util para investigar el compromiso velocidad-calidad en cuantizacion trellis sobre hardware Apple.
- Generacion de descripciones alternativas y accesibilidad: con vision operativa y baja latencia de decodificacion, puede integrarse en herramientas de escritorio que etiqueten imagenes en lotes pequenos.

## Benchmarks y rendimiento

| Metrica | oQ2.5h (este paquete) | oQ4h bf16 | QAD-INT4 | oQ4h fp16 |
|---|---|---|---|---|
| Decodificacion @16k (tok/s) | 25,1 | 17,1 (mismo build) | 20,9 | no disponible |
| Decodificacion @16k, esfuerzo alto (tok/s) | 24,9 | 25,3 (valor atipico del 2026-12-30) | no disponible | no disponible |
| Prefill 8k (tok/s) | 156,5 | 158,5 | no disponible | no disponible |
| Prefill 32k (tok/s) | 155,4 | 158,7 | no disponible | no disponible |
| Prefill 96k (tok/s) | 133,6 | 139,2 | no disponible | 149,0 |
| KL en held-out | 0,0271 | 0,0074 | 0,0278 | no disponible |
| Top-1 | 93,4 % | 97,0 % | 94,6 % | no disponible |
| bpw medidos (416 lineales) | 3,17 | ~4,67 | no disponible | no disponible |
| Vision operativa | Si | Si | No (defectuosa, U+FFFD) | no disponible |

Todas las mediciones proceden de una unica ejecucion en un Apple M2 Max de 96 GiB realizada por el autor del paquete. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM/unificada: el paquete ocupa 14,28 GiB en disco; en Apple Silicon la memoria unificada debe cubrir los pesos mas el contexto, por lo que un Mac con 32 GiB puede ejecutar el modelo con contexto moderado y uno de 64 o 96 GiB trabaja con comodidad hasta 96k.
- GPU compatibles: exclusivamente Apple Silicon con Metal. Los kernels trellis de oQh son Metal-only y el autor indica que no hay otro runtime soportado ni verificado.
- GPU consumer: si cabe en Mac con chip de la familia M, segun la memoria unificada disponible; no es ejecutable en GPU NVIDIA o AMD con los runtimes habituales.
- Opciones de despliegue: oMLX en version `v0.8.10.dev2` o posterior, que es el primer tag que incorpora el cambio #6999. No estan soportados llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: decodificacion de 25,1 tok/s a 16k y prefill de 156,5 / 155,4 / 133,6 tok/s a 8k / 32k / 96k, medidos por el autor en un M2 Max de 96 GiB.
- Decodificacion especulativa: los dos drafters DFlash-2 probados pierden rendimiento con este paquete, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Runtime / disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ2.5h (este) | 30B (no verificado) | al menos 96k | KL 0,0271; top-1 93,4 %; 25,1 tok/s @16k | Apache-2.0 | oMLX, Apple Silicon |
| Muse-Glimmer-1.5-30B-oQ4h (puerto del autor) | 30B | al menos 96k | KL 0,0074; top-1 97,0 %; 17,1 tok/s @16k (mismo build) | Apache-2.0 | oMLX, Apple Silicon |
| Muse-Glimmer-1.5-30B-oQ4h-fp16 (puerto del autor) | 30B | al menos 96k | Prefill 149,0 tok/s @96k; KL no disponible | Apache-2.0 | oMLX, Apple Silicon |
| QAD-INT4 (otro artefacto de la familia) | 30B | no disponible | KL 0,0278; top-1 94,6 %; 20,9 tok/s; vision defectuosa | no disponible | no disponible |
| Muse-Glimmer-1.5-30B BF16 (original de Meta) | 30B | no disponible | referencia de calidad; 59,58 GB en 12 shards | Apache-2.0 | MLX y otros runtimes segun el repositorio fuente |

## Limitaciones y advertencias
- Es una cuantizacion comunitaria, no un lanzamiento oficial de Meta; el autor lo indica explicitamente.
- La calidad es de clase QAD-INT4 en KL (0,0271) y queda por debajo del oQ4h bf16 (0,0074) y de la referencia bf16 original; ademas, la top-1 esta 1,2 puntos porcentuales por debajo de QAD-INT4.
- Los codigos trellis no son bit-identicos entre builds: la codificacion se ejecuto sobre una base de oMLX distinta y la busqueda GPU no es reproducible bit a bit.
- Exclusivo de Apple Silicon: los kernels oQh trellis son Metal-only y no hay otro runtime verificado. No es desplegable en GPU NVIDIA, AMD ni en infraestructura Linux convencional.
- Requiere oMLX `v0.8.10.dev2` o posterior; versiones anteriores no cargan el paquete.
- El paquete mide 3,17 bpw sobre los 416 lineales trellis, ligeramente por encima del objetivo medio de 3,1 bpw del plan, aunque dentro del tope duro de 3,3.
- La decodificacion especulativa con los drafters DFlash-2 no aporta beneficio segun las pruebas del autor.
- Los benchmarks reportados proceden de una unica ejecucion y un unico equipo; no hay replicas independientes.
- Idiomas soportados no documentados; riesgo de alucinacion no evaluado en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y los 30B del nombre no deben usarse para inferir tamano de pesos o VRAM.
- Licencia Apache-2.0 heredada del repositorio fuente, verificada en la revision indicada por el autor; para uso comercial conviene revalidar la licencia y los terminos del modelo base en su repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ2.5h
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hermano oQ4h: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h
- Hermano oQ4h fp16: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h-fp16
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (archivo LICENSE, revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`)
- oMLX, version minima `v0.8.10.dev2` (PR #6999): no disponible como URL en la informacion proporcionada
