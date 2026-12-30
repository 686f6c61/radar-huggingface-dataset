# Xylolabs/kanana-2-3b-instruct-DEEPX

## Resumen

kanana-2-3b-instruct-DEEPX es una distribucion cuantizada a 8 bits de pesos (W8) del modelo kakaocorp/kanana-2-3b-instruct, publicada por Xylolabs en formato DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime dx-open-runtime. El modelo original lo desarrolla Kakao Corp. como parte de su segunda serie de Small Language Models (Kanana-2 SLM), que incluye variantes de 3B, 1,3B y 0,9B. Esta version concreta no modifica la arquitectura ni el entrenamiento: empaqueta los 49 grafos necesarios para inferencia en NPU, ocupando 2,98 GiB de DRAM de la NPU.

El interes de esta ficha radica en que permite ejecutar un modelo de 3B parametros en hardware de borde con acelerador NPU dedicado, con un rendimiento medido de 11,23 tok/s en decodificacion y una fidelidad numerica muy alta frente a PyTorch FP32 (KL de 0,0011 en WikiText-2 y 98,0 % de top-1 coincidente). Para desarrolladores e investigadores que trabajan en inferencia on-device o en sistemas embebidos con NPU DEEPX, es una alternativa concreta frente a despliegues en GPU consumer.

La distribucion esta pensada para cargas de generacion de texto conversacional en entornos con restricciones de memoria y consumo, no para entrenamiento ni para inferencia de gran lote en servidor, donde otras opciones con runtime estandar resultan mas adecuadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base kanana-2-3b-instruct); grafos DXNN W8 para NPU DX-M1 |
| Parametros totales | 3B (según denominacion del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | La model card de esta distribucion no lo indica; el pipeline del modelo base Kanana-2 menciona soporte de hasta 32K tokens con Sliding Window Attention en la variante 1.3B. No confirmado para la variante 3B |
| Tipos de cuantizacion | W8 (pesos a 8 bits); KV cache en FP32 o int8 (opciones del runtime) |
| Idiomas soportados | no disponibles en la model card; los benchmarks incluyen prompts en ingles y coreano (33 EN+KO) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | DXNN (grafos para DEEPX DX-M1), empaquetados en el repositorio; tamano del repo 3,9 GB |
| Tamano en NPU | 2,98 GiB (49 grafos residentes, carga entre 1,95 y 2,01 s) |

## Arquitectura y entrenamiento

El modelo subyacente, kanana-2-3b-instruct, es un Transformer de 3B parametros desarrollado por Kakao Corp. como parte de la serie Kanana-2 SLM. Segun la model card del modelo base, fue preentrenado desde cero en clusters de TPU y posteriormente refinado con supervised fine-tuning y reinforcement learning para mejorar el seguimiento de instrucciones y el razonamiento. La variante 1.3B de la serie se obtiene mediante un pipeline de pruning en cascada y destilacion (3B → 2B → 1,3B → 0,9B) e incorpora Sliding Window Attention para reducir el uso de KV cache; esta distribucion DEEPX, sin embargo, parte de la variante de 3B, no de la destilada.

La contribucion tecnica de esta version la aporta Xylolabs: la conversion de los pesos a grafos DXNN cuantizados a 8 bits, optimizados para la NPU DX-M1, con 49 grafos que permanecen residentes en 2,98 GiB de DRAM. El runtime dx-open-runtime ofrece modos de ejecucion adicionales (`--fast`, `--async-reap`, `--kv-dtype int8`) y una comprobacion de fidelidad frente a la referencia en FP32. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato de chat (etiquetas de plantilla tipo `<|im_start|>`, con etiquetas think incluidas en el prompt de ejemplo).
- Seguimiento de instrucciones, según la model card del modelo base, reforzado mediante SFT y RL.
- Razonamiento y generacion de codigo y matematicas: no hay datos especificos publicados para esta distribucion.
- Soporte multilingue: los benchmarks propios del autor incluyen prompts en ingles y coreano, pero la lista oficial de idiomas no esta disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: ejecucion en NPU DX-M1 con grafos DXNN y seleccion de precision de KV cache (FP32 o int8).
- Inferencia con ventana de contexto configurable en el runtime (`--ctx 512` en el ejemplo, con 160 tokens nuevos maximos); el limite real de contexto del modelo base en esta distribucion no esta documentado.

## Casos de uso

- Asistentes conversacionales on-device en dispositivos con NPU DX-M1: el modelo se carga completo en 2,98 GiB de DRAM y ejecuta generacion de texto en local sin depender de la nube, adecuado para productos con requisitos de privacidad y consumo de energia controlados.
- Procesamiento de lenguaje natural en el borde industrial: el runtime permite fijar la ventana de contexto y limitar los tokens generados, lo que encaja en tareas de clasificacion conversacional o generacion de respuestas breves en paneles y equipos de campo.
- Carga combinada con NPU: al permanecer los 49 grafos residentes, el modelo no compite por VRAM con otros modelos en la GPU, lo que permite integrarlo en sistemas embebidos donde la GPU no existe o esta reservada a otra tarea.
- Evaluacion de cuantizacion W8 en investigacion: la ficha publica metricas de KL y top-1 frente a PyTorch FP32, por lo que sirve como caso de estudio de fidelidad de cuantizacion y de latencia en aceleradores dedicados.
- Prototipado de pipelines de chat con prompts prefijados: el repositorio incluye un prompt de ejemplo con plantilla de chat y etiquetas think que puede reutilizarse para tareas de dialogo con instrucciones fijas.
- Pruebas de despliegue de LLM en Ubuntu x86-64 con runtime de baja latencia: el script de instalacion y el binario `dx_open_llm` permiten medir throughput y TTFT de forma reproducible en una tarjeta DX-M1 M.2.

## Benchmarks y rendimiento

Datos medidos por el autor en una tarjeta DEEPX DX-M1 M.2 (PCIe 3.0 x4, 8 GT/s, firmware 2.7.6) con host Ryzen 5 9600X, `dxm1-open 3.2.2` y `dx_open_llm` de una build de desarrollo de v0.1.2, con prompt de 128 tokens y 128 tokens de salida greedy (`--fast --spin-us 2000`, mediana de 3 ejecuciones en placa fria a 56-62 C). La precision se mide frente a PyTorch FP32; WikiText-2 y chat KL/top-1 se midieron con firmware 2.8.1 y `dx_open_llm` v0.5.0.

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 11,23 tok/s (89,1 ms/tok) |
| Decode (`--async-reap`, mismos tokens que KV FP32) | 11,00 tok/s (90,9 ms/tok) |
| Decode (`--kv-dtype int8`, primeros 9/128 tokens coinciden con KV FP32) | 11,14 tok/s (89,8 ms/tok) |
| TTFT (prompt de 128 tokens, KV FP32 en serie) | 9,76 s |
| Huella en NPU | 2,98 GiB (49 grafos, carga de 1,95-2,01 s) |
| Answer check (33 prompts EN+KO) | 27/33 (identico a FP32: 27/33) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0011 / 98,0 % |
| Chat KL / top-1 (285 filas) | 0,0036 / 97,9 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 (probada en formato M.2 con PCIe 3.0 x4); el modelo ocupa 2,98 GiB de DRAM de la NPU y los 49 grafos permanecen residentes.
- Host: Ubuntu 26.04 x86-64 con `dxm1-open`, instrucciones AVX2/FMA y `curl`; la prueba de referencia emplea un Ryzen 5 9600X.
- GPU: no requerida; el modelo no se distribuye en formatos para CUDA (safetensors, GGUF) en esta publicacion.
- Consumer GPU: no aplica a esta distribucion; para ejecutar el modelo base en GPU consumer habria que recurrir al repositorio original kakaocorp/kanana-2-3b-instruct.
- Opciones de despliegue: dx-open-runtime v0.7.4 con `dx_open_llm` y el paquete `m/pack` + `m/graphs`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 9,76 s con prompt de 128 tokens y decodificacion de 11,23 tok/s con KV en FP32; la carga de los grafos en NPU tarda entre 1,95 y 2,01 s.
- Almacenamiento: el repositorio ocupa 3,9 GB en disco antes de la carga en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-DEEPX (este) | 3B | no disponible en esta card | DXNN (NPU DX-M1) | Kanana Open License | W8, 2,98 GiB en NPU, 11,23 tok/s medidos |
| kakaocorp/kanana-2-3b-instruct | 3B | no disponible en la informacion | safetensors (modelo original) | Kanana Open License | Modelo base sin cuantizar; ejecucion en GPU/CPU con runtimes estandar |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | hasta 32K (Sliding Window Attention, segun la card de la serie) | safetensors | Kanana Open License | Derivado del 3B por pruning en cascada y destilacion; orientado a on-device |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: la Kanana Open License permite desarrollo y servicios propios, pero ofrecer o revender el modelo via API o nube, integrarlo en soluciones on-premise o embebidas en dispositivos de terceros requiere una licencia comercial separada de Kakao Corp., y el uso debe cumplir las Guidelines for Responsible AI de Kakao.
- Hardware muy especifico: el modelo esta empaquetado en grafos DXNN para la NPU DEEPX DX-M1 y requiere `dxm1-open` y dx-open-runtime; no es portable a GPU CUDA ni a runtimes convencionales (vLLM, llama.cpp, TGI).
- Contexto efectivo limitado en el ejemplo de ejecucion: el comando de referencia usa `--ctx 512`; la longitud de contexto maxima real del modelo base en esta distribucion no esta documentada.
- KV cache en int8: con `--kv-dtype int8`, solo los primeros 9 de 128 tokens coinciden con KV FP32; la precision degrada en el resto de la secuencia.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones de sesgo ni mecanismos de mitigacion para el modelo base; el answer check arroja 27/33 respuestas correctas, lo que indica una tasa no trivial de fallos incluso en prompts simples.
- Idiomas: la lista oficial de idiomas no esta disponible; solo hay evidencia de pruebas en ingles y coreano.
- Proyecto independiente: la publicacion no esta afiliada, respaldada ni patrocinada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Alcance de la cuantizacion: W8 (8 bits de peso) afecta a la fidelidad numerica aunque las metricas KL publicadas sean bajas (0,0011 en WikiText-2) frente a FP32.
- Mas advertencia: no se ha confirmado el uso de datos de usuario de Kakao en el entrenamiento; la card del modelo base afirma que no se usaron datos de usuarios de Kakao ni en preentrenamiento ni en postentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Revision concreta del modelo base citada: https://huggingface.co/kakaocorp/kanana-2-3b-instruct/tree/6a5d7889964c4c590299d16e309eabab1f73f8a9
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-deepx/
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao sobre la serie Kanana-2 SLM: https://tech.kakao.com/posts/826
- Coleccion Kanana-2 SLM en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
