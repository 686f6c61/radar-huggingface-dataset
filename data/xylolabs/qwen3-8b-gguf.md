# Xylolabs/Qwen3-8B-GGUF

## Resumen

Xylolabs/Qwen3-8B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen3-8B original de Alibaba (Qwen), preparadas por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU. El modelo base es un transformer denso de 8.190.735.360 parametros (unos 8,19 mil millones) con licencia Apache 2.0, pensado para generacion de texto conversacional y razonamiento en ingles y coreano.

El repositorio incluye multiples niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat y Q2_K) con ficheros sidecar de importancia (imatrix) de 10,70 MB, lo que permite ajustar el equilibrio entre tamano en disco y fidelidad respecto a los pesos BF16 de referencia. Los tamanos van desde 3,282 GB (Q2_K) hasta 8,710 GB (Q8_0).

Su relevancia actual radica en que ofrece metricas de degradacion cuantitativa (divergencia KL y acuerdo top-1 frente a BF16) medidas sobre WikiText-2 y un conjunto held-out, algo poco habitual en repositorios GGUF de terceros, y en que permite ejecutar un modelo de 8B con contexto de hasta 32K en GPUs de 12 GB o superior y en Macs con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B); cuantizacion GGUF para llama.cpp |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 32K segun la model card (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat, Q2_K |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors/BF16 solo como referencia original) |
| Tamano del repositorio | 79,0 GB |
| Sidecars | Qwen3-8B-2m.imatrix (10,70 MB), Qwen3-8B-imat.imatrix (10,70 MB) |
| Descargas | 17.654 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de 8,19 mil millones de parametros desarrollado por Qwen (Alibaba). Xylolabs no ha entrenado el modelo: ha convertido los pesos BF16 originales a GGUF y los ha cuantizado con llama.cpp, generando ademas matrices de importancia (imatrix) para las variantes IQ4_XS-imat. La model card remite al informe tecnico de Qwen3 para los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO), que no se reproducen en este repositorio.

La innovacion tecnica destacable de este repositorio es la publicacion de curvas de fidelidad cuantitativa: divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, un conjunto held-out y un conjunto de chat, para cada nivel de cuantizacion. Esto permite elegir el compromiso tamano/calidad con datos medidos en lugar de estimaciones. Los ficheros sidecar `.imatrix` (10,70 MB cada uno) se usan con llama.cpp para mejorar la cuantizacion de bajo bit. La model card indica que se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, y que `llama-cli` y `llama-server` aceptan los mismos flags (`--jinja`, `-c`, `-ngl`).

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-8B (la model card no detalla capacidades especificas adicionales).
- Ejecucion local en CUDA, Metal (Apple Silicon) y CPU mediante llama.cpp.
- Compatibilidad con `llama-server`, lo que habilita despliegue como servidor HTTP con API compatible con endpoints.
- Contexto de hasta 32K tokens segun la model card (ejemplo de ejecucion con 8192).
- Cuantizacion seleccionable por nivel de calidad: desde Q8_0 (casi sin perdida) hasta Q2_K (degradacion notable).
- Soporte de plantilla de chat mediante `--jinja`.
- No se documentan en la model card capacidades de vision, audio, tool calling ni modo de razonamiento explicito; deben verificarse en la model card del modelo base Qwen3-8B.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 12 GB: usar Q8_0 (8,7 GB) o Q6_K (6,7 GB) con `llama-cli` o `llama-server` para asistencia conversacional en ingles o coreano sin depender de la nube.
- Portatiles Apple Silicon: las variantes Q5_K_M (5,85 GB) o Q4_K_M (5,03 GB) caben en Macs con memoria unificada de 16 GB y permiten contexto amplio con Metal.
- Servidor interno con API compatible con OpenAI: `llama-server` expone el modelo con los mismos flags que `llama-cli`, util para integrar en aplicaciones internas de chat o resumen.
- Evaluacion de impacto de cuantizacion: las tablas de KL y top-1 permiten comparar variantes y elegir el nivel minimo aceptable para una tarea concreta (por ejemplo, Q4_K_M con 93,4 % de top-1 en WikiText-2 frente a 98,2 % de Q8_0).
- Entornos con CPU sin GPU: la variante Q2_K (3,28 GB) permite ejecucion en CPU, aceptando la degradacion (82,6 % de top-1 en WikiText-2).
- Prototipado de pipelines de generacion de texto en ingles y coreano: el modelo cubre ambos idiomas declarados y puede usarse para traduccion o generacion en esos idiomas.
- Ajuste fino posterior (si se requiere): al ser GGUF, no es el formato adecuado para entrenamiento; para ello habria que partir del modelo base Qwen/Qwen3-8B en BF16.

## Benchmarks y rendimiento

Datos de fidelidad cuantitativa publicados en la model card (referencia: pesos BF16):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001430 | 98,235 % | 0,001289 | 98,431 % |
| Q6_K | 6,726 GB | 0,004610 | 96,735 % | 0,004184 | 97,343 % |
| Q5_K_M | 5,851 GB | 0,007599 | 96,255 % | 0,005816 | 96,804 % |
| Q4_K_M | 5,028 GB | 0,025368 | 93,402 % | 0,023066 | 93,833 % |
| IQ4_XS | 4,581 GB | 0,027581 | 93,039 % | 0,024024 | 93,765 % |
| IQ4_XS-imat | 4,562 GB | 0,035033 | 92,353 % | 0,032134 | 92,863 % |
| Q2_K | 3,282 GB | 0,194131 | 82,554 % | 0,184509 | 83,667 % |

Datos de fidelidad en conjunto de chat:

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001321 | 98,696 % |
| Q6_K | 6,726 GB | 0,004262 | 97,902 % |
| Q4_K_M | 5,028 GB | 0,023227 | 95,157 % |
| Q2_K | 3,282 GB | 0,287853 | 84,363 % |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para este repositorio; el autor remite a la model card de Qwen/Qwen3-8B para el informe tecnico del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB para Q8_0, 6,7 GB para Q6_K, 5,9 GB para Q5_K_M, 5,0 GB para Q4_K_M y 3,3 GB para Q2_K, mas overhead de contexto KV cache.
- GPU recomendadas: la model card indica que cabe en GPUs de 12 GB o superiores con Q8_0 y contexto de hasta 32K; GPUs de 16-24 GB (por ejemplo RTX 4080/4090, A5000) permiten margen adicional para contexto largo.
- Consumer GPU: si, cabe en GPUs de 12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) con cuantizaciones Q8_0 o inferiores, y en GPUs de 8 GB con Q5_K_M o Q4_K_M.
- Apple Silicon: soportado via Metal; la model card menciona Macs con Apple Silicon para contexto de hasta 32K con Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en CUDA, Metal o CPU; requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8,19 B | hasta 32K | Apache 2.0 | GGUF | Cuantizaciones con metricas KL/top-1 publicadas |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en esta ficha | Apache 2.0 | safetensors/BF16 | Modelo original de Qwen; referencia para cuantizar |
| Otras cuantizaciones GGUF de Qwen3-8B | 8,19 B | hasta 32K (segun cada repo) | Apache 2.0 | GGUF | La model card menciona "rivals" en BENCHMARKS.md, sin detallarlos en la informacion disponible |

No se dispone en la informacion proporcionada de datos de comparativas con modelos de otros desarrolladores (por ejemplo, Llama o Mistral de tamano similar); se indica "no disponible".

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: Q2_K baja al 82,6 % de top-1 en WikiText-2 y 84,4 % en chat, por lo que no es recomendable para tareas sensibles a la calidad.
- IQ4_XS-imat muestra peor fidelidad que IQ4_XS sin imatrix en las tablas publicadas (KL 0,0350 frente a 0,0276 en WikiText-2), lo que conviene tener en cuenta al elegir variante.
- Idiomas declarados: solo ingles y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base Qwen3-8B; no se publican evaluaciones de factualidad en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y terminos del modelo base Qwen/Qwen3-8B.
- El repositorio ocupa 79,0 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.
- No es un formato adecuado para entrenamiento o ajuste fino; para ello usar el modelo base en BF16.
- La model card no documenta tool calling, agentes ni modo de razonamiento; verificar en la model card del modelo base antes de usarlo en pipelines que dependan de esas capacidades.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones antiguas pueden no cargar correctamente los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/BENCHMARKS.md
