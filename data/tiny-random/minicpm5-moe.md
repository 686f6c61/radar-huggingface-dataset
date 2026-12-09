# tiny-random/minicpm5-moe

## Resumen

`tiny-random/minicpm5-moe` es un checkpoint de juguete con pesos inicializados aleatoriamente, creado por el usuario `tiny-random` a partir de la arquitectura del modelo `openbmb/MiniCPM5-15B-A2.5B`. No es un modelo entrenado ni utilizable para generacion real: su proposito es servir como banco de pruebas ligero para validar las rutas de ejecucion de la arquitectura MiniCPM5 MoE en Transformers y vLLM sin necesidad de descargar los 30 GB del modelo original.

El checkpoint conserva la topologia del modelo fuente a escala minima: 4 capas (1 densa y 3 sparse), 32 expertos enrutados con top-k 16 y un experto compartido, atencion con 32 cabezas de consulta y 2 de clave/valor, dimension de cabeza 128, atencion con puerta por cabeza y RoPE completo. La anchura residual se reduce a 8, lo que da un total de 2.539.048 parametros en BF16.

Es relevante para desarrolladores que implementan o depuran soporte de arquitecturas MoE en sus stacks de inferencia, ya que permite verificar que el enrutamiento sigmoide sin auxiliar, la correccion por sesgo en FP32, el tokenizer y la plantilla de chat se comportan como en el modelo grande. La salida de texto generada no tiene significado alguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion con puerta por cabeza y RoPE completo (familia MiniCPM5 MoE) |
| Parametros totales | 2.539.048 |
| Parametros activos | no disponible (top-k 16 de 32 expertos enrutados, mas 1 compartido; el autor no publica el computo activo) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `max_model_len=2048`) |
| Tipos de cuantizacion | no disponible (pesos en BF16; sesgo de correccion en FP32) |
| Idiomas soportados | no disponible (tokenizer copiado del modelo fuente, con vocabulario de 130.560 entradas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 5,1 MB) |
| Capas (total / densas / sparse) | 4 / 1 / 3 |
| Expertos enrutados / top-k / compartidos | 32 / 16 / 1 |
| Enrutamiento | sigmoide sin auxiliar, computo FP32, sesgo de correccion |
| Hidden / MLP densa / MLP experto | 8 / 64 / 16 |
| Cabezas Q / KV / dim de cabeza | 32 / 2 / 128 |
| Vocabulario / tying de embeddings | 130.560 / false |
| Precision del checkpoint | pesos BF16; sesgo de correccion FP32 |
| Libreria | transformers (soporte nativo `minicpm5_moe`) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura MiniCPM5 MoE del checkpoint `openbmb/MiniCPM5-15B-A2.5B`, pero con la anchura residual reducida a 8 y solo 4 capas. Mantiene las decisiones de diseno del original: mezcla de expertos con enrutador sigmoide sin perdida auxiliar, computo del enrutamiento en FP32 con sesgo de correccion, un experto compartido siempre activo, atencion con puerta de salida por dimension de cabeza y RoPE completo. Las cabezas de consulta y clave/valor se conservan intactas (32 y 2 respectivamente, con dimension 128), lo que permite probar rutas de atencion con replicacion de KV en tensor parallelism.

No ha habido entrenamiento. Los pesos se inicializan de forma aleatoria y el autor lo declara explicitamente: la generacion solo ejercita las rutas de ejecucion. El tokenizer, la plantilla de chat y la configuracion de generacion se copian byte a byte del modelo fuente fijado, de modo que el checkpoint es util para validar tokenizacion, plantillas y contratos de API, no para evaluar calidad. El vocabulario fijo de 130.560 filas domina el checkpoint: las dos matrices de tokens en BF16 ocupan 4.177.920 de los 5.115.680 bytes del safetensors.

## Capacidades

- Ejecucion de las rutas de inferencia de la arquitectura MiniCPM5 MoE en Transformers (verificado con la version 5.27.0.dev0) y en vLLM (verificado con 0.35.0rc1.dev71).
- Generacion de texto a nivel de contrato de API: produce tokens, pero el contenido es ruido sin valor semantico.
- Soporte de plantilla de chat copiada del modelo fuente, util para probar el formateo de conversaciones multi-turno.
- Servicio OpenAI-compatible mediante `vllm serve`, con endpoints `/v1/completions` y `/v1/chat/completions`.
- Validacion de tensor parallelism: TP=4 replica las dos cabezas KV del modelo fuente.
- Comprobacion de tokenizacion multilingue basica (el ejemplo incluye un prompt en chino).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; no dispone de capacidades reales de codigo ni matematicas.

## Casos de uso

- Pruebas de integracion continua de Transformers: el checkpoint permite verificar en segundos que una build con soporte `minicpm5_moe` carga pesos, calcula logits finitos y genera tokens, sin descargar 30 GB.
- Validacion de builds de vLLM: sirve para comprobar que la implementacion `MiniCPM5MoEForCausalLM` arranca, respeta `max_model_len`, `max_num_seqs` y tensor parallelism, y que el servidor OpenAI-compatible responde.
- Depuracion de enrutamiento MoE: al tener 32 expertos con top-k 16 y sesgo de correccion en FP32, permite inspeccionar que expertos se activan y que el computo del router se hace en la precision esperada.
- Pruebas de plantilla de chat y tokenizer: al copiarse byte a byte del modelo fuente, valida que el pipeline de formateo de mensajes produce las secuencias correctas antes de pasar al modelo real.
- Benchmarking de infraestructura: con 5,1 MB de pesos se puede medir latencia de arranque, overhead de CUDA graphs y comportamiento de `disable_custom_all_reduce` sin coste de GPU significativo.
- Desarrollo de herramientas de perfilado y tracing: un modelo de 4 capas y anchura 8 permite seguir el grafo completo de ejecucion y localizar cuellos de botella en el codigo de integracion, no en el computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la generacion sobre pesos aleatorios solo ejercita las rutas de ejecucion y que el texto de salida no es significativo, por lo que cualquier metrica de calidad seria inutil.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (pesos de 5,1 MB mas tokenizer de 9,9 MB y estados de activacion minimos).
- GPU recomendadas: cualquier GPU con soporte BF16; el ejemplo de vLLM usa TP=4 con `gpu_memory_utilization=0.25`, lo que sugiere ejecucion en 4 GPUs pequenas o incluso en una sola.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU, ya que el ejemplo de Transformers selecciona `cuda` si esta disponible y cae a `cpu` en caso contrario.
- Opciones de despliegue verificadas: Transformers (`AutoModelForCausalLM` con `use_kernels=False` si falta el paquete `kernels`) y vLLM offline y serving (`vllm serve` con `--trust-remote-code`).
- Latencia y throughput: no disponibles como metricas publicadas; al ser un modelo de juguete, la latencia estara dominada por el overhead de arranque y del servidor, no por el computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/minicpm5-moe | 2,54 M | no disponible | Pruebas de ejecucion de la arquitectura MiniCPM5 MoE | no disponible | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B | 15,00 B (BF16) | no disponible | Modelo real de generacion de texto | no disponible | Hugging Face |
| Otros checkpoints tiny-random de la familia | no disponible | no disponible | Pruebas de integracion de otras arquitecturas | no disponible | Hugging Face |

La comparativa relevante es con el modelo fuente: el checkpoint tiny conserva la topologia (cabezas, enrutamiento, tokenizer) pero reduce capas y anchura, por lo que sirve para validar integraciones que luego se trasladan al modelo de 15 B. No se dispone de datos de benchmarks ni de licencia para ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: la salida de texto no tiene significado; no debe usarse para ninguna tarea de generacion real.
- Sin entrenamiento ni ajuste: no hay RLHF, DPO ni datos de instruccion; no se puede evaluar calidad, sesgos ni alucinacion porque no hay comportamiento aprendido.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo fuente `openbmb/MiniCPM5-15B-A2.5B` antes de reutilizar cualquier componente.
- Idiomas no declarados: el tokenizer cubre el vocabulario del modelo fuente, pero no hay garantia de cobertura linguistica real.
- Longitud de contexto no documentada: el ejemplo de vLLM fija `max_model_len=2048`, pero no se especifica el maximo del modelo fuente.
- Requiere builds especificas: Transformers con soporte nativo `minicpm5_moe` (probado con 5.27.0.dev0) y vLLM con `vllm/models/minicpm5_moe` (probado con 0.35.0rc1.dev71); versiones anteriores fallaran al cargar.
- El ejemplo de vLLM usa `trust_remote_code=True`; conviene revisar el codigo remoto antes de ejecutarlo en produccion.
- El repositorio ocupa unos 15 MB, de los cuales 9,9 MB son el `tokenizer.json` copiado; no es un indicador del tamano del modelo fuente.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/minicpm5-moe
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Script de creacion del checkpoint: `.meta/create_model.py` (referenciado en la model card, dentro del repositorio)
- Documentacion de estructura del modelo: `.meta/mod` (referenciada en la model card)
