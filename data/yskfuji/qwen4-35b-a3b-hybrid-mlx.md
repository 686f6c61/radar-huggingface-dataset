# yskfuji/Qwen4-35B-A3B-Hybrid-MLX

## Resumen

Qwen4-35B-A3B Hybrid MLX es un checkpoint en formato MLX de pesos cuantizados del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) publicado por el equipo Qwen. Este repositorio, mantenido por el usuario yskfuji, no entrena ni afina nada: reempaqueta pesos ya publicados para hacer viable la inferencia local en Apple Silicon. Concretamente, toma los tensores del modelo de lenguaje de la cuantizacion 4-bit de Unsloth y los tensores de las tablas de embeddings n-gram (PLE/Engram), el codificador de vision y el modulo de prediccion multi-token (MTP) de la cuantizacion de mlx-community, fijando revisiones concretas para garantizar la reproducibilidad.

El artefacto resultante ocupa 36,7 GB distribuidos en 11 shards de safetensors con 3.260 tensores, y declara 56.823.261.843 parametros totales segun los metadatos de safetensors. La relevancia de esta ficha radica en que documenta una ruta concreta para ejecutar un MoE multimodal de gran tamano en hardware de Apple, con mediciones de throughput reales sobre un M5 Pro y un procedimiento de carga reproducible.

La licencia es Apache-2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text. No es una release oficial ni del equipo Qwen ni del proyecto Splash, y no incorpora ningun tipo de alineamiento adicional, entrenamiento de seguridad ni ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con modulo MTP, tablas de embeddings n-gram (PLE/Engram) y codificador de vision |
| Parametros totales | 56.823.261.843 (metadatos safetensors) |
| Parametros activos | no disponible (el nombre del modelo sugiere 3B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin por modulos: 4 bits (grupo 64) en gate/up del switch_mlp; 5 bits (grupo 64) en down_proj; 4 bits (grupo 32) en tablas n-gram/Engram; 8 bits (grupo 128) en el experto compartido del MTP; 8 bits (grupo 64) en el resto. 876 modulos cuantizados |
| Idiomas soportados | en, ja (declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 11 shards, 3.260 tensores, 36.688.269.946 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con un modulo de prediccion multi-token (MTP), tablas de embeddings n-gram denominadas PLE/Engram y un codificador de vision para entrada image-text-to-text. El checkpoint aqui descrito no introduce cambios arquitectonicos: reensambla pesos ya publicados en dos cuantizaciones distintas, fijando revisiones concretas (`5bd475d...` para Unsloth y `1818a05...` para mlx-community) para que el resultado sea auditable.

La cuantizacion es afin y heterogenea por modulo. Los proyectores gate y up del switch_mlp de cada capa usan 4 bits con grupo 64; el down_proj usa 5 bits con grupo 64; las tablas n-gram/Engram usan 4 bits con grupo 32; el experto compartido del MTP usa 8 bits con grupo 128; y el resto de entradas usa 8 bits con grupo 64. Esta asignacion esta registrada en el `config.json` del repositorio y cubre 876 modulos. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; el repositorio no realiza ningun entrenamiento adicional.

Como innovacion operativa, la model card documenta el uso de decodificacion especulativa con un draft model externo (RadixArk/Qwen4-35B-A3B-Dflash2) que consume las activaciones de `next_layer_mix` del modelo principal, un mecanismo propio del motor Splash y no de este checkpoint.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text: incluye codificador de vision, por lo que acepta imagenes junto a texto.
- Prediccion multi-token (MTP): el modulo MTP esta presente y se usa para decodificacion especulativa en el motor Splash.
- Soporte multilingue limitado a ingles y japones segun la model card.
- Capacidad de ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- No hay informacion sobre tool calling, function calling ni soporte de agentes en la documentacion proporcionada.
- No hay informacion sobre modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint esta pensado para ejecutarse con MLX en equipos Apple Silicon; con 36,7 GB de pesos, un M5 Pro de 48 GiB es un objetivo realista segun las mediciones del autor.
- Investigacion en cuantizacion: util para estudiar el efecto de una asignacion heterogenea de bits (4/5/8) por modulo sobre la calidad y el throughput, comparando contra las cuantizaciones de origen.
- Verificacion de procedencia de pesos: el repositorio fija revisiones concretas de los checkpoints fuente, lo que permite auditar que tensores provienen de que publicacion.
- Prototipado multimodal en local: al incluir el codificador de vision, sirve para experimentar con tareas image-text-to-text sin enviar datos a servicios externos.
- Evaluacion de decodificacion especulativa: el uso documentado del draft model Dflash2 con el mecanismo `next_layer_mix` permite reproducir y medir el impacto del speculative decoding en este MoE.
- Docencia y divulgacion: el tamano y el formato MLX lo hacen adecuado para demostrar el funcionamiento de un MoE cuantizado en hardware de consumo profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de throughput en un Apple M5 Pro (GPU de 16 nucleos, 48 GiB de memoria unificada) con una compilacion local de Splash:

| Carga de trabajo | Throughput | Condiciones registradas |
|---|---:|---|
| Problema de matematicas, decode | 116,3 tok/s | 7.787 tokens de entrada; 1.013 tokens generados |
| Implementacion en Python de una cache LRU con expiracion, decode | 99,2 tok/s | 4.021 tokens generados |
| Repeticion de cuatro tipos de peticion, prefill | 2.287 tok/s | Aprox. 7,8K–16,5K tokens de entrada; 8 peticiones; hit rate de prefix cache del 0 % |

Estas cifras corresponden a una unica ejecucion por condicion y no permiten inferir varianza entre ejecuciones ni comparaciones con otras implementaciones. No se registraron los parametros de muestreo ni el limite de longitud de contexto.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 37 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se necesita un equipo con 48 GiB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor valida un M5 Pro de 16 nucleos de GPU y 48 GiB. No hay datos para A100, H100 ni RTX 4090 con este formato MLX.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; MLX esta orientado a Apple Silicon. En GPUs NVIDIA habria que recurrir a otros formatos (GGUF, safetensors no MLX) del modelo base.
- Opciones de despliegue: MLX y el motor Splash (compilacion local segun el autor). El uso del tokenizer via Transformers requiere `trust_remote_code` por el `auto_map` hacia `tokenization_qwen4.py`.
- Latencia y throughput: 116,3 tok/s en decode para matematicas, 99,2 tok/s en decode para codigo y 2.287 tok/s en prefill, medidos en un M5 Pro con Splash y decodificacion especulativa con el draft model Dflash2.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| yskfuji/Qwen4-35B-A3B-Hybrid-MLX (este) | 56,8B (metadatos) | no disponible | MLX safetensors, mixto 4/5/8 bits | Apache-2.0 | Hugging Face, 79 descargas |
| unsloth/Qwen4-35B-A3B-MLX-4bit | no disponible | no disponible | MLX, 4 bits | Apache-2.0 (heredada) | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | MLX, oQ4e con MTP | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors originales | Apache-2.0 | Hugging Face |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- No es una release oficial: ni el equipo Qwen ni el proyecto Splash respaldan este checkpoint.
- No incorpora entrenamiento adicional, alineamiento de preferencias ni formacion de seguridad; hereda los sesgos y riesgos del modelo base.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de fidelidad publicadas para este reempaquetado.
- Idiomas declarados solo en ingles y japones; el rendimiento en castellano no esta documentado.
- La carga del tokenizer mediante Transformers exige `trust_remote_code` y ejecuta codigo Python incluido en el repositorio (`tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`, `qwen4_detector.py`); conviene inspeccionarlo antes de ejecutarlo.
- Las mediciones de throughput son de una unica ejecucion y no permiten extrapolar latencia ni varianza en produccion.
- El draft model para decodificacion especulativa no se distribuye en este repositorio y debe obtenerse por separado.
- El uso comercial esta permitido por Apache-2.0, pero conviene verificar las condiciones del modelo base y de los checkpoints fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yskfuji/Qwen4-35B-A3B-Hybrid-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizacion Unsloth (revision fijada): https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit/tree/5bd475d476564d08547250ef48373f5faf387e62
- Cuantizacion mlx-community (revision fijada): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/1818a053e7a73515b84be7661dd628c4db7e375f
- Draft model para decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Motor Splash: https://github.com/incoai/splash
- Issue de Splash sobre `next_layer_mix`: https://github.com/incoai/splash/pull/951
