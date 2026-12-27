# Renesas/Qwen3.5-2B-GGUF

## Resumen
Renesas/Qwen3.5-2B-GGUF es una distribucion en formato GGUF del modelo multimodal Qwen3.5-2B de Qwen, preparada por Renesas para ejecutarse en el NPU NPX6 del SoC R-Car X5H mediante el SDK NPX_Toolkit (una bifurcacion de llama.cpp con backend de NPU). El modelo base tiene 1.881.825.088 parametros y un pipeline image-text-to-text, por lo que combina generacion de texto con comprension de imagenes a traves de un encoder de vision separado (mmproj).

El repositorio no aloja los pesos en FP16 de forma nativa: referencia el GGUF FP16 y el mmproj F16 publicados por mradermacher en un commit concreto y aloja una version cuantizada W8A8 (Q8_0 con row-scale) generada a partir de ellos. La propuesta es de ejecucion en el borde (edge): el SDK ofrece llama-cli, llama-server con API compatible con OpenAI y llama-bench sobre el NPU.

El interes actual radica en que permite ejecutar un VLM de ~1.900 millones de parametros sobre hardware automotriz/embebido, con metricas medidas en placa (8,88 tok/s en decodificacion FP16 y 11,2 tok/s en W8A8, batch 1, un NPU NPX6 de 12 nucleos a 1066 MHz) y una divergencia KL frente a CPU F32 de 1,7e-05 en FP16 y 0,0088 en W8A8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; bifurcacion de llama.cpp con backend NPU) |
| Parametros totales | 1.881.825.088 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecucion usan -c 4096 y se reportan mediciones con 2048 tokens en cache |
| Tipos de cuantizacion | FP16 (GGUF, referenciado en mradermacher), W8A8 (Q8_0 con row-scale), mmproj F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (aplica la licencia del modelo upstream Qwen/Qwen3.5-2B) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo base; indica unicamente que deriva de Qwen/Qwen3.5-2B y que el pipeline es image-text-to-text, con un componente adicional mmproj (encoder de vision) en F16 que se ejecuta junto al modelo. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

La innovacion destacable de esta distribucion es el soporte de ejecucion en el NPU NPX6 del R-Car X5H: el NPX_Toolkit es una bifurcacion de llama.cpp con backend de NPU que expone llama-cli, llama-server (API compatible con OpenAI), llama-bench y llama-mtmd-cli (multimodal). La cuantizacion W8A8 se genera con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` a partir del FP16, o bien se aplica en tiempo de carga con la variable `NPX_W8A8=1`. La precision se valida con `llama-perplexity --kl-divergence` frente a CPU F32 sobre 6 tandas de 256 tokens, con correlacion en el token top-1 del 99,7% (FP16) y 96,1% (W8A8).

## Capacidades
- Generacion de texto conversacional, con plantilla marcada como conversational, superacion de turnos multi-turno.
- Comprension de imagenes (image-text-to-text): descripcion de imagenes mediante el mmproj y llama-mtmd-cli.
- Inferencia en NPU embebido (NPX6, 12 nucleos, 1066 MHz) con backend de llama.cpp.
- Servidor con API compatible con OpenAI (llama-server).
- Soporte HTTP de inferencia (`endpoints_compatible` en metadatos), util para integracion como servicio.
- Rendimiento medido con llama-bench (prefill pp512 y decode tg64).
- No se documentan en la model card capacidades de tool calling, agentes, audio, thinking mode ni multilingueso especifico.

## Casos de uso
- Asistente embebido en vehiculo (R-Car X5H): ejecucion de un VLM de ~1.900 M de parametros sobre el NPU sin GPU dedicada, con la API de llama-server para integrar un asistente conversacional en el GoP (gateway de informacion) automotriz, donde 11,2 tok/s (W8A8) son suficientes para respuestas breves.
- Descripcion y etiquetado de imagenes en el borde: uso de llama-mtmd-cli con el mmproj F16 para describir imagenes de camaras de entorno (por ejemplo, `Describe the image in one sentence.`), aprovechando la ventana de 4096 tokens configurada en los ejemplos.
- Prototipado en serie de aplicaciones multimodal sobre plataforma Renesas: el SDK NPX_Toolkit unifica llama-cli, llama-server y llama-bench, lo que permite validar flujos VLM sobre la misma placa antes de pasar a produccion sin reescribir la capa de inferencia.
- Evaluacion comparativa de cuantizaciones en hardware especifico: la documentacion detalla comandos de llama-bench y la comparativa KL frente a CPU F32 (1,7e-05 FP16 vs 0,0088 W8A8), util para decidir el compromiso precision/velocidad en un despliegue industrial.
- Analisis de imagenes en entornos sin conectividad: modelos de 2.3 GB en repositorio y memoria NPU configurada a 18432 MB; el VLM puede procesar imagenes localmente en el dispositivo sin acceder a la nube.
- Servicio HTTP interno de bajo consumo: llama-server con API compatible con OpenAI permite exponer el modelo a aplicaciones del mismo vehiculo o de la red local; a prefill 98,1-99,9 tok/s y decode 8,57-11,2 tok/s en W8A8 con 2048 tokens en cache, es adecuado para peticiones cortas y concurrentes en baja escala.
- Monitorizacion de calidad de imagen en linea de produccion embebida: uso combinado de texto e imagen para redactar informes cortos de un unico turno sobre capturas de camara, con el coste energetico menor del NPU frente a un acelerador grafico.

## Benchmarks y rendimiento
Datos medidos en el R-Car X5H, una instancia NPX6 (12 nucleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill, prompt 512 (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 8,88 | 96,2 | 1,7e-05 | 99,7% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 11,2 | 98,1 | 0,0088 | 96,1% |

Con 2048 tokens ya en cache:

| SDK | Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 97,8 | 7,05 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 99,9 | 8,57 |

Mediciones obtenidas con `llama-bench` (pp512 y tg64); la precision con `llama-perplexity --kl-divergence` sobre 6 tandas de 256 tokens. La cuantizacion W8A8 verificada en placa presenta una perplejidad dentro del 2% o inferior respecto al FP16 y respuestas correctas de chat. No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: Renesas R-Car X5H con NPU NPX6 (12 nucleos, 1066 MHz), un solo nucleo de NPU en las mediciones del SDK.
- Memoria: los ejemplos del SDK reservan `NPX_MEMORY_MB=18432` (18 GB), aunque el repositorio pesa 2,3 GB y los ficheros GGUF son del orden de gigas; no se indica un minimo de RAM/VRAM concreto.
- GPU recomendadas: no aplica; la distribucion esta pensada para el NPU NPX6 del R-Car X5H. No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el SDK es especifico para el NPU.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), con llama-cli, llama-server, llama-bench, llama-mtmd-cli; entail del SDK disponible en el portal seguro de Renesas (myRenesas) y guia en renesas-npx-toolkit.static.hf.space. Compatible teoricamente con llama.cpp comun, pero no se documenta soporte fuera del NPU.
- Latencia y throughput estimados: 7,05-8,88 tok/s en decode FP16 y 8,57-11,2 tok/s en decode W8A8 segun cache; prefill de 96,2-99,9 tok/s en las condiciones medidas.
- Requisitos de sistema: xOS v4.32 en la placa, driver NPU cargado y `./start-llama-cli.sh --list-devices` mostrando NPX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen3.5-2B-GGUF (W8A8) | 1.881.825.088 | no disponible (-c 4096 en ejemplos) | 11,2 tok/s decode, 98,1 tok/s prefill (NPX6) | Apache 2.0 | GGUF en Hugging Face y SDK en portal Renesas |
| Qwen/Qwen3.5-2B (base) | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 | Hugging Face |
| mradermacher/Qwen3.5-2B-GGUF | no disponible | no disponible | no disponible (solo FP16 referenciado) | Apache 2.0 (heredada del base) | Hugging Face |

No se han aportado datos de otros modelos comparables en la informacion disponible; la comparativa se limita al propio ecosistema del modelo base y su derivado GGUF.

## Limitaciones y advertencias
- Sesgos: no disponibles; la model card no documenta analisis de sesgos.
- Alucinacion: riesgo inherente a un modelo de 2.000 M de parametros y VLM; no se reportan tasas de alucinacion.
- Idiomas: no se especifica el conjunto de idiomas soportados.
- Contexto: no se documenta la longitud maxima nativa; los ejemplos usan 4096 tokens y las metricas se reportan con 2048 tokens en cache.
- Licencia: Apache 2.0, heredada del modelo base; sin restricciones comerciales conocidas, pero conviene revisar los terminos del SDK NPX_Toolkit distribuito por Renesas desde su portal seguro.
- Despliegue: el SDK requiere autenticacion myRenesas y ejecucion como root en la placa; la ruta de produccion esta acoplada al NPU NPX6 y a xOS v4.32.
- Rendimiento: con 8-11 tok/s en decodificacion (batch 1) no es adecuado para generacion larga en tiempo real; el prefill (~100 tok/s) limita prompts largos con imagenes.
- Cuantizacion: W8A8 reduce la fidelidad frente a FP16 (KL 0,0088 frente a 1,7e-05; mismo top token 96,1% frente a 99,7%), lo que puede afectar a tareas sensibles a precision.
- Compatibilidad: la cuantizacion W8A8 se verifico dentro del 2% de perplejidad frente al FP16 solo en la placa objetivo; el comportamiento en otro hardware no esta documentado.
- Reproducibilidad: los GHUF FP16 y mmproj estan fijados a un commit concreto (`064259e`) del repositorio de mradermacher y a hashes SHA-256 especificos.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/Renesas/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF FP16 y mmproj F16 (mradermacher, commit 064259e): https://huggingface.co/mradermacher/Qwen3.5-2B-GGUF/blob/064259e76b8b1f0ab1b0f5d948f58cf911507933/Qwen3.5-2B.f16.gguf
- mmproj F16: https://huggingface.co/mradermacher/Qwen3.5-2B-GGUF/blob/064259e76b8b1f0ab1b0f5d948f58cf911507933/Qwen3.5-2B.mmproj-f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
