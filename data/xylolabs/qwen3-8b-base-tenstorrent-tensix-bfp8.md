# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo base Qwen3-8B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer densa original de 8.190.735.360 parametros, pero sustituye los pesos de las capas de atencion y MLP por tensores en formato block-floating-point bfloat8_b (BFP8), mientras el resto de componentes permanece en bf16. El resultado es un checkpoint de aproximadamente 9,87 GB empaquetado, pensado para ejecutarse sobre el stack tt-metal/ttnn en hardware Tenstorrent.

La relevancia de esta publicacion es doble. Por un lado, demuestra un flujo de cuantizacion especifico para aceleradores no-GPU, un nicho con pocas alternativas publicas. Por otro, ofrece una metrica objetiva de fidelidad: una divergencia KL media de 0,00161 frente al modelo en BF16, medida sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia en coreano). El repo incluye tambien una variante BFP4 mas agresiva (6,4 GB, KL 0,04163) y versiones "packed" con los pesos almacenados directamente como tiles Tensix.

Al tratarse del modelo base (no instruct), su funcion es la continuacion de texto y el punto de partida para fine-tuning o para tareas de generacion sin instrucciones. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial. La model card no documenta idiomas soportados explicitamente, aunque el conjunto de evaluacion incluye ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados a block-floating-point para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat8_b (BFP8) en atencion y MLP; bf16 en el resto; variante bfloat4_b (BFP4) en carpeta separada |
| Idiomas soportados | no disponible (evaluacion KL sobre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp8/` y `bfp8-packed/`); tiles Tensix en la version packed |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer denso de 8.190 millones de parametros. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block-floating-point (BFP) sobre las matrices de atencion y MLP, manteniendo el resto de tensores en bf16. La tecnica BFP agrupa bloques de valores y comparte un exponente por bloque, lo que reduce el numero de bits por peso manteniendo un rango dinamico razonable. El pipeline se implementa en el repositorio tensix-bfp-gptq y produce dos formatos: BFP8 (bfloat8_b) y BFP4 (bfloat4_b).

La innovacion principal no esta en el entrenamiento sino en el empaquetado para hardware: las carpetas `*-packed/` almacenan los pesos como bytes de tiles Tensix, de modo que se cargan directamente con tensix-runner sin conversion en tiempo de carga. La model card indica que los valores packed son identicos a los de la carpeta grid salvo el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de fidelidad del formato grid aplican tambien al packed. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, ya que se trata de una cuantizacion del checkpoint base original.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, no instruct).
- Razonamiento y conocimiento general heredados de Qwen3-8B-Base.
- Generacion de codigo y matematicas en la medida en que lo soporte el modelo base.
- Capacidad multilingue heredada del modelo original, con evaluacion documentada en ingles y coreano.
- No incluye tool calling ni function calling especificos (no es un modelo instruct).
- No incorpora modo thinking ni etiquetas think (es la version base).
- No soporta vision ni audio.
- Compatible con el ecosistema transformers (AutoModelForCausalLM) y con el stack tt-metal/ttnn/tt-forge para ejecucion en NPU Tensix.

## Casos de uso

- Investigacion en cuantizacion para aceleradores no-GPU: el checkpoint permite reproducir y comparar la fidelidad BFP8 frente a BF16 sobre hardware Tenstorrent, con una metrica KL publicada como referencia.
- Despliegue en Tenstorrent Grayskull/Wormhole: el formato packed carga directamente como tiles Tensix con tensix-runner, reduciendo el trabajo de conversion en el arranque del modelo.
- Fine-tuning posterior sobre tareas de dominio: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para adaptar a generacion de texto especializado sin restricciones comerciales.
- Generacion de texto en produccion con restricciones de memoria: la variante BFP8 ocupa unos 9,87 GB empaquetados, frente a los ~16 GB en bf16, lo que facilita su ajuste en DRAM de NPU con margen para cache KV.
- Evaluacion comparativa de precisiones: la carpeta BFP4 (6,4 GB, KL 0,04163) permite medir el compromiso entre tamano y calidad frente a BFP8 (9,87 GB, KL 0,00161) en el mismo hardware.
- Prototipado de pipelines de inferencia en tt-transformers: la model card incluye comandos concretos (simple_text_demo con `--use_hf_rope` y configuraciones de precision) para validar rendimiento batch-1 en tt-metal v0.81.1.
- Benchmarking de fidelidad de cuantizacion: el script `verify_grid.py` permite comparar tensor a tensor los pesos empaquetados frente a los publicados, util para auditorias de reproducibilidad.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion (divergencia KL media frente a BF16) sobre 8.184 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 6,397 | 0,04163 |
| BFP4 packed (`bfp4-packed/`) | 6,404 | 0,04163 |
| BFP8 (`bfp8/`) | 9,870 | 0,00161 |
| BFP8 packed (`bfp8-packed/`) | 9,877 | 0,00161 |

## Requisitos de hardware

- VRAM/DRAM estimada: la variante BFP8 ocupa 9,87 GB empaquetada; la BFP4, 6,4 GB. Hay que sumar la cache KV y las activaciones, cuyo tamano depende de la longitud de contexto (no documentada).
- Hardware objetivo: NPU Tensix de Tenstorrent (Grayskull, Wormhole). La model card cita tt-metal v0.81.1 y `--use_hf_rope` como requisitos para tt-transformers.
- GPU consumer: no es el objetivo del checkpoint; puede cargarse en transformers con `dtype="bfloat16"` y `device_map="auto"`, pero los pesos BFP8 se descomprimen a bf16 en memoria, por lo que se necesita espacio equivalente al modelo original (~16 GB en bf16).
- Opciones de despliegue: tt-metal/ttnn/tt-forge en Tenstorrent; transformers para carga en GPU/CPU (con descompresion); tensix-runner 1cd8d64 o superior para los formatos packed.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona un demo de rendimiento batch-1 (`simple_text_demo.py -k "performance and batch-1"`) sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 | 8,19 B | no disponible | BFP8 / BFP4 | Apache 2.0 | NPU Tensix (Tenstorrent) |
| Qwen/Qwen3-8B-Base (original) | 8,19 B | no disponible en esta ficha | bf16 | Apache 2.0 | GPU/CPU |
| Xylolabs Qwen3-8B-Base-Tenstorrent-Tensix-BFP4 | 8,19 B | no disponible | BFP4 | Apache 2.0 | NPU Tensix (Tenstorrent) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras cuantizaciones (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo instruct: no sigue instrucciones ni soporta plantillas de chat de forma fiable, aunque el tokenizer conserve la plantilla del modelo base.
- Riesgo de alucinacion y sesgos heredados del checkpoint Qwen3-8B-Base, no mitigados por esta cuantizacion.
- La cuantizacion BFP8 introduce una divergencia medible (KL 0,00161); la BFP4 es mas agresiva (KL 0,04163) y puede degradar tareas sensibles a precision.
- La evaluacion de fidelidad se limita a 8.184 posiciones de ingles y coreano; no hay garantia sobre otros idiomas ni sobre tareas de codigo o matematicas.
- La longitud de contexto no se documenta en la informacion disponible; conviene verificar la del modelo base antes de desplegar.
- El checkpoint esta optimizado para Tensix; en GPU requiere descompresion a bf16 y pierde la ventaja de tamano.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios indicados por Xylolabs.
- Los formatos packed requieren tensix-runner 1cd8d64 o superior; versiones anteriores no cargaran los tiles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal: https://github.com/tenstorrent/tt-metal
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Paper de referencia: arxiv:2505.09388
