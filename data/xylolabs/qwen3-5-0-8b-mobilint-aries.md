# Xylolabs/Qwen3.5-0.8B-Mobilint-ARIES

## Resumen

Qwen3.5-0.8B-Mobilint-ARIES es un bundle cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3.5-0.8B, preparado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100). El paquete integra los pesos en precision W8A16 bajo el esquema Global8, con un tamano de 1,30 GB y 735 MiB de DRAM en la NPU, y se compila con el compilador abierto `aries-open-compiler` para su uso con el runtime `aries-rt` (v0.1.5 o superior) y el driver `aries-open-driver` sobre el dispositivo `/dev/aries0`.

El modelo base, Qwen3.5-0.8B, es un modelo de lenguaje causal de 0,8 mil millones de parametros con arquitectura hibrida de Gated Delta Networks (atencion lineal) y Gated Attention, desarrollado por Qwen (Alibaba). Este bundle concreto esta orientado a despliegue en hardware de borde con NPU, no a GPU de proposito general, y esta licenciado bajo Apache-2.0.

Es relevante porque demuestra la via de uso de un modelo de 0,8B en una NPU dedicada con metricas publicadas de fidelidad frente a FP32 (KL 0,0017 en WikiText-2 y 0,0024 en chat) y un rendimiento en vivo de 52,31 tok/s con TTFT de 275 ms a 128 tokens, lo que lo convierte en una referencia practica para inferencia local de bajo consumo con el ecosistema Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention + FFN; layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE a esta escala) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (Global8), formato propietario mxqpack |
| Idiomas soportados | Ingles, chino, coreano y multilingue (el modelo base declara cobertura de 201 idiomas y dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | mxqpack (bundle para NPU Mobilint ARIES MLA100; no es safetensors ni GGUF) |
| Dimensionalidad oculta | 1024 |
| Capas | 24 |
| Vocabulario (token embedding) | 248320 (padded) |
| Cabezas de atencion lineal | 16 para V y 16 para QK, head dim 128 |
| Cabezas de atencion con compuerta | 8 para Q y 2 para KV, head dim 256, RoPE dim 64 |
| Tamano del repo | 1,3 GB |
| Tamano del bundle | 1,30 GB (DRAM en NPU: 735 MiB) |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Pipeline | text-generation |
| Libreria | mobilint |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura causal hibrida que combina Gated Delta Networks, un tipo de atencion lineal con estado recurrente, con capas de Gated Attention clasica. La distribucion de capas es 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), con dimension oculta de 1024, 24 capas y un vocabulario de 248320 tokens. El modelo base se presenta como un modelo de lenguaje causal con codificador de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento) con entrenamiento multimodal de fusion temprana y generalizacion mediante aprendizaje por refuerzo a escala. El modelo base declara cobertura de 201 idiomas y dialectos.

El bundle concreto de Xylolabs no especifica el proceso de cuantizacion en detalle (datos numericos de calibracion, dataset de calibracion ni algoritmo exacto). La informacion disponible indica que se genera con `aries-open-compiler` para ejecutarse sobre la NPU Mobilint ARIES MLA100, con precision W8A16 y esquema Global8 (prefill por lotes en 8 nucleos con M=64). El bundle se evalua frente a la version FP32 de Hugging Face en WikiText-2 de 256 tokens y en prompts de chat en ingles y coreano.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino, coreano y contexto multilingue amplio heredado del modelo base (hasta 201 idiomas y dialectos segun Qwen3.5).
- Razonamiento, generacion de codigo, resolucion de problemas matematicos y comprension visual (esta ultima segun el modelo base; el bundle mxqpack expone una tarea de text-generation, por lo que la vision no se garantiza en esta ruta de despliegue).
- Capacidad de chat mediante el modo `--chat` del runtime `aries-rt`.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion del bundle.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base segun su descripcion de Qwen3.5, aunque no se detalla en la ficha del bundle.
- Modo de razonamiento ("thinking"): no disponible en la informacion proporcionada; si el modelo base usa etiquetas think, el bundle no documenta su comportamiento.

## Casos de uso

- Inferencia local en dispositivos con NPU Mobilint ARIES MLA100: el bundle `qwen35_0p8b_w8a16o16_global8.mxqpack` ocupa 735 MiB de DRAM y 1,30 GB de disco, lo que permite ejecutar un modelo de lenguaje de 0,8B en un sistema de sobremesa tipo Ryzen 5 9600X con 64 GB DDR5 y Ubuntu.
- Asistentes conversacionales de bajo consumo: con `aries-rt pack-llm --chat` se obtiene un chat interactivo con TTFT de 275 ms a 128 tokens y 52,31 tok/s, adecuado para bochas locales en ingles y coreano.
- Prototipado y evaluacion de pipelines de cuantizacion en NPU: sirve como referencia para equipos que quieran validar la fidelidad de W8A16 frente a FP32 (KL 0,0017 en WikiText-2, 96,88% top-1) antes de cuantizar modelos mayores.
- Generacion de codigo en tareas de baja latencia en el borde: por los 0,8B de parametros y la ventana de prefill en 8 nucleos, es adecuado para autocompletado y sugerencias en entornos con recursos limitados.
- Aplicaciones multilingues ligeras: al heredar los idiomas del modelo base, puede usarse en ingles, chino, coreano y otros idiomas siempre que el runtime `aries-rt` v0.1.5 o superior se use para evitar el rechazo de texto hindi, bengali y vietnamita o coreano descompuesto.
- Investigacion sobre arquitecturas hibridas DeltaNet + attention: el bundle permite comparar el comportamiento de la Gated DeltaNet en hardware real frente a implementaciones en GPU, midiendo KL y top-1 frente a FP32.
- Fine-tuning especifico de tarea: el modelo base de 0,8B se describe como adecuado para prototipado y ajuste fino de tareas; el bundle mxqpack solo cubre la inferencia, por lo que el fine-tuning se haria sobre la version Transformers del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamano | 1,30 GB |
| DRAM en NPU | 735 MiB |
| Fidelidad WikiText-2 (256 tokens) | KL 0,0017, top-1 96,88% |
| Fidelidad chat EN+KO | KL 0,0024, top-1 96,88% |
| Velocidad en vivo (MLA100) | 52,31 tok/s |
| TTFT a 128 tokens | 275 ms |
| Entorno de medida | Mobilint MLA100, PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, Global8 con prefill batcheado M=64 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este bundle. Las metricas anteriores son de fidelidad y rendimiento, no de calidad en tareas.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES MLA100, accesible en `/dev/aries0` con el driver `aries-open-driver` y el runtime `aries-rt` (v0.1.5 o superior).
- VRAM/DRAM estimada para inferencia: 735 MiB de DRAM en la NPU para el bundle W8A16 Global8.
- GPU: no aplica; el bundle `.mxqpack` esta pensado para la NPU MLA100. Si se quiere ejecutar el modelo base en GPU habria que usar la version Transformers de Qwen/Qwen3.5-0.8B (no disponible en esta ficha).
- Cabe en GPU de consumo: no disponible para este bundle; el modelo base de 0,8B cabe teoricamente en cualquier GPU de consumo, pero el formato mxqpack no es portable.
- Opciones de despliegue: `aries-rt pack-llm` con el fichero `qwen35_0p8b_w8a16o16_global8.mxqpack`, usando `--chat` y `--max-tokens`; el runtime requiere `aries-open-runtime` v0.1.5 o superior.
- Latencia y throughput estimados: 52,31 tok/s y TTFT de 275 ms a 128 tokens en la configuracion medida (MLA100, PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS).
- Host de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Mobilint-ARIES (este) | 0,8B | no disponible | 52,31 tok/s, TTFT 275 ms en MLA100; KL 0,0017/0,0024 | Apache-2.0 | HF, repo 1,3 GB, libreria mobilint |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible en esta ficha | Apache-2.0 (segun repositorio base) | HF, formato Transformers |
| Qwen3.5 (familia) | hasta escala no especificada | no disponible | se cita paridad con Qwen3 y mejora sobre Qwen3-VL en razonamiento, codigo, agentes y vision | no disponible | blog y repositorios Qwen |

No se dispone de datos de comparacion con otros modelos cuantizados de 0,8B para NPU en la informacion proporcionada. La comparativa principal es frente al modelo base FP32, del que se conoce la fidelidad pero no una tabla de benchmarks estandar en esta ficha.

## Limitaciones y advertencias

- El bundle esta vinculado a hardware concreto: solo funciona en NPU Mobilint ARIES MLA100 con `aries-rt` v0.1.5 o superior; con versiones anteriores el runtime rechaza algunos textos en hindi, bengali y vietnamita o coreano descompuesto.
- El formato `.mxqpack` no es interoperable con llama.cpp, vLLM, TGI ni Ollama; para esos entornos habria que partir del modelo base en Transformers.
- No hay datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este bundle; solo estan disponibles metricas de fidelidad KL y top-1 frente a FP32 y de velocidad en MLA100.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al tratarse de un modelo de 0,8B hereda las limitaciones tipicas de escala pequena del modelo base.
- Cobertura idiomatica: el bundle se evalua con prompts en ingles y coreano; el modelo base declara 201 idiomas, pero no hay verificacion de calidad en castellano ni en otros idiomas en esta ficha.
- Capacidad multimodal: el modelo base incluye codificador de vision, pero el bundle se expone como `text-generation`, por lo que no se garantiza el uso de vision en esta ruta.
- Uso comercial: permitido bajo Apache-2.0, siempre que se respeten las atribuciones del NOTICE y la licencia del modelo base.
- Marcas: el proyecto es una comunidad independiente y no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La cuantizacion W8A16 con Global8 puede degradar tareas sensibles a precision numerica; la fidelidad medida (96,88% top-1) no garantiza el mismo comportamiento en tareas de razonamiento o codigo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Compilador aries-open-compiler: https://github.com/XylolabsInc/aries-open-compiler
- Runtime aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md y MANIFEST: referenciados en la model card, sin URL directa disponible en la informacion proporcionada.
