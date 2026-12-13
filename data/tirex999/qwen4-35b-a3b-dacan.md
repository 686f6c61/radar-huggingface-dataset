# tirex999/Qwen4-35B-A3B-DACAN

## Resumen

Qwen4-35B-A3B-DACAN es una cuantización del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario tirex999 bajo el alias "Higgins Face 35B". Se trata de un modelo de arquitectura MoE (mixture of experts) con 40 capas y 256 expertos enrutables por capa, activando top-8, empaquetado en formato GGUF para su uso con el motor de inferencia DACAN del mismo autor. El paquete combina cuantización NVFP4 para las matrices de expertos (gate/up/down) y Q8_0 para las proyecciones densas, embeddings y salida, con una tabla PLE (probablemente positional/lookup embedding) almacenada en Q8_0 y apta para residir en memoria del sistema.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo: según las mediciones del autor, funciona en dos RTX 2080 Ti de 22 GB o incluso en una sola tarjeta de 22 GB con contexto extendido mediante offload a RAM. No es una versión oficial de Qwen ni un GGUF estándar de llama.cpp: requiere un motor que soporte la arquitectura `qwen4exp`, el tokenizador `qwen4` (BPE con ignore_merges), NVFP4 y las escalas por experto, lo que limita su interoperabilidad al ecosistema DACAN.

La relevancia actual radica en que demuestra una ruta de cuantización mixta (NVFP4 + Q8_0) para MoE de grano fino, con decodificación especulativa mediante una cabeza MTP separada y con advertencias explícitas sobre fallos de tool calling y contaminación con caracteres CJK en texto ruso. La licencia es Apache 2.0 para la base y el cuantizado, con la salvedad de que los expertos NVFP4 quedan bajo NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, 40 capas, 256 expertos enrutables por capa, top-8; arquitectura de motor `qwen4exp` |
| Parametros totales | 55.518.096.512 (dato de safetensors del repo); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | 1.048.576 tokens (metadatos nativos, no medidos); en la practica limitado por VRAM/RAM |
| Tipos de cuantizacion | NVFP4 (expertos gate/up/down con escala FP32 por matriz), Q8_0 (PLE, proyecciones densas, embeddings, salida), BF16/F16/F32 en tensores sensibles |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 (base y cuantizado); NVFP4 expertos bajo NVIDIA Open Model License; formato y flags DACAN bajo MIT |
| Formato de pesos | GGUF en dos shards, más carpeta `pack/`, `tokenizer-compat/`, tokenizador y configs; cabeza MTP en carpetas aparte (`mtp-q8-small/`, `mtp-q2/`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutables por capa, activando top-8 en cada paso. La cuantización de tirex999 se realizó desde BF16 (no desde un GGUF previo) y emplea NVFP4 para las tres matrices de cada experto (gate, up, down), con una escala FP32 independiente para cada una de las 30.720 matrices resultantes. La tabla PLE (160.003.584 filas × 128 valores, 21.760.487.424 bytes en Q8_0) puede residir en memoria del sistema, lo que permite reducir la presión sobre VRAM. Las proyecciones densas, embeddings y cabeza de salida se almacenan en Q8_0, con tensores sensibles en BF16/F16/F32 según un mapa de tipos publicado en el repo.

El autor no documenta el volumen ni la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF/DPO. La innovación técnica destacable de este paquete es la cabeza MTP (multi-token prediction) para decodificación especulativa: propone hasta dos tokens por adelantado que la modelo principal verifica en un solo paso, acelerando únicamente el decodificado sin alterar el texto final. Se ofrecen dos versiones de la cabeza (q8_0 y Q2_0) con vocabulario de borrador compartido. El motor DACAN implementa además un modo fused (`DACAN_QFUSE`) que el autor desaconseja en este cuantizado por degenerar en repeticiones tras ~500 palabras.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con soporte declarado de conversaciones multi-turno.
- Razonamiento con modo "thinking" (etiquetas think), sujeto a un presupuesto de tokens configurable (`reasoning_budget_tokens`).
- Tool calling / function calling, aunque con un formato propietario roto que requiere recuperación por parser (`tool_call_recovery` reconoce cinco formas malformadas).
- Decodificación especulativa mediante cabeza MTP opcional (hasta 2 tokens de borrador por paso).
- Contexto nominal de 1.048.576 tokens, con opción de mantener la caché KV en RAM (`--kv-resident`).
- Capacidad multimodal (visión) no incluida en este paquete.
- Capacidad de audio no disponible.
- Capacidades de agente multi-paso no verificadas de forma independiente; la model card reporta fallos sistemáticos de bucle cuando se combinan thinking y tools.

## Casos de uso

- Asistente conversacional en ruso con contexto largo: el modelo permite mantener diálogos multi-turno sobre documentos extensos gracias a su ventana nominal de 1M tokens y a la opción de residir la caché KV en RAM, aunque en la practica el contexto útil queda limitado por la VRAM disponible.
- Procesamiento de documentos largos en una sola GPU de 22 GB: con `--kv-resident 131072` y offload a RAM se pueden manejar entradas de hasta 1M tokens a ~78-83 tok/s de decodificado, adecuado para resumen y extracción sobre contratos o informes.
- Generación de código con tool calling en pipelines internos: el modelo emite llamadas a herramientas, pero el formato roto exige un parser de recuperación; es viable en entornos controlados donde se pueda validar y corregir la salida antes de ejecutarla.
- Despliegue en hardware de consumo para investigación: dos RTX 2080 Ti de 22 GB ofrecen 127-128 tok/s de decodificado con un solo usuario, lo que permite experimentar con un MoE de 55B parámetros sin GPUs de datacenter.
- Servicio de baja concurrencia con dos usuarios simultáneos: con `--batch 2` el rendimiento agregado cae a 13-105 tok/s, aceptable para prototipos o entornos de desarrollo internos.
- Traducción y redacción en ruso con mitigación de contaminación CJK: aplicando un logit-ban de tokens CJK o uno de los LoRA de corrección (Russian-Fix-LoRA, Multilingual-Fix-LoRA) se obtienen respuestas limpias, a costa de ~24% de velocidad en respuestas cortas.
- Aceleración de inferencia con decodificación especulativa: la cabeza MTP q8_0 logra tasas de aceptación de borradores del 71-77% y la q2 del 81-100%, útil para reducir latencia en generación greedy con prompts de 4K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de rendimiento de inferencia propias:

| Escenario | Hardware | Decodificado | Prefillo / notas |
|---|---|---|---|
| 1 usuario | 2× RTX 2080 Ti 22 GB (sm75) | 127,6–128,8 tok/s | Prefillo 3.610–3.871 tok/s |
| 2 usuarios (`--batch 2`) | 2× RTX 2080 Ti 22 GB | 13–105 tok/s agregados | Contexto de trabajo 131.072 |
| 1M × 2 slots vía RAM | 2× RTX 2080 Ti 22 GB | ~100 tok/s por slot | 34 GB RAM fijada, ~289 s de arranque |
| 1 GPU, contexto 128k | 1× 22 GB, Debian 13 | 82,6 tok/s | RSS 38,7 GB |
| 1 GPU, contexto 256k | 1× 22 GB | 77,9 tok/s | RSS 42,3 GB |
| 1 GPU, contexto 512k | 1× 22 GB | 83,3 tok/s | RSS 45,2 GB |
| 1 GPU, contexto 1M | 1× 22 GB | 78,8 tok/s | RSS 50,9 GB |
| MTP q2 (greedy, 4K/128) | 2× RTX 2080 Ti | 111,5–123,6 tok/s | Aceptación de borradores 81–100% |
| MTP q8 (greedy, 4K/128) | 2× RTX 2080 Ti | 117,7–124,3 tok/s | Aceptación de borradores 71–77% |

## Requisitos de hardware

- VRAM estimada: el repo pesa 45,3 GB; en una GPU de 22 GB el modelo requiere offload parcial a RAM (RSS de 38,7 a 50,9 GB según contexto).
- GPU recomendadas: 2× RTX 2080 Ti 22 GB (configuración medida por el autor); una sola GPU de 22 GB funciona con offload; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 2080 Ti de 22 GB (sm75) según las mediciones del autor; no hay datos para RTX 3090/4090.
- Opciones de despliegue: exclusivamente el motor DACAN (`dacan --native <shard 1> ... --serve`), que soporta arquitectura `qwen4exp`, tokenizador `qwen4`, NVFP4 y escalas por experto. No es compatible con llama.cpp, Ollama, vLLM ni TGI en el estado documentado.
- Latencia y throughput: ver tabla de benchmarks; el prefillo no está medido en velocidad de lectura de prompts largos, solo en perfil de carga/decodificado.
- La cabeza MTP es opcional y añade 855 MB (q8) o 226 MB (q2) al despliegue.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DACAN | 55,5B totales (repo); nombre indica 35B-A3B | 1.048.576 nominal | Apache 2.0 + NVIDIA Open Model License (expertos) | GGUF en 2 shards, solo DACAN | Cuantización NVFP4+Q8_0 de un MoE |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B según nombre | no disponible en la información | Apache 2.0 | safetensors BF16 | Modelo original; requiere hardware de datacenter o cuantización propia |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | GGUF estándar (llama.cpp) | No se dispone de datos en la información proporcionada |

No se dispone de información sobre alternativas comparables en la misma categoría (MoE de ~35B activos con cuantización mixta NVFP4) dentro de la documentación facilitada.

## Limitaciones y advertencias

- Formato de tool calling roto de origen: el modelo emite `<tool_call>read_file>`, `17=browser_vision({"…"})` o `terminal<command>…`; requiere un parser de recuperación (`tool_call_recovery`) que reconoce cinco formas.
- Bucles en modo thinking + tools: el autor reporta 32/32 fallos en 24 horas con cualquier longitud de prompt; se mitiga con `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64`.
- Contaminación con caracteres CJK en texto ruso: problema atribuido a los pesos base; se corrige con logit-ban de tokens CJK (−100 al id) a costa de ~24% de velocidad en respuestas cortas, o con LoRA externos.
- El modo fused (`DACAN_QFUSE`) degenera en repeticiones tras ~500 palabras; el autor recomienda desactivarlo.
- Interoperabilidad muy restringida: solo funciona con el motor DACAN; no hay soporte documentado en llama.cpp, vLLM, TGI u Ollama.
- Contexto de 1M tokens es nominal (metadatos), no medido ni garantizado en VRAM; en la practica el contexto útil depende del offload a RAM.
- Idiomas limitados a ruso e inglés; no se declara soporte de castellano.
- Licencia: la base y el cuantizado son Apache 2.0, pero los expertos NVFP4 quedan bajo NVIDIA Open Model License, lo que puede imponer condiciones adicionales para uso comercial.
- Riesgo de alucinación y sesgos: no documentados por el autor; no hay evaluación independiente disponible.
- Integridad: `SHA256SUMS` cubre los GGUF, `pack/`, `tokenizer-compat/`, tokenizador y configs, pero no la cabeza MTP; verificar con `sha256sum -c SHA256SUMS`.
- El paquete no incluye visión; la cabeza MTP se distribuye aparte y no está cubierta por el checksum principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor DACAN (repositorio): https://github.com/tirex999/DACAN
- Russian-Fix-LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
