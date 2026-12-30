# tiny-random/ling-3.3-flash

## Resumen

`tiny-random/ling-3.3-flash` es un checkpoint diminuto generado aleatoriamente a partir de la arquitectura de `inclusionAI/Ling-3.3-flash`, pensado exclusivamente para probar y depurar el pipeline de inferencia. No es un modelo entrenado: sus pesos se inicializan al azar y no producen texto con sentido. Su valor radica en que replica la topología completa del modelo original (atención híbrida KDA/CSA, capas MoE, torre de visión y cuantización FP8 en bloques) con 96.553.616 parámetros totales, lo que permite validar servir en vLLM con TP=4 y ejercitar todas las rutas de código (vídeo con `decord`, prefijo denso CSA de 2.052 tokens, parsers `ling3`) sin desplegar los 566,68 GB del modelo real.

El modelo maestro del que deriva, `inclusionAI/Ling-3.3-flash`, tiene 72 capas de decodificador (63 KDA + 9 CSA), 512 expertos enrutados con top-k=8 más un experto compartido, ancho oculto de 4.096 y un vocabulario de 157.184 tokens con embeddings destados. El checkpoint tiny comprime esa estructura a 16 capas (14 KDA + 2 CSA), 16 expertos enrutados (top-k=8, 1 compartido) y ancho oculto de 128, manteniendo intactos los anchos de QK, valor, índice CSA y vocabulario, que son las dimensiones críticas para comprobar aserciones del runtime.

Su relevancia actual es de ingeniería de infraestructura: permite a desarrolladores reproducir el entorno verificado (vLLM commit `32a5b8bc8b30fc18d3874560309a08ce29b8eaa0`, torch 2.14.1+cu130, transformers 5.24.0) en cuatro GPU NVIDIA H20 y confirmar el correcto funcionamiento de los parsers de razonamiento y llamadas a herramientas antes de pasar a la versión de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido multimodal: 16 capas de decodificador (14 KDA + 2 CSA), 4 capas FFN densas y 12 MoE, torre de visión de 4 niveles |
| Parametros totales | 96.553.616 (43,80M BF16 + 17,86K F32 + 52,74M F8_E4M3 de elementos tensoriales) |
| Parametros activos | No disponible (16 expertos enrutados, top-k=8, 1 compartido) |
| Longitud de contexto | No disponible como máximo nativo; umbral de prefijo denso CSA de 2.052 tokens |
| Tipos de cuantizacion | FP8 en bloques 128x128 con excepciones BF16/F32; ejecución en `--dtype bfloat16` |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, 140,61 MB, un único fichero) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura `bailing_moe_v3_vl` (implementada en vLLM como `bailing_v3`) con atención híbrida: 14 capas usan KDA y 2 usan CSA. Las cabezas de atención son 8, con Q LoRA de 128 y KV LoRA de 512; el ancho QK es de 128+64 (nope+RoPE) y el de V de 128. El indexador CSA mantiene 32 cabezas de 128 dimensiones, top-k de 2.048, ratio 4 y pooling ponderado. Las capas densas y expertas tienen ancho 512, y el ancho oculto es 128, el mínimo que satisface la aserción de `per_token_group_quant_fp8` en vLLM (la anchura de entrada de `qkv_proj` de KDA debe ser divisible por el grupo de activación de 128; anchos de 8, 16, 32 y 64 fallan). Los intermedios de 512 mantienen particiones de 128 en TP=4. La torre de visión tiene profundidad 4, ancho 32 y 4 cabezas.

No hay entrenamiento: los parámetros se inicializan aleatoriamente para emular las dimensiones del checkpoint `inclusionAI/Ling-3.3-flash`, que cuenta con 2,05B de elementos BF16, 34,88M F32 y 562,41B F8_E4M3 repartidos en 566,68 GB (53 ficheros safetensors), 72 capas (63 KDA + 9 CSA), 512 expertos enrutados, ancho oculto de 4.096 e intermedios densos de 10.240 y expertos de 1.280. No se dispone de datos sobre corpus de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) ni capa MTP (ausente en ambos checkpoints). Dos tablas de tokens BF16 no atadas de 157.184 filas cada una dominan el checkpoint tiny.

## Capacidades

- Generación de texto conversacional: el pipeline está expuesto como `image-text-to-text` y el modo chat funciona, aunque la salida no es coherente al ser pesos aleatorios.
- Entrada multimodal: acepta imágenes, vídeo (requiere `decord` instalado) y combinaciones de imagen + vídeo; el validador exige contabilidad de tokens de medio.
- Prefijos largos: ejercita la ruta de prefijo denso CSA por encima de 2.052 tokens.
- Razonamiento y llamadas a herramientas: soporte de parsers `ling3` para razonamiento y tool calling, con `--enable-auto-tool-choice`. La model card menciona etiquetas think internas para el parser.
- Multilingüe: no hay información sobre idiomas soportados; el vocabulario de 157.184 tokens sugiere cobertura amplia en el modelo base, pero no está documentado.
- Detección de alucinación a nivel de runtime: el validador comprueba logprobs finitos en diez tokens tras cada petición.
- Capacidades de producción (generación útil de código, matemáticas, agentes multi-paso): no disponibles en este checkpoint por su naturaleza aleatoria.

## Casos de uso

- Validación de despliegue vLLM con TP=4: permite levantar el servidor en cuatro GPU H20 o equivalentes y comprobar que la implementación `bailing_v3` CSA, los parsers `ling3` y la cuantización FP8 se cargan sin errores antes de migrar al checkpoint de producción.
- Integración continua del runtime: se puede usar como smoke test en pipelines que compilan vLLM con commits nuevos, verificando la aserción de divisibilidad de 128 en `per_token_group_quant_fp8` y la carga de código remoto del tokenizer.
- Pruebas de pipeline multimodal: valida el procesado de imagen, vídeo y entrada combinada, así como la contabilidad de tokens de medio, con un fichero de 140,61 MB en lugar de 566,68 GB.
- Desarrollo de agentes y function calling: ejercita los parsers de tool calling y razonamiento con `--enable-auto-tool-choice`, útil para depurar el formato de salida de herramientas antes de conectar el modelo real.
- Pruebas de umbral de contexto CSA: entorno de bajo coste para comprobar el comportamiento de la ruta de prefijo denso al superar 2.052 tokens y el particionado 128 en TP=4.
- Banco de pruebas de cuantización FP8 en bloques: permite verificar la lógica de carve-outs BF16/F32 y escalas en un checkpoint pequeño antes de aplicar el pipeline a 53 ficheros de safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con pesos aleatorios, no aplica ningún benchmark de calidad (MMLU, HumanEval, GSM8K u otros); el único criterio de validación documentado es la respuesta finita en logprobs de diez tokens y la ejecución correcta de las peticiones de texto, imagen y vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 140,61 MB en disco; con `--gpu-memory-utilization 0.25` y `--max-model-len 4096` se verificó en cuatro NVIDIA H20 (SM90) con TP=4, por lo que la huella en memoria es mínima.
- GPU recomendadas: NVIDIA H20 (SM90) es la plataforma verificada; no hay datos sobre otras generaciones. El checkpoint usa FP8 en bloques 128x128, lo que requiere soporte de FP8 nativo o emulación en el kernel elegido.
- GPU de consumo: no disponible; no se documenta si cabe en RTX 4090 u otras tarjetas consumer, aunque por tamaño podría, siempre que la suma de cuatro particiones y la implementación CSA lo permitan.
- Opciones de despliegue: vLLM con commit `32a5b8bc8b30fc18d3874560309a08ce29b8eaa0` (compilación de fuente con torch 2.14.1+cu130 y transformers 5.24.0) o el wheel nightly en `https://wheels.vllm.ai/32a5b8bc8b30fc18d3874560309a08ce29b8eaa0/`; requiere `decord` para entrada de vídeo. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de referencia usa `--max-num-batched-tokens 4096`, `--max-num-seqs 4` y deja los flags de backend de atención y CUDA graphs en sus valores por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `tiny-random/ling-3.3-flash` | 96.553.616 | No disponible (umbral CSA 2.052) | No disponible | Repo HF, 0 descargas | Pesos aleatorios, uso de depuración |
| `inclusionAI/Ling-3.3-flash` | No disponible (566,68 GB en 53 ficheros) | No disponible | No disponible | Repo HF base | Modelo real, 72 capas, 512 expertos |
| Otros tiny-random de la familia | No disponible | No disponible | No disponible | No disponible | No se han encontrado comparables en la información proporcionada |

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera texto, código ni respuestas coherentes; cualquier uso que no sea depuración o prueba de runtime es inadecuado.
- Licencia no disponible: no se puede confirmar el uso comercial, y el modelo base tampoco declara licencia en la información proporcionada.
- Idiomas no documentados: el vocabulario de 157.184 tokens no garantiza cobertura multilingüe verificada en este checkpoint.
- Dependencia de versiones exactas: el runtime verificado exige un commit concreto de vLLM, torch 2.14.1+cu130, transformers 5.24.0 y `decord`; versiones distintas pueden romper la carga de código remoto o las aserciones FP8.
- Requiere `--trust-remote-code` por el código remoto del tokenizer y del procesador original.
- El checkpoint no incluye capa MTP; cualquier pipeline que espere decodificación especulativa integrada en el modelo debe ajustarse.
- Las restricciones de hardware FP8 y la partición en TP=4 limitan su ejecución a entornos con GPU SM90 o equivalentes, sin datos de compatibilidad consumer.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tiny-random/ling-3.3-flash
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Wheel de vLLM verificado: https://wheels.vllm.ai/32a5b8bc8b30fc18d3874560309a08ce29b8eaa0/
- Script de creación: `.meta/create_model.py` (en el repositorio)
- Registro de estructura: `.meta/model.log` (en el repositorio)
- Entorno: `.meta/env.json` (en el repositorio)
