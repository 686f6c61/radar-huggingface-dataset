# tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada en GGUF del modelo MoE Qwen/Qwen4-35B-A3B (licencia Apache-2.0), publicada por tenet-lab. El autor aplica una reduccion de expertos enrutados de 256 a 80 (-68,75 %) mediante una tecnica propia denominada REAP combinada con destilacion forward-KL con top-64 del profesor, lo que da lugar a un modelo de aproximadamente 12B parametros efectivos (33.662.338.944 parametros totales segun los metadatos del Hub) orientado a despliegue en GPU de consumo y equipos con 4-16 GB de VRAM.

El paquete se distribuye con una arquitectura de particion GPU/CPU: un primer shard GGUF con los pesos MoE en GPU y un segundo shard con la tabla dispersa PLE/Engram en RAM del host, lo que reduce de forma notable el requisito de VRAM. Ademas del ajuste "terse-unslop" (calibracion de rechazos falsos y respuestas mas concisas), el modelo conserva capacidad de vision (pipeline image-text-to-text) y esta pensado para casos de uso de AppSec/DevSecOps, agentes y despliegue en entornos con recursos limitados.

Su relevancia actual radica en que demuestra que un MoE de 35B puede compactarse a un perfil ejecutable en portatiles con GPU de 6 GB sin perder demasiado rendimiento en tareas de codigo y matematicas (88,33 % en HumanEval y 86,67 % en GSM8K, datos declarados por el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen4-35B-A3B), con particion GPU/CPU PLE/Engram |
| Parametros totales | 33.662.338.944 (metadatos del Hub; el nombre comercial indica ~12B-A3B tras poda) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | GGUF: Q4_K_M, IQ3_M, IQ4_NL (tabla Engram), mmproj para vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), shards 00001-of-00002 y 00002-of-00002 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 256 expertos enrutados. Tenet-lab aplica una compactacion REAP calibrada por activaciones junto con una destilacion forward-KL con top-64 del profesor, reduciendo los expertos enrutados a 80 (-68,75 %). El resultado se empaqueta con una separacion GPU/CPU: el shard 1 (Q4_K_M, 7,77 GiB; o IQ3_M, 5,95 GiB) contiene los 40 bloques MoE y el bloque MTP `blk.40` en GPU, mientras que el shard 2 (Q4_K_M, 10,73 GiB, cuantizado IQ4_NL) aloja la tabla dispersa PLE/Engram en RAM del host mediante `-ot per_layer_token_embd=CPU`.

El ajuste "Terse-Unslop" busca reducir rechazos falsos y respuestas verbosas, algo relevante en entornos de seguridad y agentes automatizados. Se incluye tambien un `mmproj` para vision (image-text-to-text). No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Generacion de codigo (HumanEval Pass@1 de 88,33 % declarado).
- Razonamiento matematico (GSM8K 0-shot de 86,67 % declarado).
- Capacidad de vision: pipeline image-text-to-text, con fichero `mmproj` incluido.
- Soporte de tool calling / function calling mediante plantilla Jinja (`--jinja` en llama-server).
- Uso en agentes y flujos DevSecOps/AppSec (tags del modelo).
- Calibracion de rechazos falsos ("low-overrefusal", "false-refusal-calibration").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Revision de codigo y analisis de seguridad en pipelines CI/CD: el modelo puede integrarse como paso de revision estatica con tool calling para consultar repositorios y emitir informes concisos gracias al ajuste "terse".
- Asistente de desarrollo en portatil con GPU de 6 GB: con el shard IQ3_M (5,95 GiB) y la tabla PLE en RAM, es viable ejecutar un MoE de calidad en hardware de consumo.
- Generacion y correccion de codigo en produccion: HumanEval de 88,33 % permite usarlo como copiloto local en entornos con requisitos de privacidad (air-gapped).
- Razonamiento matematico y resolucion de problemas: GSM8K de 86,67 % lo hace apto para tutoria o generacion de explicaciones paso a paso.
- Analisis de capturas o diagramas de arquitectura: el soporte image-text-to-text permite extraer informacion de imagenes en flujos de documentacion tecnica.
- Agentes automatizados de AppSec: la calibracion de rechazos falsos reduce friccion cuando el agente debe ejecutar acciones o generar payloads de prueba en entornos controlados.
- Despliegue edge/air-gapped: el formato GGUF y la particion GPU/CPU facilitan ejecucion en estaciones sin conexion con llama.cpp u Ollama.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K (0-shot, CKA-Q4_K_M) | Accuracy | 86,67 % |
| HumanEval (CKA-Q4_K_M) | Pass@1 | 88,33 % |
| WikiText-2 | Perplejidad | 2,9045 |

No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,77 GiB para Q4_K_M (shard GPU) o 5,95 GiB para IQ3_M; el total CKA-Q4_K_M es de 18,50 GiB repartidos entre GPU y RAM del host.
- GPU recomendadas: H200 (177,8 tok/s reportados con IQ3_M), A100/H100 para mayor throughput; tambien viable en GPUs consumer de 6-8 GB con el shard IQ3_M.
- Cabe en GPU consumer: si, en GPUs de 6 GB o superiores usando IQ3_M; Q4_K_M requiere ~8 GB de VRAM.
- Opciones de despliegue: llama.cpp (>= build #33626), llama-server, Ollama, LM Studio; el formato es GGUF.
- Latencia y throughput estimados: 177,8 tok/s en H200 con IQ3_M (dato del autor); no se dispone de cifras para otras GPUs.
- Comando de referencia: `./llama-server -m Q4_K_M/...-00001-of-00002.gguf -ot per_layer_token_embd=CPU -ngl 99 -fa on --jinja -c 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-12B-A3B-UltraCompact (este) | 33,66B totales / ~3B activos | no disponible | GSM8K 86,67 / HumanEval 88,33 | Apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B / A3B | no disponible | no disponible en la informacion | Apache-2.0 | HF |
| Tenet-Qwen4-16B-A3B-Compact | ~16B (compactado) | no disponible | no disponible | Apache-2.0 | GGUF en HF |
| Tenet-Gemma-4-14B-A4B-Compact | ~14B | no disponible | no disponible | no disponible | GGUF en HF |

## Limitaciones y advertencias

- Los benchmarks (GSM8K, HumanEval) son datos declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- La poda de expertos (256 -> 80) puede degradar el rendimiento en dominios poco representados en la calibracion; no se han publicado evaluaciones exhaustivas.
- El ajuste "unslop" reduce rechazos, lo que puede aumentar el riesgo de respuestas inapropiadas en contextos sensibles; conviene revisar politicas de seguridad antes de produccion.
- El modelo depende de una configuracion especifica de llama.cpp (shards + `-ot per_layer_token_embd=CPU`); un despliegue incorrecto puede cargar la tabla PLE en GPU y agotar la VRAM.
- No se ha publicado informacion sobre sesgos, idiomas soportados ni comportamiento fuera de ingles.
- La licencia Apache-2.0 permite uso comercial, pero las tecnicas REAP y los kernels propios pueden tener condiciones adicionales no detalladas en la model card.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper Tenet v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Edere PR Gate: https://tenet-lab.org/edere.html
