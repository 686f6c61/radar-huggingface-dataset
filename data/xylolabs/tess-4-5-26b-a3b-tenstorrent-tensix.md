# Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix

## Resumen

Tess-4.5-26B-A3B-Tenstorrent-Tensix es una cuantizacion en block-floating-point (BFP) del modelo MoE `migtissera/Tess-4.5-26B-A3B` (fine-tune de `thinkingmachines/Inkling-2-Mini`), publicada por Xylolabs para ejecutarse sobre aceleradores Tensix de Tenstorrent (Wormhole y Blackhole) mediante su stack `tensix-runner`, `tensix-kernels`, `tt-metal` y `ttnn`. El modelo conserva 26B parametros totales con 3B activos por token (A3B) y se distribuye exclusivamente en formatos de pesos propietarios de Tensix (`bfloat4_b` y `bfloat8_b`), no en safetensors ni GGUF estandar.

La relevancia de esta ficha radica en que demuestra que un MoE de 26B puede cuantizarse a ~20 GB empaquetados con una divergencia media de solo 0,0102 KL frente a los pesos F32 (agreement top-1 del 95,56% en WikiText-2), lo que permite ejecutar inferencia local en una unica chip Blackhole p300c con 35,6 W de consumo y 7,14 J/token. Es un caso practico de cuantizacion de bajo bit ancho especifica de hardware para IA open source fuera del ecosistema NVIDIA.

La model card no detalla la longitud de contexto, los idiomas ni los datos de entrenamiento del modelo base; esta ficha marca dichos campos como no disponibles en lugar de inferirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun el tag `moe` y el nombre A3B; detalles internos de la arquitectura base no disponibles |
| Parametros totales | 26B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point especifico de Tensix: expertos enrutados gate/up en `bfloat4_b`; expertos down, proyecciones de atencion y LM head en `bfloat8_b`; embeddings, normas, convoluciones y pesos del router en `bf16`; sesgos del router y loop queries en `fp32` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base), sujeta ademas a la Model Acceptable Use Policy de Thinking Machines Lab |
| Formato de pesos | Tensix BFP empaquetado (`bfp4/`), con `export.json` que describe la rejilla BFP objetivo; no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card solo confirma que se trata de un MoE cuantizado y que el modelo base es `migtissera/Tess-4.5-26B-A3B`, un fine-tune de `thinkingmachines/Inkling-2-Mini` (etiquetado con `inkling2-loop` en los tags). No se publican en la informacion proporcionada detalles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de atencion. La cuantizacion es del tipo post-training: cada tensor se almacena con valores `bf16` sobre una rejilla block-floating-point de Tensix descrita en `export.json`, lo que implica que la de-cuantizacion debe realizarse con las herramientas de Xylolabs, no con conversores genericos.

El metodo de cuantizacion se denomina en el repositorio `tensix-bfp-gptq`. La calidad numerica reportada por el autor es una divergencia KL media de 0,0102 frente a los pesos F32 en 512 tokens de test de WikiText-2 (posiciones 256-510, tres fragmentos), con una tasa de acuerdo top-1 del 95,56%. El repositorio pesa 52,2 GB, aunque la carpeta `bfp4/` ocupa 20,041 GB empaquetados.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo: derivados de la naturaleza del modelo base y del tag `inkling2-loop`, sin evaluacion reportada en la model card.
- Capacidad MoE: 3B parametros activos de 26B totales, lo que reduce el coste por token en hardware Tensix.
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole con el stack `tt-metal`, `ttnn` y `tt-forge`.
- Decodificacion trazada (`--trace`) con `tensix-runner` v0.4.0 o superior.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo `think` en la model card (el tag `inkling2-loop` sugiere bucle de razonamiento interno, pero no se describe explicitamente).

## Casos de uso

- Inferencia local en un unico chip Blackhole: el modelo cabe en ~20 GB empaquetados y se ejecuta en un Blackhole p300c con 35,6 W, adecuado para prototipos de IA privada en escritorio o nodos edge.
- Investigacion de cuantizacion BFP y bajo bit ancho: el repositorio ofrece una referencia completa con `export.json` y divergencia KL medida, util para validar nuevas rejillas de cuantizacion sobre MoE.
- Evaluacion de MoE con 3B activos en hardware no-NVIDIA: permite medir latencia, throughput y consumo frente a GPUs convencionales en tareas de generacion de texto.
- Desarrollo de kernels Tensix: sirve como carga de prueba para `tensix-kernels` y `tt-forge`, dado que la model card advierte sobre errores de swap de matrices en versiones anteriores a v0.4.0.
- Despliegue de asistentes de texto off-line: con 4,99 tok/s en Blackhole p300c, el modelo es viable para generacion de texto de baja concurrencia donde importa el consumo energetico.
- Reproduccion de experimentos de inferencia trazada: el flag `--trace` y el script de quickstart permiten auditar la ejecucion de la decodificacion en Tensix.

## Benchmarks y rendimiento

La model card solo publica una metrica de fidelidad de cuantizacion y una medicion de velocidad; no hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL media vs F32 | 0,0102 | 512 tokens de WikiText-2 test, posiciones 256-510, tres fragmentos |
| Acuerdo top-1 vs F32 | 95,56% | Mismo conjunto de evaluacion |
| Throughput decode (tg512, 1 chip Blackhole p300c) | 4,99 tok/s | Prompt de 32 tokens, 512 tokens nuevos, mediana de 3 ejecuciones |
| Consumo de placa | 35,6 W | Medido en QuietBox 2, 29-12-2026 |
| Energia por token | 7,14 J/tok | Misma medicion |

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole p300c (mediacion medida en QuietBox 2); la model card indica compatibilidad general con Wormhole y Blackhole.
- Software: `tensix-runner` v0.4.0 o superior y `tensix-kernels` (rama v0.4.0). Versiones anteriores a v0.2.1 intercambian las matrices gate y up de cada experto y provocan respuestas repetitivas.
- VRAM/almacenamiento: ~20,041 GB empaquetados en `bfp4/` (repositorio completo 52,2 GB).
- No es compatible con GPU convencionales (A100, H100, RTX 4090) ni con vLLM, llama.cpp, Ollama o TGI: los pesos estan en rejilla BFP de Tensix.
- Latencia/throughput: 4,99 tok/s en decode tg512 (512 tokens tras prompt de 32) medido en un Blackhole p300c con 35,6 W.
- La primera ejecucion compila kernels y tarda mas que las siguientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix | 26B totales / 3B activos | No disponible | BFP Tensix (`bfp4/`) | Tensix Wormhole/Blackhole | Apache 2.0 + Acceptable Use Policy de Thinking Machines |
| migtissera/Tess-4.5-26B-A3B (base) | 26B / 3B activos | No disponible en la busqueda web | No disponible | GPU convencionales | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini (origen) | No disponible | No disponible | No disponible | No disponible | No disponible en la busqueda web |

La comparativa cuantitativa con otros MoE de 26B activos (por ejemplo, familias publicas con 3B activos) no esta disponible en la informacion proporcionada; no se incluyen datos de terceros no verificados.

## Limitaciones y advertencias

- La cuantizacion a `bfloat4_b` en las matrices gate/up de los expertos introduce una divergencia medible (KL 0,0102, top-1 95,56%); no es un reemplazo exacto de los pesos F32.
- El modelo solo funciona en chips Tensix con el stack de Xylolabs; no hay formato GGUF ni safetensors para redistribucion a GPU.
- La model card advierte que `tensix-runner` anterior a v0.2.1 corrompe la salida (intercambia gate/up en cada experto y produce frases repetitivas); hay que fijar v0.4.0 o posterior.
- Licencia Apache 2.0, pero el uso derivado de `thinkingmachines/Inkling-2-Mini` queda sujeto a la Model Acceptable Use Policy de Thinking Machines Lab; es obligatorio revisarla antes de uso comercial.
- No se documentan idiomas soportados, longitud de contexto, sesgos, tasas de alucinacion ni datos de entrenamiento: no puede evaluarse su aptitud multilingue ni su robustez en dominios especificos.
- Proyecto comunitario independiente: no esta afiliado ni avalado por Tenstorrent Inc. (marcas Tensix, Blackhole, Wormhole).
- El throughput de 4,99 tok/s por chip implica que no es adecuado para atencion al cliente interactiva de alta concurrencia sin escalado a varios chips.
- El repositorio esta muy poco utilizado (0 descargas, 1 like) y es reciente (creado el 1 de diciembre de 2026), por lo que no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo de origen: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/tess-4.5-26b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Thinking Machines Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
