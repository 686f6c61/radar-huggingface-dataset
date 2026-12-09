# yujiepan/minicpm5-moe-tiny-random

## Resumen

`yujiepan/minicpm5-moe-tiny-random` es un checkpoint de inicializacion aleatoria de tamano minimo construido a partir de la arquitectura de `openbmb/MiniCPM5-15B-A2.5B`. No es un modelo entrenado ni utilizable para generacion real de texto: su proposito es servir como banco de pruebas para validar rutas de ejecucion, integraciones de librerias (Transformers, vLLM) y configuraciones de despliegue del modelo original MiniCPM5 MoE. Lo publica el usuario yujiepan bajo el identificador `tiny-random/minicpm5-moe`.

El checkpoint conserva fielmente la topologia del modelo fuente (atencion con 32 cabezas de consulta y 2 de clave/valor, cabezas de 128 dimensiones, atencion con compuerta por cabeza, RoPE completo, vocabulario de 130.560 tokens sin embedding atado, enrutamiento MoE por sigmoide sin perdida auxiliar con sesgo de correccion en FP32), pero reduce las dimensiones internas a valores minimos: `hidden_size` de 8, MLP densa de 64, MLP de experto de 16, 4 capas (1 densa y 3 dispersas) y 32 expertos enrutados con top-k de 16 mas un experto compartido. El resultado son 2.539.048 parametros totales en BF16, con un fichero `model.safetensors` de 5,12 MB.

Su relevancia es practica para desarrolladores que integran MiniCPM5 MoE: permite verificar que una build de Transformers o de vLLM carga, ejecuta y sirve la arquitectura `minicpm5_moe` sin necesidad de GPU de gran capacidad ni de descargar los 30 GB del modelo real. El tokenizer, la plantilla de chat y la configuracion de generacion se copian byte a byte del modelo fuente, de modo que las pruebas de tokenizacion y de formato de conversacion son representativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (decoder-only) `minicpm5_moe`, con atencion por cabeza con compuerta y RoPE completo |
| Parametros totales | 2.539.048 (BF16) |
| Parametros activos | no disponible (top-k de 16 sobre 32 expertos enrutados mas 1 compartido; el autor no publica el computo activo del checkpoint tiny) |
| Longitud de contexto | no disponible (el ejemplo de vLLM fija `max_model_len=2048`, pero no se declara como contexto nativo) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura MiniCPM5 MoE del checkpoint base `openbmb/MiniCPM5-15B-A2.5B`, que combina capas densas y capas con mezcla de expertos. En esta version tiny hay 4 capas en total: 1 densa y 3 dispersas. Cada capa dispersa enruta entre 32 expertos con top-k de 16, mas un experto compartido, usando un router con activacion sigmoide, sin perdida auxiliar y con sesgo de correccion almacenado en FP32 mientras los pesos del router van en BF16. La atencion mantiene 32 cabezas de consulta y 2 de clave/valor con dimension de cabeza 128, compuerta de salida por cabeza y RoPE completo. El vocabulario de 130.560 tokens no esta atado al embedding, y el checkpoint mantiene esa decision.

No hay entrenamiento: los pesos se inicializan aleatoriamente. Segun la model card, el vocabulario fijo de 130.560 filas domina el checkpoint (las dos matrices de tokens en BF16 ocupan 4.177.920 de los 5.115.680 bytes de safetensors, bajo el objetivo de 30 millones de bytes de pesos). El tokenizer, la plantilla de chat y la configuracion de generacion se copian literalmente del modelo fuente, por lo que las pruebas de formato de conversacion y de tokenizacion son validas, pero el texto generado no tiene significado.

## Capacidades

- Carga y ejecucion con Transformers usando la implementacion nativa `minicpm5_moe` (probada con 5.27.0.dev0).
- Servicio con vLLM usando `MiniCPM5MoEForCausalLM` (probado con 0.35.0rc1.dev71+g0f15915d9), incluyendo modo offline y servidor compatible con la API de OpenAI.
- Soporte de tensor parallelism (TP=4 en los ejemplos, replicando las 2 cabezas KV).
- Tokenizacion y plantilla de chat identicas al modelo fuente: permite validar `apply_chat_template` y el formato de mensajes.
- Generacion de texto solo a efectos de probar rutas de ejecucion; la salida no es coherente por pesos aleatorios.
- No dispone de capacidades reales de razonamiento, codigo, matematicas, vision, tool calling ni agentes, al no estar entrenado.

## Casos de uso

- Pruebas de integracion de Transformers: validar que la build instalada reconoce la arquitectura `minicpm5_moe` y ejecuta un forward y un `generate` sin errores, con `use_kernels=False` si falta el paquete `kernels`.
- Pruebas de integracion de vLLM: comprobar que la version de vLLM contiene `vllm/models/minicpm5_moe` y que el motor arranca con `tensor_parallel_size=4` sin caidas.
- CI/CD de pipelines de inferencia: usar este checkpoint para tests de humo en cada PR que toque configuracion de despliegue, ya que ocupa 5 MB de pesos y el repo completo unos 15 MB.
- Validacion de servidores OpenAI-compatibles: levantar `vllm serve` con este modelo y verificar los endpoints `/v1/completions` y `/v1/chat/completions` con `max_tokens` y `min_tokens` fijos.
- Pruebas de tokenizacion y plantilla de chat: como el `tokenizer.json` y la plantilla se copian byte a byte del modelo fuente, sirve para verificar el formato de conversacion en aplicaciones que luego usaran el modelo real.
- Depuracion de configuraciones de memoria y paralelismo: ajustar `gpu_memory_utilization`, `max_num_batched_tokens` y `max_num_seqs` contra un checkpoint diminuto antes de aplicarlas al modelo de 15B.
- Docencia y demostraciones: ilustrar la topologia de un transformer MoE con enrutamiento sigmoide y sesgo de correccion sin requerir hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la generacion sobre pesos aleatorios solo ejercita las rutas de ejecucion y que el texto de salida no es significativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en BF16 (5,12 MB de safetensors); el consumo real vendra de activaciones, cache KV y overhead de runtime.
- GPU recomendadas: cualquier GPU con soporte BF16; el ejemplo del autor usa `tensor_parallel_size=4`, lo que implica 4 GPUs para reproducir exactamente esa configuracion, aunque el checkpoint cabe en una sola GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB libres; tambien puede ejecutarse en CPU segun el ejemplo de Transformers con `device="cpu"` si no hay CUDA.
- Opciones de despliegue: Transformers (5.27.0.dev0 o superior con soporte `minicpm5_moe`), vLLM (0.35.0rc1.dev71 o superior con `vllm/models/minicpm5_moe`) en modo offline y servidor OpenAI-compatible. No se documentan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yujiepan/minicpm5-moe-tiny-random | 2,54 M | no disponible | Pruebas de integracion de la arquitectura MiniCPM5 MoE | no disponible | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B | 15,00 B (BF16) | no disponible | Modelo MoE real de MiniCPM5 | no disponible | Hugging Face |
| Otros checkpoints tiny-random de arquitecturas populares | variable (millones) | no disponible | Pruebas de integracion | variable | Hugging Face |

La comparativa directa con alternativas de la misma categoria (checkpoints tiny de prueba) no esta disponible en la informacion proporcionada; el unico pariente claro es el modelo base del que deriva.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el texto generado no tiene sentido y no debe usarse en produccion ni para evaluacion cualitativa.
- No se ha publicado licencia: no hay autorizacion explicita de uso comercial; hay que contactar con el autor o consultar la licencia del modelo base antes de cualquier uso mas alla de pruebas internas.
- Idiomas soportados no declarados; el tokenizer se hereda del modelo fuente, pero el checkpoint no ha sido entrenado y no puede evaluarse por idioma.
- Contexto nativo no declarado; el valor 2048 de los ejemplos es solo una configuracion de prueba de vLLM.
- Requiere versiones muy concretas de Transformers y vLLM con soporte nativo de `minicpm5_moe`; builds anteriores fallaran al cargar la arquitectura.
- Con `tensor_parallel_size=4` se replican las 2 cabezas KV; no es una configuracion optima de produccion, solo una prueba de que el particionado funciona.
- No apto para benchmarks de calidad, evaluacion de sesgos ni validacion de capacidades: cualquier metrica obtenida no es representativa del modelo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujiepan/minicpm5-moe-tiny-random
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Script de creacion del repo: `.meta/create_model.py` (referenciado en la model card dentro del propio repositorio)
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Documentacion de vLLM: https://docs.vllm.ai
