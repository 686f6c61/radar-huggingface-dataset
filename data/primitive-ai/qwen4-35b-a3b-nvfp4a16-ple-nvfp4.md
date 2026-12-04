# primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4 es una compilacion cuantizada del modelo multimodal Qwen4-35B-A3B publicado por Qwen (Alibaba). La desarrolla el usuario primitive-ai y aplica cuantizacion NVFP4 a los pesos de los 256 expertos enrutados de cada una de las 40 capas, manteniendo las activaciones en BF16 (esquema W4A16). Ademas, la tabla de embeddings n-grama de 20.000 millones de parametros tambien se almacena en NVFP4. El resto del modelo (atencion, expertos compartidos, routers, hiperconexiones, capa MTP, embeddings, LM head y codificador de vision) permanece en BF16 y es identico byte a byte a la version original.

El objetivo es reducir el peso del checkpoint de 113,65 GB a 37,91 GB, permitiendo servir el modelo en una sola GPU de 96 GB (RTX PRO 6000 Blackwell) con una ventana de contexto de 32.768 tokens y un pool de KV cache de 4.434.027 tokens, frente a los 1.331.415 tokens posibles con la version BF16. La deriva medida respecto a BF16 es de +21,00e-3 nats por token con un acuerdo top-1 del 94,5%, manteniendo practicamente intactas las puntuaciones de conocimiento (92,1) y con una ligera perdida en tool calling (81,7 frente a 83,1).

Arquitectonicamente se trata de un modelo MoE hibrido con 30 capas de atencion lineal Gated DeltaNet y 10 capas de atencion dispersa, con 35.000 millones de parametros totales, 3.000 millones activos, una tabla n-grama de 20.000 millones y una capa MTP de 2.000 millones. La licencia es Apache 2.0 y el formato es compatible con vLLM a traves de compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas Gated DeltaNet linear-attention + 10 capas sparse-attention), 40 capas, 256 expertos enrutados top-8 + 1 experto compartido por capa, 4-stream hyper-connections, capa MTP |
| Parametros totales | 46.583.032.467 (segun safetensors); 35B del modelo base + 20B tabla n-grama + 2B capa MTP |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de despliegue; pool de KV cache de 4.434.027 tokens en una tarjeta de 96 GB |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 por cada 16 valores y escala global FP32) para expertos enrutados (W4A16) y tabla n-grama; BF16 para el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida de 40 capas: 30 capas de atencion lineal Gated DeltaNet y 10 capas de atencion dispersa. Cada capa contiene 256 expertos enrutados con activacion top-8 y un experto compartido. Incorpora 4-stream hyper-connections, una capa de decodificacion especulativa MTP (multi-token prediction) y un codificador de vision de 27 bloques que habilita la modalidad image-text-to-text. La tabla de embeddings n-grama anade 20.000 millones de parametros, lo que explica que el recuento total en safetensors (46,58B) supere los 35B nominales del modelo.

Esta compilacion concreta no reentrena el modelo: parte de los pesos publicados por Qwen y aplica cuantizacion NVFP4 unicamente a los pesos de los expertos enrutados (gate, up, down en las 40 capas) y a la tabla n-grama, que se cuantiza desde la tabla BF16 original. Las activaciones se mantienen en BF16, de ahi la designacion W4A16. El resto de modulos permanece en BF16 sin alteracion. El checkpoint se empaqueta con compressed-tensors para su carga en vLLM. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (parsers `qwen4` de razonamiento en vLLM).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision de 27 bloques.
- Tool calling y function calling, con parser dedicado y auto-tool-choice en vLLM.
- Razonamiento multi-paso y uso como agente, con soporte de decodificacion especulativa MTP de 3 tokens borrador.
- Capacidad de abstenerse (metrica "abstain" de 67,5 en la suite del autor).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking con presupuesto de tokens configurable (16.384 tokens en las mediciones del autor).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, tickets, fotos de producto) gracias al pipeline image-text-to-text y a una ventana de 32.768 tokens, con un pool de KV cache que permite mantener muchas sesiones concurrentes en una sola GPU.
- Agente con tool calling en produccion: el soporte nativo de parser de tool calls y auto-tool-choice en vLLM permite integrarlo en orquestadores de agentes que consulten APIs, bases de datos o servicios internos, con decodificacion especulativa MTP para reducir latencia.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre documentos escaneados, facturas o formularios, combinando vision y contexto largo para procesar varias paginas por peticion.
- Asistente de codigo y razonamiento tecnico: el modo thinking con presupuesto de tokens permite resolver problemas de matematicas y logica paso a paso, adecuado para entornos de desarrollo asistido.
- Despliegue en una sola GPU de 96 GB: gracias a los 37,91 GB del checkpoint, cabe en una RTX PRO 6000 Blackwell con margen para KV cache y alcanza 1.002 tok/s a concurrencia 32 y 157,9 tok/s en flujo unico, lo que lo hace viable para servicios de inferencia de coste contenido.
- Clasificacion y enrutamiento con abstención: la metrica de abstención (67,5) sugiere utilidad en tareas donde el modelo debe declinar responder cuando no tiene informacion, como triaje de soporte o moderacion asistida.
- Prototipado e investigacion: al ser Apache 2.0 y caber en una sola tarjeta profesional, sirve para experimentacion con modelos MoE multimodales sin infraestructura multi-GPU.

## Benchmarks y rendimiento

Mediciones del autor sobre una RTX PRO 6000 Blackwell (96 GB), con thinking activado, temperatura 0,6 / top_p 0,95 / top_k 20, presupuesto de 16.384 tokens y concurrencia 32. La suite de conocimiento tiene 1.170 items y la de tool calling 200 items. El throughput es 8K entrada / 512 salida en una tarjeta, sin prefix cache.

| Build | Formato | Tamano | Deriva (x10^-3 nats/token) | Acuerdo top-1 | Conocimiento | Tool call | Abstain | Finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release de Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 99,6% | 139,0 | 700 |
| NVFP4, tabla NVFP4 (W4A4) | NVFP4 W4A4 expertos, tabla NVFP4, resto BF16 | 37,92 GB | +34,01 | 93,5% | 92,6 | 82,1 | 68,3 | 99,7% | 148,2 | 1.073 |
| Este repo (W4A16) | NVFP4 W4A16 expertos, tabla NVFP4, resto BF16 | 37,91 GB | +21,00 | 94,5% | 92,1 | 81,7 | 67,5 | 99,6% | 157,9 | 1.002 |
| Mixto NVFP4/FP8 | FP8 W8A8 expertos en capas 10-29, NVFP4 W4A16 en el resto, tabla NVFP4 | 45,02 GB | +12,67 | 95,1% | 92,4 | 82,3 | 66,7 | 99,6% | 157,8 | 962 |

La deriva y el acuerdo top-1 se calculan sobre 400 trazas (142.894 tokens de completion); el error estandar por traza es 1,53 para esta build. El tool calling se mide con tres ejecuciones por build y variaciones de hasta 4,0 puntos en la puntuacion agrupada entre ejecuciones del mismo build. El conocimiento se mide con una sola ejecucion por build.

## Requisitos de hardware

- VRAM estimada para inferencia: 37,91 GB de pesos; con `--gpu-memory-utilization 0.92` en una GPU de 96 GB quedan unos 50 GB para KV cache (4.434.027 tokens con KV cache NVFP4). La tabla n-grama puede mantenerse en memoria de host (unos 11,5 GB) segun el autor.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la tarjeta de referencia medida; cualquier GPU con al menos 48 GB de VRAM puede alojar los pesos, aunque el pool de KV cache se reduce proporcionalmente.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni de 32 GB sin cuantizacion adicional no documentada en esta ficha; se requiere al menos una GPU profesional de 48 GB o superior.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (receta oficial de Qwen), soporte de compressed-tensors, parser de razonamiento `qwen4`, parser de tool calls `qwen4` y decodificacion especulativa MTP con 3 tokens borrador. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 157,9 tok/s en flujo unico y 1.002 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, frente a 139,0 y 700 del release BF16 en la misma tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B NVFP4 W4A16) | 35B (3B activos) + 20B tabla n-grama + 2B MTP | 32.768 tokens configurados | NVFP4 W4A16, 37,91 GB | Apache 2.0 | Deriva +21,00e-3, 1.002 tok/s @32 |
| Qwen4-35B-A3B BF16 (release original) | 35B (3B activos) | no disponible | BF16, 113,65 GB | Apache 2.0 | Referencia de calidad, 700 tok/s @32 |
| Qwen4-35B-A3B NVFP4 W4A4 | 35B (3B activos) | no disponible | NVFP4 W4A4, 37,92 GB | Apache 2.0 | Deriva +34,01e-3, 1.073 tok/s @32 |
| Qwen4-35B-A3B mixto NVFP4/FP8 | 35B (3B activos) | no disponible | FP8 + NVFP4, 45,02 GB | Apache 2.0 | Deriva +12,67e-3, 962 tok/s @32 |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes (por ejemplo, alternativas MoE de rango similar) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una deriva de +21,00e-3 nats por token respecto a BF16 y un acuerdo top-1 del 94,5%, lo que implica degradacion medible en la distribucion de probabilidad aunque las puntuaciones agregadas se mantengan.
- El tool calling baja de 83,1 a 81,7 puntos respecto a BF16; el autor advierte que ejecuciones del mismo build pueden diferir hasta 4,0 puntos, por lo que diferencias pequenas no son concluyentes.
- La metrica de conocimiento se basa en una sola ejecucion por build, sin intervalo de confianza reportado.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en esta build.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Requiere la imagen de vLLM `vllm/vllm-openai:qwen4` y `--trust-remote-code`; no se documenta compatibilidad con otros runtimes.
- El rendimiento medido corresponde a una unica GPU RTX PRO 6000 Blackwell; en hardware distinto el throughput y el pool de KV cache variaran.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen4-35B-A3B y de los datos de entrenamiento originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 W4A4 con tabla NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4
- Build mixto NVFP4/FP8 con tabla NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4
- Build NVFP4A16 con tabla FP8 de Qwen: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Sitio del autor: https://primitive.com
