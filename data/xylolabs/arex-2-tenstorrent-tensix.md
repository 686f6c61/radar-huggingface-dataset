# Xylolabs/AREX-2-Tenstorrent-Tensix

## Resumen

AREX-2-Tenstorrent-Tensix es una distribucion cuantizada del modelo BAAI/AREX-2, un fine-tune orientado a agentes desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) a partir de Qwen/Qwen3.8-27B. La publica Xylolabs con el objetivo de ejecutar el modelo sobre las NPU Tensix de Tenstorrent, mediante formatos de bloque de coma flotante (block floating point) bfloat4_b y bfloat8_b empaquetados con su propio pipeline GPTQ para tt-metal y ttnn.

El modelo conserva la modalidad image-text-to-text del original y una ventana de contexto no declarada en la model card, pero el interes practico de esta version esta en el empaquetado para hardware Tensix: reduce el peso de 53,79 GB en BF16 a 17,596 GB en BFP4 y 30,963 GB en BFP8, con una divergencia KL media frente a BF16 de 0,03640 y 0,00082 respectivamente sobre 16.240 posiciones de texto en ingles y coreano.

Es relevante ahora porque permite desplegar un modelo de 27B paramétrico en aceleradores Tensix con perdida de calidad medida y reproducible, algo poco habitual en el ecosistema abierto, y porque el repositorio incluye scripts de empaquetado y verificacion junto con una demo funcional sobre tt-metal v0.81.1. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (hibrida), segun la model card; detalles completos no disponibles |
| Parametros totales | 27B (heredados de Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), BF16, Q4_K_M (llama.cpp) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn), carpetas bfp4/ y bfp8/; Q4_K_M para llama.cpp |

## Arquitectura y entrenamiento

La model card describe el modelo base como un fine-tune de agentes de Qwen/Qwen3.8-27B realizado por BAAI, con atencion estandar combinada con capas DeltaNet, lo que sugiere una arquitectura hibrida de atencion lineal y completa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; el paper citado (arXiv:2609.38288, "AREX-2: Advancing Self-Improving Agents through Long-Horizon Reflective Tasks") es la referencia para esos detalles.

La innovacion tecnica de esta distribucion es el pipeline de cuantizacion de Xylolabs (tensix-bfp-gptq), que aplica GPTQ con formatos de bloque bfloat4_b y bfloat8_b propios de Tensix. En BFP4 se cuantizan atencion, DeltaNet y MLP, mientras que la LM head queda en bfloat8_b y el resto en bf16; en BFP8 se cuantizan atencion, DeltaNet y MLP en bfloat8_b. El repositorio incluye pack_tensix.py y verify_grid.py para empaquetar matrices y verificar el round-trip contra DRAM del dispositivo.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat.
- Razonamiento orientado a agentes y tareas de horizonte largo, segun el enfoque del modelo base AREX-2.
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face).
- Capacidades de codigo y matematicas heredadas de Qwen3.8-27B (no verificadas en esta ficha).
- Soporte multilingue: no confirmado; la evaluacion KL usa ingles y coreano.
- Ejecucion en NPU Tensix mediante ttnn con dtypes bfloat4_b y bfloat8_b.
- Compatibilidad con llama.cpp a traves de la variante Q4_K_M incluida como referencia.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el formato BFP4 permite servir un modelo de 27B en 17,6 GB de pesos empaquetados sobre NPU Tensix, adecuado para entornos con aceleradores Tenstorrent en lugar de GPU.
- Evaluacion de calidad de cuantizacion: la metrica KL frente a BF16 (0,03640 en BFP4, 0,00082 en BFP8) permite decidir que formato usar segun la tolerancia a deriva del caso de uso.
- Agentes de horizonte largo: el fine-tune de AREX-2 esta orientado a tareas reflectivas y multi-paso, apropiado para pipelines de automatizacion con tool calling.
- Procesamiento de documentos con imagen y texto: al conservar el pipeline image-text-to-text, sirve para extraccion y resumen de contenido multimodal.
- Investigacion en cuantizacion de bloque: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la fidelidad numerica en dispositivo.
- Comparativa de backends: la inclusion de Q4_K_M para llama.cpp facilita contrastar el rendimiento de Tensix frente a CPU/GPU con el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Q4_K_M | BF16 |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 17,596 | 30,963 | 16,547 | 53,79 |
| KL medio frente a BF16 | 0,03640 | 0,00082 | 0,02480 | 0 |

La KL se calcula sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: los pesos empaquetados ocupan 17,596 GB (BFP4) y 30,963 GB (BFP8); el runtime necesita memoria adicional para activaciones y cache KV.
- Acelerador objetivo: NPU Tenstorrent Tensix con tt-metal v0.81.1 y ttnn; la demo de referencia es models/demos/qwen38_27b_qb2.
- GPU consumer: no es el objetivo de esta distribucion; la variante Q4_K_M (16,547 GB) puede ejecutarse en llama.cpp en GPU con al menos 24 GB de VRAM.
- Despliegue: ttnn/tt-metal para Tensix, transformers con device_map="auto" para prueba en GPU, llama.cpp para Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix | 27B | no disponible | BFP4, BFP8, Q4_K_M | Apache 2.0 | Hugging Face |
| BAAI/AREX-2 | 27B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | BF16 y otras | no disponible | Hugging Face |

La comparativa se limita al linaje directo del modelo; no se dispone de datos de rendimiento de tareas para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,03640 frente a BF16, superior a la de Q4_K_M (0,02480); no es recomendable para tareas que exijan alta fidelidad numerica.
- La evaluacion de KL solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta medido.
- No se declaran sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El riesgo de alucinacion del modelo base no esta cuantificado en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y las condiciones del modelo base BAAI/AREX-2 y de Qwen3.8-27B.
- El despliegue en Tensix requiere tt-metal v0.81.1 y una configuracion concreta (QWEN_PRECISION_CONFIG=baseline); no es un entorno estandar.
- El repositorio ocupa 106 GB en total al incluir todas las variantes; descargar solo la carpeta necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2609.38288
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix/blob/main/LICENSE
