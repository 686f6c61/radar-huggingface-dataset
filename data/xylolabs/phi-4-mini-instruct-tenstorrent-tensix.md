# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix es una version cuantizada del modelo microsoft/Phi-4-mini-instruct, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante la pila tt-metal/ttnn. El modelo conserva la arquitectura y los pesos del Phi-4-mini original, pero los tensores de las capas MLP se almacenan en formato block-floating-point de 4 bits (bfloat4_b) y los de atencion en bfloat8_b, mientras el resto de pesos permanece en bf16. Esta cuantizacion reduce el peso del repositorio a 3,44 GB en la carpeta `bfp4/` (4,69 GB en la version empaquetada en tiles Tensix), frente a los aproximadamente 7,7 GB del modelo base en bf16.

El objetivo del proyecto es permitir la inferencia de un modelo de lenguaje de 3,8 mil millones de parametros sobre hardware Tenstorrent, una alternativa a las GPU tradicionales, manteniendo una divergencia controlada respecto al modelo original. La model card reporta una KL media de 0,0503 frente a la referencia en BF16, medida sobre 16.312 posiciones en un conjunto de referencia en ingles y coreano.

La relevancia actual radica en la combinacion de un modelo compacto y capaz (Phi-4-mini, con contexto de 128.000 tokens y entrenamiento orientado a razonamiento y matematicas) con un formato de cuantizacion especifico para NPUs, lo que abre la puerta a despliegues de bajo consumo energetico y a entornos donde las GPU no estan disponibles. La licencia MIT facilita su adopcion comercial, aunque el ecosistema de herramientas asociado (adaptador y scripts) se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-mini), cuantizado para Tensix |
| Parametros totales | 3,8 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; la model card menciona reconstruccion de prefijo al cruzar 4.096 tokens en generacion con cache |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; resto en bf16; formato block-floating-point (BFP) |
| Idiomas soportados | Ingles (segun la model card); el conjunto de referencia de calibracion incluye ingles y coreano |
| Licencia | MIT (pesos); adaptador y scripts bajo Apache 2.0 |
| Formato de pesos | safetensors; variantes `bfp4/` (grid) y `bfp4-packed/` (tiles Tensix) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Phi-4-mini-instruct de Microsoft, un transformer decoder-only de 3,8 mil millones de parametros. No se ha reentrenado el modelo: los pesos originales se han convertido a formatos block-floating-point compatibles con la pila ttnn de Tenstorrent. En concreto, las matrices de las capas MLP se representan con bfloat4_b (bloques de 4 bits con exponente compartido) y las de atencion con bfloat8_b, mientras que el resto de tensores se mantienen en bf16. Esta asignacion selectiva busca preservar la precision en los componentes mas sensibles (atencion) y comprimir mas agresivamente las proyecciones MLP, que suelen tolerar mejor la cuantizacion.

La model card no detalla el proceso de calibracion ni el dataset de entrenamiento original de Phi-4-mini (que en su version de Microsoft incluye datos sinteticos y filtrados orientados a razonamiento, matematicas y codigo). El autor reporta una divergencia KL media de 0,0502733368136 frente a BF16 sobre 16.312 posiciones de un conjunto de referencia bilingue ingles/coreano. La carpeta `bfp4-packed/` contiene los mismos valores almacenados como bytes de tiles Tensix y es cargable con tensix-runner (commit 1cd8d64 o posterior); el autor indica que los valores son identicos salvo el signo del cero (-0.0 se carga como +0.0). Se incluye un adaptador `install_prefix_rebuild` que reconstruye el prefijo de cache cuando la generacion supera por primera vez los 4.096 tokens, necesario para generacion larga con cache.

## Capacidades

- Generacion de texto en ingles, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento y matematicas: heredadas del Phi-4-mini-instruct original, orientado a tareas de razonamiento multi-paso.
- Generacion de codigo: el modelo base esta entrenado para tareas de programacion, aunque la model card no aporta evaluaciones especificas tras la cuantizacion.
- Contexto largo: el modelo base soporta 128.000 tokens; la implementacion incluye reconstruccion de prefijo para cache de generacion mas alla de 4.096 tokens.
- Inferencia sobre hardware Tensix: ejecucion nativa en NPUs Tenstorrent mediante ttnn, con conversion de tensores a `ttnn.TILE_LAYOUT` y tipos `bfloat4_b`/`bfloat8_b`.
- Compatibilidad con Transformers: carga mediante `AutoModelForCausalLM` y `AutoTokenizer` (requiere Transformers 5.23.0 segun la model card).
- Tool calling y agentes: no documentado en la model card para esta version cuantizada; el modelo base soporta function calling, pero no se confirma su comportamiento tras la cuantizacion.
- Capacidades multilingues: la model card declara solo ingles; el conjunto de calibracion incluye coreano, pero no se garantiza calidad multilingue.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo sobre NPUs Tensix para entornos con restricciones de consumo energetico o sin acceso a GPU, usando la carpeta `bfp4-packed/` y tensix-runner.
- Prototipado de asistentes conversacionales en ingles: el modelo soporta plantilla de chat y generacion multi-turno, adecuado para demos y validaciones de producto con contexto moderado.
- Generacion de codigo en pipelines locales: integrable via Transformers en herramientas de autocompletado o revision de codigo, con la ventaja de un peso reducido (3,44 GB) que cabe en memoria de NPU.
- Razonamiento y resolucion de problemas matematicos: el modelo base esta orientado a tareas de razonamiento; util para asistentes educativos o generacion de explicaciones paso a paso.
- Evaluacion de cuantizacion BFP: caso de uso de investigacion para medir el impacto de bfloat4_b/bfloat8_b en tareas de generacion, comparando la KL reportada con otras tecnicas de cuantizacion.
- Despliegue en entornos con licencia permisiva: al ser MIT, puede integrarse en productos comerciales sin restricciones de atribucion mas alla de la licencia, siempre que se respete el aviso de cambios (NOTICE).
- Generacion con contexto largo: con el adaptador `install_prefix_rebuild`, puede usarse para resumir o responder sobre documentos extensos, aunque la calidad mas alla de 4.096 tokens no esta evaluada en la model card.

## Benchmarks y rendimiento

La model card solo reporta la divergencia KL frente a BF16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| KL media vs BF16 | 0,0502733368136 |
| Posiciones evaluadas | 16.312 |
| Conjunto de referencia | 16 secuencias en ingles y coreano |
| Tamano `bfp4/` (grid) | 3,444 GB |
| Tamano `bfp4-packed/` | 4,689 GB |

## Requisitos de hardware

- VRAM/memoria: la carpeta `bfp4/` ocupa 3,44 GB en disco; en memoria, el modelo se carga en bf16 para las capas no cuantizadas y en formatos BFP para MLP y atencion, por lo que se recomienda al menos 8 GB de memoria disponible en el dispositivo de destino.
- Hardware objetivo: NPUs Tenstorrent Tensix con soporte tt-metal/ttnn; la model card incluye ejemplos de ejecucion con `ttnn.open_device` y conversion a `TILE_LAYOUT`.
- GPU consumer: no es el objetivo del modelo; puede cargarse en GPU via Transformers (dtype bfloat16), pero la cuantizacion BFP esta pensada para Tensix y no se garantiza aceleracion en GPU.
- Despliegue: Transformers 5.23.0 para carga estandar; tensix-runner (commit 1cd8d64 o posterior) para la version empaquetada; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix (este) | 3,8 B | 128.000 (base) | MIT | safetensors BFP4/BFP8 | Cuantizado para Tensix; KL 0,0503 vs BF16 |
| microsoft/Phi-4-mini-instruct | 3,8 B | 128.000 | MIT | safetensors bf16 | Modelo base sin cuantizar; referencia de calidad |
| Phi-3-mini (Microsoft) | 3,8 B | 128.000 | MIT | safetensors | Generacion anterior; sin cuantizacion especifica para Tensix |
| Modelos cuantizados GGUF de Phi-4-mini (comunidad) | 3,8 B | 128.000 | MIT | GGUF (Q4, Q5, etc.) | Orientados a CPU/llama.cpp; no especificos para Tensix |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta evaluado, aunque la calibracion incluyo coreano.
- La cuantizacion introduce divergencia respecto a BF16 (KL 0,0503); tareas sensibles a precision (matematicas complejas, codigo critico) pueden degradarse.
- La generacion con cache mas alla de 4.096 tokens requiere el adaptador `install_prefix_rebuild`; sin el, el comportamiento puede ser incorrecto.
- No hay benchmarks estandar publicados tras la cuantizacion; la evaluacion se limita a la KL reportada.
- El modelo esta disenado para hardware Tensix; su uso en GPU o CPU no aprovecha la cuantizacion BFP y puede no ofrecer ventajas.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia MIT permite uso comercial, pero los scripts y el adaptador son Apache 2.0; es necesario conservar los avisos de cambios (NOTICE) y respetar ambas licencias.
- La fecha de creacion del repositorio (2026-11-13) y las actualizaciones posteriores indican un proyecto reciente; la estabilidad de las herramientas asociadas puede ser limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
