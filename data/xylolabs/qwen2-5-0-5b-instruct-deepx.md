# Xylolabs/Qwen2.5-0.5B-Instruct-DEEPX

## Resumen

Qwen2.5-0.5B-Instruct-DEEPX es una version cuantizada a 6 bits del modelo Qwen/Qwen2.5-0.5B-Instruct, empaquetada como grafos DXNN para la NPU DEEPX DX-M1. La publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se ejecuta mediante el runtime abierto dx-open-runtime. El modelo mantiene la licencia Apache 2.0 del original y esta pensado para inferencia en hardware de borde con aceleracion NPU, no en GPU convencional.

El paquete contiene grafos de 6 bits para todas las proyecciones y la cabeza LM de cada capa, con grafos INT8 adicionales para el prefill en bloques de 16 tokens. El host se encarga de embeddings, normalizaciones, RoPE, atencion sobre la cache KV y muestreo. El contexto esta limitado a 1.024 tokens en esta implementacion.

Su relevancia radica en que demuestra la ejecucion de un LLM instruct de 0,5B parametros sobre una NPU de bajo consumo (DX-M1 en formato M.2) con 62,5 tokens por segundo en decodificacion y una fidelidad alta frente a FP32 (KL de 0,0191 en WikiText-2), lo que lo hace interesante para despliegues en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5B (modelo base); pesos cuantizados a 6 bits en formato DXNN |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (limite de la implementacion DEEPX) |
| Tipos de cuantizacion | 6 bits (DXNN) para proyecciones y LM head; grafos INT8 para prefill |
| Idiomas soportados | No disponibles en la model card (el modelo base Qwen2.5 soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (91 grafos de decode, 96 de prompt) y pack con tokenizer; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal y RoPE. Sobre esa base, Xylolabs ha generado grafos DXNN cuantizados a 6 bits que cubren todas las proyecciones lineales y la cabeza LM, con el bloque feed-forward de cada capa empaquetado como un grafo independiente. El prefill se ejecuta con grafos INT8 que procesan el prompt en bloques de 16 tokens, leyendo sus escalas de `pack/balanced_prefill.f32`. El host ejecuta embeddings, normas, RoPE, atencion sobre la cache KV y muestreo.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la model card proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). La cuantizacion se realizo presumiblemente con la herramienta tensix-bfp-gptq de Xylolabs, segun los enlaces del repositorio, aunque la model card no detalla el metodo exacto.

## Capacidades

- Generacion de texto instructiva en el modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 0,5B parametros.
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base, no verificadas en la model card).
- Ejecucion en NPU DEEPX DX-M1 mediante dx-open-runtime, con prefill INT8 en bloques de 16 tokens.
- Decodificacion greedy con muestreo en host.
- Soporte multilingue heredado del modelo base (no detallado en la model card).
- No se documenta soporte de tool calling, function calling, agentes ni vision en esta ficha.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 0,69 GiB de grafos en la NPU DX-M1 y ofrece 62,5 tokens/s, adecuado para asistentes embebidos con contexto de hasta 1.024 tokens.
- Clasificacion y extraccion de informacion en tiempo real: con 254 ms de time to first token, se puede usar en pipelines de procesamiento de texto en dispositivos con NPU donde no hay GPU.
- Generacion de respuestas cortas en kioscos o terminales industriales: la latencia de 15,99 ms por token permite interacciones conversacionales de turnos cortos.
- Prototipado de aplicaciones de IA en hardware DEEPX: sirve como referencia para validar el runtime dx-open-runtime y el flujo de cuantizacion DXNN antes de pasar a modelos mayores.
- Investigacion en cuantizacion de bajo bit: el paquete incluye metricas de fidelidad frente a FP32 (KL 0,0191 en WikiText-2, top-1 91,1%), util para estudiar el impacto de 6 bits en modelos pequenos.
- Evaluacion de despliegue en Linux con driver dxm1-open: permite comparar el rendimiento frente a llama.cpp Q4_K_M y builds INT8, segun el BENCHMARKS.md del repositorio.
- Automatizacion de tareas de resumen o reescritura de textos cortos en entornos con restricciones de consumo energetico.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver dxm1-open 3.2.2, prompt de 128 tokens de WikiText-2, 128 tokens greedy, media de 5 ejecuciones:

| Metrica | Valor |
|---|---|
| Decode | 62,5 tokens/s (15,99 ms/token) |
| Time to first token | 254 ms |
| Grafos en la tarjeta | 0,69 GiB (91 decode, 96 prompt) |
| WikiText-2 KL / top-1 vs FP32 | 0,0191 / 91,1% |
| Chat KL / top-1 vs FP32 | 0,0139 / 96,2% |
| Answer check | 20/33 (BF16: 18/33) |

La model card menciona comparativas con llama.cpp Q4_K_M, la build INT8 y numeros publicados de DEEPX en BENCHMARKS.md, pero no se incluyen esos valores en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe Gen3 x4) con driver dxm1-open 3.2.2.
- Host Linux con Rust para compilar dx_open_llm desde dx-open-runtime (commit 64f2611).
- Memoria en la tarjeta: 0,69 GiB para los grafos (91 decode, 96 prompt).
- No cabe en GPU consumer convencional: el formato DXNN es especifico de la NPU DEEPX.
- Opciones de despliegue: dx-open-runtime (dx_open_llm); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia: 254 ms hasta el primer token; throughput de 62,5 tokens/s en decodificacion.
- Contexto maximo: 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-DEEPX | 0,5B (6 bits) | 1.024 | 62,5 tok/s en DX-M1; KL 0,0191 vs FP32 | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| Qwen/Qwen2.5-0.5B-Instruct (FP16/BF16) | 0,5B | 32.768 (segun modelo base) | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| llama.cpp Q4_K_M del mismo base | 0,5B (4 bits) | Depende del runtime | Mencionado en BENCHMARKS.md sin valores | Apache 2.0 | Hugging Face / llama.cpp |
| Build INT8 del mismo base | 0,5B (8 bits) | Depende del runtime | Mencionado en BENCHMARKS.md sin valores | Apache 2.0 | No disponible |

No se dispone de datos numericos de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1.024 tokens, muy inferior al del modelo base Qwen2.5-0.5B-Instruct.
- Requiere hardware DEEPX DX-M1 y driver dxm1-open; no es portable a GPU sin reconversion.
- El modelo base de 0,5B tiene capacidad limitada de razonamiento y puede alucinar en tareas complejas.
- La cuantizacion a 6 bits introduce degradacion frente a FP32 (KL 0,0191 en WikiText-2, top-1 91,1%).
- No se documentan sesgos conocidos ni idiomas soportados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente de DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El paquete no incluye pesos en safetensors ni GGUF; solo grafos DXNN y pack del tokenizer.
- No se documenta soporte de tool calling, agentes ni vision; no asumir estas capacidades en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-0.5B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md en el repositorio de Hugging Face del modelo (referenciado en la model card)
