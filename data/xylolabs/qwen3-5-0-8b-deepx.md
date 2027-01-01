# Xylolabs/Qwen3.5-0.8B-DEEPX

## Resumen

Qwen3.5-0.8B-DEEPX es una distribucion optimizada para NPU del modelo Qwen/Qwen3.5-0.8B, publicada por Xylolabs bajo licencia Apache 2.0. Su objetivo es habilitar la inferencia de un modelo vision-language de 0,8B parametros sobre la NPU DEEPX DX-M1 mediante grafos DXNN y el runtime dx-open-runtime, en lugar de hacerlo sobre GPU o CPU.

El repo contiene grafos de red neuronal precompilados: alimentacion 6-bit, cabeza LM 4-bit, proyecciones de atencion y DeltaNet en INT8, conjuntos de prefill de 128 y 16 tokens y un encoder de vision INT8 de 51 grafos a 448x448 (99 MiB). El host se encarga de embeddings, normalizaciones, recurrencia DeltaNet, atencion y muestreo.

Es relevante porque demuestra que un VLM de menos de mil millones de parametros puede ejecutarse en hardware de baja potencia de una tarjeta M.2 (DX-M1, PCIe 3.0 x4) con 45,5 tokens/s en decodificacion y 243 ms de TTFT para 128 tokens. No obstante, el repo tiene 0 descargas y 0 likes y se publico el 14 de diciembre de 2026, por lo que es un artefacto muy reciente y comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con DeltaNet y encoder de vision (family Qwen3.5); grafos DXNN compilados |
| Parametros totales | 0,8B (heredados del modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens en el ejemplo de ejecucion; no se indica el maximo soportado |
| Tipos de cuantizacion | Alimentacion 6-bit, cabeza LM 4-bit, atencion y DeltaNet INT8, encoder de vision INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (libreria dxrt); tokenizer.json incluido en pack/ |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-0.8B, un modelo vision-language de 0,8B parametros. Esta variante no reentrena los pesos: los cuantiza y los convierte a grafos DXNN para la NPU DEEPX DX-M1 mediante dx-open-runtime. El reparto es hibrido: la NPU ejecuta las matrices de alimentacion (6-bit), la cabeza LM (4-bit), las proyecciones de atencion y DeltaNet (INT8) y el encoder de vision (INT8); el host ejecuta embeddings, normalizaciones, recurrencia DeltaNet, atencion y muestreo.

Los grafos suman 1,42 GiB en la NPU: 104 de decodificacion, 72 + 96 de prompt, mas 51 grafos para el encoder de vision. Se emplean conjuntos de prefill de 128 y 16 tokens. No se publican datos de entrenamiento propios (tokens, composicion, RLHF/DPO) porque es una conversion cuantizada del modelo base.

## Capacidades

- Generacion de texto en modo chat, con plantilla basada en etiquetas think (soporta el modo de razonamiento del modelo base).
- Comprension de imagen y texto (pipeline image-text-to-text); para imagenes se pasan `--embeds` y `--splice-token 248056`.
- Razonamiento de varios pasos mediante la plantilla de chat y el modo thinking.
- Ejecucion sobre NPU de borde, con prefill y decodificacion separados.
- Multilingue: no disponible (los idiomas del modelo base no se detallan en la ficha).
- Tool calling / function calling: no disponible en esta variante.
- Capacidades de agente: la model card propone un prompt para que un agente de programacion ejecute el modelo, no un soporte de herramientas dentro del modelo.

## Casos de uso

- Asistente local de borde para consultas image-text-to-text en dispositivos con NPU DX-M1: el modelo recibe una imagen (448x448) y una pregunta y responde en 45,5 tok/s, suficiente para interacciones conversacionales breves.
- Evaluacion de modelos VLM de menos de 1B en hardware no GPU: permite medir calidad (KL frente a BF16) frente a coste energetico y precio de un accelerador M.2.
- Prototipado de agentes ligeros: la model card incluye un prompt para que un agente de codigo instale y ejecute el modelo, util para pipelines de reproduccion automatica.
- Clasificacion o descripcion de imagenes en flujos de inspeccion industrial o retail con latencia contenida (encoder de vision en 57,1 ms en NPU).
- Chat de contexto corto (hasta 1024 tokens) para tareas administrativas o de soporte en entornos sin GPU.
- Investigacion sobre cuantizacion extrema en NPU: el repo compara KL/top-1 frente a BF16 (0,0201/91,9% en WikiText-2), util como referencia para tecnicas de cuantizacion 4-6 bit.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la variante cuantizada sobre DX-M1 con el modelo base BF16 y con una build anterior del runtime. No hay comparacion con otros modelos de la categoria.

| Metrica | Valor |
|---|---|
| Decodificacion (DX-M1 M.2, PCIe 3.0 x4, Ryzen 5 9600X) | 45,5 tok/s (21,99 ms/tok) |
| TTFT (128 tokens, v0.7.0) | 243 ms |
| TTFT (chat 25 tokens, build de desarrollo v0.1.0) | 115 ms |
| Grafos en NPU | 1,42 GiB (104 decodificacion, 72 + 96 prompt) |
| WikiText-2 KL / top-1 | 0,0201 / 91,9% |
| Chat KL / top-1 | 0,0174 / 96,8% |
| Answer check | 20/33 (BF16: 22/33, ninguno perdido); 2/7 con thinking, BF16: 0/7 |
| Encoder de vision 448x448 (51 grafos) | 57,1 ms NPU / 435-452 ms wall, cos 0,974-0,993 |

Las condiciones: 128 tokens de prompt + 128 tokens greedy, media de 6 ejecuciones, firmware 2.8.1, dx-open-runtime v0.5.0; los datos de KL y answers proceden de firmware 2.7.6 y una build de desarrollo de v0.1.0. El encoder de vision se compara contra PyTorch FP32.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4). Los grafos ocupan 1,42 GiB en la NPU.
- Memoria host: no disponible; el repo pesa 2,2 GB en disco (incluye pack y grafos).
- CPU: Ubuntu 26.04 x86-64 con AVX2/FMA; el host ejecuta embeddings, normas, atencion, recurrencia DeltaNet y muestreo.
- GPU: no se usa; esta variante esta disenada para NPU. No cabe en GPU consumer en este formato (los grafos DXNN son propietarios).
- Despliegue: dx-open-runtime v0.7.4 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: decode 21,99 ms/token; TTFT 243 ms con 128 tokens de prompt; 115 ms con 25 tokens en chat.
- Tiempo de carga y consumo de energia: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como referencias del mismo modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-DEEPX | 0,8B | 1024+ (ejemplo) | DXNN / dxrt | Apache 2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (base, BF16) | 0,8B | no disponible | safetensors | Apache 2.0 | citado como base |
| Otros VLM de menos de 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

A nivel de rendimiento, la variante cuantizada pierde 2 de 33 respuestas correctas respecto a BF16 (20/33 frente a 22/33) y gana en el modo thinking (2/7 frente a 0/7).

## Limitaciones y advertencias

- Requiere hardware propietario de DEEPX (DX-M1) y dx-open-runtime; no es portable a GPU ni a otros aceleradores sin conversion.
- Cuantizacion agresiva: alimentacion 6-bit y cabeza LM 4-bit. La fidelidad medida frente a BF16 es alta (KL 0,02 en WikiText-2), pero el answer check baja de 22/33 a 20/33.
- Contexto limitado: el ejemplo usa 1024 tokens; no se documenta un maximo superior. No apto para conversaciones o documentos largos.
- El encoder de vision va a 448x448 y su latencia wall es muy superior a la de la NPU (435-452 ms frente a 57,1 ms), lo que puede dominar el coste en pipelines con muchas imagenes.
- Modelo comunitario, no afiliado a DEEPX Co., Ltd. ni a Qwen; 0 descargas y 0 likes en el momento de la consulta. No hay garantia de mantenimiento.
- Idiomas y sesgos no documentados: no hay informacion sobre cobertura linguistica ni sesgos conocidos.
- Licencia Apache 2.0 (heredada de Qwen/Qwen3.5-0.8B), por lo que el uso comercial esta permitido con las obligaciones de atribucion y NOTICE; revisar las condiciones del modelo base y las marcas registradas de DEEPX.
- Riesgo de alucinacion propio de un modelo de 0,8B; conviene validar respuestas en escenarios sensibles.
- Se necesita plantilla de chat con etiquetas think para el modo de razonamiento; no se documentan utilidades de alto nivel para agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-deepx/
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalacion: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Comparativas y split host/NPU: BENCHMARKS.md (referenciado en la model card, no se incluye URL directa)
- Licencia: LICENSE y NOTICE en el repositorio del modelo
