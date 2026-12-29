# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw es una cuantizacion de precision mixta en formato MLX del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, un transformer denso de 29.78B parametros con ventana de contexto de 1M tokens y encoder de vision ViT-G/14 de 50 capas. La publica el usuario precisit sobre el repositorio base de meta-models, orientada a Apple Silicon, con el metodo propio SegKGB v2.5 (escalado de canales AWQ absorbido y asignacion de sensibilidad minimax de 4 ejes con Winsorized-VJP).

El problema que resuelve es ejecutar un modelo de casi 30B con vision y contexto largo en Macs de 24 GB de memoria unificada: los pesos ocupan 12.50 GiB en disco (3.61 bits por peso) y el pico de memoria medido es de 13.6 GiB a 1K y 15.1 GiB a 64K con vision cargada. Es relevante ahora porque mantiene calidad cercana al BF16 de referencia en tareas de razonamiento, codigo y tool calling con una huella de memoria cuatro veces menor, y funciona con mlx-vlm estandar sin parches privados.

La cuantizacion es 4-bit (mxfp4 y AWQ en precision mixta) y la licencia es Apache 2.0, heredada del modelo base junto con su USAGE_POLICY.md.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo de lenguaje + encoder de vision ViT-G/14 de 50 capas) |
| Parametros totales | 29.78B (modelo base, BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens en el modelo base; necesidades de memoria verificadas hasta 64K |
| Tipos de cuantizacion | Precision mixta 4-bit (mxfp4, AWQ absorbido); media efectiva 3.61 bits por peso; metodo SegKGB v2.5 |
| Idiomas soportados | Ingles y multilingue (la model card declara `en` y `multilingual`; se documentan pruebas en sueco) |
| Licencia | Apache 2.0 (incluye LICENSE y USAGE_POLICY.md del upstream) |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`, pipeline `image-text-to-text`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29.78B parametros con modalidad imagen-texto a texto, equipado con un encoder visual ViT-G/14 de 50 capas y ventana de contexto de 1M tokens. La model card no detalla el corpus de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica relevante esta en la cuantizacion. SegKGB v2.5 combina AWQ con escalado de canales absorbido (`act_ABC`, alpha=0.25) y una asignacion de sensibilidad minimax de 4 ejes con Winsorized-VJP, que decide la precision por capa sin coste extra en disco, RAM ni tiempo de ejecucion. La actualizacion del 21 de diciembre de 2026 en la rama `main` reduce el KL frente al profesor en un conjunto de 16K de validacion un 39.3% (de 0.17660 a 0.10731) y sube el Top-1 del 85.07% al 87.63%. La version previa (SegKGB v2.0) queda fijada en la etiqueta de git `v2.0`.

El repositorio incluye tambien soporte para decodificacion especulativa (DFlash-2) mediante un modelo asistente companion aparte, Muse-Glimmer-1.5-30B-assistant-MLX-4bit.

## Capacidades

- Generacion de texto, razonamiento (con `reasoning_effort` configurable) y matematicas de nivel alto.
- Generacion de codigo, con resultados verificados en HumanEval+.
- Vision: procesamiento de pares imagen-texto con encoder ViT-G/14; 4/4 pruebas de vision superadas.
- Tool calling y function calling: 12/12 en la evaluacion de tool-call.
- Contexto largo: hasta 1M tokens en el modelo base, con recuperacion tipo needle documentada como superada hasta 64K.
- Multilingue: declarado `multilingual`, con evaluacion especifica en sueco (Belebele-sv 95.0%, ScaLA-sv 77.0%).
- Modo conversacional multi-turno.
- Decodificacion especulativa opcional con DFlash-2 (aceleracion 1.59x a 2.55x segun el modelo asistente).

## Casos de uso

- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo gracias a la ventana declarada de 1M tokens y al modo conversacional, con tool calling para consultar sistemas internos.
- Analisis de documentos extensos en local: con hasta 64K tokens verificados en memoria y recuperacion needle superada, permite resumir y consultar contratos o informes sin salir de la maquina.
- Generacion de codigo asistida en Mac: HumanEval+ del 90.2% en cuantizacion de 3.61 bits y soporte de tool calling, adecuado para editores y pipelines que ejecuten en Apple Silicon sin GPU dedicada.
- Agentes con razonamiento de varios pasos: la combinacion de tool calling, `reasoning_effort` configurable y contexto largo permite construir agentes locales con bucle de herramientas.
- Procesamiento de imagenes con pregunta en lenguaje natural: el encoder ViT-G/14 y la pipeline image-text-to-text sirven para descripcion, extraccion de informacion y QA sobre imagenes en puesto de trabajo local.
- Evaluacion de matematicas de nivel universitario: MATH-500 L4-L5 del 88.3% en configuracion 4.096 tokens, util como tutoria o comprobacion de ejercicios.
- Despliegue en portatiles de 16-24 GB: la familia ofrece tiers de 3.17 y 3.61 bpw que caben en MacBook Air con memoria unificada, ideal para prototipado sin servidores.
- Aplicaciones multilingues locales: con buen rendimiento en sueco y licencia Apache 2.0, apto para prototipos de NLP multilingue fuera de la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card (`precisit_eval_v3`, decodificacion greedy, `temperature=0.0`, `reasoning_effort="low"`, corrector `strict-v2`, `max_tokens=4096`):

| Benchmark | Este modelo (3.61 bpw) | BF16 de referencia | 4.67 bpw v2.5 | 3.17 bpw |
|---|---:|---:|---:|---:|
| GPQA-Diamond (198) | 82.3% | 82.3% | 84.3% | 77.8% |
| MATH-500 L4-5 (120) | 88.3% | 89.2% | 91.7% | 86.7% |
| HumanEval+ (164) | 90.2% | 90.2% | 89.6% | 92.7% |
| Tool-Call | 12/12 | 11/12 | no disponible | no disponible |
| ViT-G/14 vision probes | 4/4 | no disponible | no disponible | no disponible |
| Belebele-sv | 95.0% | no disponible | no disponible | no disponible |
| ScaLA-sv | 77.0% | no disponible | no disponible | no disponible |
| KL 16K validacion | 0.10731 | 0.00000 | 0.03132 | 0.22168 |
| Top-1 16K | 87.6% | 100.0% | 93.6% | 82.7% |

Velocidad de decodificacion 1K medianas sin drafter (v2.5, vision cargada):

| Hardware | Prefill / decode | Pico de memoria | DFlash-2 |
|---|---|---|---|
| Apple M5 Max (128 GB) | 1,059 / 37.8 tok/s | 13.6 GiB | 61.0 tok/s (1.59x) |
| Apple M6 (32 GB) | 324 / 11.7 tok/s | 13.4 GiB | 20.8 tok/s |
| BF16 referencia (M5 Max) | 10.3 tok/s | no disponible | no disponible |

## Requisitos de hardware

- Almacenamiento: 12.50 GiB en disco para los pesos cuantizados.
- VRAM/memoria unificada: carga en 12.51 GiB; pico de 13.6 GiB a 1K y 15.1 GiB a 64K con vision cargada, KV en BF16 y `prefill_step_size=512`.
- Modo solo texto: 11.5 GiB; con `--no-vision` en un Mac de 16 GB, pico de 10.8 GiB a 9.4K.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); probado en Apple M5 Max de 128 GB y Apple M6 de 32 GB.
- Cabe en Macs de 24 GB segun diseno, aunque la model card advierte que no se ha ejecutado aun en un Mac de 24 GB; en Mac de 16 GB requiere tier alternativo (`glimmer-air` 3.17 bpw).
- No esta disenado para GPU NVIDIA: el formato MLX no es compatible con CUDA.
- Opciones de despliegue: mlx-vlm estandar (PR #3022), sin parches; decodificacion especulativa opcional con el asistente DFlash-2.
- Latencia y throughput: 37.8 tok/s en M5 Max y 11.7 tok/s en M6 sin drafter; 61.0 y 20.8 tok/s respectivamente con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA-D | MATH L4-5 | HE+ | Disco (GiB) | Licencia |
|---|---|---|---:|---:|---:|---:|---|
| Este modelo (3.61 bpw) | 29.78B | 1M | 82.3% | 88.3% | 90.2% | 12.50 | Apache 2.0 |
| Muse-Glimmer-1.5-30B 3.17 bpw | 29.78B | 1M | 77.8% | 86.7% | 92.7% | 11.00 | Apache 2.0 |
| Muse-Glimmer-1.5-30B 4.67 bpw | 29.78B | 1M | 84.3% | 91.7% | 89.6% | 16.20 | Apache 2.0 |
| Muse-Glimmer-1.5-30B 6.35 bpw | 29.78B | 1M | 83.3% | 89.2% | 89.0% | 22.00 | Apache 2.0 |
| Muse-Glimmer-1.5-30B BF16 | 29.78B | 1M | 82.3% | 89.2% | 90.2% | 55.46 | Apache 2.0 |

No hay comparacion publicada en la documentacion con modelos de otros fabricantes; los datos disponibles son entre cuantizaciones de la misma familia.

## Limitaciones y advertencias

- Dependencia de Apple Silicon: el formato MLX solo funciona en hardware Apple; no se ejecuta en CUDA ni en CPU convencional.
- La ejecucion en Macs de 24 GB no se ha verificado aun; el perfil de memoria esta estimado a partir de mediciones en M5 Max y M6 de 32 GB.
- A 1M tokens de contexto el requisito de memoria no esta publicado; las pruebas verificadas llegan a 64K (15.1 GiB).
- Riesgo de alucinacion inherente al modelo base; no se documentan tasas especificas de hallucination.
- La cuantizacion a 3.61 bits introduce perdida frente a BF16 (KL 0.10731, Top-1 87.6% frente a 100.0%), mayor en dominios de razonamiento y matematicas.
- Sesgos del modelo base no documentados en la model card; no hay evaluacion de sesgos disponible.
- Licencia Apache 2.0 con USAGE_POLICY.md adicional del upstream que puede imponer restricciones especificas de uso; hay que revisarlo antes de produccion.
- La decodificacion especulativa requiere el modelo asistente companion, que anade 1.59 GiB en disco.
- Los parametros se reportan como no verificados por el recuento de Hugging Face; el dato de 29.78B proviene de la model card.
- La model card menciona etiquetas think para el modo de razonamiento, sin detallar su comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version previa SegKGB v2.0: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw/tree/v2.0
- Tier de 3.17 bpw (glimmer-air): https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Tier de 4.67 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Tier de 6.35 bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Modelo asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Coleccion de la familia: https://huggingface.co/collections/precisit/muse-glimmer-15-30b-mlx-segkgb
- Mapa de bits interactivo (TensorLens): https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Coleccion en TensorLens: https://tensorlens.dev/collections/precisit/muse-glimmer-15-30b-mlx-segkgb
- Fact Sheet del modelo (PDF referenciado en la model card): ./assets/muse-glimmer-1.5-fact-sheet.pdf
- Paper referenciado (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
