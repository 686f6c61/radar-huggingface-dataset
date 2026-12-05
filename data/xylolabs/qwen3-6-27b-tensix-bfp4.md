# Xylolabs/Qwen3.6-27B-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tensix-BFP4 es una cuantizacion del modelo denso Qwen3.6-27B (Qwen Team, abril de 2026) realizada por Xylolabs para su ejecucion sobre NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer denso de 27.781 millones de parametros orientado a generacion de codigo de nivel flagship, con capacidades multimodales de entrada imagen-texto segun el pipeline declarado (image-text-to-text). Esta version aplica cuantizacion de bloque en punto flotante (block floating point, BFP) a las matrices de atencion, DeltaNet y MLP, manteniendo el resto de tensores en bf16.

La relevancia de esta ficha radica en que el formato bfloat4_b reduce el peso empaquetado a 18,788 GB frente a los 53,79 GB del BF16 original, con una divergencia media KL de 0,03097 sobre 16.240 posiciones de texto en ingles y coreano, por debajo del limite de 1,5 veces la referencia Q4_K_M de llama.cpp (0,02582). Es, por tanto, una alternativa de cuantizacion pensada especificamente para el hardware de Tenstorrent, no para GPUs convencionales, y con un objetivo de fidelidad medido de forma explicita.

El modelo se distribuye bajo licencia Apache 2.0, igual que el modelo base, e incluye scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`) para volcar los pesos a tensores ttnn. El repositorio unifica desde el 27 de noviembre de 2026 los formatos BFP4 y BFP8, anteriormente en repos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion y capas DeltaNet (hibrido atencion/DeltaNet), segun nombres de modulos del repo |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion, DeltaNet y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index json y `quant4.json` de metadatos de formato), mas BF16 de referencia y Q4_K_M de llama.cpp como comparativa |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de 27,78 mil millones de parametros. Los nombres de modulo presentes en el repositorio (`model.language_model.layers.0.mlp.down_proj.weight`, referencias a DeltaNet en la tabla de carpetas) indican una arquitectura hibrida que combina capas de atencion con capas DeltaNet, un mecanismo de memoria lineal recurrente. La cuantizacion de Xylolabs actua sobre las matrices de atencion, DeltaNet y MLP, dejando el resto de tensores en bf16; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de esta ficha es el esquema de cuantizacion de bloque en punto flotante (BFP) empaquetado para el formato de tile de Tensix. Los pesos se almacenan en safetensors con un `quant4.json` que describe el formato por capa, y se convierten a `ttnn.bfloat4_b` o `ttnn.bfloat8_b` con layout `TILE_LAYOUT` en DRAM. El repositorio incluye verificacion de round-trip (comparacion exacta entre el tensor empaquetado y el original en float) y una validacion de grid (`verify_grid.py`) que comprueba la integridad del empaquetado. La fidelidad se mide con divergencia KL media frente a BF16 sobre WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen3.6-27B.
- Generacion de codigo de nivel flagship, segun la descripcion del modelo base ("Flagship-Level Coding in a 27B Dense Model").
- Procesamiento de entrada imagen-texto: el pipeline declarado es image-text-to-text, por lo que el modelo base admite entradas multimodales de imagen.
- Soporte de plantilla de chat (`apply_chat_template` con `add_generation_prompt`), lo que permite conversaciones multi-turno.
- Ejecucion sobre NPUs Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal, ademas de inferencia estandar en transformers con `device_map="auto"`.
- Capacidades multilingues: la evaluacion cubre ingles y coreano; no se detalla la lista completa de idiomas.
- No se dispone de informacion sobre tool calling, function calling, modo thinking ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal del modelo es ejecutar un LLM de 27B en NPUs Wormhole o Blackhole, donde el formato bfloat4_b reduce el peso a 18,788 GB y permite encajar el modelo en la memoria del acelerador sin recurrir a GPUs.
- Generacion de codigo en produccion sobre aceleradores Tensix: el modelo base esta orientado a codigo, y esta cuantizacion permite integrarlo en pipelines de generacion y revision de codigo ejecutados en infraestructura Tenstorrent, con un coste de fidelidad medido (KL 0,03097).
- Investigacion en cuantizacion de bloque: el repositorio incluye scripts de empaquetado y verificacion, por lo que sirve como referencia reproducible para estudiar el impacto de BFP4 frente a Q4_K_M en un modelo denso de 27B.
- Evaluacion comparativa de fidelidad: los datos de KL sobre WikiText-2 y Wikipedia coreana permiten usar el modelo como banco de pruebas para medir la degradacion de la cuantizacion BFP4 en tareas de texto plano y conversacional.
- Procesamiento de documentos con imagen: al declarar pipeline image-text-to-text, puede emplearse para tareas de descripcion o extraccion de informacion a partir de imagenes combinadas con texto, siempre que el modelo base lo soporte.
- Prototipado en transformers: la model card incluye un ejemplo funcional con `AutoModelForCausalLM` y `device_map="auto"`, lo que permite validar el modelo en CPU/GPU antes de portarlo a Tensix.
- Servicio de chat multi-turno: el uso de plantilla de chat y la ventana de contexto del modelo base (no disponible) permiten desplegar asistentes conversacionales, con la cautela de que la fidelidad se ha medido solo en ingles y coreano.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 18,788 | 30,963 | 53,79 | 16,811 |
| KL media a BF16 | 0,03097 | 0,00081 | 0 | 0,02582 |
| Posiciones evaluadas | 16.240 (WikiText-2 test + Wikipedia coreana, plano y chat) | idem | idem | idem |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las divergencias KL anteriores.

## Requisitos de hardware

- VRAM/DRAM estimada: 18,788 GB para BFP4 y 30,963 GB para BFP8 en formato empaquetado; 53,79 GB para BF16 de referencia.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal (version v0.81.1 segun la model card) y ttnn.
- Inferencia en transformers: el ejemplo usa `dtype="bfloat16"` y `device_map="auto"`, por lo que requiere memoria suficiente para los pesos en bf16 (aproximadamente 55 GB) si se carga sin el empaquetado Tensix.
- GPU consumer: no se documenta soporte; el formato bfloat4_b es especifico de ttnn y no es directamente compatible con GPUs NVIDIA o AMD. Para GPU habria que usar el BF16 original o el Q4_K_M de llama.cpp.
- Opciones de despliegue: tt-metal con `models/demos/qwen38_27b_qb2/demo/text_demo.py`, ttnn para empaquetado manual, y transformers para validacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tensix-BFP4 | 27,78B | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | 27,78B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.6-27B Q4_K_M (llama.cpp) | 27,78B | no disponible | Q4_K_M | Apache 2.0 | conversion comunitaria |

La comparativa se limita al mismo modelo base en distintos formatos, ya que no se dispone de datos de benchmarks de tareas que permitan contrastarlo con otras familias de modelos de tamano similar. El dato diferencial es la KL media: BFP4 (0,03097) queda por encima de Q4_K_M (0,02582) pero dentro del margen declarado de 1,5 veces, mientras que BFP8 (0,00081) es practicamente indistinguible de BF16.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media KL de 0,03097 frente a BF16, superior a la de Q4_K_M (0,02582); no es una cuantizacion sin perdida y puede degradar tareas sensibles a precision, como matematicas o codigo complejo.
- El modelo esta empaquetado para Tensix; no es directamente ejecutable en GPUs convencionales con el formato bfloat4_b. Para GPU debe usarse el BF16 original o una cuantizacion GGUF.
- La evaluacion de fidelidad cubre solo ingles y coreano; no hay datos de degradacion en castellano ni en otros idiomas, por lo que el comportamiento multilingue en produccion es incierto.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la documentacion proporcionada.
- El repositorio tiene 146 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs y la atribucion al modelo base.
- El ejemplo de la model card descarga la carpeta `bfp4/*` del repositorio `Qwen3.6-27B-Tenstorrent-Tensix`, no del ID `Xylolabs/Qwen3.6-27B-Tensix-BFP4`; conviene verificar la ruta correcta antes de automatizar la descarga.
- La version de tt-metal indicada (v0.81.1) y la ruta de demo (`qwen38_27b_qb2`) deben coincidir con el entorno del usuario; no se documentan requisitos de version de Python ni de ttnn.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/LICENSE
