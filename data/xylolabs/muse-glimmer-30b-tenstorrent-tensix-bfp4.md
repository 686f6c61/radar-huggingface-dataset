# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal meta-models/Muse-Glimmer-30B publicada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). Se trata de un modelo de tipo image-text-to-text (entrada de imagen y texto, salida de texto) cuyos pesos de atencion y MLP se almacenan en formato block-floating-point bfloat4_b, mientras que el resto de capas se mantienen en bf16.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: pesos cuantizados y empaquetados en carpetas tile-packed con un formato por carpeta, pensados para ejecutarse con tensix-runner y los kernels tensix-kernels sobre hardware Tenstorrent. El repositorio ocupa 50,1 GB y contiene dos variantes: bfp4-packed (23,409 GB empaquetados, KL media de 0,03407 frente a BF16) y bfp8-packed (35,991 GB, KL media de 0,00089).

La licencia es Apache 2.0, heredada del modelo base, con una politica de uso adicional (USAGE_POLICY.md). Es un proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; pesos cuantizados en block-floating-point) |
| Parametros totales | No disponible (el nombre indica 30B, pero el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (atencion y MLP en bfp4-packed), bfloat8_b (atencion y MLP en bfp8-packed), bf16 para el resto de capas |
| Idiomas soportados | No disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors empaquetados en carpetas tile-packed (bfp4-packed/, bfp8-packed/); desempaquetables a rejilla BF16 safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-30B en la informacion proporcionada: ni tipo de transformer, ni numero de capas, ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es la relacion de cuantizacion: los pesos de atencion y MLP se convierten a block-floating-point bfloat4_b o bfloat8_b, y el resto de capas permanecen en bf16.

El proceso de cuantizacion se evalua mediante divergencia KL frente a los pesos BF16 originales sobre 15.880 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. Los resultados son 0,03407 de KL media para bfp4-packed y 0,00089 para bfp8-packed. El empaquetado tile-packed esta disenado para la ejecucion nativa en NPU Tensix mediante tt-metal, ttnn y tt-forge; tambien se puede desempaquetar a una rejilla BF16 safetensors para su uso con Transformers (>= 5.22.1) via AutoModelForImageTextToText.

## Capacidades

- Generacion de texto a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento multimodal: el pipeline declarado acepta imagenes junto con texto.
- Inferencia en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Ejecucion en modo traced decode con lote 1; el modo MTP (multi-token prediction) aparece desactivado en las mediciones publicadas.
- Compatibilidad con Transformers tras desempaquetar los pesos a BF16 safetensors.
- Soporte de plantilla de chat (la evaluacion KL incluye texto con chat template).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en NPU Tenstorrent Blackhole: el modelo esta empaquetado para ejecutarse en cuatro chips p300c (TT-QuietBox 2) con tensix-runner, lo que permite servir inferencia multimodal en hardware no-GPU con un limite de 180 W TDP por chip.
- Evaluacion de cuantizacion en produccion: comparar bfp4-packed (23,4 GB, KL 0,03407) frente a bfp8-packed (36,0 GB, KL 0,00089) para decidir el equilibrio entre huella de memoria y fidelidad respecto a BF16.
- Investigacion en formatos block-floating-point: usar las dos variantes como referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b en tareas de vision-lenguaje.
- Prototipado con Transformers: desempaquetar bfp4-packed a una rejilla BF16 safetensors y cargarlo con AutoModelForImageTextToText (Transformers >= 5.22.1) para validar el modelo en un entorno estandar antes de portarlo a Tensix.
- Servicio de descripcion de imagenes en entornos de bajo consumo: con 55 tok/s sostenidos y 4,985 J/tok en cuatro chips Blackhole, resulta adecuado para cargas de batch 1 donde la eficiencia energetica importa mas que el throughput.
- Benchmarking de kernels: las cifras publicadas (pp512 2.159,54 tok/s; tg128 51,01 tok/s a d0; 49,92 tok/s a d4096) sirven como linea base para medir mejoras en tensix-kernels y tensix-runner.
- Integracion en pipelines de chat multilingue: la evaluacion KL cubre ingles y coreano, por lo que el modelo es verificable en esos dos idiomas antes de desplegarlo en aplicaciones conversacionales.

## Benchmarks y rendimiento

Rendimiento medido en cuatro chips Blackhole p300c (limite 180 W TDP, FABRIC_1D_RING), lote 1, traced decode sin MTP, con tensix-runner (fuente de 2026-12-19) y tensix-kernels (fuente de 2026-12-17; eager==traced 32/32):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 4 | 2.159,54 | 51,01 | 49,92 | 55,00 | 274,2 | 4,985 |

Fidelidad de cuantizacion (KL media frente a BF16 sobre 15.880 posiciones de ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| bfp4-packed/ | Atencion y MLP bfloat4_b; resto bf16 | 23,409 | 0,03407 |
| bfp8-packed/ | Atencion y MLP bfloat8_b; resto bf16 | 35,991 | 0,00089 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo esta destinado a NPU Tensix. Como referencia de memoria, bfp4-packed ocupa 23,409 GB empaquetados y bfp8-packed 35,991 GB; el repositorio completo ocupa 50,1 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole. Las mediciones publicadas usan cuatro chips Blackhole p300c en una TT-QuietBox 2 con limite de 180 W TDP por chip.
- GPU consumer: no disponible; no se documenta ejecucion en GPU consumer ni en GPU NVIDIA.
- Despliegue: tensix-runner con tensix-kernels para ejecucion nativa; alternativamente, desempaquetado a BF16 safetensors y carga con Transformers >= 5.22.1 mediante AutoModelForImageTextToText.
- Throughput y latencia: pp512 de 2.159,54 tok/s; tg128 de 51,01 tok/s a distancia 0 y 49,92 tok/s a distancia 4096; tg sostenido de 55,00 tok/s; 274,2 W de potencia agregada y 4,985 J/tok.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 | No disponible (nombre indica 30B) | No disponible | KL 0,03407 vs BF16; 55 tok/s sostenidos en 4 chips Blackhole | Apache 2.0 | Hugging Face (37 descargas, 0 likes) |
| Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP8 (variante bfp8-packed del mismo repo) | No disponible | No disponible | KL 0,00089 vs BF16; sin mediciones de throughput publicadas | Apache 2.0 | Incluida en el mismo repositorio |
| meta-models/Muse-Glimmer-30B (modelo base) | No disponible | No disponible | Referencia BF16 de las metricas KL | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir del nombre "30B".
- La cuantizacion bfloat4_b introduce una divergencia media de KL de 0,03407 frente a BF16, muy superior a la de bfloat8_b (0,00089); para tareas sensibles a la precision conviene evaluar bfp8-packed o el modelo base.
- La evaluacion de fidelidad solo cubre ingles y coreano; el rendimiento en castellano u otros idiomas no esta medido.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K), por lo que no se puede caracterizar el rendimiento en razonamiento, codigo o matematicas.
- El modelo esta empaquetado para NPU Tensix; no se documenta soporte en GPU NVIDIA, GPU consumer ni en motores de inferencia habituales como vLLM, llama.cpp, Ollama o TGI.
- Las mediciones de rendimiento corresponden a un entorno concreto (cuatro chips Blackhole p300c, lote 1, traced decode sin MTP, versiones especificas de tensix-runner y tensix-kernels) y no son extrapolables a otras configuraciones.
- La licencia Apache 2.0 va acompanada de una politica de uso (USAGE_POLICY.md) del modelo base que debe revisarse antes de un uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene un volumen de descargas muy bajo (37) y ningun like, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/muse-glimmer-30b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (en el repositorio del modelo)
- Licencia y politica de uso: LICENSE y USAGE_POLICY.md (en el repositorio del modelo)
