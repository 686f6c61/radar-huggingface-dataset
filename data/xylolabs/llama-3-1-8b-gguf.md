# Xylolabs/Llama-3.1-8B-GGUF

## Resumen

Llama-3.1-8B-GGUF es una cuantización en formato GGUF del modelo base Llama 3.1 8B de Meta, publicada por Xylolabs. El repositorio contiene un único fichero de pesos, `Llama-3.1-8B-Q4_K_M.gguf` (4,921 GB), pensado para ejecutarse con llama.cpp. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión directa de los pesos originales a un formato de inferencia eficiente en memoria, sin cambios en la arquitectura ni en el entrenamiento.

El modelo subyacente es un transformer decoder-only denso de 8.030.261.312 parámetros, entrenado por Meta con una ventana de contexto de 128.000 tokens. Al ser el checkpoint base (no instruct), su comportamiento nativo es de continuación de texto, no de diálogo: la model card indica explícitamente que se use con `llama-completion` y un prefijo en `prompt.txt`, no con modo conversacional (`-no-cnv`).

La relevancia de esta ficha es práctica: permite desplegar un modelo de 8B con contexto largo en hardware de consumo (una RTX 4090 de 24 GB puede sostener 64K de contexto con este fichero) a cambio de una pérdida medible de fidelidad respecto a BF16, cuantificada por el autor en la tabla de divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (64K en GPU de 24 GB según la tabla del autor) |
| Tipos de cuantizacion | Q4_K_M incluida en el repo; la model card compara Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M |
| Idiomas soportados | en, ko (según etiquetas del repo) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (fichero único `Llama-3.1-8B-Q4_K_M.gguf`, 4,921 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B original de Meta: transformer decoder-only denso con atención por cabezas agrupadas (GQA), RoPE y ventana de contexto de 128K tokens. No hay innovaciones arquitectónicas propias de Xylolabs; el trabajo del autor se limita a la conversión a GGUF y a la cuantización Q4_K_M, ejecutable con la build de llama.cpp referenciada en la model card (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior).

No se documentan en la información disponible los detalles del entrenamiento original (número de tokens, composición del dataset, fases de RLHF/DPO). Al tratarse de un checkpoint base, no cabe esperar alineamiento instruct. La model card sí aporta una evaluación de fidelidad de la cuantización frente a BF16, con divergencia KL y top-1 sobre WikiText-2 y un conjunto held-out, que se reproduce en la sección de benchmarks.

## Capacidades

- Generación de texto por continuación de prefijo (modelo base, no instruct): completa secuencias a partir de un `prompt.txt`.
- Razonamiento y conocimiento general heredados del checkpoint Llama 3.1 8B, sin ajuste instructivo adicional.
- Capacidad multilingüe limitada a lo declarado en el repo: inglés y coreano.
- Contexto largo de hasta 128K tokens en hardware con memoria suficiente.
- No se documenta soporte de tool calling, function calling ni modo agente en esta model card.
- No se documenta modo thinking, visión ni audio.
- Compatible con endpoints (`endpoints_compatible` en las etiquetas del repo).

## Casos de uso

- Continuación de texto y generación de borradores: el modelo base completa prefijos de forma coherente; útil para autocompletado de documentación o generación de variantes de texto con un pipeline de `llama-completion`.
- Procesamiento de documentos largos en local: con 128K de contexto en una GPU de 80 GB (H100) o 64K en una RTX 4090, permite resumir o extraer información de contratos, informes o transcripciones sin trocear.
- Base para fine-tuning posterior: al ser un checkpoint base en GGUF, sirve como referencia de comportamiento y como punto de partida para adaptaciones con LoRA sobre los pesos originales en safetensors.
- Evaluación de cuantizaciones: la tabla de KL y top-1 del autor permite medir el coste de bajar de Q8_0 a Q3_K_M antes de decidir el fichero para producción.
- Despliegue en estaciones de trabajo sin GPU dedicada: con llama.cpp en CPU o en Mac con memoria unificada (Mac Studio M5 Max, 128 GB), el fichero de 4,9 GB cabe holgadamente y permite contexto completo.
- Generación de texto en coreano e inglés: para pipelines bilingües que necesiten continuación de texto en esos dos idiomas.
- Prototipado de aplicaciones de texto sin coste de API: 4,9 GB de pesos y llama.cpp permiten iterar localmente sin dependencia de servicios externos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a BF16 (divergencia KL y top-1), no benchmarks de tarea (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 8,541 GB | 0,000841 | 98,750% | 0,000789 | 98,265% |
| llama.cpp Q6_K | 6,596 GB | 0,004468 | 96,696% | 0,004305 | 96,216% |
| llama.cpp Q5_K_M | 5,733 GB | 0,009516 | 95,358% | 0,008728 | 95,010% |
| Q4_K_M | 4,921 GB | 0,029846 | 92,162% | 0,026917 | 91,716% |
| llama.cpp Q3_K_M | 4,019 GB | 0,098527 | 86,377% | 0,093630 | 84,667% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima para el fichero Q4_K_M: 4,9 GB de pesos más KV cache; la tabla del autor asigna 64K de contexto a 24 GB y 128K a partir de 32 GB.
- GPU recomendadas según el autor: RTX 4090 / RTX 3090 (24 GB, 64K), RTX 5090 (32 GB, 128K), RTX 6000 Ada o 2 x 24 GB (48 GB, 128K), H100 (80 GB, 128K), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 5090 y cualquier GPU con 8 GB o más para contextos cortos.
- Memoria unificada: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256/512 GB) y DGX Spark (128 GB) soportan 128K según la tabla.
- Despliegue: llama.cpp (build indicada o posterior), con `llama-completion`; el repo está etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.1-8B-GGUF (Q4_K_M) | 8,03B | 128K | GGUF | Llama 3.1 Community | Hugging Face, 641 descargas |
| meta-llama/Llama-3.1-8B (original) | 8,03B | 128K | safetensors | Llama 3.1 Community | Hugging Face (oficial) |
| Otras cuantizaciones GGUF de Llama 3.1 8B (p. ej. las de la comunidad) | 8,03B | 128K | GGUF | Llama 3.1 Community | Hugging Face |

La diferencia frente al original es exclusivamente el formato y la pérdida de fidelidad de la cuantización; frente a otras cuantizaciones GGUF de la comunidad, la model card de Xylolabs aporta una tabla de KL y top-1 explícita, lo que permite comparar la calidad del fichero. No se dispone de datos de benchmarks de tarea para comparar rendimiento real entre estas alternativas.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni mantiene formato conversacional; requiere prompts de continuación.
- Pérdida de fidelidad medible: Q4_K_M baja a 92,162% de top-1 en WikiText-2 frente a 98,750% de Q8_0; para tareas sensibles a la precisión conviene usar Q6_K o Q8_0.
- Riesgo de alucinación inherente al checkpoint Llama 3.1 8B; la cuantización puede amplificarlo en contextos largos.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (política de uso aceptable en `USE_POLICY.md` y obligaciones de atribución "Built with Llama"); conviene revisar los términos antes de producción.
- El repositorio tiene 0 likes y 641 descargas: es una cuantización de terceros, no la oficial de Meta; para producción de alto riesgo es preferible validar contra los pesos originales.
- Solo se publica un fichero (Q4_K_M); el resto de cuantizaciones de la tabla son referencias comparativas, no ficheros descargables del repo.
- No hay datos de throughput ni latencia publicados, por lo que el dimensionamiento debe hacerse con pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Build de llama.cpp referenciada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia en el repo: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/LICENSE
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
