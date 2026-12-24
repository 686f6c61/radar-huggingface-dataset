# Xylolabs/Qwen3-4B-Thinking-2507-DEEPX

## Resumen

Qwen3-4B-Thinking-2507-DEEPX es una cuantización mixta de 6 y 8 bits del modelo Qwen3-4B-Thinking-2507 (4.000 millones de parámetros, 3.600 millones sin embeddings, 36 capas) publicada por Xylolabs para su ejecución en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El repositorio redistribuye el modelo original de Qwen compilado en 56 grafos DXNN (una capa de proyecciones QKV, 36 bloques transformer fusionados y 19 shards de la cabeza LM) que permanecen residentes en 3,35 GiB de DRAM de la NPU, sin intercambio de bancos de memoria.

El modelo base resuelve tareas de razonamiento complejo únicamente en modo thinking: el template de chat inserta automáticamente la etiqueta de apertura think y el modelo genera tratamientos razonados largos antes de la respuesta final. Frente a la versión original, la revisión 2507 mejora el rendimiento en razonamiento lógico, matemáticas, ciencia y código, así como el uso de herramientas y la comprensión de contexto largo. Su relevancia actual radica en que acerca un modelo de razonamiento con contexto de 262.144 tokens nativos a hardware de borde (NPU DX-M1 en formato M.2 PCIe 3.0 x4), con un runtime abierto en Rust y licencia Apache 2.0.

Es un proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd. La cuantización reduce la huella a 4,4 GB de repositorio y permite ejecutar el modelo en una tarjeta de borde a unos 10 tokens por segundo, con una fidelidad medida de 91,3 % de top-1 en WikiText-2 y 92,1 % en chat respecto a PyTorch FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con GQA: 32 cabezas Q, 8 cabezas KV, 36 capas |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; la configuración de ejemplo del runtime usa 2.176 tokens de contexto |
| Tipos de cuantizacion | Mixta 6 y 8 bits en grafos DXNN; KV cache en FP32 o INT8 (opción `--kv-dtype int8`) |
| Idiomas soportados | No disponible (la model card cita comprobaciones de thinking en ingles y coreano) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-4B-Thinking-2507) |
| Formato de pesos | Grafos DXNN para la NPU DEEPX DX-M1 (`graphs/`) más `pack/tokenizer.json`; librería `dxrt` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 densa: 36 capas transformer con atención de consultas agrupadas (GQA) de 32 cabezas Q y 8 KV, 4.000 millones de parámetros totales y 262.144 tokens de contexto nativo. El entrenamiento del base se realizó en dos fases (preentrenamiento y postentrenamiento) según la documentación de Qwen; la model card no detalla el número de tokens, la composición del dataset ni el uso concreto de RLHF o DPO.

La aportación técnica de esta versión DEEPX es la compilación a DXNN: 56 grafos (capa `l00_qkv`, 36 bloques transformer fusionados y 19 shards de la cabeza LM) residentes íntegramente en 3,35 GiB de DRAM de la NPU, con un tiempo de carga de entre 2,18 y 2,26 s. El runtime dx-open-runtime (Rust) está compilado para Linux y requiere el driver dxm1-open; el modelo solo funciona en modo thinking, por lo que el template de chat debe terminar con la etiqueta de apertura think. Las métricas de fidelidad (KL 0,0382 y top-1 91,3 % en WikiText-2 con 4.088 filas; KL 0,0485 y top-1 92,1 % en chat con 315 filas) se midieron contra PyTorch FP32.

## Capacidades

- Generación de texto autoregresiva con razonamiento extenso en modo thinking obligatorio.
- Razonamiento lógico, matemáticas, ciencia y código, con modos de thinking de longitud ampliada.
- Comprensión de contexto largo, hasta 262.144 tokens en el modelo base.
- Seguimiento de instrucciones mejorado, uso de herramientas (tool calling) y alineación con preferencias humanas según la documentación del modelo base.
- Razonamiento de múltiples pasos y flujos de agente, gestionados por el llamador mediante el protocolo de chat (la card no documenta soporte específico de function calling en el runtime).
- Capacidades multilingües: no disponibles de forma explícita; se mencionan pruebas en inglés y coreano.
- Capacidades especiales: no dispone de visión ni audio; únicamente texto.
- Ejecución en NPU de borde DX-M1 sin GPUs ni cambio de bancos de memoria.

## Casos de uso

- Asistentes de razonamiento en dispositivos de borde: una caja industrial o un kiosco con DX-M1 puede ejecutar un modelo de razonamiento de 4B a ~10 tok/s sin depender de la nube, útil cuando los datos no pueden salir del emplazamiento.
- Análisis de documentos técnicos largos: el modelo base soporta 262.144 tokens nativos, aunque la configuración recomendada para DX-M1 usa 2.176 tokens de contexto; sirve para resumir informes, registros de error o normativa si se limita la entrada a la ventana configurada.
- Educación y tutoria en matemáticas o ciencias: el modo thinking produce explicaciones paso a paso; la comprobación de thinking en silicio (6 de 7 ítems) indica que las respuestas completas son viables con ventanas de hasta 2.048 tokens nuevos.
- Automatización de soporte técnico multilingüe (inglés y coreano en las pruebas): conversaciones de un turno con respuesta razonada en entornos con red intermitente.
- Analítica embebida en sistemas de fabricación: generación de explicaciones de alertas y clasificación de incidencias a partir de registros de sensores, desplegando el runtime dx_open_llm como proceso local en Linux.
- Prototipado de investigación en hardware de borde: base para estudiar cuantización mixta 6/8 bits y grafos DXNN con un runtime abierto y métricas de fidelidad reproducibles contra PyTorch FP32.
- Evaluación de despliegues sin GPU: entornos que requieren baja potencia y PCIe 3.0 x4 como enlace, con un consumo de DRAM de NPU de 3,35 GiB y una carga inferior a 2,3 s.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, `dxm1-open` y `dx_open_llm` v0.5.0 sobre Linux, prompt de 128 tokens de WikiText-2 y 128 tokens greedy:

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 9,77 tok/s (102,3 ms/tok) |
| Decode (`--async-reap`, idéntico bit a bit vs KV FP32) | 9,92 tok/s (100,8 ms/tok) |
| Decode (`--kv-dtype int8`) | 10,14 tok/s (98,7 ms/tok) |
| Huella en NPU | 3,35 GiB (56 grafos, carga de 2,18–2,26 s) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0382 / 91,3 % |
| Chat KL / top-1 (315 filas) | 0,0485 / 92,1 % |
| Comprobación de thinking en silicio (7 ítems, EN/KO) | 6/7 (el séptimo se cortó por el límite de tiempo; FP32: 6/7) |

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) del modelo base en esta ficha; remite a la documentación de Qwen.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4). La huella en DRAM de NPU es de 3,35 GiB con los 56 grafos residentes.
- No es un formato para GPU convencional: los pesos son grafos DXNN propietarios y no se pueden cargar con llama.cpp, vLLM, Ollama ni TGI.
- Memoria del host: no disponible; el host de referencia es un Ryzen 5 9600X con Linux.
- Despliegue: compilar `dx_open_llm` (Rust) desde dx-open-runtime v0.5.0 con el driver dxm1-open; el tokenizador requiere `pip install 'tokenizers<1'`.
- Rendimiento: 9,77–10,14 tok/s en decodificación según opciones (FP32 KV, async-reap o KV INT8), con latencia de ~98–102 ms por token.
- Consumo y temperatura: no disponibles; las mediciones se tomaron con la placa en frío a 59–61 °C.
- No cabe en GPU de consumo como RTX 4090 porque no existe una exportación de pesos estándar en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-DEEPX | 4,0B (denso) | 262.144 en el base; 2.176 en la configuración de ejemplo | ~10 tok/s en DX-M1; top-1 91,3 % WikiText-2 | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| Qwen/Qwen3-4B-Thinking-2507 | 4,0B (denso) | 262.144 | No disponible en esta ficha; referencia FP32 de las métricas del DEEPX | Apache 2.0 | Hugging Face, vLLM, llama.cpp, Ollama |
| Otros modelos de razonamiento de ~4B en NPU de borde | No disponible | No disponible | No disponible | No disponible | No disponibles en la información proporcionada |

La comparativa frente a alternativas de la misma categoría (modelos de razonamiento de ~4B cuantizados para aceleradores de borde) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en modo thinking: no admite generaciones sin razonamiento previo y el template de chat debe incluir la etiqueta de apertura think.
- La ventana de contexto real en la configuración de ejemplo es de 2.176 tokens, muy por debajo de los 262.144 tokens nativos del base; contextos largos pueden no caber en la DRAM de la NPU.
- Fidelidad reducida por la cuantización mixta 6/8 bits: top-1 del 91,3 % en WikiText-2 y 92,1 % en chat respecto a FP32, con mayor riesgo de deriva en cadenas de razonamiento largas.
- Dependencia de hardware y software propietarios: requiere DEEPX DX-M1, driver dxm1-open y compilación del runtime; no hay soporte en GPU, CPU estándar ni formatos GGUF o safetensors.
- En las pruebas de thinking en silicio, uno de los siete ítems se cortó por límite de tiempo; en producción es necesario dimensionar los límites de generación, que la card recomienda amplios para tareas complejas.
- Momento de publicación: 0 descargas y 0 likes en Hugging Face; proyecto comunitario sin afiliación con DEEPX.
- Riesgo de alucinación inherente al razonamiento extendido: no se documentan salvaguardas específicas ni evaluación de sesgos en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y respetar las marcas de DEEPX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-DEEPX
- Modelo base Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/tree/768f209d9ea81521153ed38c47d515654e938aea
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
