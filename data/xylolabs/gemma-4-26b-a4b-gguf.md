# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Gemma 4 26B A4B GGUF es la version cuantizada en formato GGUF del modelo multimodal google/gemma-4-26B-A4B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 25.233.142.046 parametros totales y una designacion "A4B" que indica del orden de 4.000 millones de parametros activos por token, orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text).

La relevancia de esta publicacion radica en que ofrece un abanico amplio de cuantizaciones (desde Q2_K de 10,582 GB hasta Q8_0 de 26,765 GB) con metricas de fidelidad frente a la referencia BF16 en GPU completa, medidas sobre WikiText-2, chat plano y texto retenido. Esto permite desplegar un modelo de 26B en hardware de consumo o en servidores con 16-32 GB de memoria, ajustando el equilibrio entre tamano y perdida de precision.

La ficha recoge los datos disponibles en el repositorio de Hugging Face (18.571 descargas, 3 likes, 179,4 GB de tamano total del repo) y en su model card. Los datos no disponibles se marcan explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mixture-of-experts (MoE), segun la nomenclatura del modelo base; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | No disponible de forma explicita; la designacion "A4B" del modelo base sugiere del orden de 4.000 millones activos |
| Longitud de contexto | Hasta 128K en configuracion con 24 GB de memoria (Q4_K_M); 32K con 16 GB (IQ3_M); 64K con 32 GB o mas (Q8_0) |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj en Q8_0 y BF16; imatrix Q4_K_M |
| Idiomas soportados | Ingles (en) y coreano (ko), segun los metadatos y la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars mmproj para entrada multimodal |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-26B-A4B, es un modelo de arquitectura transformer con mezcla de expertos (MoE) de 25.233.142.046 parametros totales, segun los metadatos del Hub. La publicacion de Xylolabs no detalla la composicion interna de bloques, el numero de expertos ni el esquema de enrutamiento; esta informacion no esta disponible en la informacion proporcionada.

Respecto al proceso de cuantizacion, Xylolabs emplea un flujo con matriz de importancia (imatrix, archivo gemma-4-26B-A4B-Q4_K_M.imatrix.gguf de 55,66 MB) y publica medidas de divergencia KL media y acuerdo top-1 frente a la referencia BF16 en GPU completa. Sobre WikiText-2 (80x512), chat plano (40x512) y texto retenido (40x512), los valores van de 0,468140 de KL media con Q2_K (75,36 % top-1) a 0,002474 con Q8_0 (98,16 % top-1). No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y coreano, segun los idiomas declarados.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text); requiere los archivos mmproj para la torre de vision.
- Ejecucion en llama.cpp con soporte CUDA, Metal y CPU.
- Inferencia multimodal mediante llama-mtmd-cli con el mismo selector -hf.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Razonamiento, codigo, matematicas, tool calling, agentes y modos de pensamiento: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Ejecucion local en estacion de trabajo con GPU de consumo: usar Q4_K_M (16,783 GB) o IQ4_XS (13,915 GB) en una GPU de 24 GB permite obtener hasta 128K de contexto con el proyector de vision, ideal para prototipos de asistentes multimodales sin servidor.
- Despliegue en servidor con 16 GB de VRAM: la cuantizacion IQ3_M (12,392 GB) con 32K de contexto encaja en tarjetas de 16 GB y mantiene un 87,79 % de acuerdo top-1 con BF16, adecuado para tareas de resumen o clasificacion sobre imagenes y texto.
- Clasificacion y etiquetado de imagenes con descripcion textual: el pipeline image-text-to-text y el proyector mmproj Q8_0 (806,41 MB) permiten anadir una torre de vision ligera a un flujo de ingesta documental con llama-mtmd-cli.
- Atencion al cliente multilingue en ingles y coreano: el modelo declara soporte para ambos idiomas; con Q5_K_M (19,038 GB) y 96,14 % de acuerdo top-1 se puede desplegar en servidores de 24 GB con contexto amplio para conversaciones multi-turno.
- Generacion de codigo asistida en CPU: al soportar llama.cpp en CPU, las cuantizaciones Q3_K_M (13,255 GB) o Q4_K_S (15,433 GB) permiten ejecutar el modelo en equipos sin GPU, con la penalizacion de velocidad propia de CPU.
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: la publicacion incluye BENCHMARKS.md con comparaciones entre cuantizadores, util para medir el impacto de la cuantizacion antes de fijar una configuracion de produccion.
- Sustitucion de un modelo base en servidores existentes de llama.cpp: la compatibilidad con llama.cpp b8730 o superior y con el selector -hf facilita la integracion en despliegues ya operativos sin cambios de infraestructura.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento son metricas de fidelidad de la cuantizacion frente a la referencia BF16, medidas por el autor sobre WikiText-2 (80x512), chat plano (40x512) y texto retenido (40x512):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs Q2_K | 10,582 GB | 0,468140 | 75,36 % |
| Xylolabs IQ3_S | 12,221 GB | 0,129965 | 86,74 % |
| Xylolabs IQ3_M | 12,392 GB | 0,107997 | 87,79 % |
| Xylolabs Q3_K_M | 13,255 GB | 0,094654 | 88,64 % |
| Xylolabs IQ4_XS | 13,915 GB | 0,037479 | 92,42 % |
| Xylolabs IQ4_NL | 14,439 GB | 0,036390 | 92,56 % |
| Xylolabs Q4_K_S | 15,433 GB | 0,027244 | 93,80 % |
| Xylolabs Q4_K_M | 16,783 GB | 0,006907 | 96,99 % |
| Xylolabs Q5_K_M | 19,038 GB | 0,009131 | 96,14 % |
| Xylolabs Q6_K | 22,543 GB | 0,004758 | 97,34 % |
| Xylolabs Q8_0 | 26,765 GB | 0,002474 | 98,16 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,582 GB (Q2_K) y 26,765 GB (Q8_0), mas KV cache, proyector de vision (mmproj Q8_0 de 806,41 MB o BF16 de 1,19 GB) y 1 GB de buffers segun la guia del autor.
- Configuraciones recomendadas por el autor: 16 GB de memoria con IQ3_M (12,4 GB, contexto 32K); 24 GB con Q4_K_M (16,8 GB, contexto 128K); 32 GB o mas con Q8_0 (26,8 GB, contexto 64K).
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card solo indica ejecucion en CUDA, Metal o CPU con llama.cpp.
- Cabe en consumer GPU: si, con cuantizaciones IQ3_S a Q6_K en tarjetas de 16 a 24 GB, segun la tabla de memoria del autor.
- Opciones de despliegue: llama.cpp (b8730 o superior), con llama-completion y llama-mtmd-cli para multimodal; el autor enlaza una guia de Model Zoo. No se mencionan vLLM, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado datos suficientes en la informacion proporcionada para comparar con modelos alternativos de la misma categoria en cuanto a parametros, contexto, rendimiento, licencia y disponibilidad. El unico elemento de comparacion interno son las propias cuantizaciones del repositorio, cuyas metricas de fidelidad se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- Alcance linguistico limitado: la model card declara solo ingles y coreano; no se garantiza un rendimiento solido en castellano u otros idiomas.
- Perdida de precision por cuantizacion: las cuantizaciones de baja precision (Q2_K con 75,36 % de acuerdo top-1; IQ3_S con 86,74 %) degradan la fidelidad frente a BF16. Para produccion se recomienda Q4_K_M o superior.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones especificas; el riesgo es el habitual en modelos generativos y no esta cuantificado en la informacion disponible.
- Contexto dependiente del hardware: las longitudes de contexto de la tabla de memoria son especificas de cada cuantizacion y configuracion; superar el contexto indicado puede provocar desbordamiento de memoria.
- Licencia Apache 2.0: el repositorio de cuantizacion se distribuye bajo Apache 2.0, con un archivo NOTICE de atribucion; no se detallan restricciones adicionales en la informacion proporcionada.
- Proyecto de tercero: se trata de una cuantizacion de Xylolabs sobre el modelo de Google; la compatibilidad futura con nuevas versiones de llama.cpp no esta garantizada.
- No se documentan limitaciones especificas de la torre de vision ni de sesgos en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa de cuantizaciones: ./BENCHMARKS.md (relativo al repositorio)
