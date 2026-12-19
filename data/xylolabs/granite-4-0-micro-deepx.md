# Xylolabs/granite-4.0-micro-DEEPX

## Resumen
`Xylolabs/granite-4.0-micro-DEEPX` es una distribucion cuantizada a 8 bits del modelo instructivo `ibm-granite/granite-4.0-micro` de IBM, empaquetada en grafos DXNN v9 para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`. No es un modelo nuevo: es un port de inferencia que permite correr Granite-4.0-Micro (3B parametros, contexto largo) en hardware de borde con aceleracion NPU, sin GPU y sin necesidad de bancos de memoria externos.

El paquete incluye 54 grafos (`l00_qkv`, 40 bloques transformer fusionados con los multiplicadores muP plegados fuera de linea y 13 shards de LM-head) que permanecen residentes en 3,19 GiB de DRAM de la NPU. El proyecto es una iniciativa comunitaria de Xylolabs, no afiliada a DEEPX, y hereda la licencia Apache 2.0 del modelo base de IBM.

Su relevancia es practica: demuestra que un modelo de 3B con soporte de tool calling y contexto largo puede desplegarse en una tarjeta M.2 de bajo consumo con un rendimiento medido de ~10 tok/s, lo que abre la puerta a asistentes locales en entornos industriales, automocion o dispositivos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Granite-4.0-Micro); grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 3B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso configura `--ctx 512`) |
| Tipos de cuantizacion | 8 bits (DXNN v9); KV cache en FP32 o int8 |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino (segun el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN v9 + `pack/tokenizer.json` (libreria `dxrt`); tamano del repo 3,9 GB |

## Arquitectura y entrenamiento
El modelo subyacente, Granite-4.0-Micro, es un transformer denso de 3B parametros afinado desde Granite-4.0-Micro-Base con datasets de instruccion de licencia permisiva y datos sinteticos internos. IBM aplico supervised fine-tuning, alineamiento mediante reinforcement learning y fusion de modelos (model merging), con una plantilla de chat estructurada y un system prompt por defecto anadido en octubre de 2025 para mejorar la precision y seguridad de las respuestas.

La contribucion de Xylolabs es de despliegue, no de entrenamiento: convierte el modelo a grafos DXNN v9 de 8 bits para la NPU DX-M1, fusiona los 40 bloques transformer plegando los multiplicadores muP offline y divide la LM-head en 13 shards. El resultado son 54 grafos que caben en 3,19 GiB de DRAM de la NPU sin intercambio de bancos. La precision se mide contra PyTorch FP32: KL de 0,0106 en WikiText-2 (512 tokens), top-1 del 95,3 % y top-5 del 99,8 %; en silicio real, KL de 0,00044 y coseno de 0,9997 en 8 prompts.

## Capacidades
- Generacion de texto instructivo con plantilla de chat de Granite.
- Razonamiento, resumen, clasificacion y extraccion de texto.
- Respuesta a preguntas y soporte de RAG.
- Tareas de codigo, incluida completacion Fill-In-the-Middle (FIM).
- Function calling y tool calling para agentes.
- Dialogo multilingue en 12 idiomas.
- Decodificacion con KV cache en FP32 o int8 y modo asincrono (`--async-reap`) bit-exacto respecto a FP32.
- Ejecucion integra en NPU DX-M1 con todos los grafos residentes en memoria.

## Casos de uso
- Asistentes locales en dispositivos de borde: el modelo corre en una tarjeta M.2 DX-M1 sin GPU, ideal para terminales industriales, kioscos o equipos embebidos que necesitan un asistente de ~10 tok/s con consumo reducido.
- Atencion al cliente multilingue: con 12 idiomas soportados y plantilla de chat, puede gestionar conversaciones multi-turno en entornos sin conectividad a la nube.
- Agentes con tool calling en automatizacion industrial: el soporte de function calling permite orquestar acciones sobre APIs locales o PLCs desde un dispositivo con NPU.
- RAG en entornos air-gapped: clasificacion, extraccion y respuesta sobre documentos internos sin salida a internet, aprovechando el contexto del modelo base.
- Generacion y completado de codigo en estaciones de trabajo: las capacidades FIM permiten integrarlo en editores o pipelines locales de revision.
- Clasificacion y extraccion de documentos en lote: el rendimiento de ~10 tok/s y la residencia completa en NPU lo hacen adecuado para procesamiento continuo de formularios o tickets.
- Prototipado de investigacion en hardware de borde: el runtime abierto `dx-open-runtime` y los benchmarks publicados permiten reproducir y comparar experimentos de cuantizacion 8-bit en NPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 9,90 tok/s (101,0 ms/tok) |
| Decode (`--async-reap`, bit-exacto vs KV FP32) | 10,03 tok/s (99,7 ms/tok) |
| Decode (`--kv-dtype int8`) | 10,17 tok/s (98,3 ms/tok) |
| Huella en NPU | 3,19 GiB (54 grafos, carga de 2,30-2,43 s) |
| KL / coseno / top-1 en silicio (8 prompts) | 0,00044 / 0,9997 / 8/8 |
| Verificacion de respuestas (33 items, EN/KO) | 24/33 (FP32: 25/33; 1 flip de margen estrecho) |
| KL en WikiText-2 off-device (512 tokens) | 0,0106 (top-1 95,3 %, top-5 99,8 %) |

Medido en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en frio a 58-62 C.

## Requisitos de hardware
- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4) con 3,19 GiB de DRAM dedicada para los grafos.
- Host Linux x86-64 (el benchmark usa Ryzen 5 9600X); no requiere GPU.
- Driver `dxm1-open` y runtime `dx-open-runtime` (commit `d4af7ab3` o posterior), compilado con Cargo/Rust.
- No cabe en GPU consumer porque el formato es DXNN v9 especifico de la NPU; para GPU o CPU habria que usar el modelo base en safetensors/GGUF.
- Despliegue mediante `dx_open_llm` con flags `--fast --spin-us 2000 --async-reap`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia medida: ~98-101 ms por token; carga de grafos de 2,30-2,43 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| granite-4.0-micro-DEEPX | 3B | No disponible | Apache 2.0 | NPU DX-M1 (DXNN v9, 8-bit) |
| ibm-granite/granite-4.0-micro | 3B | No disponible | Apache 2.0 | GPU/CPU (safetensors) |
| Modelos 3B instruct de otros fabricantes | 3B | No disponible | Variable | GPU/CPU |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada. Frente al modelo base de IBM, la version DEEPX sacrifica portabilidad (solo NPU DX-M1) a cambio de ejecucion local sin GPU a ~10 tok/s con precision cercana a FP32.

## Limitaciones y advertencias
- El paquete solo funciona en NPU DEEPX DX-M1 con `dx-open-runtime`; no es portable a GPU, CPU u otras NPU.
- La cuantizacion 8-bit introduce degradacion menor: 24/33 frente a 25/33 en la verificacion de respuestas, con un flip de margen estrecho.
- El modelo base puede alucinar y hereda los sesgos de sus datos de entrenamiento; no se documentan sesgos especificos en la informacion disponible.
- La longitud de contexto del modelo base no se detalla en la ficha; el ejemplo de uso limita `--ctx 512`, por lo que el contexto largo debe validarse por el usuario.
- El proyecto es comunitario y no esta respaldado por DEEPX; el soporte y mantenimiento dependen de Xylolabs.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las marcas registradas de DEEPX y el aviso NOTICE.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/granite-4.0-micro-DEEPX
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro/tree/56111ae135df9c53a78c99028e7bc24035a9e979
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio del modelo base: https://github.com/ibm-granite/granite-4.0-language-models
- Coleccion Granite 4.0: https://huggingface.co/collections/ibm-granite/granite-40-language-models-6811a18b820ef362d9e5a82c
- Documentacion Granite: https://www.ibm.com/granite/docs/
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Badge de calificacion: https://mot.isitopen.ai/model/1160
