# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.8-27B realizada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un transformer multimodal de tipo image-text-to-text desarrollado por el equipo Qwen, con 27.781.427.952 parametros totales (segun los safetensors del repositorio) y licencia Apache 2.0.

La contribucion de Xylolabs no es un modelo nuevo, sino un pipeline de cuantizacion en formato block-floating-point (BFP) compatible con el stack tt-metal/ttnn de Tenstorrent. El repositorio empaqueta dos variantes: BFP4 (atención, DeltaNet y MLP en bfloat4_b, LM head en bfloat8_b, resto en bf16) con 17,596 GB empaquetados y KL medio de 0,02894 frente a BF16; y BFP8 (atención, DeltaNet y MLP en bfloat8_b) con 30,963 GB y KL medio de 0,00074. Ambas variantes mantienen el resto de tensores en bf16.

Es relevante ahora porque permite ejecutar un modelo multimodal de ~27,8 mil millones de parametros en hardware de inferencia no-GPU (NPUs Tensix) con perdida de calidad medida y acotada, algo poco comun en el ecosistema de cuantizacion, dominado por GGUF/AWQ/GPTQ para GPUs. La model card documenta tanto la metodologia de evaluacion KL como scripts de empaquetado y verificacion, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion, DeltaNet y MLP; pesos cuantizados en block-floating-point para Tensix |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8); resto de tensores en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros de indice `model.safetensors.index.json` y `quant4.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de tipo image-text-to-text. La model card de la cuantizacion menciona explicitamente capas de atencion, capas DeltaNet y bloques MLP como las secciones que se cuantizan, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos DeltaNet (lineales/recurrentes). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El trabajo de Xylolabs consiste en una cuantizacion post-entrenamiento a block-floating-point con granularidad de bloque, implementada en el repositorio `tensix-bfp-gptq`. Se ofrecen dos niveles: BFP4 (mayor compresion, 17,596 GB) y BFP8 (menor perdida, 30,963 GB). La evaluacion de calidad se hace mediante divergencia KL frente a BF16: para BFP4 se miden 16.240 posiciones sobre cuatro textos (Wikipedia en ingles, Wikipedia en coreano y respuestas del propio modelo a "Write an encyclopedia article." con su plantilla de chat), obteniendo un KL medio de 0,02894 (1,39 veces la referencia Q4_K_M); para BFP8 se miden 4.094 posiciones sobre WikiText-2 y Wikipedia en coreano, con KL medio de 0,00074. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip en dispositivo.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun la etiqueta del modelo base.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-27B.
- Soporte de inferencia en Transformers (con `dtype="bfloat16"` y `device_map="auto"`) y en el stack Tenstorrent tt-metal/ttnn.
- Capacidades multilingues del modelo base: la evaluacion de la cuantizacion incluye texto en ingles y coreano, lo que confirma cobertura al menos en esos idiomas.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni decodificacion especulativa especifica para esta cuantizacion.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar el modelo en NPUs Wormhole o Blackhole usando la variante BFP4 (17,6 GB) para entornos con memoria DRAM limitada, aprovechando el empaquetado nativo `ttnn.bfloat4_b`.
- Servicio de chat multimodal en produccion: usar la variante BFP8 (30,96 GB) cuando la fidelidad frente a BF16 sea prioritaria (KL 0,00074), por ejemplo en asistentes que reciben imagenes y texto.
- Evaluacion de calidad de cuantizacion: reproducir los scripts `pack_tensix.py` y `verify_grid.py` para medir el impacto de BFP4/BFP8 en un dominio propio antes de adoptar el modelo.
- Procesamiento de documentacion multilingue: la evaluacion con texto en ingles y coreano sugiere uso en pipelines que mezclan ambos idiomas, con verificacion previa en el dominio concreto.
- Prototipado en hardware no-GPU: integrar el modelo en demos basadas en tt-metal (`models/demos/qwen38_27b_qb2/demo/text_demo.py`) para validar latencia y throughput en Tensix antes de escalar.
- Investigacion en cuantizacion block-floating-point: usar el repositorio como referencia para estudiar la relacion entre formato BFP, tamano empaquetado y divergencia KL frente a BF16 y Q4_K_M.
- Fine-tuning o evaluacion con Transformers: cargar la variante BFP4 en GPUs convencionales usando el ejemplo de la model card, ya que los pesos son safetensors estandar y compatibles con `AutoModelForCausalLM`.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion (KL frente a BF16), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Referencia |
|---|---|---|---|---|
| Xylolabs BFP4 | Atencion, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 17,596 | 0,02894 | 1,39x Q4_K_M |
| Xylolabs BFP8 | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16 | 30,963 | 0,00074 | limite 1,5x Q4_K_M |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 ocupa 17,596 GB empaquetados; BFP8, 30,963 GB. En GPUs, la carga en bf16 del modelo completo requiere aproximadamente 55,6 GB (27,78 mil millones de parametros x 2 bytes), por lo que no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional.
- GPU recomendadas para la variante Transformers: A100 80 GB, H100 80 GB o multiples GPUs con `device_map="auto"`. En RTX 4090 (24 GB) no cabe en bf16.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal v0.81.1 y ttnn.
- Despliegue: Transformers (ejemplo incluido), tt-metal/ttnn con los scripts del repositorio, y potencialmente vLLM/SGLang/TokenSpeed segun la model card upstream del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.8-27B-Tenstorrent-Tensix-BFP4 (este) | 27,78 B | no disponible | BFP4/BFP8 para Tensix; safetensors | Apache 2.0 | Hugging Face, 230 descargas |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | safetensors bf16; Transformers, vLLM, SGLang | Apache 2.0 | Hugging Face (oficial) |
| Cuantizacion Q4_K_M del mismo base | 27,78 B | no disponible | GGUF para llama.cpp/GPUs | Apache 2.0 (heredada) | Referencia citada en la model card |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida medible: KL medio de 0,02894 en BFP4 (1,39 veces Q4_K_M) y 0,00074 en BFP8; puede degradar tareas sensibles que no esten cubiertas por los textos de evaluacion (Wikipedia y respuestas de chat en ingles y coreano).
- La evaluacion KL se limita a 16.240 posiciones (BFP4) y 4.094 posiciones (BFP8) en dos idiomas; no hay garantia de comportamiento equivalente en otros dominios o idiomas.
- La variante esta pensada para Tensix; el uso en GPUs requiere cargar los safetensors en bf16, lo que anula el ahorro de memoria de la cuantizacion.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto especificas en la informacion disponible; deben evaluarse sobre el modelo base Qwen3.8-27B.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` por los cambios introducidos por Xylolabs.
- El repositorio tiene 0 likes y 230 descargas, lo que indica adopcion limitada; no hay validacion independiente publicada en la informacion disponible.
- Requiere tt-metal v0.81.1 y configuracion `QWEN_PRECISION_CONFIG=baseline` para el demo; versiones distintas pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix/blob/main/LICENSE
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Qwen3 Technical Report (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Model card upstream del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
