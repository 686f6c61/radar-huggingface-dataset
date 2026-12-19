# Xylolabs/Qwen2.5-Coder-1.5B-Instruct-DEEPX

## Resumen

Qwen2.5-Coder-1.5B-Instruct-DEEPX es una version cuantizada a 8 bits del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen, empaquetada por Xylolabs en formato DXNN para ejecutarse sobre la NPU DEEPX DX-M1. El paquete incluye 48 grafos (una capa QKV, 28 bloques transformer fusionados y 19 fragmentos de LM-head) que permanecen residentes en 1,45 GiB de DRAM de la NPU, con tiempos de carga inferiores a un segundo y sin intercambio de bancos de memoria.

El modelo base es un transformer causal de 1,54B parametros (1,31B sin embeddings) con 28 capas, atencion con GQA (12 cabezas Q, 2 KV), RoPE, SwiGLU, RMSNorm y embeddings atados. Su ventana de contexto completa es de 32.768 tokens. Esta orientado a generacion de codigo, razonamiento sobre codigo y correccion de codigo, y hereda las capacidades generales y matematicas de la familia Qwen2.5.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de codigo de 1,5B en hardware de borde especializado (NPU DX-M1 en formato M.2) con precision de 8 bits, alcanzando 22-23 tokens por segundo y una fidelidad respecto a FP32 de 0,9997 en coseno y KL de 0,0007 en pruebas sobre silicio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, GQA (12 Q / 2 KV) y embeddings atados |
| Parametros totales | 1,54B (1,31B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (contexto completo del modelo base) |
| Tipos de cuantizacion | 8 bits en formato DXNN (grafos completos); KV cache en FP32 o int8 |
| Idiomas soportados | No disponible en la model card (el benchmark incluye prompts en EN y KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (48 grafos) + `pack/tokenizer.json`; no se distribuyen safetensors ni GGUF en este repo |
| Numero de capas | 28 |
| Tamano del repo | 2,0 GB |
| Libreria | dxrt |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct (commit 2e1fd397ee46) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de la familia Qwen2.5-Coder, entrenado por Alibaba Qwen con 5,5 billones de tokens que incluyen codigo fuente, text-code grounding y datos sinteticos, segun la model card del modelo base. La arquitectura emplea RoPE para codificacion posicional, SwiGLU en las capas feed-forward, RMSNorm, atencion con QKV bias y Grouped Query Attention con 12 cabezas de query y 2 de key/value, lo que reduce el coste de la KV cache. El modelo base pasa por etapas de pretraining y post-training (instrucciones), aunque la model card no detalla el metodo exacto de alineacion.

La contribucion especifica de Xylolabs es el empaquetado para la NPU DEEPX DX-M1: 48 grafos DXNN en 8 bits que cubren la capa QKV inicial, 28 bloques transformer fusionados y 19 fragmentos de LM-head. Todos residen simultaneamente en 1,45 GiB de DRAM de la NPU, con carga de 0,94-0,98 s y sin swaps de banco. El runtime `dx_open_llm` (de `dx-open-runtime`) soporta modos `--fast`, `--async-reap` (bit-exacto frente a KV en FP32) y `--kv-dtype int8`. La fidelidad medida contra PyTorch FP32 en silicio real es de KL 0,0007, coseno 0,9997 y top-1 8/8 en 8 prompts.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (el modelo base esta entrenado sobre codigo fuente y text-code grounding).
- Razonamiento sobre codigo: explicacion, depuracion y correccion de fragmentos.
- Capacidades matematicas y de competencia general heredadas de Qwen2.5.
- Instrucciones conversacionales mediante plantilla de chat (`apply_chat_template` en el modelo base; el paquete incluye `pack/tokenizer.json`).
- Inferencia en NPU de borde DX-M1 con KV cache configurable en FP32 o int8.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo en dispositivos de borde: el modelo puede ejecutarse en una NPU DX-M1 integrada en un equipo industrial o embebido para autocompletar y explicar codigo sin conexion a la nube, gracias a sus 1,45 GiB de huella en NPU y 22-23 tok/s.
- Revision de codigo en pipelines locales: con 32.768 tokens de contexto puede recibir un fichero completo o un diff y generar comentarios de revision o parches, integrándose en un flujo de CI en el propio dispositivo.
- Generacion de scripts de automatizacion en entornos aislados: al ejecutarse en hardware local sin dependencia de API externa, es adecuado para plantas o laboratorios con requisitos de confidencialidad.
- Educacion y formacion en programacion: el modelo puede responder preguntas y proponer ejercicios en un dispositivo de bajo consumo, con latencia de ~44 ms por token.
- Prototipado de agentes de codigo en borde: aunque la model card no documenta tool calling, el modelo base puede usarse como generador de llamadas en un bucle orquestado por el desarrollador, con el runtime `dx_open_llm` gestionando la generacion.
- Traduccion y documentacion tecnica: el modelo base cubre varios idiomas (el benchmark incluye EN y KO), por lo que puede emplearse para generar docstrings y comentarios en distintos idiomas, aunque la lista oficial de idiomas no esta disponible.
- Evaluacion de cuantizacion en NPU: util como referencia reproducible para comparar fidelidad 8-bit frente a FP32 en hardware DX-M1.

## Benchmarks y rendimiento

Datos medidos por el autor en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, runtime `dxm1-open` (`dx_open_llm`, commit `d4af7ab3`), prompt WikiText-2 de 128 tokens y 128 tokens greedy, mediana de 3 ejecuciones en frio a 60-64 C. La precision se mide contra PyTorch FP32.

| Metrica | Valor |
|---|---|
| Decode (`--fast --spin-us 2000`, KV FP32) | 22,77 tok/s (43,9 ms/tok) |
| Decode (`--async-reap`, bit-exacto vs KV FP32) | 22,51 tok/s (44,4 ms/tok) |
| Decode (`--kv-dtype int8`) | 23,14 tok/s (43,2 ms/tok) |
| Huella en NPU | 1,45 GiB (48 grafos, carga 0,94-0,98 s) |
| KL / coseno / top-1 en silicio (8 prompts) | 0,0007 / 0,9997 / 8/8 |
| Verificacion de respuestas (33 items, EN/KO) | 24/33 (FP32: 24/33, sin perdidas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4) con driver `dxm1-open`.
- Huella en NPU: 1,45 GiB de DRAM para los 48 grafos; no requiere GPU dedicada.
- Host de referencia: Ryzen 5 9600X; el runtime `dx_open_llm` se compila en Linux con Rust (`cargo build --release`).
- No cabe en GPU consumer como sustituto directo del paquete DXNN: el formato de pesos es especifico de la NPU DX-M1. Para ejecutar el modelo base en GPU seria necesario descargar Qwen/Qwen2.5-Coder-1.5B-Instruct en safetensors y usar transformers, vLLM o llama.cpp con una conversion a GGUF.
- Despliegue: `dx_open_llm` de `dx-open-runtime` (commit `d4af7ab3` o posterior) con el driver `dxm1-open`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 43,2-44,4 ms por token segun modo de KV cache (22,5-23,1 tok/s); carga de grafos en 0,94-0,98 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct-DEEPX | 1,54B | 32.768 | Apache 2.0 | DXNN, NPU DX-M1 | 8 bits, 22-23 tok/s en DX-M1 |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | safetensors, GPU/CPU | Modelo base sin cuantizar; referencia de precision |
| Qwen2.5-Coder-3B-Instruct | ~3B | 32.768 | Apache 2.0 | safetensors, GPU/CPU | Misma familia, mayor capacidad y requisitos |
| DeepSeek-Coder-1.3B-Instruct | ~1,3B | 16.384 (segun version) | Licencia propia del modelo | safetensors, GPU/CPU | Alternativa de codigo de tamano similar; no disponible en DXNN |

La comparativa de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada, salvo la fidelidad del paquete DXNN frente a FP32 del propio modelo base.

## Limitaciones y advertencias

- El paquete DXNN solo es ejecutable en NPU DEEPX DX-M1 con el runtime `dx_open_llm` y el driver `dxm1-open`; no es portable a GPU, CPU ni otras NPU sin reconversion.
- La cuantizacion a 8 bits introduce una desviacion minima (KL 0,0007, coseno 0,9997) pero no nula frente a FP32; en tareas de codigo muy sensibles conviene validar.
- La model card no documenta la lista de idiomas soportados ni sesgos conocidos; el benchmark solo cubre EN y KO.
- Riesgo de alucinacion inherente a un modelo de 1,5B: puede generar APIs o fragmentos de codigo inexistentes, especialmente en bibliotecas poco comunes.
- El contexto de 32.768 tokens es el del modelo base; el ejemplo de uso del runtime emplea `--ctx 512`, por lo que la ventana efectiva depende de la configuracion del runtime y de la memoria disponible.
- No se documenta soporte de tool calling ni de agentes multi-paso en el paquete.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE y respetar las marcas de DEEPX Co., Ltd.; el proyecto es una iniciativa comunitaria no afiliada a DEEPX.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente sin validacion externa publica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-1.5B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/tree/2e1fd397ee46e1388853d2af2c993145b0f1098a
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- GitHub de Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper: https://arxiv.org/abs/2409.12186
- Paper adicional citado en tags: https://arxiv.org/abs/2407.10671
- Chat de Qwen: https://chat.qwenlm.ai/
