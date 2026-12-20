# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Xylolabs/gemma-4-26B-A4B-GGUF es la coleccion de cuantizaciones GGUF, publicada por Xylolabs, del modelo multimodal google/gemma-4-26B-A4B de Google. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.233.142.046 parametros totales, de los cuales 4B estan activos por token segun la nomenclatura A4B, y acepta entradas de imagen y texto (pipeline image-text-to-text). Esta pensado para ejecutarse en llama.cpp sobre CUDA, Metal o CPU, lo que permite desplegarlo en GPUs de consumo y en Apple Silicon.

La relevancia de esta publicacion radica en que ofrece 11 niveles de cuantizacion (desde Q2_K de 10.582 GB hasta Q8_0 de 26.765 GB) con metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el compromiso tamano-calidad con datos medidos en lugar de estimaciones. La cuantizacion Q4_K_M (16.783 GB) alcanza un 96.99% de acuerdo top-1 con la referencia y cabe en GPUs de 24 GB o superiores con contexto de hasta 64K.

El repo ocupa 179.4 GB e incluye archivos multimodales mmproj (Q8_0 y BF16) para el proyector de vision, ademas de los pesos cuantizados. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 25.233.142.046 (25.23B) |
| Parametros activos | 4B (denominacion A4B) |
| Longitud de contexto | Hasta 64K en configuracion Q4_K_M sobre 24 GB+ (segun el autor) |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector mmproj en Q8_0 y BF16 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B emplea una arquitectura de mezcla de expertos con 25.23B parametros totales y 4B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Es multimodal: procesa imagenes y texto mediante un proyector de vision que en esta distribucion GGUF se entrega como archivo mmproj independiente (Q8_0 o BF16) y se carga con llama-mtmd-cli.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs utiliza imatrix (etiqueta imatrix en el repo) y se evalua frente a la referencia BF16 completa en GPU sobre WikiText-2 (80x512), chat plano (40x512) y texto reservado (40x512). Se requiere llama.cpp b8730 o superior.

## Capacidades

- Generacion de texto y razonamiento en ingles y coreano.
- Comprension de imagenes y texto (image-text-to-text) mediante el proyector mmproj.
- Ejecucion local en llama.cpp sobre CUDA, Metal o CPU.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Cuantizacion con imatrix para preservar calidad en niveles bajos de bits.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 24 GB: cargar Q4_K_M (16.783 GB) con llama.cpp y -ngl 99 permite ejecutar el modelo con contexto de hasta 64K sin depender de la nube.
- Analisis de imagenes en escritorio: usando llama-mtmd-cli con el mmproj Q8_0 se pueden describir, clasificar o extraer informacion de imagenes junto a prompts de texto.
- Despliegue en Apple Silicon: las cuantizaciones Q4_K_M o Q5_K_M caben en Macs con memoria unificada de 24 GB o mas, aprovechando el backend Metal de llama.cpp.
- Prototipado de asistentes multilingues ingles-coreano: el soporte declarado de en y ko permite construir demos de chat y traduccion asistida en local.
- Evaluacion de calidad de cuantizacion en pipelines de investigacion: las metricas KL y top-1 publicadas permiten seleccionar el nivel de cuantizacion segun la tolerancia de degradacion del caso de uso.
- Servicio de inferencia con presupuesto de VRAM limitado: Q2_K (10.582 GB) o IQ3_M (12.392 GB) permiten ejecutar el modelo en GPUs de 12-16 GB aceptando una caida de acuerdo top-1 (75.36% y 87.79% respectivamente).
- Integracion en entornos sin GPU: la ejecucion en CPU de llama.cpp hace viable el modelo en servidores sin acelerador para cargas por lotes de baja concurrencia.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por Xylolabs frente a la referencia BF16 en GPU (WikiText-2 80x512, chat plano 40x512 y texto reservado 40x512):

| Cuantizacion | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| Q2_K | 10.582 GB | 0.468140 | 75.36% |
| IQ3_S | 12.221 GB | 0.129965 | 86.74% |
| IQ3_M | 12.392 GB | 0.107997 | 87.79% |
| Q3_K_M | 13.255 GB | 0.094654 | 88.64% |
| IQ4_XS | 13.915 GB | 0.037479 | 92.42% |
| IQ4_NL | 14.439 GB | 0.036390 | 92.56% |
| Q4_K_S | 15.433 GB | 0.027244 | 93.80% |
| Q4_K_M | 16.783 GB | 0.006907 | 96.99% |
| Q5_K_M | 19.038 GB | 0.009131 | 96.14% |
| Q6_K | 22.543 GB | 0.004758 | 97.34% |
| Q8_0 | 26.765 GB | 0.002474 | 98.16% |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 10.582 GB (Q2_K) hasta 26.765 GB (Q8_0) solo para pesos; hay que sumar el contexto KV y el proyector mmproj si se usa vision.
- GPU recomendadas: el autor indica que Q4_K_M (16.783 GB) cabe en GPUs de 24 GB o superiores (por ejemplo RTX 3090, RTX 4090, A10, L4) con contexto de hasta 64K; Q8_0 requiere 32 GB o mas (A100 40 GB, H100).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o inferiores; en GPUs de 12-16 GB con Q2_K a IQ4_NL.
- Apple Silicon: soportado via Metal en Macs con memoria unificada de 24 GB o mas para Q4_K_M.
- Opciones de despliegue: llama.cpp (b8730 o superior), llama-completion, llama-mtmd-cli para multimodal; el formato GGUF es compatible con el ecosistema llama.cpp (Ollama, servidores basados en llama.cpp).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-GGUF | 25.23B totales, 4B activos | Hasta 64K (Q4_K_M, 24 GB+) | GGUF | Apache 2.0 | Cuantizaciones con metricas KL/top-1 publicadas |
| google/gemma-4-26B-A4B | 25.23B totales, 4B activos | No disponible | Safetensors | Apache 2.0 (segun este repo) | Modelo base oficial de Google |
| Otros modelos GGUF de tamano similar | No disponible | No disponible | GGUF | No disponible | No se dispone de datos comparables en la informacion |

No se dispone en la informacion proporcionada de resultados de benchmarks de tarea que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Cuantizaciones agresivas: Q2_K e IQ3_S presentan un acuerdo top-1 con BF16 del 75.36% y 86.74% respectivamente, con degradacion notable; para produccion conviene Q4_K_M o superior.
- Contexto: el limite de 64K se declara para Q4_K_M en 24 GB+; con cuantizaciones mayores o GPUs mas pequenas el contexto efectivo sera menor.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE de atribucion y la licencia del modelo base google/gemma-4-26B-A4B.
- Dependencia de version: requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar los archivos.
- Vision: el soporte multimodal exige cargar el archivo mmproj adicional, lo que incrementa el consumo de memoria.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en produccion sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
