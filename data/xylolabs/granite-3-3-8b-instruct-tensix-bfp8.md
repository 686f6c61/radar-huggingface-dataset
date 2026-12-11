# Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8

## Resumen

Granite-3.3-8b-instruct-Tensix-BFP8 es una versión cuantizada del modelo ibm-granite/granite-3.3-8b-instruct, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo mantiene la arquitectura original de IBM, un transformer decoder-only denso de 8.372.219.904 parámetros, pero sustituye los pesos de las capas de atención y MLP por el formato block-floating-point bfloat8_b (BFP8), mientras que el resto de tensores permanece en bf16. El resultado es un checkpoint de aproximadamente 8,9 GB empaquetado, frente a los ~16 GB de la versión BF16.

La relevancia de esta ficha radica en que el modelo no es una cuantización genérica de propósito general, sino un artefacto de despliegue para hardware de inferencia especializado. Xylolabs proporciona dos carpetas: `bfp8/` con los tensores en formato estándar y `bfp8-packed/` con los mismos valores almacenados como tiles nativos de Tensix, cargables mediante su runner propio. El autor reporta una divergencia media de KL de 0,00262 frente al modelo BF16 de referencia, calculada sobre 15.840 posiciones de texto en inglés y coreano.

Es importante señalar que esta ficha describe el artefacto cuantizado y su ecosistema de despliegue, no las capacidades intrínsecas del modelo base, que están documentadas en la model card de IBM. Cualquier evaluación de calidad lingüística o de razonamiento debe remitirse al modelo original, ya que la cuantización introduce una degradación medible aunque pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de granite-3.3-8b-instruct) |
| Parametros totales | 8.372.219.904 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en atención y MLP; resto en bf16; dos carpetas: `bfp8/` y `bfp8-packed/` |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexado con `model.safetensors.index.json`), más metadatos `quant4.json` y scripts `pack_tensix.py` / `verify_grid.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de IBM, del que esta publicación hereda íntegramente la topología. La modificación de Xylolabs consiste en una cuantización post-entrenamiento de tipo block-floating-point: las matrices de atención y de las capas MLP se convierten a bfloat8_b, un formato de bloque con exponente compartido por grupo de valores, mientras que el resto de tensores (embeddings, normalizaciones, posibles sesgos) se conservan en bf16. El autor no documenta el proceso de calibración ni el dataset empleado para derivar las escalas de cuantización, más allá de indicar que la métrica de fidelidad se calcula sobre WikiText-2 y Wikipedia en coreano.

La carpeta `bfp8-packed/` contiene exactamente los mismos valores que `bfp8/`, pero reorganizados como bytes de tile Tensix para su carga directa con tensix-runner (commit 1cd8d64 o posterior). El autor verifica la equivalencia tensor a tensor y señala que la única diferencia observable es el signo del cero (-0.0 se carga como +0.0). No se documentan en la información proporcionada detalles sobre el entrenamiento original de IBM (número de tokens, composición del corpus, fases de RLHF/DPO), por lo que deben consultarse en la model card del modelo base.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`), tal como demuestra el ejemplo de la model card.
- Razonamiento y respuesta a instrucciones, heredados del modelo instruct de IBM.
- Capacidades de código y matemáticas: no verificadas en esta publicación, deben consultarse en la model card del modelo base.
- Tool calling / function calling: no documentado en esta publicación; remitirse al modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta publicación.
- Capacidades multilingües: no documentadas en esta publicación; la métrica KL cubre inglés y coreano, lo que sugiere cobertura al menos de esos dos idiomas en la evaluación, pero no implica soporte oficial.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.
- Ejecución nativa en NPU Tensix (Wormhole, Blackhole) mediante ttnn/tt-metal, además de inferencia estándar en transformers con `dtype="bfloat16"`.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso de uso principal. El modelo está empaquetado para cargarse directamente en NPU Wormhole o Blackhole mediante tensix-runner, lo que permite servir un modelo de 8B en aceleradores de bajo consumo sin GPU convencional.
- Inferencia en entornos con restricciones de memoria: la cuantización BFP8 reduce el checkpoint a ~8,9 GB, lo que facilita alojar el modelo en nodos con DRAM limitada o compartir el acelerador entre varias instancias.
- Servicio de chat conversacional: la plantilla de chat y el ejemplo de generación de la model card permiten integrar el modelo en backends de atención al cliente o asistentes internos, siempre que se valide la calidad frente al modelo BF16.
- Evaluación de fidelidad de cuantización: investigadores que comparan esquemas BFP8 frente a Q4_K_M u otras cuantizaciones pueden usar las métricas KL publicadas (0,00262) y los scripts `verify_grid.py` para reproducir la comparación.
- Prototipado en pipelines de transformers: al cargarse con `AutoModelForCausalLM` en bf16, el checkpoint `bfp8/` sirve como sustituto directo del modelo base en scripts existentes, sin cambiar la API.
- Investigación en formatos block-floating-point: el repositorio incluye herramientas de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) que pueden reutilizarse para estudiar el impacto del formato bfloat8_b en otras arquitecturas.
- Docencia y experimentación con aceleradores: al ser un artefacto pequeño y con licencia Apache 2.0, es adecuado para laboratorios que quieran experimentar con NPU Tensix sin adquirir modelos mayores.

## Benchmarks y rendimiento

La model card solo publica una métrica de fidelidad de cuantización, no benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de tarea en la información disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,00262 |
| Cobertura de la metrica KL | 15.840 posiciones (WikiText-2 test, Wikipedia coreana), texto plano y con plantilla de chat |
| Umbral de referencia | 1,5 veces el KL de Q4_K_M |
| Tamano empaquetado `bfp8/` | 8,871 GB |
| Tamano empaquetado `bfp8-packed/` | 9,277 GB |

## Requisitos de hardware

- VRAM/DRAM estimada: el checkpoint `bfp8/` ocupa 8,871 GB empaquetado; en ejecución con transformers en bf16 se expande a los ~16 GB del modelo base, por lo que se recomienda al menos 16-20 GB de memoria de dispositivo para inferencia cómoda.
- GPUs recomendadas para la ruta transformers: A100 40GB, H100, L40S o RTX 4090 (24 GB). En GPUs consumer de 16 GB puede requerir offload o cuantización adicional.
- Aceleradores objetivo: NPU Tenstorrent Wormhole y Blackhole, con la carpeta `bfp8-packed/` y tensix-runner 1cd8d64 o posterior.
- Opciones de despliegue: transformers (ruta estándar), ttnn/tt-metal (ruta Tensix), tensix-runner. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tensix-BFP8 | 8,37B | no disponible | BFP8 (atención/MLP) + bf16 | Apache 2.0 | Hugging Face, 171 descargas |
| ibm-granite/granite-3.3-8b-instruct (base) | 8,37B | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Cuantizaciones Q4_K_M del mismo modelo base | 8,37B | no disponible | Q4_K_M (GGUF) | Apache 2.0 | Referencia usada por el autor para el umbral KL |

La comparación con alternativas de la misma categoría (otros 8B instruct) queda fuera del alcance de la información proporcionada; no se dispone de datos de rendimiento de tarea para establecer comparaciones rigurosas.

## Limitaciones y advertencias

- La cuantización BFP8 introduce una degradación medible (KL medio 0,00262 frente a BF16); no es un checkpoint sin pérdida y puede afectar a tareas sensibles a pequeños errores numéricos.
- El autor no documenta el proceso de calibración de la cuantización, lo que dificulta auditar su robustez en dominios distintos de WikiText-2 y Wikipedia coreana.
- La ficha no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base; deben consultarse en la model card de IBM.
- El soporte de tool calling, agentes y razonamiento multi-paso no está verificado en esta publicación.
- La ruta de despliegue nativa requiere hardware Tenstorrent y tensix-runner en un commit concreto; no hay garantía de compatibilidad con versiones futuras.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también las condiciones del modelo base y del software de Tenstorrent (tt-metal, ttnn) empleado.
- El repositorio tiene 0 likes y 171 descargas, lo que indica una validación comunitaria muy limitada; conviene realizar pruebas propias antes de usarlo en producción.
- El nombre del repositorio cambió el 2026-11-27 (antes `...-Tenstorrent-Tensix-BFP8`); enlaces antiguos pueden estar rotos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit referenciado): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md (comparativa completa): https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8/blob/main/BENCHMARKS.md
