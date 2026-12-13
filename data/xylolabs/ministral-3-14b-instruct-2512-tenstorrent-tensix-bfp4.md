# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Ministral-3-14B-Instruct-2512 de Mistral AI, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original es un transformer decoder-only de 13.506.073.600 parametros con licencia Apache 2.0, orientado a generacion de texto e instrucciones en once idiomas. Esta version elimina la torre de vision y su proyector, conservando unicamente la parte textual.

La relevancia de esta ficha radica en que no es una cuantizacion generica: emplea formatos de coma flotante por bloques (block floating point) propios del hardware Tensix, concreta­mente bfloat4_b y bfloat8_b, y se distribuye en dos variantes (text-BFP4 y text-BFP8) con tamanos empaquetados de 10,576 GB y 15,609 GB respectivamente. Incluye artefactos de verificacion (pack_tensix.py, verify_grid.py) y datos de rendimiento medidos en una placa TT-QuietBox 2 con un chip Blackhole.

El modelo resuelve el problema de desplegar un LLM de ~14B en aceleradores Tensix con un compromiso controlado entre precision y velocidad. Frente a ejecutar el BF16 original, la variante BFP8 reduce el peso a menos de un tercio manteniendo una divergencia KL media de 0,00046 respecto a BF16, mientras que BFP4 alcanza 0,01849. La licencia Apache 2.0 y el soporte de once idiomas lo hacen apto tanto para investigacion como para produccion en entornos con hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral; sin torre de vision en esta exportacion) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado para Tensix; indice model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Mistral AI con 13.506.073.600 parametros, entrenado por el autor original; esta exportacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Lo que si documenta Xylolabs es el proceso de cuantizacion: se aplica un esquema de block floating point sobre los pesos BF16 del modelo original, con una politica por capas. En la variante BFP4, las capas MLP usan bfloat4_b, la atencion usa bfloat8_b y el resto de tensores permanece en bf16. En la variante BFP8, tanto atencion como MLP usan bfloat8_b y el resto se mantiene en bf16.

La innovacion tecnica principal es la alineacion con el formato nativo de las NPU Tensix, que operan con bloques de coma flotante compartiendo exponente. El repositorio incluye utilidades para empaquetar matrices (pack_tensix.py) y verificar la rejilla empaquetada (verify_grid.py), ademas de ficheros de metadatos (quant4.json) que describen el formato por capa. La validacion de fidelidad se hizo comparando la salida del modelo empaquetado contra el BF16 original: 32 tokens greedy identicos en dispositivo y coincidencia por PCC de al menos 0,99996 en las capas 0, 20 y 39. La divergencia KL se midio sobre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat, usando como referencia un limite de 1,5 veces el KL de una cuantizacion Q4_K_M.

## Capacidades

- Generacion de texto e instrucciones en once idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Razonamiento de multiples pasos y conversacion multiturno, heredado del modelo instruct base.
- Generacion de codigo y matematicas (capacidades propias del modelo base; no se documentan metricas especificas en esta exportacion).
- Soporte de plantilla de chat (apply_chat_template) para formateo de mensajes de sistema, usuario y asistente.
- Capacidad de ejecucion tanto en transformers (dtype bfloat16, device_map auto) como en dispositivo Tensix mediante TT-NN.
- No incluye vision: la torre de vision y su proyector fueron eliminados deliberadamente en esta exportacion.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (depende del modelo base).
- Modo thinking o etiquetas think: no documentado en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal es servir Ministral-3-14B en placas Wormhole o Blackhole usando la variante BFP8, que ocupa 15,609 GB empaquetados y rinde 2.937 tok/s de prefill (pp512) y 20,4 tok/s de decodificacion (tg128) en un chip Blackhole.
- Generacion de texto a gran escala con coste energetico controlado: la decodificacion en Blackhole consume 76,1 W a profundidad 4096, lo que permite planificar costes por token en centros de datos con NPU.
- Asistentes conversacionales multilingues: con soporte de once idiomas y plantilla de chat, sirve para atencion al cliente en espanol, frances, aleman, arabe o japones desde un unico modelo.
- Prototipado e investigacion en cuantizacion: los ficheros quant4.json, pack_tensix.py y verify_grid.py permiten estudiar el impacto de BFP4 frente a BFP8 con metricas KL reproducibles.
- Pipelines de generacion de codigo en entornos con hardware Tenstorrent: integrable via transformers en fase de desarrollo y via TT-NN en produccion, con verificacion de fidelidad frente a BF16.
- Evaluacion comparativa de precision: la tabla de KL (0,00046 para BFP8 y 0,01849 para BFP4) permite decidir que variante usar segun tolerancia a la degradacion en tareas de clasificacion o extraccion de informacion.
- Servicio de inferencia batch 1 de baja latencia: primer token en 174,3 ms con prompt de 512 tokens en Blackhole, adecuado para aplicaciones interactivas donde el time-to-first-token es critico.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de una placa p300c, batch 1, decodificacion trazada sin MTP, relojes de stock, media de 3 ejecuciones con tensix-runner 5fd3503 sobre TT-NN 0.83.0):

| Metrica | text-BFP8 |
|---|---:|
| Prefill pp512 (tok/s) | 2.937 |
| Primer token con prompt de 512 tokens (ms) | 174,3 |
| Decodificacion tg128 (tok/s) | 20,4 |
| Decodificacion a profundidad 4096 (tok/s) | 19,6 |
| Potencia de decodificacion (W) | 76,1 |

Fidelidad respecto a BF16 (KL medio sobre 12.104 posiciones de ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---:|---:|
| text-BFP4 | 10,576 | 0,01849 |
| text-BFP8 | 15,609 | 0,00046 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino son NPU Tensix con memoria propia; el tamano empaquetado es de 10,576 GB (BFP4) y 15,609 GB (BFP8).
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; los datos de rendimiento se midieron en un chip Blackhole de una placa TT-QuietBox 2.
- GPU consumer: no es el objetivo de esta exportacion; para ejecucion en GPU se usaria el modelo base en BF16 (aproximadamente 27 GB en bf16) o cuantizaciones GGUF/AWQ del modelo original.
- Software de despliegue: TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0) y tt-transformers con tt-metal v0.81.1 y la opcion --use_hf_rope; tambien es cargable con transformers en bfloat16 para validacion.
- Herramientas auxiliares: tensix-runner (commit 5fd3503), pack_tensix.py y verify_grid.py incluidos en el repositorio.
- Latencia y throughput: primer token en 174,3 ms y 20,4 tok/s de decodificacion en Blackhole segun la tabla anterior; no se proporcionan datos para Wormhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 (esta ficha) | 13,5B | no disponible | Apache 2.0 | BFP4/BFP8 para Tensix | Sin vision; 10,576 GB (BFP4) y 15,609 GB (BFP8) |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 13,5B | no disponible | Apache 2.0 | BF16, GPU/CPU | Modelo base con vision; referencia de fidelidad |
| Q4_K_M del modelo base (referencia citada en la model card) | 13,5B | no disponible | Apache 2.0 | GGUF, llama.cpp | Usado como umbral de KL (limite 1,5x) |

No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con alternativas; la comparacion se limita a formato, tamano y fidelidad KL.

## Limitaciones y advertencias

- Modelo especifico de hardware: los pesos estan empaquetados para Tensix; no son directamente utilizables en GPU o CPU sin el modelo base o una cuantizacion alternativa.
- Sin vision: la torre de vision y el proyector fueron eliminados, por lo que no admite entradas de imagen.
- Perdida de precision: BFP4 presenta un KL medio de 0,01849 frente a BF16, unas 40 veces mayor que BFP8 (0,00046); puede degradar tareas sensibles a la precision numerica.
- Validacion limitada: la metrica KL se midio solo en ingles y coreano; no hay evidencia publicada para el resto de idiomas soportados.
- Sin benchmarks de tareas: no se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible, lo que impide comparar calidad funcional con alternativas.
- Contexto no documentado: la longitud de contexto del modelo base no se especifica en esta ficha.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en esta exportacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Mistral AI y de las herramientas de Tenstorrent (tt-metal, TT-NN) por separado.
- Dependencia de versiones: requiere TT-NN 0.83.0 y tt-metal v0.81.1 con --use_hf_rope; versiones distintas pueden alterar el rendimiento o la fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
