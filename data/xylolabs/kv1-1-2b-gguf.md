# Xylolabs/KV1-1.2B-GGUF

## Resumen

KV1-1.2B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo KV1-1.2B, publicada por Xylolabs a partir de los pesos originales de klein-ml/KV1-1.2B, que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct. Se trata de un modelo de generacion de texto conversacional de aproximadamente 1.170 millones de parametros, pensado para ejecutarse en llama.cpp y en cualquier runtime compatible con GGUF, incluyendo entornos de consumo sin GPU dedicada de gran capacidad.

La relevancia de esta publicacion esta en el proceso de cuantizacion: Xylolabs aplica calibracion con matriz de importancia (imatrix) sobre el checkpoint original y publica una tabla de degradacion medida en KL-divergence y top-1 agreement frente a los pesos BF16 de referencia, con 18 variantes de cuantizacion que van desde IQ1_S (0,304 GB) hasta Q8_0 (1,246 GB). Eso permite elegir el compromiso tamano-fidelidad con datos, algo poco habitual en repositorios GGUF de terceros.

El modelo base emplea la arquitectura LFM2 (familia de LiquidAI) y el checkpoint original usa una cache KV personalizada de 2 bits que llama.cpp estandar no reproduce: en el runtime habitual se ejecuta con cache KV FP16 o Q8. El repositorio ocupa 10,8 GB en total por contener todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI; tags del repo: lfm2) |
| Parametros totales | 1.170.340.608 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (declarada como `other` con `license_name: lfm1.0`) |
| Formato de pesos | GGUF |
| Modelo base | klein-ml/KV1-1.2B |
| Tamano del repo | 10,8 GB |
| Libreria / runtime | gguf, llama-cpp |

## Arquitectura y entrenamiento

El checkpoint subyacente pertenece a la familia LFM2 de LiquidAI, segun los tags del repositorio y la referencia explicita a LiquidAI/LFM2.5-1.2B-Instruct como origen de klein-ml/KV1-1.2B. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, tipo exacto de mezclador de secuencia ni sobre el dataset o el proceso de entrenamiento (tokens, composicion, RLHF o DPO).

El detalle tecnico destacable que si aparece es que el checkpoint original incorpora una cache KV personalizada de 2 bits, que llama.cpp estandar no implementa: al ejecutar las cuantizaciones se usa cache KV FP16 o Q8 convencional. La cuantizacion de Xylolabs se realiza con calibracion imatrix, y la evaluacion de fidelidad se hace contra los pesos BF16 de referencia de klein-ml/KV1-1.2B-GGUF sobre tres conjuntos: WikiText-2 (80 fragmentos), chat (40 fragmentos) y texto reservado (40 fragmentos), con ventana de 512 tokens.

## Capacidades

- Generacion de texto conversacional en un solo turno o multiturno (tag `conversational`).
- Ejecucion local en llama.cpp y runtimes compatibles con GGUF (endpoints_compatible en los tags del Hub).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking, vision o audio: no disponible; el pipeline declarado es unicamente text-generation.
- Ajuste fino de fidelidad mediante seleccion de cuantizacion: desde IQ1_S para entornos extremos hasta Q8_0 casi sin perdida (KL medio 0,0008, top-1 98,35 %).

## Casos de uso

- Asistentes conversacionales en local: con Q4_K_M (0,731 GB) el modelo cabe en cualquier portatil y puede gestionar dialogos multiturno mediante `llama-cli` o `llama-server`, sin depender de API externa.
- Clasificacion y etiquetado de texto por lotes: la variante Q8_0 (1,246 GB) ofrece top-1 agreement del 98,35 % frente a BF16, suficiente para tareas de etiquetado donde la fidelidad al modelo original importa mas que el tamano.
- Prototipado rapido de aplicaciones LLM: con Q4_K_M como valor por defecto se puede integrar en un endpoint compatible con OpenAI usando llama.cpp server y validar el flujo completo antes de escalar a un modelo mayor.
- Despliegue en dispositivos con memoria muy limitada: las variantes IQ2_M (0,434 GB) o IQ3_M (0,567 GB) permiten ejecutar generacion de texto en Raspberry Pi, telefonos o contenedores con poca RAM, asumiendo la perdida de calidad documentada (KL 0,4748 y 0,1257 respectivamente).
- Generacion de texto en pipelines de CI o entornos air-gapped: al ser un unico fichero GGUF sin dependencias de red, se puede versionar y ejecutar en runners sin acceso a internet para tareas de resumen, extraccion o generacion de plantillas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `accuracy-by-size.csv` y `BENCHMARKS.md`, utiles para investigar el compromiso entre tamano y fidelidad en modelos de ~1B y para reproducir el metodo imatrix en otros checkpoints.
- Chat integrado en herramientas de escritorio: con Q4_K_M o Q5_K_M (0,843 GB) se puede incrustar en un editor o IDE como asistente de texto y autocompletado, con latencia baja en CPU moderna.

## Benchmarks y rendimiento

Los datos publicados por el autor son metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia (KL-divergence media y top-1 agreement en WikiText-2), no benchmarks de tareas como MMLU o HumanEval:

| Cuantizacion | Tamano | KL medio | Wiki top-1 | Nota |
|---|---:|---:|---:|---|
| IQ1_S | 0,304 GB | 2,8281 | 29,98 % | extrema |
| IQ1_M | 0,327 GB | 2,0532 | 39,26 % | extrema |
| IQ2_XXS | 0,365 GB | 1,1817 | 51,64 % | extrema |
| IQ2_XS | 0,396 GB | 0,7908 | 59,44 % | extrema |
| IQ2_S | 0,404 GB | 0,6458 | 63,12 % | extrema |
| IQ2_M | 0,434 GB | 0,4748 | 67,25 % | muy pequena |
| Q2_K | 0,483 GB | 0,4761 | 65,57 % | muy pequena |
| IQ3_XXS | 0,491 GB | 0,2392 | 74,92 % | muy pequena |
| IQ3_S | 0,558 GB | 0,1476 | 78,83 % | pequena |
| IQ3_M | 0,567 GB | 0,1257 | 80,16 % | pequena |
| Q3_K_M | 0,600 GB | 0,1100 | 81,50 % | pequena |
| IQ4_XS | 0,663 GB | 0,0437 | 88,18 % | 4 bits compacta |
| IQ4_NL | 0,696 GB | 0,0432 | 87,95 % | 4 bits compacta |
| Q4_K_S | 0,700 GB | 0,0319 | 89,81 % | 4 bits compacta |
| Q4_K_M | 0,731 GB | 0,0286 | 90,11 % | por defecto |
| Q5_K_M | 0,843 GB | 0,0085 | 94,75 % | equilibrada |
| Q6_K | 0,963 GB | 0,0034 | 96,47 % | alta precision |
| Q8_0 | 1,246 GB | 0,0008 | 98,35 % | casi sin perdida |

Comparativa directa citada por el autor: en Q4_K_M (0,731 GB), Xylolabs obtiene un KL medio de 0,0286 frente a 0,0417 de klein-ml. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 0,3 GB (IQ1_S) y 1,25 GB (Q8_0) solo para los pesos; el valor por defecto Q4_K_M ocupa 0,731 GB. Hay que sumar la cache KV, que en llama.cpp estandar se usa en FP16 o Q8 (no la cache de 2 bits del checkpoint original), por lo que con contextos largos la memoria crece de forma apreciable.
- GPU recomendadas: al ser un modelo de ~1,2B, cualquier GPU consumer moderna es sobrada. RTX 4090, RTX 3090 o RTX 4070 permiten cargar Q8_0 completo en VRAM con contexto amplio; GPUs de datacenter como A100 u H100 no aportan ventaja practica para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM, y tambien en CPU con 2-4 GB de RAM libre.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime que acepte GGUF (LM Studio, kobold.cpp, text-generation-webui). El ejemplo del autor es `llama-cli -m KV1-1.2B-Q4_K_M.gguf -ngl 99 -c 4096`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-GGUF | 1,17B | no disponible | lfm1.0 | GGUF (18 cuantizaciones) | Cuantizaciones imatrix con tabla de KL publicada |
| klein-ml/KV1-1.2B-GGUF | 1,17B | no disponible | lfm1.0 | GGUF (BF16 y otras) | Referencia BF16 usada por Xylolabs; KL 0,0417 en Q4_K_M segun el autor |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | lfm1.0 | safetensors / GGUF | Modelo original de la familia; no se dispone de datos comparativos de rendimiento en la informacion proporcionada |
| klein-ml/KV1-1.2B | 1,17B | no disponible | lfm1.0 | safetensors | Checkpoint base sin cuantizar; no se dispone de datos comparativos |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo frente a alternativas de la misma categoria (por ejemplo, otros modelos de ~1B como Qwen o Llama de tamano equivalente); la comparativa disponible se limita a fidelidad de cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo de ~1,2B entrenado por terceros, hereda los sesgos del checkpoint original.
- Riesgo de alucinacion: propio de un modelo de 1,2B; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto soportada ni los idiomas cubiertos; el ejemplo de uso emplea 4096 tokens.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como `other` en el Hub). Es necesario revisar el fichero LICENSE del repositorio antes de uso comercial, ya que las condiciones de LFM 1.0 pueden imponer requisitos de atribucion o restricciones de escala.
- Cache KV: llama.cpp estandar no reproduce la cache KV de 2 bits del checkpoint original; se usa FP16 o Q8, lo que incrementa el consumo de memoria con contextos largos respecto al diseno original.
- Cuantizaciones extremas: las variantes IQ1 e IQ2 presentan degradaciones severas (KL medio de 0,47 a 2,83 y top-1 entre 29,98 % y 67,25 %); no son aptas para produccion salvo en escenarios donde la calidad es secundaria.
- Fecha de creacion del repositorio: los metadatos indican 2026-12-03, dato a tener en cuenta si se cita la ficha.
- El repositorio ocupa 10,8 GB por incluir todas las variantes; para descargar una sola cuantizacion conviene usar el fichero especifico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo de referencia BF16 GGUF: https://huggingface.co/klein-ml/KV1-1.2B-GGUF
- Modelo original de la familia: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kv1-1.2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de utilidades de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks del autor: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/accuracy-by-size.csv
