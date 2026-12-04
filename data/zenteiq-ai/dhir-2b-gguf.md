# zenteiq-ai/Dhir-2B-GGUF

## Resumen

Dhir 2B es un modelo de lenguaje de 2.030 millones de parametros desarrollado por ZenteiQ, orientado a conversacion multilingue en ingles y once idiomas indicos (hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punyabi y oriya). Forma parte de la familia BrahmAI y esta pensado explicitamente para despliegue en el borde: moviles, chips embebidos y portatiles sin GPU. El repositorio que nos ocupa, `zenteiq-ai/Dhir-2B-GGUF`, es la distribucion cuantizada del modelo base `zenteiq-ai/Dhir-2B` en formato GGUF para llama.cpp.

La relevancia actual del modelo radica en su tamano contenido y su ventana de contexto de 16.384 tokens, combinados con una licencia Apache 2.0 sin restricciones para uso comercial. El repositorio ofrece cinco builds que van desde BF16 (4,1 GB) hasta Q4_0 con matriz de importancia (1,2 GB), incluyendo una variante especifica para la NPU Hexagon de Qualcomm Snapdragon y soporte para backends Vulkan y OpenVINO de Intel (Arc, Core Ultra, Xeon).

La ficha se centra en la version GGUF, pero conviene tener presente que el modelo original Dhir-2B es la referencia de pesos completos y que existe un hermano mayor, Dhir-5B-A1.7B, con arquitectura MoE (5,1B parametros totales, 1,7B activos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de atencion no disponible) |
| Parametros totales | 2.030.167.040 (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q4_0, Q4_0 con matriz de importancia (`imat-pure`, embedding Q6_K) |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, pa, or |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales del modelo base presumiblemente safetensors (no confirmado en la informacion disponible) |
| Tamano de los artefactos | BF16 4,1 GB; Q8_0 2,2 GB; Q4_K_M 1,3 GB; Q4_0 1,3 GB; Q4_0-imat-pure 1,2 GB |
| Modelo base | zenteiq-ai/Dhir-2B |
| Familia | BrahmAI (ZenteiQ) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que es un transformer de 2B parametros con 16.384 tokens de contexto. No se especifica si emplea atencion con RoPE, GQA, sliding window u otras variantes, ni el numero de capas, dimensiones ocultas o cabezas de atencion. Tampoco se documenta el volumen de tokens de entrenamiento, la composicion del corpus (proporcion de ingles frente a idiomas indicos), ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Toda esta informacion debe considerarse "no disponible" a partir de la documentacion publica del repositorio GGUF.

La innovacion tecnica destacable en este repositorio no esta en el modelo sino en el empaquetado: se ofrecen builds especificos para aceleradores concretos. El fichero `Q4_0-imat-pure` almacena todas las matrices en Q4_0 con una matriz de importancia calculada, y usa embedding de tokens en Q6_K; esta construccion es la unica compatible con el backend Hexagon de Snapdragon, que no soporta cuantizaciones K-quant como Q4_K_M. Ademas, la documentacion guia la compilacion de llama.cpp con backends CUDA, Vulkan (Intel Arc e integradas) y OpenVINO (CPU, GPU Arc y NPU AI Boost de Core Ultra). Hasta que el soporte de Dhir se fusione en el llama.cpp upstream, es necesario compilar desde la rama `dhir-support` del fork `zenteiq-research/llama.cpp`.

## Capacidades

- Generacion de texto y conversacion multiturno en ingles y diez idiomas indicos.
- Razonamiento basico y respuesta a instrucciones (no se documenta modo thinking explicito).
- Soporte de plantilla de chat compatible con `--jinja` en llama.cpp, lo que habilita el formato de mensajes estructurado.
- Servidor compatible con la API de OpenAI a traves de `llama-server`, lo que facilita integracion con clientes existentes.
- Capacidades multilingues nativas para el bloque indico (hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punyabi, oriya).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.
- Orientado a despliegue en el borde con requisitos de memoria muy reducidos (1,2-4,1 GB segun cuantizacion).

## Casos de uso

- Asistentes conversacionales en dispositivos moviles sin conexion: el build Q4_K_M (1,3 GB) o Q4_0-imat-pure (1,2 GB) cabe en la memoria de un telefono de gama media y permite conversacion en hindi, tamil o bengali sin enviar datos a la nube, relevante por privacidad y por conectividad intermitente.
- Traduccion y atencion al cliente en idiomas indicos: con 16.384 tokens de contexto se pueden mantener conversaciones multiturno con historial largo en marathi, telugu o gujarati, un nicho poco cubierto por modelos generalistas de este tamano.
- Procesamiento en chips embebidos y kioscos: el build `Q4_0-imat-pure` esta pensado para la NPU Hexagon de Snapdragon y tambien funciona bien en CPU Arm, lo que permite integrar el modelo en terminales punto de venta, totems o dispositivos IoT con presupuesto de memoria inferior a 2 GB.
- Despliegue en portatiles sin GPU: con Q8_0 (2,2 GB) se obtiene una calidad casi identica al BF16 original y se ejecuta en CPU con llama.cpp, util para prototipado y demos en entornos de desarrollo sin acelerador.
- Aceleracion en hardware Intel: mediante el backend OpenVINO se puede ejecutar en la NPU AI Boost de Intel Core Ultra o en GPU Arc integradas, lo que permite prototipos de asistentes locales en portatiles empresariales con consumo contenido.
- Generacion de contenido y resumenes en ingles e idiomas indicos: el modelo puede redactar respuestas, resumir documentos cortos o generar borradores en ingles y en lenguas indicas con un coste de inferencia minimo, adecuado para pipelines de bajo presupuesto.
- Servicio interno compatible con OpenAI: `llama-server` expone un endpoint OpenAI-compatible en el puerto 8080, de modo que se puede sustituir una API en la nube por este modelo local para tareas de chat sencillas sin cambiar el codigo cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, MMLU-Pro ni evaluaciones multilingues tipo IndicMMLU o MILU. Tampoco se aportan mediciones de latencia o throughput mas alla de la sugerencia de usar `llama-bench` con `-p 1024 -n 128 -r 3` para medirlos en el propio hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo ocupa aproximadamente el tamano del fichero GGUF mas overhead de contexto. Q4_K_M ~1,3 GB, Q8_0 ~2,2 GB, BF16 ~4,1 GB.
- GPU recomendadas: no se especifican minimos. La documentacion cubre CUDA (NVIDIA), Vulkan (Intel Arc e integradas) y OpenVINO (CPU, GPU Arc, NPU AI Boost de Core Ultra).
- Cabe en GPU consumer: si, practicamente cualquier GPU con 4 GB o mas puede alojar el build BF16; con Q4_K_M basta con 2 GB de VRAM. Tambien cabe en iGPU y en NPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), compilando desde la rama `dhir-support` del fork `zenteiq-research/llama.cpp` o usando binarios precompilados de llama.cpp Releases. Backends: CUDA, Vulkan, OpenVINO. No se documenta soporte de vLLM, TGI, Ollama ni SGLang en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card sugiere medirlos con `llama-bench` en el hardware objetivo. En CPU se recomienda ajustar `-t` al numero de nucleos de rendimiento y `-tb` al total de nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Dhir-2B-GGUF | 2,03B | 16.384 | en + 10 indicos | Apache 2.0 | GGUF |
| Dhir-5B-A1.7B-GGUF (misma familia) | 5,1B totales / 1,7B activos (MoE) | no disponible | no disponible | Apache 2.0 (presumible) | GGUF |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | multilingue amplio | Apache 2.0 | safetensors, GGUF |
| Gemma 2 2B | 2,6B | 8.192 | multilingue amplio | Gemma license | safetensors, GGUF |

La comparacion con Qwen2.5 y Gemma 2 se ofrece como referencia de categoria (modelos de 1,5-3B con despliegue en el borde), pero no se dispone de cifras de rendimiento comparativas para Dhir-2B en la informacion proporcionada. La ventaja diferencial de Dhir-2B es la cobertura nativa de diez idiomas indicos y los builds especificos para NPU Hexagon y OpenVINO, que sus competidores no ofrecen de forma oficial.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero un modelo de 2B entrenado con corpus no detallado tiende a presentar sesgos culturales y de genero; se recomienda evaluacion especifica antes de produccion.
- Riesgo de alucinacion elevado por el tamano reducido del modelo; no es adecuado para tareas que requieran precision factual alta sin verificacion posterior.
- La ventana de contexto es de 16.384 tokens, inferior a la de modelos contemporaneos de su categoria (Qwen2.5 ofrece 32.768).
- Cobertura linguistica limitada a ingles y once idiomas indicos; no se documenta rendimiento en castellano ni en otras lenguas europeas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocacion de funciones.
- El soporte en llama.cpp upstream aun no esta fusionado; es necesario compilar desde el fork `zenteiq-research/llama.cpp` o usar binarios que incluyan la rama `dhir-support`, lo que anade friccion operativa.
- El backend Hexagon solo admite el build `Q4_0-imat-pure`; los K-quants como Q4_K_M no funcionan en esa NPU.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base, no documentada en la informacion disponible.
- No se han publicado evaluaciones de seguridad, red teaming ni filtros de contenido; en produccion habria que anadir moderacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zenteiq-ai/Dhir-2B-GGUF
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
- Modelo hermano MoE: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-GGUF
- Web de ZenteiQ: https://www.zenteiq.ai
- Ficha en AIKosh: https://aikosh.indiaai.gov.in/home/models/details/dhir_2b.html
- Fork de llama.cpp con soporte Dhir: https://github.com/zenteiq-research/llama.cpp
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Guia de build Vulkan: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md#vulkan
- Guia de build OpenVINO: https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md#build-instructions
