# Xylolabs/WoRV-0-9B-NVFP4

## Resumen

WoRV-0-9B-NVFP4 es la version cuantizada en NVFP4 (4 bits, con escalado por bloque y activaciones en BF16, W4A16) del checkpoint worv-ai/WoRV-0-9B, un modelo de vision-lenguaje de 9.000 millones de parametros orientado al control nativo de robots. Lo publica Xylolabs como cuantizacion para vLLM del modelo base de worv-ai, descrito en el paper "WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations" (arXiv:2612.47164).

El modelo resuelve el control roboticо sin cabeza de accion dedicada: recibe, en un unico hilo conversacional por episodio, la tarea, la calibracion de la camara, frames, la pose y apertura de la pinza y el feedback del ultimo comando, y devuelve texto con observaciones, memoria y plan, seguido de un comando en formato Adaptive Keypose (puntos clave de la punta de la pinza y acciones). Su relevancia reside en unificar percepcion, memoria y razonamiento en un solo checkpoint para tres dominios simulados (RoboMME, Mind2Act World y LIBERO) con ventanas de contexto de hasta 278.192 tokens.

La cuantizacion reduce el almacenamiento de pesos a 9,361 GB y esta pensada para servirse con vLLM en GPU NVIDIA H200; la model card reporta un acuerdo top-1 medio del 92,88% frente al modelo en BF16, medido con peso NVFP4 reconstruido y activaciones BF16 (W4A16). No es un modelo de proposito general: es un escalafon especializado en robots manipulados que tambien puede usarse como modelo vLLM estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), transformer vision-lenguaje con capa de prediccion multi-token (MTP) para decodificacion especulativa |
| Parametros totales | ~9.000 millones (9B); recuento del repo sin verificar |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 278.192 tokens (requiere `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`, ya que supera las 262.144 posiciones del modelo base) |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos 4 bits con escalado por bloque, activaciones BF16); formato `8-bit` en tags de ModelOpt; no se ofrecen GGUF ni otros esquemas en este repositorio |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca vLLM); incluye `model-mtp.safetensors` con la capa MTP sin cambios |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`) y fue ajustado en su totalidad (todos los parametros) a partir de worv-ai/WoRV-0-9B-Base, sin cabeza de accion separada. El control se emite como texto: cada turno del episodio es una conversacion que empieza con la tarea y la calibracion de la camara fija, y cada turno anade frames de la camara, la pose y apertura de la pinza y el feedback del ultimo comando. El modelo escribe lo que ve, lo que debe recordar y como cambia el plan, y termina con una linea de comando en formato Adaptive Keypose (p. ej. `act: ak4 62.3 4.2 20.0 0.9`), que un ejecutor externo traduce a comandos articulares y vuelve a llamar al modelo. La capa MTP de Qwen3.5-9B se conserva para decodificacion especulativa (`num_speculative_tokens: 3`).

El entrenamiento usó 26.000 demostraciones expertas simuladas de LIBERO, RoboMME y Mind2Act World, con ejemplos de razonamiento encarnado intercalados (8% de los tokens). En total fueron 4,23.000 millones de tokens en 5.698 actualizaciones, con 401 horas de GPU H200 y calculo de perdida solo sobre los tokens de respuesta. La cuantizacion NVFP4 de Xylolabs se evaluo en H200 comparando la reconstruccion W4A16 frente a BF16 sobre WikiText-2, chat y texto reservado, con una divergencia KL media de 0,025346 y un 92,88% de acuerdo top-1 medio.

## Capacidades

- Generacion de texto multimodal: entrada de imagen (frames de camara) y texto, salida de texto con observaciones, memoria y plan en un solo turno.
- Control nativo de robots mediante texto: emite comandos Adaptive Keypose (puntos clave de la punta de la pinza, modo de aproximacion, accion de la pinza y momento de pedir feedback); no necesita cabeza de accion.
- Memoria multiturno: mantiene el estado del episodio en una conversacion unica con cache de prefijo reutilizada, incluyendo frames anteriores.
- Razonamiento encarnado intercalado: describir lo observado, decidir que recordar y revisar el plan antes de actuar.
- Razonamiento en modo thinking: el chat template admite `enable_thinking=False` (y, por tanto, activarlo) para respuestas sin o con trazas de razonamiento.
- Decodificacion especulativa mediante la capa MTP del modelo base (3 tokens especulativos) para acelerar la generacion.
- Despliegue como modelo vLLM estandar con `--enable-prefix-caching` y preprocesado de imagenes configurable (`size.shortest_edge`, `size.longest_edge`).
- Capacidades multilingues: no disponibles (la model card no las documenta).

## Casos de uso

- Evaluacion de referencia en RoboMME: servir el checkpoint con vLLM y el ejecutor Adaptive Keypose del repo para reproducir la evaluacion de test de 16 tareas x 50 episodios (800 episodios, 93,1% de exito) y comparar politicas simuladas.
- Investigacion en LIBERO y LIBERO-PRO: usar el modelo como politica de manipulacion en simulacion (89,8% en LIBERO y 71,5% en LIBERO-PRO con 8.000 ensayos perturbados) para estudiar robustez ante perturbaciones de camara y objeto.
- Razonamiento de memoria a largo plazo en robots: episodios con mas de 200.000 tokens de contexto permiten mantener en conversacion cientos de frames y el historial de comandos, util en tareas que requieren recordar posiciones de objetos ya vistos.
- Servidor de control por conversacion: montar el servidor `worv0.robomme.server` (puerto 8000) que persiste cada episodio como una conversacion y reutiliza el prefijo cacheado, reduciendo latencia de ciclo.
- Integracion en pipelines de investigacion vLLM: al ser un modelo vLLM estandar, puede incrustarse en un harness de evaluacion tipo `vla-eval` con configuracion YAML y renderizado en CPU.
- Pruebas de cuantizacion para produccion en GPU: usar este checkpoint como version de bajo ancho de bits (9,361 GB) de WoRV-0-9B para medir la caida de calidad (KL y top-1) y validar la viabilidad de inferencia W4A16 en H200.

## Benchmarks y rendimiento

Resultados del modelo base WoRV-0-9B (heredables por la cuantizacion; la model card no publica benchmarks de tareas simuladas especificos de la version NVFP4):

| Benchmark | Division | Resultado |
|---|---|---|
| RoboMME (16 tareas de memoria) | test, 800 episodios | 93,1% de exito |
| Mind2Act World, Clean | validacion, 900 ensayos | 33,8 global (Mind 56,7; Act 43,0; Mind2Act 17,7) |
| LIBERO | 2.000 ensayos | 89,8% de exito |
| LIBERO-PRO | 8.000 ensayos perturbados | 71,5% de exito |

Fidelidad de la cuantizacion NVFP4 frente a BF16 (medida en NVIDIA H200, W4A16):

| Cuantizacion | Tamano (GB) | Wiki KL | Chat KL | Held-out KL | KL medio | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 9,361 | 0,026338 | 0,031642 | 0,018060 | 0,025346 | 92,88% |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 9,4 GB; con pesos NVFP4 de 4 bits y activaciones BF16, la inferencia requiere aproximadamente 10-14 GB de VRAM mas cache KV y buffer de frames (depende de `max_model_len`; con 278.192 tokens de contexto la cache KV domina y no cabe en GPU de consumo).
- GPU de referencia: NVIDIA H200, donde se realizaron las mediciones de precision y del entrenamiento (401 horas de GPU).
- GPU recomendadas: H200 o H100 para contexto completo (278.192 tokens) y lotes de evaluacion; A100 80 GB como alternativa practica con contexto reducido.
- GPU de consumo: con contexto corto (p. ej. `max_model_len=1024` del ejemplo de la model card) la huella encaja teoricamente en RTX 4090 o RTX 3090, pero el kernel NVFP4 de vLLM esta pensado para arquitecturas NVIDIA con soporte de 4 bits ampliado; no se documenta su ejecucion en Ampere.
- Opciones de despliegue: exclusivamente vLLM (biblioteca declarada `vllm`); no se ofrecen GGUF, llama.cpp, Ollama ni TGI en este repositorio. Servidor de robot del repo: `uv run python -m worv0.robomme.server --model ... --port 8000`.
- Ajustes obligatorios: `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`, `--enable-prefix-caching`, `--limit-mm-per-prompt '{"image": 8000}'`, `--mm-processor-kwargs '{"size": {"shortest_edge": 50176, "longest_edge": 409600}}'`, configuracion especulativa `{"method": "mtp", "num_speculative_tokens": 3}`, decodificacion greedy (`temperature=0`), parada en `|im_end|` y hasta 8.192 tokens por turno.
- Latencia y throughput: no disponibles; la model card no publica cifras de latencia ni de tokens por segundo, solo la aceleracion esperada por MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WoRV-0-9B-NVFP4 | 9B (NVFP4, W4A16) | 278.192 tokens | Vision-lenguaje para control de robots + razonamiento | apache-2.0 | Hugging Face, vLLM |
| worv-ai/WoRV-0-9B (BF16) | 9B (BF16) | 278.192 tokens | Identico al anterior, sin cuantizar | apache-2.0 | Hugging Face, vLLM |
| worv-ai/WoRV-0-9B-Base | 9B | no disponible | Modelo base previo al ajuste de control | apache-2.0 | Hugging Face |
| Politicas VLA genericas de 7-9B (p. ej. familia OpenVLA) | no disponible | no disponible | Vision-lenguaje-accion con cabeza de accion | no disponible | no disponible |

La model card no cita comparativas directas frente a otras politicas de robotica; los unicos datos comparables documentados son la fidelidad NVFP4 frente al propio checkpoint BF16 (92,88% de acuerdo top-1, KL medio 0,025346).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con demostraciones simuladas de LIBERO, RoboMME y Mind2Act World; no hay evidencia de transferencia a robots fisicos ni a entornos reales.
- Riesgo de alucinacion en la descripcion visual y en el plan: el modelo escribe lo que cree ver antes de emitir el comando; un error de percepcion se propaga directamente al ejecutor roboticо, por lo que se recomienda validacion externa del comando.
- Dependencia fuerte del ejecutor y del formato: la accion no es una probabilidad sobre un espacio continuo, sino texto en la sintaxis Adaptive Keypose; un cambio de formato o un parser tolerante rompe la ejecucion.
- Preprocesado obligatorio de imagenes: las frames deben enviarse al tamano de entrenamiento (224x224 en RoboMME; 640x640 agentview o 256x256 en LIBERO, con vista de muneca 256x256). Sin `mm_processor_kwargs` una frame de 224 px se reescala y degrada el resultado.
- Contexto practico y coste: el contexto de 278.192 tokens excede las 262.144 posiciones del modelo base y obliga a `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`; la cache KV correspondiente no cabe en GPU de consumo.
- Memoria de contexto condicionada a la reutilizacion de prefijo: mantener un episodio como una sola conversacion es necesario para conservar la cache; reiniciar la conversacion pierde el estado anterior.
- Idiomas no documentados: no se declaran idiomas soportados; el comportamiento fuera del ingles no esta verificado.
- Licencia apache-2.0: permite uso comercial, pero revise `NOTICE` y las condiciones del modelo base; no hay garantias de calidad ni soporte.
- Recuento de parametros sin verificar en el repositorio y ausencia de cifras de latencia, throughput y consumo, lo que impide dimensionar un despliegue de produccion solo con la model card.
- La cuantizacion NVFP4 se midio en H200; su comportamiento en otras GPU y con contextos muy largos no esta documentado.
- Este modelo no es un asistente conversacional general: preguntas fuera del ambito robotico pueden producir respuestas poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-NVFP4
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B
- Modelo base previo: https://huggingface.co/worv-ai/WoRV-0-9B-Base
- Paper: https://arxiv.org/abs/2612.47164
- Proyecto WoRV-0: https://worv-ai.github.io/worv-0/
- Repositorio de codigo: https://github.com/worv-ai/WoRV-0
- Detalles de benchmark de la cuantizacion: https://huggingface.co/Xylolabs/WoRV-0-9B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/WoRV-0-9B-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/WoRV-0-9B-NVFP4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/WoRV-0-9B-NVFP4/blob/main/NOTICE
- Imagen de portada del proyecto: https://huggingface.co/worv-ai/WoRV-0-9B/resolve/main/overview.png
