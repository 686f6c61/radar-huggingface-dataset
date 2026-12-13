# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion post-entrenamiento del modelo denso Qwen3.6-27B de Qwen Team, adaptada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El resultado se distribuye como pesos safetensors en formato block floating point (bfloat4_b y bfloat8_b), listos para cargarse con ttnn/tt-metal o con transformers en bfloat16. El repositorio incluye dos carpetas de precision (bfp4 y bfp8) con scripts de empaquetado y verificacion propios.

El modelo base es un transformer denso de 27.781 millones de parametros (27,78 B) con torre de vision, disenado por Qwen para tareas de codigo, razonamiento y comprension de imagen y texto. La cuantizacion de Xylolabs reduce el peso empaquetado a 18,788 GB en BFP4 y 30,963 GB en BFP8, con una divergencia KL media frente a BF16 de 0,03097 y 0,00081 respectivamente, medidas sobre 16.240 posiciones de texto en ingles y coreano.

La relevancia actual es doble: por un lado, demuestra que un modelo de ~28 B puede ejecutarse en hardware NPU no-GPU con decodificacion de ~10,9 tok/s en una placa TT-QuietBox 2 (dos chips Blackhole en paralelo tensorial); por otro, publica la metodologia y las herramientas (tensix-bfp-gptq, tensix-runner) bajo Apache 2.0, lo que facilita reproducir el pipeline en otros modelos. La licencia permisiva y el formato abierto lo hacen apto para evaluacion en produccion sobre silicio Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (pipeline image-text-to-text); atencion, DeltaNet y MLP cuantizados en block floating point |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) para atencion, DeltaNet y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 104,3 GB; carpeta bfp4 de 18,788 GB y bfp8 de 30,963 GB empaquetadas) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de 27,78 B de parametros con atencion estandar y capas DeltaNet, ademas de una torre de vision que habilita el pipeline image-text-to-text. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo GPTQ con block floating point (BFP) sobre las matrices de atencion, DeltaNet y MLP, manteniendo el resto de pesos en bf16. Cada formato se publica en su propia carpeta con un fichero de configuracion de cuantizacion (quant4.json) que mapea capa y modulo al formato asignado.

La innovacion tecnica principal es el empaquetado nativo para Tensix: los pesos se convierten a ttnn.bfloat4_b o ttnn.bfloat8_b con layout TILE_LAYOUT en DRAM, y se verifican mediante scripts (pack_tensix.py, verify_grid.py) que hacen round-trip de los valores empaquetados. La model card reporta que en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 32 y 63 alcanzan un PCC de al menos 0,99999, lo que respalda que la tabla de precision se mantiene en Blackhole. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno en el modelo base Qwen3.6-27B.
- Generacion de codigo, con el modelo base descrito por Qwen como "flagship-level coding in a 27B dense model".
- Matematicas y razonamiento de varios pasos, heredados del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no se ejecuta aun en dispositivo Tensix segun la model card.
- Soporte de plantilla de chat (chat template) con roles system/user/assistant.
- Capacidades multilingues del modelo base: la evaluacion KL de la cuantizacion cubre ingles y coreano, pero no se publica la lista completa de idiomas.
- No se confirma en la informacion disponible soporte de tool calling, function calling ni modo thinking explicito para esta cuantizacion.

## Casos de uso

- Inferencia en NPU Tenstorrent: el caso principal es desplegar el modelo en placas Wormhole o Blackhole con ttnn, usando la carpeta bfp8 para maxima fidelidad (KL 0,00081) o bfp4 para minimizar huella (18,788 GB empaquetados).
- Evaluacion de hardware alternativo a GPU: util para equipos que quieren medir latencia y throughput de un modelo de ~28 B en silicio Tenstorrent antes de comprometer un cluster, con datos de referencia de 1.300 tok/s en prefill pp512 y 10,9 tok/s en decode tg128 sobre TT-QuietBox 2.
- Generacion de codigo en pipelines internos: al heredar las capacidades de codigo del Qwen3.6-27B, puede integrarse en asistentes de programacion o revision de parches, siempre que se ejecute en bf16 sobre GPU o en Tensix con la torre de texto.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite OCR, descripcion de figuras o respuesta a preguntas sobre capturas, aunque en la actualidad la torre de vision solo corre fuera del dispositivo Tensix.
- Servicio de chat multi-turno con contexto largo: la plantilla de chat y el modelo base permiten conversaciones con historial; la ventana de contexto concreta no se publica en esta ficha.
- Prototipado de cuantizacion BFP: los scripts pack_tensix.py y verify_grid.py sirven como referencia para cuantizar otros modelos densos y validar la fidelidad numerica antes de desplegar.
- Investigacion en eficiencia energetica: la model card reporta 101,6 W de consumo en decode sobre Blackhole, dato util para comparar coste energetico por token frente a GPU.

## Benchmarks y rendimiento

Datos publicados en la model card para Tenstorrent Blackhole (TT-QuietBox 2, dos chips p300c en paralelo tensorial, batch 1, decode eager sin MTP, relojes de stock, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0):

| Metrica | BFP8 |
|---|---|
| Prefill pp512 (tok/s) | 1.300 |
| Primer token con prompt de 512 tokens (ms) | 393,9 |
| Decode tg128 (tok/s) | 10,9 |
| Decode a profundidad 4096 (tok/s) | 10,8 |
| Consumo en decode (W) | 101,6 |

Fidelidad de la cuantizacion frente a BF16 (KL media sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, texto plano y con plantilla de chat):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| bfp4 | bfloat4_b en atencion, DeltaNet y MLP | 18,788 | 0,03097 |
| bfp8 | bfloat8_b en atencion, DeltaNet y MLP | 30,963 | 0,00081 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 104,3 GB; la carpeta bfp4 empaquetada son 18,788 GB y la bfp8 30,963 GB. En GPU con transformers en bfloat16 se necesita espacio para los 27,78 B de parametros (aproximadamente 56 GB en bf16, mas overhead).
- GPU recomendadas: para bf16 completo, A100 80 GB, H100 80 GB o dos RTX 4090 de 24 GB con sharding; para cuantizaciones adicionales no incluidas en este repo, seria necesario reconvertir los pesos.
- Consumer GPU: la carpeta bfp4 (18,788 GB) es la unica que podria aproximarse a una RTX 4090 de 24 GB, pero el formato bfloat4_b es nativo de Tensix y no se ejecuta directamente en CUDA; en GPU habria que usar transformers con los pesos en bf16.
- Despliegue en Tensix: tt-metal v0.81.1, TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0, con el demo models/demos/qwen38_27b_qb2/demo/text_demo.py y QWEN_PRECISION_CONFIG=baseline.
- Despliegue en GPU/CPU: transformers con dtype bfloat16 y device_map="auto"; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: en TT-QuietBox 2 (Blackhole), 1.300 tok/s en prefill pp512, 393,9 ms hasta el primer token con prompt de 512 tokens y 10,9 tok/s en decode; no se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4 | 27,78 B | no disponible | BFP4/BFP8 para Tensix | apache-2.0 | Hugging Face, 130 descargas |
| Qwen/Qwen3.6-27B (base) | 27,78 B | no disponible | bf16 | apache-2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ de Qwen3.6-27B | 27,78 B | no disponible | Q4_K_M, AWQ, etc. | apache-2.0 | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de benchmarks de tareas para contrastar con alternativas de la misma categoria. La diferencia clave frente al base es el formato BFP para Tensix y la reduccion de tamano (18,788 GB frente a los ~56 GB en bf16).

## Limitaciones y advertencias

- La torre de vision no se ejecuta en dispositivo Tensix segun la model card; el pipeline image-text-to-text solo es funcional fuera del NPU.
- El formato bfloat4_b y bfloat8_b es especifico de Tensix; no es portable a CUDA sin reconvertir los pesos.
- La cuantizacion BFP4 introduce una KL media de 0,03097 frente a BF16, muy superior a la de BFP8 (0,00081); para tareas sensibles a la fidelidad conviene usar bfp8.
- La evaluacion de fidelidad se limita a ingles y coreano sobre WikiText-2 y Wikipedia; no hay datos para otros idiomas ni para tareas de codigo o matematicas.
- No se publica la longitud de contexto del modelo base en esta ficha, lo que impide garantizar conversaciones de contexto largo.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el NOTICE debe conservarse y las modificaciones de Xylolabs se rigen por la misma licencia.
- El rendimiento reportado corresponde a TT-QuietBox 2 con relojes de stock y decode eager; no se garantizan las mismas cifras en otras configuraciones Wormhole o Blackhole.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de evaluacion: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/LICENSE
