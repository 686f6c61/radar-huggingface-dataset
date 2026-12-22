# tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE, licencia Apache-2.0), publicada por el proyecto tenet-lab. Se trata de una compilacion calibrada por activaciones con un ajuste fino orientado a reducir la verborrea y la sobre-rechazo ("terse-unslop"), empaquetada con un esquema de reparto GPU/CPU denominado "GPU Backbone + CPU PLE/Engram Split": el shard 1 (20,60 GiB, Q4_K_M) contiene los 40 bloques MoE y el bloque MTP en VRAM, mientras que el shard 2 (10,73 GiB, IQ4_NL) aloja la tabla dispersa per_layer_token_embd en RAM del host.

El modelo esta pensado para despliegues de IA en el borde (edge-ai), entornos air-gapped y casos de DevSecOps/appsec, donde el ajuste de falsos rechazos y la concision de las respuestas son requisitos operativos. El repositorio ocupa 62,9 GB y los metadatos del Hub declaran 56.376.690.560 parametros de pesos completos.

La relevancia actual radica en que permite ejecutar un MoE de ~35B parametros activos (~3B) en GPUs de consumo o estaciones de trabajo con 24-32 GiB de VRAM combinando VRAM y RAM del host, manteniendo soporte multimodal (pipeline image-text-to-text) y un formato compatible con llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen4-35B-A3B), con bloque MTP y tabla per_layer_token_embd (PLE/Engram) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B nominales segun el nombre del modelo |
| Parametros activos | ~3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (shard GPU) + IQ4_NL (shard host), CKA-IQ3_M, mmproj para vision; calibracion con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multishard: `00001-of-00002.gguf`, `00002-of-00002.gguf` y `engram/Tenet-Qwen4-engram-IQ4_NL.gguf_file`) |

## Arquitectura y entrenamiento

La base es un transformer con mezcla de expertos (MoE) de Qwen, con aproximadamente 35B parametros totales y ~3B activos por token. Sobre esa base, tenet-lab aplica un ajuste fino ("Terse-Unslop", version v4) orientado a reducir la sobre-rechazo y calibrar falsos rechazos, y una compilacion CKA (calibrada por activaciones) con matrices de importancia (imatrix) para la cuantizacion. El paquete divide los pesos en un "backbone" GPU (40 bloques MoE mas el bloque MTP `blk.40` en Q8_0 shexp) y una tabla dispersa PLE/Engram en RAM del host, que se enruta con `-ot per_layer_token_embd=CPU`. Incluye tambien un proyector multimodal `mmproj` para entrada de imagen.

El autor documenta dos configuraciones de muestreo recomendadas segun el modo de razonamiento: con thinking activado, temperatura 1.0, top_p 0.95, top_k 20 y `repeat_penalty = 1.0`; con thinking desactivado, temperatura 0.7, top_p 0.8, top_k 20 y `repeat_penalty = 1.0`. Advierte explicitamente de no usar `repeat_penalty > 1.0` (por ejemplo 1.1) porque desestabiliza la autoverificacion en cadenas de razonamiento largas y provoca bucles de hasta 64k tokens en GPQA y MMLU-Pro. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (`conversational`) y razonamiento con modo thinking activable/desactivable (`--reasoning on/off`).
- Generacion de codigo y resolucion de problemas matematicos (HumanEval Pass@1 91,67% y GSM8K 100% declarados por el autor en CKA-Q4_K_M).
- Capacidad multimodal de imagen a texto (`image-text-to-text`, proyector `mmproj` incluido).
- Ajuste especifico de calibracion de falsos rechazos ("low-overrefusal", "false-refusal-calibration"), orientado a reducir rechazos innecesarios en tareas legitimas de seguridad.
- Soporte de tool calling / function calling segun el template Jinja (`--jinja` en llama-server); no se detallan capacidades concretas de agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Enfoque de aplicacion a appsec, DevSecOps y entornos air-gapped.

## Casos de uso

- Revision de codigo y analisis de seguridad en pipelines de CI/CD: el ajuste "terse-unslop" y la calibracion de falsos rechazos permiten analizar codigo potencialmente sensible (exploits, PoC, configuraciones inseguras) sin rechazos innecesarios, integrándose como paso de gate en pipelines DevSecOps.
- Asistente de desarrollo en estacion de trabajo con GPU de consumo: con el reparto GPU 20,60 GiB + RAM 10,73 GiB se puede ejecutar en una RTX 4090 (24 GiB) o similar, ofreciendo generacion de codigo y explicaciones tecnicas localmente.
- Despliegue air-gapped en entornos regulados: al ser un GGUF Apache-2.0 ejecutable con llama.cpp/Ollama sin dependencias de red, encaja en instalaciones sin conexion a Internet donde no se permite enviar codigo a APIs externas.
- Analisis de capturas y documentacion tecnica con vision: el pipeline image-text-to-text con `mmproj` permite describir diagramas de arquitectura, capturas de paneles o errores en pantalla y extraer informacion estructurada.
- Automatizacion de tareas matematicas y de razonamiento en modo thinking: con GSM8K al 100% declarado en 0-shot, es adecuado para calculos encadenados y verificaciones paso a paso en modo razonamiento.
- Chat de soporte tecnico con contexto de 16k tokens: la ventana configurada en el ejemplo (`-c 16384`) permite conversaciones multi-turno con historial de logs o fragmentos de codigo extensos.
- Evaluacion de modelos y benchmarking de cuantizaciones: el repo incluye el benchmark SecGym-Eval y datos de WikiText-2 PPL (2,4406), util para comparar el impacto de CKA-Q4_K_M frente a otras cuantizaciones.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`), medidos en CKA-Q4_K_M con CUDA `llama-server`:

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | Accuracy (0-shot) | 100,00% |
| HumanEval | Pass@1 | 91,67% |
| WikiText-2 | Perplejidad (PPL) | 2,4406 |

No se han publicado en la informacion disponible resultados de MMLU, GPQA, MMLU-Pro ni comparativas con el modelo base sin ajuste.

## Requisitos de hardware

- VRAM estimada: 20,60 GiB en GPU para el shard 1 (Q4_K_M, 40 bloques MoE + MTP `blk.40`) y 10,73 GiB en RAM del host para el shard 2 (IQ4_NL, `per_layer_token_embd` en CPU); total 31,33 GiB combinados con CKA-IQ3_M y `mmproj`.
- GPU recomendadas: RTX 4090 (24 GiB) o RTX 3090 (24 GiB) como minimo practico para el shard GPU; A100 40/80 GiB, H100 o RTX A6000 (48 GiB) permiten cargar mas capas en VRAM y reducir la dependencia de RAM del host.
- Cabe en GPU de consumo: si, en tarjetas de 24 GiB o superiores, siempre que el sistema disponga de al menos ~12 GiB de RAM libre para el shard PLE/Engram.
- Opciones de despliegue: llama.cpp (>= build #33626) con `llama-server`, `-ot per_layer_token_embd=CPU -ngl 99 -fa on --jinja`; Ollama y LM Studio (etiquetas del repo); no se menciona soporte de vLLM ni TGI para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de ejecucion: el autor recomienda `repeat_penalty = 1.0` para evitar bucles en cadenas de razonamiento largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF | ~35B totales / ~3B activos (56,38B en metadatos Hub) | No disponible (ejemplo con 16k) | GSM8K 100%, HumanEval 91,67% | Apache-2.0 | GGUF en Hugging Face |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B nominales / A3B | No disponible | No disponible | Apache-2.0 (heredada) | GGUF, 10,1 GiB |
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF | 12B nominales / A3B | No disponible | No disponible | Apache-2.0 (heredada) | GGUF, 7,8 GiB |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B / A3B | No disponible | No disponible | Apache-2.0 | Pesos originales en Hugging Face |

Los modelos de la misma familia Tenet v4 comparten el ajuste Terse-Unslop y la licencia, pero difieren en tamano y huella de memoria; el modelo base Qwen4-35B-A3B es la referencia sin ajuste ni cuantizacion CKA. No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Los benchmarks declarados (GSM8K 100%, HumanEval 91,67%) estan marcados como no verificados (`verified: false`) y proceden del propio autor; deben tomarse con cautela hasta su reproduccion independiente.
- El ajuste "unslop" reduce rechazos por diseno; en entornos de produccion con requisitos de seguridad o cumplimiento puede aumentar el riesgo de responder a peticiones que otros modelos filtrarian, por lo que conviene una capa de politicas externa.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en dominios especializados.
- El autor advierte de inestabilidad en cadenas de razonamiento largas si se usa `repeat_penalty > 1.0`, con bucles de hasta 64k tokens en GPQA y MMLU-Pro.
- El despliegue requiere reparto GPU/RAM del host (`-ot per_layer_token_embd=CPU`); configuraciones incorrectas o RAM insuficiente provocan fallos de carga o degradacion severa de rendimiento.
- La longitud de contexto real y los idiomas soportados no estan documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden tener condiciones adicionales no detalladas en la model card.
- El repo pesa 62,9 GB, lo que exige espacio en disco considerable y descarga de multiples shards.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
