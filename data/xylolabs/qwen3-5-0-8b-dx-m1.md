# Xylolabs/Qwen3.5-0.8B-DX-M1

## Resumen

Qwen3.5-0.8B-DX-M1 es una compilación cuantizada y empaquetada del modelo base Qwen/Qwen3.5-0.8B (revisión `2fc06364715b`), publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. El repositorio no contiene pesos en formato convencional, sino grafos DXNN (formato propietario de la NPU DX-M1) junto con un paquete de tokenizador y un codificador de visión de 51 grafos, orientados a inferencia multimodal de bajo consumo en el borde.

El modelo resuelve el problema de desplegar un modelo visión-lenguaje de 0,8 mil millones de parámetros en hardware NPU de borde con memoria y cómputo limitados: la carga de trabajo se reparte entre los grafos descargados a la NPU (feed-forward en 6 bits, cabeza LM en 4 bits, atención y proyecciones DeltaNet en INT8, más el codificador de visión en INT8) y el host, que ejecuta embeddings, normalizaciones, recurrencia DeltaNet, atención y muestreo. El repositorio ocupa 2,2 GB e incluye conjuntos de prefill de 128 y 16 tokens.

Su relevancia actual es la combinación de licencia Apache 2.0, compatibilidad con el pipeline `image-text-to-text` y medidas de rendimiento publicadas sobre una tarjeta DX-M1 M.2 (PCIe 3.0 x4): 45,5 tok/s en decodificación, 243 ms de TTFT con prompt de 128 tokens y 57,1 ms en NPU para el codificador de visión a 448x448. Es un proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet (modelo base Qwen3.5-0.8B); grafos DXNN para NPU DX-M1 con partición host/NPU |
| Parametros totales | 0,8B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | No fijada en la ficha; los ejemplos de ejecución usan `--ctx 1024`, los conjuntos de prefill son de 128 y 16 tokens y la ventana nativa del modelo base no está indicada en la información disponible |
| Tipos de cuantizacion | Feed-forward 6-bit, cabeza LM 4-bit, atención y proyecciones DeltaNet INT8, codificador de visión INT8 (51 grafos, 99 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-0.8B; ver NOTICE) |
| Formato de pesos | Grafos DXNN (librería `dxrt`), paquete de tokenizador `pack/tokenizer.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha no documenta entrenamiento propio: el artefacto es una cuantización y compilación del modelo Qwen/Qwen3.5-0.8B, con relación `base_model_relation: quantized`. La arquitectura del modelo base combina atención con capas DeltaNet, según se deduce de la partición descrita por el autor (el host ejecuta la recurrencia DeltaNet y la atención, mientras la NPU ejecuta las proyecciones asociadas en INT8).

El reparto de ejecución es explícito: la NPU DX-M1 ejecuta los grafos de feed-forward (6 bits), la cabeza LM (4 bits), las proyecciones de atención y DeltaNet (INT8), los conjuntos de prefill de 128 y 16 tokens y el codificador de visión de 448x448 (51 grafos, 99 MiB); el host se encarga de embeddings, normalizaciones, recurrencia DeltaNet, atención y muestreo. No se informa del número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, al tratarse de una redistribución cuantizada y no de un entrenamiento nuevo.

## Capacidades

- Generación de texto en modo conversacional con plantilla de chat (`<|im_start|>` / `<|im_end|>`) y modo de razonamiento opcional, con etiquetas think insertadas en el prompt.
- Razonamiento multi-paso: el autor reporta mejora en la comprobación de respuestas con el modo de pensamiento activado (2/7 frente a 0/7 del modelo BF16 en su prueba de respuesta).
- Comprensión de imágenes y texto: pipeline `image-text-to-text`, con codificador de visión a 448x448 (coseno 0,974-0,993 frente a PyTorch FP32) mediante `--embeds` y `--splice-token 248056`.
- Generación de código y matemáticas: capacidades heredadas del modelo base Qwen3.5, no verificadas de forma específica en los benchmarks publicados en la ficha.
- Multilingüismo: no disponible; los idiomas soportados no se detallan.
- Tool calling y agentes: no se documenta soporte explícito en la información disponible.
- Ejecución acelerada con decodificación codiciosa (greedy), prefill opcional y control de hilos y espera activa (`--threads`, `--fast`, `--spin-us`).

## Casos de uso

- Automatización en el borde con visión: descripción o respuesta a preguntas sobre imágenes de 448x448 capturadas por sensores, con el codificador de visión ejecutándose en la NPU en 57,1 ms y el modelo de texto en el mismo dispositivo.
- Asistentes locales embebidos: despliegue de un chatbot de 0,8B sobre una NPU DX-M1 M.2 en un mini-PC o equipo industrial, con TTFT de 243 ms para prompts de 128 tokens y 45,5 tok/s de decodificación.
- Clasificación y extracción de información en flujos de inspección: identificar objetos o texto en imágenes de productos y devolver una respuesta estructurada en texto, dentro del pipeline `image-text-to-text`.
- Procesamiento de documentación escaneada: combinar el codificador de visión con el modo de conversación para transcribir o resumir contenido visual sin salir del dispositivo.
- Prototipado de aplicaciones de visión-lenguaje en Python: usar `dx_open_vlm` con los grafos y el tokenizador empaquetados para validar prompts y cuantización antes de portar a producción.
- Evaluación de cuantización de bajo bit: comparar la salida de los grafos 6-bit/4-bit del feed-forward y la cabeza con el modelo BF16 usando las métricas KL y top-1 publicadas (WikiText-2: 0,0201 / 91,9%; chat: 0,0174 / 96,8%).
- Integración en pipelines automatizados de instalación: la guía de inicio rápido permite que un agente de código descargue el modelo, instale `dx-open-runtime` v0.7.2 y ejecute el ejemplo de capital de Francia sin intervención manual.

## Benchmarks y rendimiento

Datos publicados por el autor sobre DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, firmware 2.8.1 y `dx-open-runtime` v0.5.0 para decodificación (media de 6 ejecuciones, prompt de 128 tokens de WikiText-2 más 128 tokens greedy); KL y respuestas con firmware 2.7.6 y build de desarrollo de v0.1.0; codificador de visión con firmware 2.7.6 frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decodificacion | 45,5 tok/s (21,99 ms/tok) |
| TTFT, prompt de 128 tokens (`dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 243 ms |
| TTFT, chat de 25 tokens (build de desarrollo v0.1.0) | 115 ms |
| Grafos NPU | 1,42 GiB (104 grafos de decodificación, 72 + 96 de prompt) |
| WikiText-2 KL / top-1 | 0,0201 / 91,9% |
| Chat KL / top-1 | 0,0174 / 96,8% |
| Comprobacion de respuestas | 20/33 (BF16: 22/33, ninguno perdido); 2/7 con pensamiento activado (BF16: 0/7) |
| Codificador de vision (448x448, `vision/`, 51 grafos) | 57,1 ms NPU / 435-452 ms de reloj (`99 MiB`, cos 0,974-0,993) |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador objetivo: NPU DEEPX DX-M1, en formato M.2 (PCIe 3.0 x4), con driver `dxm1-open` 3.2.2 o superior y firmware compatible (se midió con 2.8.1 y 2.7.6).
- Memoria de los grafos en NPU: 1,42 GiB para el conjunto completo (104 grafos de decodificación, 72 + 96 de prompt) más 99 MiB del codificador de visión.
- Host: Ubuntu 26.04 x86-64 con AVX2/FMA; el ejemplo usa 4 hilos (`--threads 4`).
- GPU convencional: no es necesaria ni está soportada por este artefacto; el sistema de ejecución es `dxrt` / `dx-open-runtime`. No hay datos sobre ejecución en RTX 4090, A100 o H100.
- Opciones de despliegue: `dx-open-runtime` v0.7.2 con `dx_open_vlm`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 45,5 tok/s de decodificación, 243 ms de TTFT con 128 tokens de prompt, 115 ms de TTFT con chat de 25 tokens y 57,1 ms en NPU para la codificación de visión (435-452 ms de tiempo de reloj).
- Instalación: script `install.sh --prebuilt --version v0.7.2`, `uv` 0.14.0 y descarga del repositorio (2,2 GB) mediante `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-DX-M1 | 0,8B | no disponible (ejemplos con `--ctx 1024`) | 45,5 tok/s en DX-M1; WikiText-2 top-1 91,9% | Apache 2.0 | Hugging Face, libreria `dxrt` |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible en la informacion | 22/33 en comprobacion de respuestas BF16; 0/7 con pensamiento | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-DEEPX (mismo proyecto, version previa/anterior en el repo de Xylolabs) | 0,8B | no disponible | Metricas del firmware 2.7.6 y v0.1.0 en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas comparables en NPU de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros modelos cuantizados para NPU en la información proporcionada.

## Limitaciones y advertencias

- Artefacto ligado a hardware: solo se ejecuta en NPU DEEPX DX-M1 con `dx-open-runtime`; no hay pesos en safetensors ni GGUF para otros aceleradores.
- Fidelidad de la cuantización: la comprobación de respuestas baja de 22/33 en BF16 a 20/33 en el artefacto cuantizado; para producción conviene validar la tarea concreta frente al modelo base.
- Divergencia respecto al modelo base: los KL publicados (0,0201 en WikiText-2 y 0,0174 en chat) implican diferencias de distribución en la salida; no se garantiza equivalencia token a token.
- Modo de pensamiento: con pensamiento activado se reportan 2/7 aciertos, aunque el autor señala que las etiquetas think están soportadas en el prompt; el comportamiento no está validado de forma extensa.
- Idiomas y sesgos: no se documentan los idiomas soportados ni sesgos conocidos del modelo base en la información disponible.
- Comportamiento del codificador de visión: el coseno frente a PyTorch FP32 varía entre 0,974 y 0,993, y el tiempo total de 435-452 ms es muy superior al tiempo en NPU (57,1 ms), por lo que el cuello de botella principal está en el host.
- Contexto: los ejemplos usan `--ctx 1024`; el límite real de contexto del modelo base no se indica en la ficha.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el LICENSE y el NOTICE procedentes de Qwen/Qwen3.5-0.8B.
- Marcas: DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.; el proyecto es comunitario e independiente, no está respaldado por dicha empresa.
- Sin historial de uso: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad que valide el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Runtime abierto dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación (v0.7.2): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Documento BENCHMARKS.md del repositorio: citado en la model card, no se enlaza una URL concreta en la información disponible
- Repositorio tensix-bfp-gptq (recursos de imagen de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Instalador de uv 0.14.0: https://astral.sh/uv/0.14.0/install.sh
