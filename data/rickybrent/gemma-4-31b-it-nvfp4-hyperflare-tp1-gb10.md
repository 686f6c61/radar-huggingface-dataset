# rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb10

## Resumen

Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb10 es un paquete de inferencia firmado para el modelo Gemma 4 31B IT en cuantizacion NVFP4, empaquetado por el usuario rickybrent sobre el checkpoint `nvidia/Gemma-4-31B-IT-NVFP4` (a su vez cuantizacion ModelOpt de `google/gemma-4-31B-it`). Incluye el runtime Hyperflare v0.7.5 y un borrador especulativo `google/gemma-4-31B-it-assistant`, todo configurado para ejecutarse en una unica NVIDIA DGX Spark (GB10, SM121, 128 GB de memoria unificada, arm64) con tensor-parallel TP1.

Su relevancia radica en que permite servir un modelo multimodal de 31B con 262.144 tokens de contexto y cache KV en BF16 sin cuantizar (964.096 tokens de pool KV) sobre hardware de escritorio de NVIDIA, algo poco habitual. El paquete alcanza 22,8 tok/s en decodificacion C1 con MTP y soporta 4 peticiones simultaneas de texto y 4 de imagen. No es un modelo nuevo: es un artefacto de despliegue y validacion reproducible de Gemma 4 31B IT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con atencion circular deslizante y capas globales paginadas; no se detalla el tipo exacto de atencion por capa |
| Parametros totales | 31B (segun el nombre del modelo; no se desglosa en la informacion) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | NVFP4 en capas MLP; atencion y torre de vision en BF16; cache KV en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (`license: other`, `license_name: apache-license-2.0`, enlace a `ai.google.dev/gemma/apache_2`) |
| Formato de pesos | safetensors (revision `gb10-tp1`, 33,9 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT, un transformer multimodal de 31.000 millones de parametros para tareas image-text-to-text. La cuantizacion NVFP4 de NVIDIA (ModelOpt) deja las capas MLP en FP4 mientras mantiene la atencion y la torre de vision en BF16, lo que reduce el peso en memoria sin degradar las partes sensibles. La cache KV usa BF16 sin cuantizar en dos tipos de capa: 50 capas circulares deslizantes y 10 capas globales paginadas.

El paquete Hyperflare v0.7.5 anade decodificacion especulativa con MTP (`--mtp-draft-tokens 5`, anchos 1/2/4/6) usando el borrador `google/gemma-4-31B-it-assistant`, y graficas alternativas sin MTP (`--include-no-mtp`) para cambiar en tiempo de ejecucion. La gestion de memoria unificada de GB10 reserva 4 GiB para el sistema operativo y asigna 76,75 GiB al pool de cache KV (7.532 paginas de 128 tokens). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Comprension de imagenes: la pipeline es `image-text-to-text` y soporta hasta 4 peticiones de imagen concurrentes.
- Contexto largo de hasta 262.144 tokens con cache KV BF16, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa con borrador MTP para reducir latencia en generacion autoregresiva.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo razonamiento con etiquetas think.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto y un pool KV de 964.096 tokens, permite procesar contratos, informes o expedientes largos sin trocear, manteniendo varias conversaciones abiertas a la vez.
- Atencion al cliente multimodal: admite hasta 4 conversaciones de imagen y 4 de texto en paralelo, con lo que un chatbot puede recibir capturas o fotos de producto y responder con contexto conversacional largo.
- Procesamiento de imagenes en lote en local: la torre de vision en BF16 y la concurrencia de 4 imagenes permiten clasificar o describir lotes de imagenes en un servidor de escritorio sin enviar datos a la nube.
- Despliegue de IA confidencial en escritorio: al ejecutarse integramente en una DGX Spark con memoria unificada, es apto para entornos con requisitos de privacidad donde no se puede usar API externa.
- Prototipado de asistentes con contexto largo: la combinacion de contexto de 262K y MTP permite experimentar con resumenes iterativos o agentes de lectura sobre corpus grandes a baja latencia.
- Investigacion sobre cuantizacion NVFP4: el paquete incluye graficas con y sin MTP y metadatos de revision, util para medir el impacto de FP4 en calidad y velocidad frente al checkpoint BF16 original.
- Servir un endpoint compatible con OpenAI en local: el comando `flare run` expone un servidor HTTP en el puerto 8000 con `--served-model-name`, facil de integrar en herramientas de desarrollo.

## Benchmarks y rendimiento

Datos de rendimiento reportados por el autor del paquete (no son benchmarks estandar de calidad):

| Metrica | Valor |
|---|---|
| Decodificacion C1 con MTP (v0.7.5) | 22,8 tok/s |
| Decodificacion C1 sin MTP (`--mtp-draft-tokens 0`) | 7,2 tok/s |
| Decodificacion C1 con MTP (v0.4.1 anterior) | 15,6 tok/s |
| Mejora C1 MTP v0.4.1 a v0.7.5 | +46% (3,17x frente a base sin MTP) |
| Pool KV BF16 (v0.7.5, reserva 4 GiB) | 964.096 tokens, 93 slots, 76,75 GiB |
| Pool KV BF16 (v0.4.1) | 909.824 tokens, 87 slots, 73,40 GiB |
| Concurrencia de imagen | 4 peticiones (antes 2) |
| Tamano de chunk de prefill | 4.096 tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: 33,9 GB de pesos en el repositorio; requiere una GPU con memoria unificada o VRAM suficiente. El despliegue validado usa una NVIDIA DGX Spark (GB10, SM121, 128 GB de memoria unificada) con TP1 y reserva de 4 GiB para el sistema.
- GPU recomendadas: NVIDIA DGX Spark es el unico hardware validado en la informacion. No se indica compatibilidad con A100, H100, RTX 4090 ni otras GPU.
- Cabe en consumer GPU: no disponible; el paquete esta compilado para arm64 y SM121, no para arquitecturas x86 o sm_89/sm_90.
- Opciones de despliegue: runtime oficial `flare v0.7.5` (`flare-linux-arm64.tgz`) desde `NVIDIA/hyperflare-inference`, con `flare download` y `flare run`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,8 tok/s en decodificacion C1 con MTP y 7,2 tok/s sin MTP; max concurrency 4; prefill en chunks de 4.096 tokens.
- Memoria: `--memory-limit=-4G` reserva 4 GiB para el sistema operativo y deja 76,75 GiB para el pool KV.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa no esta disponible.

## Limitaciones y advertencias

- Paquete personal: el autor declara que no es un producto de Google y no reclama autoria sobre el modelo, la cuantizacion ni el runtime.
- Hardware muy especifico: solo funciona en NVIDIA DGX Spark (GB10, SM121) con binario arm64; no es portable a GPU x86 convencionales.
- La revision `main` solo contiene metadatos y artefactos de benchmark; los pesos estan en la revision `gb10-tp1` y deben descargarse explicitamente.
- La cuantizacion NVFP4 en MLP puede introducir perdida de calidad frente al checkpoint BF16 original; no se aportan evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas de mitigacion.
- Idiomas soportados no disponibles; la ficha no puede confirmar el rendimiento en castellano.
- La licencia se declara como Apache 2.0 con enlace a la licencia de Gemma de Google; conviene revisar los terminos aplicables antes de uso comercial.
- Cache KV en BF16 sin cuantizar consume mucha memoria: 76,75 GiB para el pool, lo que limita el despliegue a hardware con memoria unificada amplia.
- No se documenta soporte de tool calling ni de agentes; si se necesitan, debe verificarse antes de integrar en produccion.
- El paquete incluye un borrador especulativo de Google; su uso en produccion depende de los terminos de la licencia correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb10
- Revision de pesos: https://huggingface.co/rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb10/blob/gb10-tp1/README.md
- Modelo base cuantizado: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Borrador especulativo: https://huggingface.co/google/gemma-4-31B-it-assistant
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Release v0.7.5: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.5
- Recetas Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- Documentacion de contenedor de servicio: https://github.com/NVIDIA/hyperflare-inference/blob/main/docs/packaging-and-release.md#serving-container
- Licencia: https://ai.google.dev/gemma/apache_2
