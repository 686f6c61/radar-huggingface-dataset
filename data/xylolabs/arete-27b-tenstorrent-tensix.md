# Xylolabs/Arete-27B-Tenstorrent-Tensix

## Resumen

Arete-27B-Tenstorrent-Tensix es una distribucion cuantizada del modelo NousResearch/Arete-27B, un ajuste supervisado (SFT) de Qwen/Qwen3.8-27B realizado por Nous Research. La publica Xylolabs y su proposito no es ofrecer un modelo nuevo, sino empaquetar los pesos en formatos de bloque de coma flotante (BFP4 y BFP8) que las NPU Tensix de Tenstorrent pueden ejecutar de forma nativa a traves de tt-metal y TT-NN. Resuelve, por tanto, el problema de desplegar un modelo denso de 27 000 millones de parametros en aceleradores de inferencia de Tenstorrent sin recurrir a GPU convencionales.

La relevancia del artefacto es de infraestructura: demuestra que un transformer denso de esta escala, con atencion hibrida y capas DeltaNet, puede cuantizarse a 4 y 8 bits por bloque manteniendo una divergencia KL muy baja respecto a BF16 (0,02909 en BFP4 y 0,00071 en BFP8 sobre 16 240 posiciones de texto en ingles y coreano). El repositorio ocupa 106 GB e incluye los pesos en safetensors, scripts de empaquetado y verificacion, y utilidades para ejecutar el modelo tanto en transformers como en hardware Blackhole.

El modelo base conserva la arquitectura y capacidades de Qwen3.8-27B, incluyendo torre de vision, plantilla de chat y etiquetas think. La cuantizacion se aplica a atencion, DeltaNet y MLP, dejando el resto en bf16 y la cabeza LM en bfloat8_b en la variante BFP4. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida y capas DeltaNet (heredada de Qwen3.8-27B) |
| Parametros totales | 27 000 millones (aproximado, segun denominacion del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) por bloque; resto en bf16; LM head en bfloat8_b en BFP4 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json y ficheros quant4.json / quant8.json de metadatos) |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un ajuste supervisado de Qwen/Qwen3.8-27B. La arquitectura es un transformer denso que combina atencion clasica con capas DeltaNet, un mecanismo de atencion lineal recurrente que reduce el coste de contexto largo. Esta distribucion no reentrena el modelo: parte de los pesos del SFT y aplica cuantizacion de bloque de coma flotante (block floating point) mediante la herramienta tensix-bfp-gptq de Xylolabs. En BFP4 se cuantizan a bfloat4_b las proyecciones de atencion, DeltaNet y MLP, mientras que la cabeza LM pasa a bfloat8_b y el resto queda en bf16. En BFP8 todas esas matrices pasan a bfloat8_b.

La innovacion tecnica esta en el empaquetado para Tensix: cada matriz se almacena en formato de bloque compartido (bfloat4_b, bfloat8_b) que la NPU procesa en TILE_LAYOUT dentro de DRAM, con verificacion de ida y vuelta mediante pack_tensix.py y verify_grid.py. La model card reporta que en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos, salvo casos en que los dos logits superiores de transformers quedan dentro de un paso de bfloat16, lo que respalda que la tabla de precision se mantiene en hardware Blackhole. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Razonamiento con modo thinking (etiquetas think) heredado de Qwen3.8-27B.
- Generacion de codigo y matematicas, segun las capacidades del modelo base.
- Torre de vision presente en los pesos, aunque la model card indica que no se ejecuta en dispositivo Tensix todavia; solo se validan prompts de texto.
- Soporte multilingue parcial: la evaluacion KL cubre ingles y coreano, sin listado oficial de idiomas.
- Ejecucion en transformers (bf16) y en NPU Tensix via tt-metal / TT-NN.
- No se documenta tool calling, function calling ni soporte de agentes en la informacion disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: ejecutar un modelo de 27B en una NPU Blackhole (TT-QuietBox 2) con prefill de 1 162 tok/s y decodificacion de 8,6 tok/s, adecuado para entornos donde no hay GPU NVIDIA.
- Servicio de chat de bajo consumo: con 65 W de potencia de decodificacion en Blackhole, el modelo encaja en despliegues con restricciones energeticas y cargas interactivas de batch 1.
- Evaluacion de cuantizacion BFP: usar las dos carpetas (bfp4 y bfp8) para medir el impacto de la precision en tareas propias, comparando la KL reportada con la observada en el dominio de interes.
- Prototipado en transformers: cargar la carpeta bfp4 en bf16 con device_map="auto" para validar prompts y plantillas antes de pasar al dispositivo.
- Investigacion en atencion lineal: estudiar el comportamiento de las capas DeltaNet bajo cuantizacion de bloque a 4 y 8 bits.
- Generacion de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, por lo que sirve para tareas bilingues en esos dos idiomas.
- Base para ajuste fino posterior: al ser Apache 2.0 y safetensors, permite partir de los pesos cuantizados o del modelo base para tareas especificas.

## Benchmarks y rendimiento

Precision respecto a BF16 (KL media sobre 16 240 posiciones de WikiText-2 y Wikipedia en coreano, texto plano y con plantilla de chat):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 (bfp4/) | Atencion, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 17,596 | 0,02909 |
| Xylolabs BFP8 (bfp8/) | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16 | 30,963 | 0,00071 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion sin MTP, decodificacion trazada, relojes de stock, media de 3 ejecuciones con tensix-runner 70287df sobre TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia de decodificacion (W) |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (bfp8/) | 1 162 | 440,4 | 8,6 | 8,6 | 65,0 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma explicita; el repositorio completo ocupa 106 GB, la carpeta bfp4 pesa 17,596 GB y la bfp8 30,963 GB empaquetadas.
- GPU recomendadas: no especificadas en la informacion; el destino principal es la NPU Tensix de Tenstorrent.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos, bfp4 (17,6 GB) podria caber en GPUs con 24 GB o mas, pero no se documenta soporte ni rendimiento.
- Opciones de despliegue: transformers (bf16, device_map="auto"), tt-metal v0.81.1 con demo qwen38_27b_qb2, TT-NN 0.83.0 y tensix-runner.
- Latencia y throughput en Blackhole: primer token 440,4 ms con prompt de 512 tokens, decodificacion 8,6 tok/s a profundidad 128 y 4096, prefill 1 162 tok/s, 65 W en decodificacion.
- Requisitos de software en dispositivo: KMD 2.12.0, firmware 19.15.0, TT-NN 0.83.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-Tenstorrent-Tensix | ~27B denso | no disponible | BFP4 / BFP8 por bloque | Apache 2.0 | Tenstorrent Tensix (Blackhole) |
| NousResearch/Arete-27B | ~27B denso | no disponible | bf16 | Apache 2.0 (segun modelo base) | GPU convencionales |
| Qwen/Qwen3.8-27B | ~27B denso | no disponible | bf16 y otras | no disponible | GPU convencionales |

La comparativa se limita al linaje directo porque la informacion disponible no incluye modelos de terceros con cuantizacion BFP para Tensix. No se dispone de datos de rendimiento en tareas para ninguno de los tres en la informacion proporcionada, por lo que la comparacion se reduce a formato, licencia y hardware.

## Limitaciones y advertencias

- La torre de vision no se ejecuta en dispositivo Tensix; solo se validan prompts de texto.
- La evaluacion de precision cubre unicamente ingles y coreano; el comportamiento en otros idiomas no esta medido.
- La cuantizacion BFP4 introduce una KL media de 0,02909 frente a BF16, mayor que la de BFP8 (0,00071); para tareas sensibles a la precision conviene usar bfp8.
- No se documentan resultados de benchmarks de tareas, por lo que no se puede verificar la calidad en razonamiento, codigo o matematicas.
- El rendimiento reportado es de batch 1 y sin MTP; el throughput en produccion con concurrencia no esta medido.
- El modelo base puede presentar sesgos y alucinaciones; la cuantizacion no los corrige y puede amplificarlos en BFP4.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar NOTICE y la licencia del modelo base NousResearch/Arete-27B antes de desplegar.
- El repositorio completo ocupa 106 GB; descargar solo la carpeta necesaria con el filtro --include.
- La fecha de creacion del repositorio (2026-11-11) y las actualizaciones indicadas en la model card deben verificarse contra el estado actual del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de evaluacion tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE dentro del repositorio del modelo
