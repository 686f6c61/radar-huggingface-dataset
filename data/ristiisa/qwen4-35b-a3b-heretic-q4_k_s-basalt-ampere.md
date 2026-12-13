# ristiisa/Qwen4-35B-A3B-Heretic-Q4_K_S-Basalt-Ampere

## Resumen

Este repositorio contiene un paquete de pesos en formato `.basalt` del modelo Qwen4-35B-A3B en su variante Heretic, cuantizado a Q4_K_S y empaquetado especificamente para Basalt-Ampere v0.7.2-ampere.1, un fork del motor de inferencia Basalt orientado a tarjetas NVIDIA de la generacion Ampere (sm_86, como la RTX 3080 y la RTX 3090). El autor, ristiisa, no entrena ningun modelo nuevo: redistribuye un GGUF de terceros (synthetic0x/Qwen4-35B-A3B-Heretic-GGUF) en un contenedor optimizado para hardware consumer.

La relevancia tecnica del paquete esta en dos decisiones de empaquetado. Primero, elimina la seccion `hc_fp8` y almacena las matrices de hiper-conexion en BF16 y copias de 8 bits (`hc8`), de modo que la inferencia no invoca ninguna GEMM en FP8 que exija sm_89 o superior; los packs `--one-copy` estandar abortan en sm_86. Segundo, incorpora dos drafters de decodificacion especulativa: DFlash 2 y la capa MTP propia del modelo, que el GGUF original no incluye y que el autor reconstruyo a partir de un checkpoint Q8_0 separado.

El resultado es un modelo de arquitectura MoE (35B parametros totales, 3B activos por token) con capacidad de vision, contexto de 131.072 tokens y una tasa de generacion medida de 105-209 tok/s en una RTX 3080 Ti de 12 GB, con parte de los expertos leidos desde SSD. La licencia es Apache-2.0, heredada del modelo base Qwen/Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hiper-conexiones y atencion completa solo en una de cada cuatro capas; capa MTP para decodificacion especulativa |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (MoE, segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (`max-context` en la configuracion de ejemplo) |
| Tipos de cuantizacion | Q4_K_S (pesos principales); Q8_0 en el checkpoint MTP de origen; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propio de Basalt; origen GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La model card del paquete indica dos rasgos estructurales concretos: solo cada cuarta capa tiene atencion completa (lo que reduce el coste del KV cache a aproximadamente 0,4 GiB por cada 32k tokens en int8) y el modelo incorpora matrices de hiper-conexion, almacenadas en este pack como BF16 mas copias `hc8`. Tambien existe una capa MTP (multi-token prediction) que actua como drafter especulativo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO, ni en la informacion proporcionada ni en la model card citada. La variante Heretic procede de synthetic0x y no se documenta en este repositorio en que consiste la edicion. Lo que si documenta el autor es el proceso de reconstruccion de la capa MTP: el bloque `blk.40` del GGUF Q8_0 se convirtio de nuevo a tensores Hugging Face `mtp.*` en BF16 (separando `nextn.eh_proj` en `fc_embedding | fc_hidden`, `hc_*_down_inject` en `input_mix_weight_down | block_inject_weight`, uniendo `q_proj | k_proj` en `index_qk_proj` y `ffn_gate_exps | ffn_up_exps` en `gate_up_proj`, y restando 1 a los pesos de normalizacion), verificando cada orden de separacion contra el checkpoint oficial de Qwen con correlacion 0,9-1,0.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Vision: el pack incluye la seccion `vision/mmproj`, por lo que admite entrada de imagenes.
- Decodificacion especulativa con dos drafters intercambiables: DFlash 2 (`"drafter": "dflash2"`) y la capa MTP del propio modelo (`"drafter": "mtp"`).
- Servidor compatible con las APIs de OpenAI y Anthropic, segun la model card.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en GPU consumer Ampere: el pack esta disenado para ejecutarse en RTX 3080, 3080 Ti y 3090 (sm_86), con los expertos repartidos entre VRAM, RAM y SSD. Es el escenario principal y el unico con mediciones publicadas.
- Prototipado de asistentes con vision: al incluir `vision/mmproj`, permite construir demos de descripcion de imagenes o extraccion de datos de capturas sin depender de APIs externas.
- Evaluacion de decodificacion especulativa: los dos drafters incluidos permiten comparar DFlash 2 (73-82 % de aceptacion, 105-209 tok/s) frente a MTP (73 %, 101 tok/s) sobre el mismo modelo y hardware.
- Despliegue con contexto largo: la configuracion de ejemplo fija 131.072 tokens con KV cache int8 a ~0,4 GiB por 32k, adecuado para analisis de documentos extensos siempre que se acepte el coste de lectura desde disco.
- Integracion en herramientas que hablan la API de OpenAI o Anthropic: el servidor Basalt expone ambos protocolos, lo que facilita conectar clientes existentes sin adaptadores.
- Experimentacion con cuantizacion Q4_K_S en produccion de baja concurrencia: util para medir la perdida de calidad frente a Q8_0 en tareas concretas antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas mediciones son de velocidad de generacion en RTX 3080 Ti 12 GB, Ryzen 7 5800X3D y 32 GB de RAM, con parte de los expertos leidos desde SSD y, en algunas ejecuciones, con otro programa consumiendo RAM y VRAM:

| Drafter | Aceptacion | Generacion (respuesta larga) |
|---|---|---|
| DFlash 2 | 73-82 % | 105-209 tok/s |
| MTP | 73 % | 101 tok/s |

## Requisitos de hardware

- VRAM: el pack pesa 37,7 GB (35,1 GiB) y no cabe completo en ninguna GPU consumer actual; el autor confirma que los expertos no caben en VRAM mas RAM libre y parte se lee desde SSD.
- GPU objetivo: arquitectura Ampere sm_86 (RTX 3080, 3080 Ti, 3090). No funciona en sm_89 o superiores por la ruta FP8 eliminada, y en sm_86 fallaria con packs `--one-copy` estandar.
- Medicion real: RTX 3080 Ti de 12 GB con Ryzen 7 5800X3D y 32 GB de RAM en Windows 10, con rendimiento degradado cuando otro programa ocupa RAM y VRAM.
- KV cache: aproximadamente 0,4 GiB por cada 32k tokens en int8, gracias a que solo una de cada cuatro capas tiene atencion completa.
- Despliegue: exclusivamente mediante `basalt serve` con el fork Basalt-Ampere v0.7.2-ampere.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 105-209 tok/s con DFlash 2 y 101 tok/s con MTP en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B Heretic Q4_K_S Basalt-Ampere) | 35B totales / 3B activos | 131.072 | `.basalt` | Apache-2.0 | Solo Ampere sm_86; vision y doble drafter incluidos |
| synthetic0x/Qwen4-35B-A3B-Heretic-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 (heredada) | Origen del pack; sin capa MTP |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Checkpoint oficial, sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El pack solo es compatible con Basalt-Ampere v0.7.2-ampere.1 sobre sm_86; no es portable a otros motores de inferencia ni a GPUs fuera de Ampere.
- El rendimiento medido (105-209 tok/s) se obtuvo con lectura parcial de expertos desde SSD; en configuraciones con menos RAM o almacenamiento mas lento el throughput caera de forma significativa.
- La cuantizacion Q4_K_S introduce perdida de calidad frente al checkpoint original; no se han publicado evaluaciones que la cuantifiquen.
- La variante Heretic no esta documentada en este repositorio: se desconoce que modificacion introduce respecto al modelo base y como afecta a sesgos o alineamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de evaluacion para esta variante.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- El repositorio registra 0 descargas y 0 likes, y fue creado el 2026-12-13: no hay validacion comunitaria independiente.
- La licencia Apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones de la variante Heretic de synthetic0x antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ristiisa/Qwen4-35B-A3B-Heretic-Q4_K_S-Basalt-Ampere
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Motor Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Rama con el soporte MTP para GGUF: https://github.com/ristiisa/Basalt-Ampere/tree/gguf-mtp-checkpoint
