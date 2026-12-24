# Xylolabs/Raon-1-nano-QC

## Resumen
Raon-1-nano-QC es la version cuantizada y empaquetada para la NPU Hexagon de Qualcomm del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje denso de 1,5B parametros efectivos (3,1B totales, incluyendo una tabla de embeddings por capa de 1,5B). Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm, y se distribuye en formato ONNX Runtime con el execution provider QNN para ejecutar inferencia sobre aceleradores Hexagon HTP (por ejemplo, el SoC QCS6490 DragonWing).

El modelo resuelve el despliegue en dispositivo (on-device) de un LLM conversacional con soporte de coreano e ingles, tool calling y contexto nativo de hasta 262 144 tokens, convirtiendolo en una opcion para edge computing, movilidad y sistemas embebidos con NPU. La relevancia actual reside en que reduce un modelo hibrido con atencion lineal a dos context binaries con pesos compartidos (`AR=8`/`AR=1`) que caben en un unico dominio FastRPC con `ctx_len=1024`, algo poco comun en el ecosistema de modelos abiertos para NPU.

Arquitecturalmente es un transformer hibrido de 24 capas: 18 capas de Residual Delta Attention (RDA, atencion lineal con reglas delta y estado recurrente de tamano fijo) y 6 capas de Multi-Head Latent Attention absorbida, sin RoPE (NoPE MLA), con hyper-connections mHC y embeddings por capa (PLE). Esta ficha documenta la variante QC; para detalles del modelo base conviene consultar la model card de KRAFTON/Raon-1-nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 18 capas RDA (atencion lineal delta con estado recurrente fijo) + 6 capas NoPE MLA absorbida, con Raon-mHC y embeddings por capa (PLE) |
| Parametros totales | 3,1B (incluye tabla de embeddings por capa de 1,5B) |
| Parametros activos | 1,5B efectivos (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens nativos en el modelo base; `ctx_len=1024` en los context binaries QNN de esta version QC |
| Tipos de cuantizacion | Per-channel W8A16 (QNN context binaries), LM head W8A16; estado RDA en UINT16 y cache KV latente MLA en UINT8 |
| Idiomas soportados | Coreano (ko), ingles (en), multilingue (segun tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn); el modelo base ofrece GGUF, MLX y LiteRT-LM |
| Tamano del repositorio | 13,0 GB |
| Tamano de binarios en ejecucion | 1 574,9 MB (shards + head) |
| Runtime | onnxruntime con execution provider QNN (un unico dominio FastRPC) |
| Relacion con el modelo base | Cuantizado de KRAFTON/Raon-1-nano (revision `b2ad9e4ba2e3`) |

## Arquitectura y entrenamiento
El modelo base Raon-1-nano emplea un diseno hibrido denso de 24 capas. 18 de ellas son Raon Delta Attention (RDA): atencion lineal con regla delta y gates separados de borrado y escritura, lo que mantiene un estado recurrente de tamano fijo en lugar de una cache KV que crece con el contexto. Las 6 restantes son capas de Multi-Head Latent Attention (MLA) absorbida y sin codificacion posicional rotatoria (NoPE). Sobre esta base se anaden Raon-mHC, una variante optimizada de las manifold-constrained hyper-connections de DeepSeek que reduce el coste computacional del entrenamiento, y embeddings por capa (PLE): cada capa dispone de un embedding de 256 dimensiones por token que se usa, tras el MLP, para ajustar la salida antes de propagarla.

La version QC no reentrena el modelo: convierte los pesos a per-channel W8A16 y los compila a QNN context binaries con dos configuraciones de pesos compartidos (`AR=8` y `AR=1`), estado RDA en UINT16 y cache KV latente de MLA en UINT8, todo dentro de un unico dominio FastRPC. El modelo base de KRAFTON se publica en GGUF, MLX y LiteRT-LM ademas de los formatos originales, y esta orientado a inferencia local. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades
- Generacion de texto conversacional con seguimiento de instrucciones y de contexto.
- Conversacion en coreano e ingles, con capacidades solidas en ambos idiomas.
- Tool calling dentro de conversaciones para tareas cotidianas (oficina, control movil).
- Soporte de contexto largo nativo de hasta 262 144 tokens en el modelo base (limitado a 1024 tokens en esta version QC para NPU).
- Decodificacion autoregresiva con pesos compartidos en dos modos de aceleracion (`AR=8` y `AR=1`).
- Ejecucion en dispositivo sobre NPU Hexagon HTP mediante onnxruntime-qnn y FastRPC.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Asistentes conversacionales on-device en espanol-koreano/ingles: el modelo gestiona dialogos multi-turno en coreano e ingles; en esta version QC el contexto se limita a 1024 tokens, suficiente para turnos cortos en dispositivos moviles con NPU.
- Automatizacion de tareas de oficina con tool calling: el modelo puede invocar funciones para crear eventos, enviar correos o consultar datos, integrándose en un agente local sobre el SoC del dispositivo.
- Control de dispositivos moviles por voz/texto: el soporte de tool calling y el despliegue en NPU Hexagon lo hacen adecuado para asistentes embebidos en smartphones y terminos industriales con QCS6490 o similares.
- Procesamiento de documentos largos (con el modelo base): sus 262 144 tokens de contexto permiten resumir y responder preguntas sobre contratos, manuales o informes extensos en local sin enviar datos a la nube.
- Chatbots de atencion al cliente multilingues: combinacion coreano-ingles con baja latencia en hardware edge, util para kioscos y puntos de venta con conectividad limitada.
- Generacion de codigo asistida en entornos embebidos: el modelo, de 1,5B parametros efectivos, puede autocompletar y explicar fragmentos de codigo en local; la version QC permite ejecutarlo en el propio dispositivo para evitar dependencias de red.
- Prototipado e investigacion en NPU: util como referencia para medir rendimiento de modelos hibridos cuantizados en Hexagon HTP (prefill y decode) y validar pipelines onnxruntime-qnn.
- Resumen y extraccion de informacion en dispositivos con recursos limitados: con 363 MB de RSS y 1,57 GB de binarios, cabe en dispositivos con memoria moderada.

## Benchmarks y rendimiento
Los unicos datos publicados corresponden a la version QC en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128`/`tg32`, `ctx_len=1024`, pesos compartidos `AR=8`/`AR=1`):

| Hardware | Precision | Binarios (shards+head) | Prefill (`pp128`, `AR=1` / `AR=8`) | Decode (`tg32`) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 + W8 head | 1 574,9 MB | 6,81 / 30,61 tok/s | 5,31 tok/s | 363 MB / 46,9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del modelo base menciona comparativas frente a modelos abiertos de tamano similar en instrucciones, seguimiento de contexto y conversacion en coreano, pero sin cifras en el texto proporcionado.

## Requisitos de hardware
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (validado en QCS6490 DragonWing). No se documenta ejecucion en GPU convencional con estos binarios QNN.
- VRAM/RAM: 1 574,9 MB de binarios (shards + head) y 363 MB de RSS medidos en el QCS6490; se recomienda al menos 2 GB de memoria libre para el runtime y el tokenizador.
- GPU recomendadas: no aplica; esta version esta compilada para Hexagon NPU. Para GPU o CPU conviene usar el modelo base en GGUF, MLX o LiteRT-LM.
- Cabe en hardware consumer/edge: si, en placas con QCS6490 u otros SoC con Hexagon HTP compatible; no esta pensado para RTX 4090, A100 o H100.
- Opciones de despliegue: script `run_raon_qcs6490.py` incluido en el repo, con `onnxruntime` y `onnxruntime-qnn`; el modelo base soporta llama.cpp/Ollama (GGUF), MLX y LiteRT-LM.
- Latencia y throughput: prefill de 6,81 tok/s (`AR=1`) y 30,61 tok/s (`AR=8`) para `pp128`; decode de 5,31 tok/s para `tg32`; temperatura de 46,9 °C.
- Requisitos de software: `pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-QC | 1,5B efectivos (3,1B totales) | 1024 tokens en QNN (262 144 en el base) | ONNX/QNN para Hexagon NPU | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| KRAFTON/Raon-1-nano | 1,5B efectivos (3,1B totales) | 262 144 tokens | Pesos originales, GGUF, MLX, LiteRT-LM | Apache 2.0 | Hugging Face |
| Modelos abiertos de ~1,5B (p. ej., Qwen2.5-1.5B, Llama-3.2-1B) | ~1-1,5B | 32k-128k tipicamente | GGUF, safetensors, etc. | Apache 2.0 / licencias especificas | Amplia disponibilidad |

La comparativa cuantitativa de rendimiento frente a modelos de tamano similar no esta disponible en la informacion proporcionada. La principal diferencia de la version QC es el formato QNN y la ventana reducida a 1024 tokens para encajar en el dominio FastRPC del Hexagon.

## Limitaciones y advertencias
- Contexto reducido en esta version: los context binaries QNN usan `ctx_len=1024`, muy por debajo de los 262 144 tokens nativos del modelo base; no sirve para documentos largos sin recompilar.
- Cobertura de idiomas: coreano e ingles principalmente; el rendimiento en espanol no esta documentado y el tag "multilingual" no garantiza calidad uniforme.
- Riesgo de alucinacion: al ser un modelo de 1,5B efectivos, la fidelidad factual en tareas abiertas puede degradarse; conviene validar salidas en produccion.
- Cuantizacion W8A16: puede producir perdida de calidad frente al modelo base en tareas sensibles; no se publican evaluaciones comparativas de calidad.
- Sesgos: no hay informacion sobre sesgos en la model card; se recomienda evaluacion propia por dominio.
- Licencia Apache 2.0: permite uso comercial, pero requiere conservar avisos y NOTICE; el proyecto es comunitario e independiente de Qualcomm, y las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Dependencia de hardware: los binarios QNN solo funcionan en NPU Hexagon compatible; no son portables a GPU o CPU sin el modelo base.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la ficha, creado el 2026-12-20; probablemente poco probado en produccion.
- Requiere `tokenizers<1` y versiones concretas de onnxruntime-qnn; posibles incompatibilidades de entorno.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-QC
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Revision base: https://huggingface.co/KRAFTON/Raon-1-nano/tree/b2ad9e4ba2e3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/raon-1-nano-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets/quantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- KRAFTON AI: https://krafton.ai/en/
- Perfil de KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- X/Twitter de KRAFTON AI: https://x.com/Krafton_AI
- Comunidad Discord: https://discord.gg/sDG7mmZPnc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado en tags: arXiv:2605.28207 (identificador presente en los tags; no se ha podido verificar el contenido)
