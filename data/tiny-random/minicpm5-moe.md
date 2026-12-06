# tiny-random/minicpm5-moe

## Resumen

`tiny-random/minicpm5-moe` es un checkpoint de depuracion creado por el usuario `tiny-random` a partir del modelo `openbmb/MiniCPM5-15B-A2.5B`. No es un modelo entrenado: sus pesos se inicializan de forma aleatoria y su unico proposito es servir como banco de pruebas para validar rutas de ejecucion de la arquitectura MiniCPM5 MoE en distintas librerias (Transformers, vLLM offline y servidor OpenAI-compatible de vLLM).

El checkpoint conserva intactos el tokenizador, la plantilla de chat y la configuracion de generacion del modelo fuente, pero reduce drasticamente la red: 4 capas en lugar de 28, hidden size de 1 en lugar de 2.048 y 32 expertos enrutados en lugar de 160. El vocabulario fijo de 130.560 entradas (sin atado de embeddings) domina el peso del checkpoint, con 522.240 de los 612.866 bytes del fichero `model.safetensors`.

Su relevancia es practica para desarrolladores que integran MiniCPM5 MoE: permite verificar que la instalacion de Transformers o vLLM soporta la arquitectura `minicpm5_moe`, el enrutamiento sigmoide sin aux loss, la atencion con gate por cabeza y las rutas de expertos, sin necesidad de descargar los 30 GB del modelo real. El texto generado no tiene significado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5 MoE (transformer denso + capas sparse MoE), 4 capas (1 densa, 3 sparse) |
| Parametros totales | 288.121 elementos de tensor (288,02K BF16 + 96 F32) |
| Parametros activos | no disponible (top-k = 16 de 32 expertos enrutados, mas 1 experto compartido) |
| Longitud de contexto | no disponible (los ejemplos usan `max_model_len=2048`) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | no disponible (el tokenizador del modelo fuente incluye chino e ingles en los ejemplos) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 0,6 MB) |

## Arquitectura y entrenamiento

La arquitectura replica la del modelo fuente `openbmb/MiniCPM5-15B-A2.5B` con dimensiones reducidas. Consta de 4 capas: 1 densa y 3 con mezcla de expertos. El enrutamiento usa sigmoide sin funcion auxiliar, calculo en FP32 con sesgo de correccion, 32 expertos enrutados con top-k = 16 y 1 experto compartido. La atencion emplea 16 cabezas de consulta, 1 cabeza KV (GQA extremo) con dimension de cabeza 128, gate de salida por dimension de cabeza y RoPE completo. El hidden size es 1, el MLP denso tiene 4 unidades y el MLP de cada experto 4 unidades.

No hay entrenamiento: los pesos son aleatorios y el checkpoint solo ejercita las rutas de ejecucion. El tokenizador, la plantilla de chat y la configuracion de generacion se copian byte a byte del modelo fuente fijado. Se verifico que las anchuras de hidden 1, 2, 4 y 8 pasan las pruebas de vLLM con TP=4 y se ejecutan en Transformers; la anchura 1 se retiene por ser la mas pequena probada. El GEMM agrupado por defecto de Transformers rechaza el stride de experto de esta anchura, por lo que el ejemplo selecciona `experts_implementation="batched_mm"`; el MoE fusionado de vLLM no tiene esa restriccion.

## Capacidades

- Generacion de texto: el modelo ejecuta el pipeline de generacion, pero al tener pesos aleatorios la salida no es coherente ni util.
- Validacion de arquitectura: sirve para comprobar que una build de Transformers (soporte nativo `minicpm5_moe`, probado con 5.27.0.dev0) o de vLLM (probado con 0.35.0rc1.dev71+g0f15915d9) carga y ejecuta el modelo.
- Prueba de rutas de expertos: permite validar `batched_mm` frente al GEMM agrupado por defecto y la ruta eager.
- Prueba de atencion GQA con una sola cabeza KV replicada en tensor parallel (TP=4).
- Prueba de tokenizador y plantilla de chat: al copiarse del modelo fuente, valida el formateo de conversaciones multi-turno.
- Prueba de servidor OpenAI-compatible: los endpoints `/v1/completions` y `/v1/chat/completions` de vLLM funcionan con este checkpoint.
- No soporta tool calling, agentes, vision ni audio de forma verificable; cualquier capacidad del modelo fuente no es comprobable con pesos aleatorios.

## Casos de uso

- Validacion de instalacion de Transformers: cargar el checkpoint con `AutoModelForCausalLM.from_pretrained`, `use_kernels=False` y `experts_implementation="batched_mm"` para confirmar que la version instalada soporta `minicpm5_moe` antes de descargar el modelo real de 30 GB.
- Pruebas de integracion en vLLM: lanzar `LLM(...)` con `tensor_parallel_size=4` y `max_model_len=2048` para verificar que la build de vLLM incluye `vllm/models/minicpm5_moe` y que la replicacion de la unica cabeza KV funciona en TP=4.
- CI/CD de infraestructura de inferencia: incluir el checkpoint en tests automatizados que comprueben que un despliegue de vLLM arranca, sirve peticiones y responde en los endpoints OpenAI-compatible sin consumir GPUs de gran capacidad.
- Pruebas de humo del servidor OpenAI-compatible: arrancar `vllm serve` con `--served-model-name minicpm5-moe-tiny-random` y lanzar peticiones a `/v1/completions` y `/v1/chat/completions` para validar configuracion de red, autenticacion y formato de respuesta.
- Validacion de plantillas de chat: usar `tokenizer.apply_chat_template` con mensajes de rol `user` para comprobar que la plantilla del modelo fuente se integra correctamente en un pipeline conversacional.
- Depuracion de rutas de expertos: comparar la salida de `batched_mm` frente a la ruta eager para detectar problemas de stride o de kernel en entornos sin el paquete `kernels`.
- Pruebas de tokenizador multilingue: enviar prompts en chino e ingles (como en el ejemplo de vLLM) para verificar la tokenizacion del vocabulario de 130.560 entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el checkpoint en BF16 (612,87 KB de pesos mas overhead de activaciones y cache KV).
- GPU recomendadas: cualquier GPU con soporte BF16; los ejemplos verificados usan TP=4, por lo que se probo en un entorno de 4 GPUs (modelo no especificado).
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU, ya que el checkpoint es de menos de 1 MB.
- Opciones de despliegue verificadas: Transformers (con soporte nativo `minicpm5_moe`), vLLM offline y servidor OpenAI-compatible de vLLM.
- Latencia y throughput: no disponibles; al ser un modelo de juguete no son representativos del modelo fuente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/minicpm5-moe | 288,12K | no disponible | Depuracion de arquitectura MiniCPM5 MoE | no disponible | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B | 15B (2,5B activos) | no disponible | Modelo real de generacion de texto | no disponible | Hugging Face |
| Otros checkpoints `tiny-random` | variable | no disponible | Depuracion de arquitecturas | variable | Hugging Face |

No se dispone de datos de rendimiento comparables, ya que el checkpoint de juguete no produce salidas significativas y el modelo fuente no aporta benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos aleatorios: la salida de texto no tiene significado; no debe usarse para ninguna tarea de generacion real.
- No es un modelo entrenado: no ha pasado por preentrenamiento, RLHF ni DPO; no tiene capacidades linguisticas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo fuente `openbmb/MiniCPM5-15B-A2.5B`.
- Idiomas no declarados: el tokenizador cubre chino e ingles en los ejemplos, pero no hay garantia de cobertura multilingue.
- Dependencia de versiones concretas: requiere Transformers con soporte nativo `minicpm5_moe` (probado con 5.27.0.dev0) o vLLM con `vllm/models/minicpm5_moe` (probado con 0.35.0rc1.dev71+g0f15915d9); versiones anteriores fallaran al cargar.
- Restriccion de kernel: el GEMM agrupado por defecto de Transformers rechaza el stride de experto de anchura 1; es obligatorio usar `experts_implementation="batched_mm"` o la ruta eager.
- Contexto no documentado: los ejemplos usan `max_model_len=2048`, pero no se especifica la ventana real del modelo fuente.
- No apto para produccion: es una herramienta de depuracion, no un modelo desplegable en un servicio real.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/minicpm5-moe
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
