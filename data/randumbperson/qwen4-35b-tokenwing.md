# RandumbPerson/qwen4-35b-tokenwing

## Resumen

Qwen4-35B-A3B TokenWing es un reempaquetado del modelo Qwen4-35B-A3B de Qwen (Alibaba) en formato GGUF, preparado por el usuario RandumbPerson para su uso con el motor de inferencia TokenWing y su modo de streaming de expertos. No se trata de una nueva cuantizacion: los pesos conservan los bytes originales de la cuantizacion UD-Q4_K_XL de Unsloth, y el trabajo del autor consiste en convertir y reorganizar los tensores de expertos para que TokenWing pueda transmitirlos bajo demanda desde disco en lugar de cargarlos completos en memoria.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 40 capas y 256 expertos por capa (top-8 activos por token), identificado con la arquitectura `qwen4exp`. El paquete incluye un shard separado de tipo engram (una tabla de embeddings por capa, `per_layer_token_embd.weight`) cuantizado en iq4_nl, que se lee de forma perezosa mediante mmap. El repositorio ocupa 36,3 GB repartidos en dos shards y varios ficheros auxiliares opcionales.

Su relevancia radica en que permite ejecutar un modelo MoE grande en hardware con VRAM limitada, ya que los expertos enrutados se transmiten desde el GGUF en lugar de residir en memoria, y funciona tambien en CPU. Es un artefacto experimental, sin descargas ni valoraciones en el momento de la consulta, y requiere una compilacion especifica de TokenWing con soporte para Qwen4 (PR #96).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 40 capas, todos los bloques MoE |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | UD-Q4_K_XL (expertos y tensores del modelo); iq4_nl (engram) |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la del modelo base Qwen4-35B-A3B; el motor TokenWing es MIT) |
| Formato de pesos | GGUF (dos shards, con sidecars JSON y binarios opcionales) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos por capa y enrutamiento top-8 por token. La arquitectura interna se denomina `qwen4exp` e incorpora un componente adicional llamado engram: una tabla de embeddings por capa (`per_layer_token_embd.weight`) de forma `[128, 160003584]`, empaquetada en un shard independiente. El autor no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion de este paquete no esta en el modelo sino en el formato de despliegue. TokenWing convierte los expertos enrutados para poder transmitirlos bajo demanda desde el fichero GGUF (`--moe-stream model`), con sidecars opcionales para correccion de router (`--moe-stream-correction`), lista de expertos en VRAM (`--moe-stream-vram-experts-file`), orden de capas (`--moe-stream-layer-order`) y prediccion de expertos compartidos (`--moe-stream-pred-shared`). El engram no se carga en RAM: solo se leen las filas utilizadas. Los pesos no se recuantizan, aunque el autor advierte de posibles diferencias de redondeo entre rutas de ejecucion.

## Capacidades

- Generacion de texto y razonamiento conversacional mediante la plantilla de chat `Qwen4-35B-A3B.jinja`.
- Modo de razonamiento configurable: `reasoning_effort="off"` o `"none"` desactiva el pensamiento; el modelo usa etiquetas think compactas cuando esta activo.
- Tool calling y function calling al estilo Qwen3-Coder, segun la model card.
- Capacidades de codigo y matematicas: no detalladas en la informacion disponible, aunque el modelo base pertenece a la familia Qwen4.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Ejecucion en CPU (`-ngl 0`, `--moe-stream-gpu-layers 0`) y en GPU con streaming de expertos.

## Casos de uso

- Despliegue de un MoE de 35B en estaciones de trabajo con VRAM limitada: el streaming de expertos permite mantener en memoria solo los expertos activos y leer el resto desde disco, haciendo viable un modelo de esta escala en una sola GPU consumer.
- Inferencia en CPU sin GPU: con `-ngl 0` y `--moe-stream-gpu-layers 0`, el modelo funciona integramente en CPU, util para entornos sin acelerador dedicado.
- Servicio de chat con `llama-server`: el binario de TokenWing expone una API compatible con el servidor de llama.cpp, adecuada para prototipos de asistentes conversacionales multi-turno.
- Agentes con tool calling: la plantilla de chat y el soporte de llamadas a herramientas al estilo Qwen3-Coder permiten integrar el modelo en flujos de agente que invocan funciones externas.
- Experimentacion con enrutamiento MoE: los sidecars de correccion de router y estadisticas de uso (`usage.json`, `usage-seed.json`) permiten analizar y ajustar el comportamiento del enrutamiento en cargas reales.
- Evaluacion comparativa de tecnicas de streaming: sirve como banco de pruebas para medir el impacto del streaming de expertos en latencia y calidad frente a la carga completa del modelo.
- Razonamiento con modo de pensamiento desactivable: util en pipelines donde se requiere baja latencia y no se necesita cadena de pensamiento, activando `reasoning_effort="off"`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no es un paquete orientado a velocidad y que no se ofrece ninguna afirmacion de rendimiento; la memoria y la velocidad dependen de la maquina, la cuantizacion, el contexto y los flags `--moe-stream*`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El shard 1 (expertos y tensores) ocupa 24,7 GB y el shard 2 (engram) 10,7 GB; el streaming reduce la VRAM necesaria al no cargar todos los expertos.
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU consumer: no confirmado; el diseno de streaming de expertos esta pensado precisamente para reducir los requisitos de VRAM, pero no se detallan modelos concretos.
- Opciones de despliegue: TokenWing `llama-server` con soporte para Qwen4 (PR #96). llama.cpp estandar falla con `unknown pre-tokenizer type: 'qwen4'`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del hardware y de los flags de streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B TokenWing (este) | 35B totales, ~3B activos | no disponible | other (hereda del base) | GGUF (2 shards) | Streaming de expertos, requiere TokenWing con PR #96 |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | other (Qwen) | safetensors / GGUF | Modelo original de Qwen; requiere carga completa o cuantizacion estandar |
| Qwen4-35B-A3B UD-Q4_K_XL (Unsloth) | 35B totales, ~3B activos | no disponible | other (Qwen) | GGUF (2 shards) | Cuantizacion de origen de la que deriva este paquete; sin streaming de expertos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una compilacion de TokenWing con soporte para Qwen4 (PR #96); llama.cpp estandar no puede cargar el tokenizador `qwen4`.
- No es un paquete de velocidad: el autor no ofrece ninguna garantia de rendimiento y advierte que la memoria y la velocidad dependen del hardware y de los flags.
- Los shards no deben fusionarse: el shard 2 es exclusivamente el engram y debe mantenerse junto al shard 1 con el nombre exacto.
- No se admite el intercambio externo de engram (`--ple`) en esta compilacion.
- Posibles diferencias de redondeo entre rutas de ejecucion que pueden alterar la salida greedy sin dejar de ser coherente.
- Licencia "other" heredada del modelo base: es necesario verificar la licencia vigente de Qwen4-35B-A3B antes de redistribuir o usar comercialmente.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Repositorio sin descargas ni valoraciones en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RandumbPerson/qwen4-35b-tokenwing
- Motor TokenWing: https://github.com/runmyai/tokenwing
- PR #96 de TokenWing (soporte Qwen4): https://github.com/runmyai/tokenwing/pull/96
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
