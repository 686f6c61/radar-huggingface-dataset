# yujiepan/flung-8b-tiny-random

## Resumen

`yujiepan/flung-8b-tiny-random` es un checkpoint de juguete (tiny) derivado de `black-forest-labs/flung-8b`, un modelo de lenguaje basado en una arquitectura denominada "FLUNG language-flow TextDiT". Lo publica el usuario yujiepan con fines exclusivos de prueba y depuracion: no es un modelo entrenado, sino una inicializacion aleatoria con la misma estructura de codigo, tokenizer y pipeline de generacion que el modelo original, pero con dimensiones reducidas para que quepa y se ejecute en cualquier equipo.

El modelo conserva el vocabulario del original (151.936 tokens, sin embeddings atados) y la misma logica de modelado remoto y generacion, de modo que sirve para validar integraciones, probar el flujo de `trust_remote_code` y verificar pipelines de inferencia sin necesidad de descargar los 18 GB del checkpoint completo. El checkpoint real tiene 9.975.424 parametros en BF16 (19,96 MB), frente a los 9,03 mil millones del modelo base.

Es relevante unicamente como utilidad de desarrollo: permite comprobar que el codigo de carga, el tokenizer y el bucle de muestreo "flow-map" funcionan antes de pasar a produccion con el modelo grande. No debe usarse para tareas reales de generacion, ya que sus pesos son aleatorios y su salida carece de sentido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLUNG language-flow TextDiT (transformer de difusion de flujo con time embedding) |
| Parametros totales | 9.975.424 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 19,96 MB) |
| Profundidad / ancho / cabezas | 4 / 32 / 4 |
| Time embedding / ancho de representacion | 64 / 32 |
| MLP ratio | 4 |
| Vocabulario / embeddings atados | 151.936 / no |
| Precision de serializacion | BF16 |

## Arquitectura y entrenamiento

La arquitectura es un "language-flow TextDiT": un transformer de difusion (Diffusion Transformer) adaptado a generacion de texto mediante muestreo de flujo, con un time embedding que inyecta el paso de integracion en cada bloque. El modelo base emplea 34 capas, ancho 3.584 y 56 cabezas; esta version tiny reduce a 4 capas, ancho 32 y 4 cabezas, manteniendo el mismo vocabulario de 151.936 tokens y embeddings no atados (las dos matrices de vocabulario dominan el tamano del checkpoint).

No ha habido entrenamiento: los pesos son una inicializacion aleatoria. La model card indica que se preservan los ficheros remotos de modelado, generacion y tokenizer del modelo original, y que la generacion se realiza mediante `generate_chat` con muestreo de flujo ("flow-map sampling", parametro `steps`). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto mediante muestreo de flujo iterativo (`generate_chat` con `steps` y `max_new_tokens`), sobre pesos aleatorios.
- Interfaz conversacional con lista de mensajes en formato rol/contenido.
- Carga via `transformers` con `trust_remote_code=True` y codigo de modelado remoto.
- Compatible con `dtype=torch.bfloat16` y ejecucion en CUDA.
- No dispone de capacidades reales de razonamiento, codigo, matematicas, vision ni audio: al no estar entrenado, sus salidas son ruido estadistico.
- No hay soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Pruebas de integracion del codigo remoto: verificar que `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoTokenizer` cargan correctamente antes de usar el modelo de 9B.
- Validacion de pipelines de CI: ejecutar tests unitarios de carga, tokenizacion y generacion en segundos sin descargar 18 GB.
- Depuracion del bucle de muestreo de flujo: ajustar `steps`, `max_new_tokens` y `stable_stop` con un modelo ligero para entender la semantica de los parametros.
- Desarrollo de wrappers y servidores de inferencia: probar APIs propias (FastAPI, vLLM adaptado, etc.) contra un checkpoint que responde en milisegundos.
- Pruebas de compatibilidad de tokenizer: validar el manejo del vocabulario de 151.936 tokens y los embeddings no atados en herramientas propias.
- Formacion y demos: ilustrar como se estructura un checkpoint de difusion de texto sin coste de computo ni de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) seria irrelevante.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (19,96 MB de pesos mas activaciones minimas); cabe en CPU.
- GPU recomendadas: cualquier GPU con soporte BF16 (RTX 3090, RTX 4090, A100, H100); tambien funciona en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (verificado en la model card); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con codigo remoto complica su uso en llama.cpp.
- Latencia y throughput: no disponibles de forma oficial; por tamano, la generacion deberia completarse en decenas de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| yujiepan/flung-8b-tiny-random | 9,98 M | no disponible | no disponible | Pruebas y depuracion |
| black-forest-labs/flung-8b | 9,03 B | no disponible | no disponible | Modelo base real |
| Otros "tiny-random" de HF (p. ej. tiny-random/gpt2) | variable | variable | variable | Pruebas de integracion |

La comparativa con alternativas de la misma categoria (modelos tiny de prueba) es limitada porque no se dispone de datos de rendimiento ni de licencia del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: las salidas no tienen significado; no usar en produccion ni en evaluaciones de calidad.
- No se ha entrenado, por lo que no tiene sesgos aprendidos, pero tampoco conocimiento del mundo.
- Licencia no disponible: no se puede asumir uso comercial sin consultar el repositorio del modelo base.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de usar en entornos sensibles.
- Longitud de contexto e idiomas no documentados.
- El nombre "8b" del repositorio puede inducir a error: el checkpoint real tiene unos 10 millones de parametros.
- Generado automaticamente segun la model card ("generated by GPT-6.1-Sol"), lo que reduce la garantia de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/flung-8b-tiny-random
- Modelo base: https://huggingface.co/black-forest-labs/flung-8b
- Script de creacion: https://huggingface.co/yujiepan/flung-8b-tiny-random/blob/main/.meta/create_model.py
- Log de estructura: https://huggingface.co/yujiepan/flung-8b-tiny-random/blob/main/.meta/model.log
- Entorno: https://huggingface.co/yujiepan/flung-8b-tiny-random/blob/main/.meta/env.json
