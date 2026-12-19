# Xylolabs/Phi-4-mini-reasoning-DEEPX

## Resumen

Phi-4-mini-reasoning-DEEPX es una compilación cuantizada de microsoft/Phi-4-mini-reasoning en grafos DXNN v9 de precisión mixta 6/8 bits, publicada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: reproduce el modelo base de Microsoft (familia Phi-4, orientado a razonamiento matemático, con 128K tokens de contexto) en un formato específico de acelerador de borde.

Su relevancia radica en que permite inferencia local de un modelo de razonamiento sobre hardware de bajo consumo (tarjeta M.2 DX-M1 por PCIe 3.0 x4) sin depender de GPU. Los 50 grafos (proyección QKV, 32 bloques transformer fusionados y 17 fragmentos de LM head) permanecen residentes en 3,22 GiB de DRAM de la NPU sin intercambio de bancos, con una tasa de decodificación medida de 10,55-10,85 tok/s.

El proyecto es independiente y no está afiliado a DEEPX Co., Ltd. La licencia MIT proviene del modelo base de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-mini-reasoning de Microsoft), compilado como grafos DXNN v9 |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; en la demo medida se usa --ctx 2176 (ventana configurable) |
| Tipos de cuantizacion | Mixta 6/8 bits (proyecciones gate_up en 6 bits, LM head en 8 bits; KV cache FP32 o int8) |
| Idiomas soportados | no disponible (la comprobacion de thinking incluye EN/KO) |
| Licencia | MIT (heredada de microsoft/Phi-4-mini-reasoning) |
| Formato de pesos | Grafos DXNN v9 (dxrt) + pack/tokenizer.json; tamano del repo 4,7 GB |
| Hardware objetivo | NPU DEEPX DX-M1 (M.2, PCIe 3.0 x4) |
| Huella en NPU | 3,22 GiB (50 grafos, carga de 2,33-2,49 s) |
| Commit del modelo base | 0e3b1e2d02ee478a3743abe3f629e9c0cb722e0a |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-mini-reasoning, un transformer decoder-only de la familia Phi-4 entrenado por Microsoft sobre datos sinteticos con enfasis en datos densos en razonamiento y ajustado posteriormente para razonamiento matemático avanzado. La model card del modelo base no detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

La contribucion de esta ficha es la compilacion: Xylolabs convierte el modelo en 50 grafos DXNN v9 con cuantizacion mixta 6/8 bits, fusionando los 32 bloques transformer y dividiendo el LM head en 17 fragmentos. Se aplica plegado parcial de RoPE en FP32 (coincide con FP32 hasta una KL de 7,3e-11) y el LM head en 8 bits anade solo +0,0004 de KL. El runtime soporta decodificacion con KV cache en FP32 o int8, modo `--async-reap` bit-exacto frente a KV FP32 y `--fast --spin-us 2000` para reducir latencia de sincronizacion.

## Capacidades

- Generacion de texto con razonamiento multi-paso y modo de pensamiento (etiquetas think), verificado en 7 elementos EN/KO.
- Razonamiento matemático avanzado: problemas verbales, computacion simbolica y generacion de pruebas formales, segun los usos previstos del modelo base.
- Mantenimiento de contexto a lo largo de cadenas de pasos logicos gracias a la ventana de hasta 128K tokens del modelo base.
- Generacion de codigo y resolucion de problemas estructurados (capacidad heredada del modelo base, no evaluada en esta compilacion).
- Inferencia en NPU de borde con los 50 grafos residentes en DRAM, sin swaps.
- Soporte de KV cache en int8 para mayor velocidad (10,85 tok/s frente a 10,55 tok/s en FP32).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matemático en dispositivos de borde: desplegar el modelo en una NPU DX-M1 dentro de un equipo industrial o embebido para resolver problemas de algebra, calculo o logica sin conexion a la nube, aprovechando los 3,22 GiB de huella y los ~10,6 tok/s.
- Asistente de pruebas formales en estaciones de trabajo sin GPU: generar borradores de demostraciones y comprobar pasos logicos localmente con latencia predecible (94 ms/token).
- Tutor de matematicas offline: integrar el modelo en una aplicacion educativa para resolver problemas verbales paso a paso con contexto largo (hasta 128K tokens en el modelo base, configurable en el runtime).
- Validacion de pipelines de cuantizacion: usar los grafos DXNN y las metricas de KL/cosine publicadas como referencia para comparar futuras compilaciones o cuantizaciones sobre el mismo hardware.
- Prototipado de inferencia en NPU para investigacion: evaluar el comportamiento de un modelo de razonamiento de ~4,7 GB en un acelerador de bajo consumo antes de escalar a produccion.
- Automatizacion de calculo simbolico en entornos aislados: ejecutar tareas de derivacion, simplificacion o resolucion de ecuaciones en redes air-gapped donde no se permite acceso a APIs externas.
- Benchmarking de runtime: emplear el comando de ejemplo (`dx_open_llm` con `--fast --spin-us 2000 --async-reap`) como caso de prueba reproducible para medir latencia y throughput de dx-open-runtime en DX-M1.

## Benchmarks y rendimiento

Medido en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en frio a 59-61 C. La precision se mide frente a PyTorch FP32.

| Metrica | Valor |
|---|---|
| Decode (`--fast --spin-us 2000`, KV FP32) | 10,55 tok/s (94,8 ms/tok) |
| Decode (`--async-reap`, bit-exacto vs KV FP32) | 10,65 tok/s (93,9 ms/tok) |
| Decode (`--kv-dtype int8`) | 10,85 tok/s (92,2 ms/tok) |
| Huella en NPU | 3,22 GiB (50 grafos, carga 2,33-2,49 s) |
| KL / cosine / top-1 en silicio (8 prompts) | 0,0072 / 0,9863 / 8/8 |
| Comprobacion de thinking en silicio (7 items, EN/KO) | 3/7 (FP32: 3/7, ninguno perdido) |
| KL WikiText-2 fuera de dispositivo (512 tok, media / mediana) | 0,176 / 0,046 (top-5 98,0%) |

La KL media mas alta en WikiText-2 procede de las proyecciones `gate_up` en 6 bits amplificadas por logits de razonamiento pronunciados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con interfaz PCIe 3.0 x4; huella de 3,22 GiB de DRAM de la NPU.
- Host Linux x86-64 (probado con Ryzen 5 9600X); se requiere el driver dxm1-open y dx-open-runtime (commit d4af7ab3 o posterior).
- No cabe en GPU consumer: el formato DXNN v9 es especifico de la NPU DX-M1 y no es ejecutable en CUDA, ROCm ni llama.cpp.
- Despliegue: compilacion de `dx_open_llm` con Cargo (Rust) y ejecucion con `--pack`, `--graphs`, `--ctx`, `--max-new`, `--fast`, `--spin-us` y `--async-reap`.
- Latencia y throughput medidos: 10,55-10,85 tok/s (92,2-94,8 ms/token) con KV FP32 o int8; carga de grafos de 2,33-2,49 s.
- Repo de 4,7 GB, descargable con `hf download Xylolabs/Phi-4-mini-reasoning-DEEPX`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-DEEPX | no disponible (base Phi-4-mini-reasoning) | 128K (base); 2176 en demo | NPU DEEPX DX-M1 | MIT | Hugging Face (dxrt) |
| microsoft/Phi-4-mini-reasoning | no disponible en la informacion | 128K | GPU/CPU (PyTorch, safetensors) | MIT | Hugging Face |
| Phi-4-mini-reasoning (ONNX) | no disponible | 128K | CPU/GPU via ONNX Runtime | MIT | Hugging Face (variantes onnx de la familia Phi-4) |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. La diferencia clave es el formato de ejecucion: DXNN v9 para NPU DX-M1 frente a PyTorch u ONNX para GPU/CPU.

## Limitaciones y advertencias

- El modelo base esta disenado y probado solo para razonamiento matemático; no se ha evaluado para otros propositos downstream.
- La KL media de 0,176 en WikiText-2 indica una deriva apreciable frente a FP32 en secuencias largas, atribuida a las proyecciones `gate_up` en 6 bits; la mediana (0,046) es mucho menor.
- La comprobacion de thinking en silicio solo acierta 3/7 items, aunque el modelo FP32 obtiene el mismo resultado (no se pierde capacidad por la cuantizacion).
- Riesgo de alucinacion y sesgos propios de los modelos de lenguaje; la model card recomienda evaluar y mitigar precision, seguridad y equidad antes de uso en escenarios de alto riesgo.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero con obligacion de conservar avisos (NOTICE y NOTICE.md).
- Dependencia de hardware muy especifica: solo funciona en NPU DEEPX DX-M1 con driver dxm1-open y dx-open-runtime; no hay soporte para GPU ni CPU.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://huggingface.co/papers/2504.21233
- Blog de Phi-4-mini-reasoning: https://aka.ms/phi4-mini-reasoning/blog
- Articulo para desarrolladores: https://techcommunity.microsoft.com/blog/azuredevcommunityblog/make-phi-4-mini-reasoning-more-powerful-with-industry-reasoning-on-edge-devices/4409764
- Informe tecnico: https://aka.ms/phi4-mini-reasoning/techreport
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Phi Portal: https://azure.microsoft.com/en-us/products/phi
- Prueba en Azure: https://aka.ms/phi4-mini-reasoning/azure
