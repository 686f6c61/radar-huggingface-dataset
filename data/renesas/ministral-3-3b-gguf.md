# Renesas/Ministral-3-3B-GGUF

## Resumen

Renesas/Ministral-3-3B-GGUF es una distribucion en formato GGUF del modelo multimodal mistralai/Ministral-3-3B-Instruct-2512, preparada por Renesas para ejecutarse en la NPU NPX6 del SoC R-Car X5H (familia Gen5) mediante su SDK NPX_Toolkit. No se trata de un modelo entrenado de nuevo: el repositorio aloja el GGUF en precision FP16 (convertido con `convert_hf_to_gguf.py` sin modificaciones) y el `mmproj` F16 que contiene el codificador de vision, ambos con hashes SHA-256 publicados.

El modelo combina comprension de imagen y texto (pipeline `image-text-to-text`) con generacion conversacional, y su interes practico reside en que demuestra inferencia de un VLM de 3.429.006.336 parametros sobre hardware automotriz/embebido de Renesas. La model card documenta throughput medido en una instancia NPX6 (12 nucleos, 1066 MHz, batch 1): 8,48 tok/s en decode con FP16 y 12,0 tok/s con cuantizacion W8A8, con prefill de 427 y 409 tok/s respectivamente para un prompt de 512 tokens.

La licencia es Apache 2.0, heredada del modelo base, y la fecha de publicacion (24 de diciembre de 2026) lo situa como una de las primeras exportaciones oficiales de los modelos Ministral 3 en el ecosistema R-Car X5H.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) para image-text-to-text; detalles internos no disponibles |
| Parametros totales | 3.429.006.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en las configuraciones documentadas (`-c 4096`); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | FP16 (archivo publicado) y W8A8 (cuantizacion en carga con `NPX_W8A8=1`); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16) y GGUF mmproj (codificador de vision, F16) |

## Arquitectura y entrenamiento

Aqui no se describe un entrenamiento propio de Renesas: el repositorio contiene una conversion a GGUF del modelo upstream mistralai/Ministral-3-3B-Instruct-2512 realizada con `convert_hf_to_gguf.py` de llama.cpp, sin cambios adicionales sobre los pesos. El componente de vision se distribuye por separado como `mmproj-Ministral-3-3B-F16.gguf`, el formato que usa llama.cpp para modelos multimodales (`llama-mtmd-cli` con la opcion `--mmproj`).

El detalle de arquitectura del transformer, el numero de tokens de entrenamiento, la composicion del dataset y las etapas de ajuste (RLHF/DPO) no se especifican en la informacion disponible y deben consultarse en la model card de mistralai/Ministral-3-3B-Instruct-2512. La innovacion relevante de esta distribucion es de despliegue: el SDK NPX_Toolkit es un llama.cpp con backend para la NPU NPX6, que expone `llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench` y `llama-perplexity`, y admite cuantizacion W8A8 en el momento de carga.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Comprension de imagen y texto: descripcion de imagenes y respuesta a preguntas sobre imagenes mediante `mmproj`.
- Prompting guiado por texto e imagen (ejemplo oficial: "Describe the image in one sentence.").
- Inferencia en cuantizacion FP16 o W8A8 sin necesidad de archivos W8A8 pregenerados.
- Servidor HTTP con API compatible con OpenAI (`llama-server`).
- Evaluacion de rendimiento integrada (`llama-bench`) y de calidad (`llama-perplexity --kl-divergence`).
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Vision embebida en vehiculo: el modelo ejecuta un codificador de vision (`mmproj`) en la NPU NPX6 del R-Car X5H con 18.432 MB de memoria configurada (`NPX_MEMORY_MB=18432`), por lo que puede describir o interpretar imagenes capturadas por camaras del vehiculo dentro del propio SoC, sin GPU dedicada.
- Asistente de cabina con acceso a red cortado: el MMODE `llama-server` expone una API compatible con OpenAI en el dispositivo, aplicaciones de infoentretenimiento pueden consumir el modelo en local sin enviar conversaciones a la nube.
- Evaluacion de modelos en placa antes de integrarlos en produccion: `llama-perplexity --kl-divergence` contra CPU F32 (6 x 256 tokens) permite verificar que la cuantizacion W8A8 mantiene calidad (KL 0,012, 96,3 % de coincidencia en token top frente a 0,00032 y 99,6 % en FP16).
- Banco de pruebas de latencia en hardware automotriz: `llama-bench` con pp512/tg64 y con 2048 tokens en cache (prefill 301-312 tok/s, decode 5,95-7,45 tok/s) sirve para dimensionar presupueblos de tiempo real en funciones de asistencia.
- Procesamiento de documentos escaneados en el borde: al combinarse modelo de lenguaje y codificador de vision en un paquete GGUF autocontenido de 7,7 GB de repo, encaja en escenarios de digitalizacion de etiquetas, fotografias de mantenimiento o partes de taller.
- Prototipado de agentes conversacionales en el SoC: con un contexto de 4096 tokens y soporte de historial en cache, resulta suficiente para dialogos multi-turno cortos en tareas de consulta de estado del vehiculo o soporte tecnico de campo.

## Benchmarks y rendimiento

Resultados medidos en una instancia NPX6 (12 nucleos, 1066 MHz, batch 1) con NPX_Toolkit 1.0-rc5:

| SDK / Precision | Decode (tok/s) | Prefill 512 (tok/s) | KL div. vs CPU F32 | Mismo top token |
|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 / FP16 | 8,48 | 427 | 0,00032 | 99,6 % |
| NPX_Toolkit 1.0-rc5 / W8A8 | 12,0 | 409 | 0,012 | 96,3 % |

Con 2048 tokens ya en cache:

| Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|
| FP16 | 312 | 5,95 |
| W8A8 | 301 | 7,45 |

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Renesas R-Car X5H (Gen5), NPU NPX6 (12 nucleos, 1066 MHz), probado con xOS v4.32 y driver NPU cargado.
- Memoria: las instrucciones oficiales reservan `NPX_MEMORY_MB=18432` (18 GB) para modelo y mmproj.
- Pesos en disco: repositorio de 7,7 GB (GGUF F16 del LLM y GGUF F16 del mmproj).
- Opciones de despliegue: NPX_Toolkit (llama-cli, llama-server, llama-bench, llama-perplexity, llama-mtmd-cli), descargable desde el portal seguro de Renesas; otras alternativas como vLLM, Ollama o TGI no estan documentadas en esta ficha.
- Throughput y latencia: ver tablas de benchmarks anteriores; con cache llena el decode cae a 5,95 tok/s (FP16) y 7,45 tok/s (W8A8).

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria, salvo la referencia al panel Renesas AI Dashboard para comparar con otros modelos.

## Limitaciones y advertencias

- Solo se publica la variante FP16 (y W8A8 generada al vuelo); no hay cuantizaciones de menor precision en este repositorio.
- El contexto documentado en las instrucciones es de 4096 tokens; ventanas mayores no han sido validadas en la NPU con este SDK.
- No se especifican idiomas soportados ni sesgos conocidos; se heredan los del modelo upstream mistralai/Ministral-3-3B-Instruct-2512.
- Riesgo de alucinacion no cuantificado en la informacion disponible; conviene validar salidas antes de usarlas en produccion.
- El SDK NPX_Toolkit es una release candidata (1.0-rc5) y requiere cuenta myRenesas para descargarlo; el driver NPU debe cargarse manualmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: soporte comunitario pratico, no hay reportes externos de uso.
- Licencia Apache 2.0 sin restricciones adicionales declaradas; el texto de licencia esta en `LICENSE`.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/Ministral-3-3B-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Portal seguro Renesas (SDK): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web corporativa: https://www.renesas.com/en
