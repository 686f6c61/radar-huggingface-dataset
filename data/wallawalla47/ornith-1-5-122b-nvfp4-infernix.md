# wallawalla47/Ornith-1.5-122B-NVFP4-Infernix

## Resumen

Ornith-1.5-122B-NVFP4-Infernix es un artefacto de cuantizacion empaquetado por el usuario wallawalla47 para su propio motor de inferencia, Infernix, un runtime en C++/CUDA. El modelo subyacente es Ornith-1.5-122B-NVFP4, un transformer MoE multimodal de la familia Qwen3.5 (geometria 122B-A10B) con torre de vision, cabezal MTP y drafter DFlash2. El artefacto convierte el checkpoint original a un formato propietario `.infernix` dividido en tres partes de unos 75 GB totales.

Su relevancia radica en la estrategia de despliegue: los 12.288 expertos enrutados (60,75 GiB) residen en RAM del host y solo un subconjunto caliente (aproximadamente 4.450-4.850 expertos) se cachea en VRAM, de modo que el modelo puede ejecutarse en una unica GPU consumer RTX 5090 de 32 GB. Es un trabajo de aficionado, hecho con asistencia de IA, y el propio autor advierte de que puede estar incompleto o contener imprecisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3_5MoeForCausalLM), 48 capas, hidden size 3072, 256 expertos enrutados por capa, top-8 |
| Parametros totales | 122B (geometria Qwen3.5-122B-A10B) |
| Parametros activos | 10B |
| Longitud de contexto | Hasta 262.144 tokens en la configuracion de servidor recomendada (32.768 tokens de KV en VRAM al arranque) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados y compartidos; FP8 (E4M3, row-scaled) en atencion, GDN y proyecciones de salida; Q4 y Q8 en drafters MTP/DFlash2; cabezal de propuesta Q4 |
| Idiomas soportados | no disponible |
| Licencia | MIT (el drafter DFlash2 tiene licencia Apache 2.0, con NOTICE de atribucion) |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix, dividido en 3 partes) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la geometria Qwen3.5-122B-A10B: un transformer con mezcla de expertos de 48 capas, dimension oculta 3072, 256 expertos enrutados por capa con seleccion top-8 y 12.288 expertos enrutados en total. El artefacto incluye ademas una torre de vision (pipeline image-text-to-text), un drafter MTP, un drafter DFlash2 y un cabezal de propuesta Q4 de 131.072 filas derivado del cabezal de salida.

La conversion se realizo con la receta `qwen3_5_moe_nvfp4_modelopt` del motor Infernix y se verifico con `verify_qwen3_5`: 12.336 registros de expertos, 1.178 tensores y 240 escalas de entrada FP8 sin discrepancias. Los expertos enrutados y compartidos, las proyecciones de atencion, GDN y salida, el router, las normas, los embeddings y la torre de vision son bit-exactos respecto al checkpoint; solo los drafters (777 tensores MTP y 55 tensores DFlash2) se recuantizaron a los layouts Q4 y Q8 del motor. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base.

## Capacidades

- Generacion de texto multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento en dos modos de pensamiento (thinking modes), con ajustes de muestreo recomendados: temperatura 1.0, top-p 0.95, top-k 20, min-p 0, penalizacion de presencia 1.5.
- Decodificacion especulativa mediante drafter MTP (dos borradores por ronda, verificados solo cuando el drafter tiene confianza suficiente) y drafter DFlash2 alternativo.
- Soporte de contexto largo: hasta 262.144 tokens con gestion dinamica de KV (los primeros 32.768 tokens en VRAM, el resto desde la cache de expertos).
- Dynamic LoRA para ablacion condicional (soporte en el motor, sin gate publicado para esta conversion).
- Modo de ejecucion bit-exacta (`--reproducible`) y modo sin perdida con redondeo correcto (`--lossless`).
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no detalladas en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 122B en una unica RTX 5090: el artefacto permite ejecutar un MoE de gran tamano en hardware consumer gracias a la residencia de expertos en RAM del host y la cache selectiva en VRAM.
- Servicio de chat multimodal con contexto largo: con `--max-context 262144` y `--max-concurrency 2`, el servidor puede gestionar conversaciones multi-turno con imagenes y ventanas de hasta 262K tokens, usando cache de prefijos (`--host-context-mib 4096`).
- Prototipado de tecnicas de decodificacion especulativa: el artefacto incluye drafters MTP y DFlash2, lo que permite comparar politicas de especulacion (MTP con dos borradores por ronda, DFlash2 con politica por ronda) en un entorno reproducible.
- Investigacion sobre cuantizacion NVFP4 y FP8 en MoE: la verificacion bit-exacta de 12.336 registros de expertos y 240 escalas FP8 permite estudiar el impacto de la cuantizacion en la calidad de salida.
- Evaluacion de precision numerica: los modos `--reproducible` y `--lossless` (aproximadamente 5 tok/s) sirven para comparar rutas bit-exactas frente a rutas redondeadas correctamente.
- Despliegue en entornos con RAM abundante y GPU limitada: con unos 70 GiB de RAM libre en modo all-in-RAM, o menos usando el tier de expertos en SSD (`--expert-ram-mib`), se puede servir el modelo en una maquina de escritorio con RTX 5090.
- Experimentacion con Dynamic LoRA: el motor soporta ablacion condicional para adaptadores PEFT de solo atencion, aunque no hay gate publicado para esta conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad en una RTX 5090 con i9-13900K, 96 GB DDR5 y PCIe 5.0 x8, con una peticion:

| Medida | Resultado |
|---|---|
| Decodificacion, KV INT8, prompts de 1.280 tokens, greedy: plano / `--spec mtp --draft-tokens auto` | 69-81 / 77-103 tok/s |
| La misma, muestreo con temperatura 1.0 | 64-74 / 66-91 tok/s |
| Decodificacion plana, greedy, KV BF16 (tg256 tras prompt de 512 tokens) | 90-97 tok/s |
| Prefill, KV BF16, prompt de 4K / 32K | 1.750 / (dato incompleto en la informacion disponible) |

La especulacion MTP es un 14 % mas rapida que la decodificacion plana con una peticion, pero aproximadamente un 6 % mas lenta con dos peticiones simultaneas. El drafter DFlash2 no aporta ganancia con la politica automatica.

## Requisitos de hardware

- GPU: RTX 5090 (32 GB) o cualquier GPU `sm_120a` con 32 GB de VRAM.
- RAM del host: aproximadamente 70 GiB libres para el modo all-in-RAM; con menos, el ledger de RAM conserva los expertos que quepan y lee el resto desde el artefacto (tier SSD), configurable con `--expert-ram-mib`. En Windows la memoria paginada se limita al 80 % de la RAM.
- Disco: aproximadamente 75 GB.
- Software: build de Infernix desde `main` en el commit `f5b2d84b` o posterior.
- Despliegue: motor Infernix (`infernix` para CLI y `infernix-serve` para servidor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 77-103 tok/s con MTP y KV INT8 en una peticion; prefill de 1.750 tok/s con prompt de 4K y KV BF16.
- Memoria KV: solo los primeros 32.768 tokens de KV se mantienen en VRAM al arranque; los contextos mas largos toman su KV de la cache de expertos conforme crecen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B-NVFP4-Infernix | 122B totales / 10B activos | Hasta 262.144 | MIT | Solo formato `.infernix` | Cuantizacion NVFP4/FP8, requiere motor Infernix y RTX 5090 |
| ornith-ai/Ornith-1.5-122B-NVFP4 | 122B totales / 10B activos | no disponible | MIT | Hugging Face (checkpoint base) | Checkpoint original del que deriva este artefacto |
| incoai/Ornith-1.5-122B-DFlash2 | no disponible | no disponible | Apache 2.0 | Hugging Face | Drafter DFlash2 incluido en el artefacto |

No se dispone de datos de benchmarks para comparar el rendimiento de calidad frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Trabajo de aficionado hecho con asistencia de IA (mayoritariamente Claude Opus 5.5), segun el propio autor; puede estar incompleto o contener imprecisiones.
- El formato `.infernix` es propietario y solo funciona con el motor Infernix; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware muy especifico: RTX 5090 o GPU `sm_120a` con 32 GB, y aproximadamente 70 GiB de RAM libre para el modo all-in-RAM.
- La decodificacion especulativa MTP pierde aproximadamente un 6 % de rendimiento con dos peticiones concurrentes; DFlash2 pierde un 16 % frente a decodificacion plana con dos peticiones.
- `--lm-head-draft` no aporta ganancia en este artefacto.
- Dynamic LoRA esta soportado por el motor, pero no hay gate publicado para esta conversion; habria que entrenar uno especifico y usar adaptadores PEFT de solo atencion sin pesos de expertos.
- Los drafters (MTP y DFlash2) y el cabezal de propuesta Q4 estan recuantizados, por lo que no son bit-exactos respecto al checkpoint.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni riesgos de alucinacion del modelo base.
- La licencia MIT del artefacto convive con la licencia Apache 2.0 del drafter DFlash2, que exige atribucion (fichero NOTICE incluido).
- El rendimiento de prefill para prompts de 32K no esta completo en la informacion disponible.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/wallawalla47/Ornith-1.5-122B-NVFP4-Infernix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B-NVFP4
- Repositorio del modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Licencia del modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Documentacion de Dynamic LoRA: https://github.com/Wallawalla47/Infernix/blob/d01979a7e143792b63ed996825db8ad0be472927/docs/lora.md#dynamic-lora
- Guia de ajuste de gates: https://github.com/Wallawalla47/Infernix/blob/d01979a7e143792b63ed996825db8ad0be472927/docs/ablate-fitting.md#export-a-gate
