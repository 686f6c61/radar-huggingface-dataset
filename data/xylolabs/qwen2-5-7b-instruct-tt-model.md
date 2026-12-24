# Xylolabs/Qwen2.5-7B-Instruct-tt-model

## Resumen

Qwen2.5-7B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen2.5-7B-Instruct (7.000 millones de parametros, licencia Apache 2.0) sobre aceleradores Tenstorrent Blackhole en lugar de GPUs convencionales. No es un modelo entrenado desde cero, sino un bundle (scripts, manifiesto y pesos en formato bfp8) orientado a un runtime específico: tensix-runner y tensix-kernels sobre ttnn 0.83.0, con servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad de un LLM instructivo de tamano medio a hardware no-NVIDIA: los pesos se sirven empaquetados en bfp8 (9,12 GB) desde Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix y se cargan con el gestor tt-model. Es relevante ahora porque aparece como alternativa de inferencia en hardware Tenstorrent (Blackhole P150 y configuraciones multichip p300 y p300x2), un nicho con muy pocas recetas listas para usar pese a la popularidad de la familia Qwen2.5.

La ficha se centra en lo que documenta el autor: requisitos de sistema (Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0), rendimiento medido en QuietBox 2 y limitaciones explicitas del servidor (una sola peticion concurrente, contexto efectivo de 4224 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-7B-Instruct), cuantizado en bfp8 para Tenstorrent |
| Parametros totales | 7.000 millones (7B, del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion; el servidor limita `max_model_len = 4224` |
| Tipos de cuantizacion | bfp8 (bfp8-packed) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | bfp8-packed (9,12 GB) desde Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only de tipo denso (no MoE) afinado para instrucciones por Alibaba/Qwen. Este repositorio no aporta entrenamiento propio: reempaqueta los pesos en bfp8 (formato de bloque de punto flotante propietario de Tenstorrent) y los acompaña de kernels y scripts de arranque de Xylolabs (tensix-runner, tensix-kernels) sobre ttnn 0.83.0, con las revisiones fijadas en `install.sh`.

No consta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos detalles serian los del modelo base Qwen2.5-7B-Instruct, no de este bundle. La innovacion tecnica relevante aqui es de despliegue: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`, servidor compatible con OpenAI y soporte de herramientas (`tt-model check --tools`).

## Capacidades

- Generacion de texto instructiva y conversacional, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y matematicas (capacidades del modelo base; tanpa benchmarks publicados en esta ficha).
- Generacion de codigo (capacidad del modelo base).
- Soporte de tool calling / function calling: documentado mediante `tt-model check --tools`.
- Capacidades multilingues: no disponibles en la informacion (dependen del modelo base).
- Servidor HTTP compatible con OpenAI en un unico chip o en configuraciones de 2 y 4 chips.
- No se documenta vision, audio ni modo thinking.

## Casos de uso

- Despliegue local en hardware Tenstorrent Blackhole: ejecutar un asistente conversacional de 7B en una P150 (1 chip) o en QuietBox 2 sin depender de GPUs NVIDIA, usando `tt-model pull` y `tt-model serve`.
- Servicio interno de generacion de texto con API OpenAI-compatible: integrar el endpoint `http://localhost:20000` en aplicaciones existentes que ya hablan el protocolo de OpenAI, aprovechando el tool calling disponible.
- Prototipado y validacion de kernels Tenstorrent: usar el bundle como referencia reproducible (commits fijados, ttnn 0.83.0) para medir TTFT, throughput y consumo energetico en Blackhole.
- Generacion de codigo asistida y reescritura de texto en entornos con requisitos de soberania de hardware o sin GPUs dedicadas, con peticiones serializadas.
- Flujos de agente de un solo paso con herramientas: peticiones encadenadas prompt-tool-documento donde el limite de una peticion simultanea no es cuello de botella.
- Evaluacion comparativa de eficiencia energetica: los datos de W y J/tok permiten calcular coste por token para estimar viabilidad en despliegues en borde con QuietBox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de inferencia en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512 y OSL 128, 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 131,2 | 3.901,0 | 44,58 | 68,0 | 1,542 | 1 chip bfp8-packed (d4096: 41,66) |
| p300 | 512 | 128 | 1 | 83,5 | 6.129,5 | 62,56 | 132,7 | 2,019 | 2 chips bfp8-packed (d4096: 58,91) |
| p300x2 | 512 | 128 | 1 | 68,0 | 7.534,3 | 86,60 | 225,2 | 2,562 | 4 chips bfp8-packed (d4096: 76,21) |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole `P150` (1 chip), `p300` (2 chips) o `p300x2` (4 chips); la medicion se hizo en QuietBox 2 con 4x Blackhole p300c a 180 W TDP.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (instalado por `install.sh`), tt-model-manager.
- Memoria: los pesos ocupan 9,12 GB en bfp8-packed; no se especifica VRAM ni uso de memoria de dispositivo para buffers activos.
- No aplica cuantizacion GGUF ni despliegue en GPU consumer: el runtime es ttnn/tensix, no llama.cpp ni vLLM sobre CUDA (la etiqueta `vllm` figura en el repositorio pero no se documentan pasos sobre GPU).
- Opciones de despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`; servidor HTTP compatible con OpenAI.
- Latencia y throughput: segun tabla anterior; primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware/despliegue | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-tt-model | 7B | 4224 (`max_model_len`) | apache-2.0 | Tenstorrent Blackhole (ttnn) | Bundle bfp8, servidor OpenAI, 1 request concurrente |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en la informacion | apache-2.0 | GPU (vLLM, TGI, llama.cpp) | Modelo base en pesos originales |
| Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7B | no disponible en la informacion | apache-2.0 | Tenstorrent Blackhole | Repositorio de pesos bfp8 asociado, con KL divergence y answer-check |

No se dispone de datos de rendimiento del modelo base ni de terceros comparables en la informacion proporcionada, por lo que la comparativa de calidad no esta disponible.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`), lo que limita el throughput bajo carga real a una consulta en vuelo.
- Contexto efectivo limitado a `max_model_len = 4224` tokens en el servidor, inferior al contexto nominal del modelo base.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`: la latencia inicial es mayor y cualquier cambio de longitud de prompt puede requerir recompilacion.
- Dependencia estricta de versiones (TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0, commits fijados): actualizar el runtime puede romper el bundle.
- Riesgo de alucinacion propio de un LLM de 7B; no hay evaluaciones publicadas de fidelidad ni de seguridad en la informacion disponible.
- Sesgos e idiomas: no disponibles; al no listarse los idiomas soportados, no se puede garantizar el rendimiento fuera de ingles y chino.
- Etiquetas think: el autor no documenta si el modelo las emite o las procesa.
- Licencia: los scripts y el manifiesto son Apache-2.0 (Copyright 2026 Jiyong Youn y Xylolabs Inc.); los pesos siguen la licencia del Qwen2.5-7B-Instruct (apache-2.0), por lo que el uso comercial esta permitido con atribucion.
- Aviso de marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: soporte comunitario inexistente y riesgo de falta de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-tt-model
- Pesos en bfp8 (Tensix): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (activos e imagenes): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Paper, blog y demos: no disponibles.
