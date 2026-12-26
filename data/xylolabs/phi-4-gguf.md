# Xylolabs/phi-4-GGUF

## Resumen

Xylolabs/phi-4-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo microsoft/phi-4, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base phi-4 es un transformer denso de 14.659.507.200 parametros desarrollado por Microsoft, orientado a generacion de texto, razonamiento y codigo, con enfasis en calidad por parametro y eficiencia en contextos de investigacion y despliegue local.

Esta publicacion no entrena un modelo nuevo: convierte los pesos originales de Microsoft a GGUF y aplica cuantizacion con tecnicas de imatrix, ofreciendo variantes Q5_K_M, Q4_K_M e IQ4_XS (con y sin imatrix) que reducen el peso de 10.500 GB a 8.187 GB. La relevancia actual radica en que permite ejecutar phi-4 en GPUs de consumo de 16 GB o superiores y en Apple Silicon, con contextos de hasta 16K, manteniendo una fidelidad medida frente a BF16 mediante divergencia KL y acuerdo top-1.

El repositorio ocupa 36.0 GB, incluye el sidecar `phi-4.imatrix` (10.70 MB), esta etiquetado con licencia MIT y declara soporte para ingles (y coreano en los metadatos del Hub). La model card documenta metricas de precision por cuantizacion, lo que facilita elegir el compromiso entre tamano y calidad para despliegues en produccion o entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16K segun la model card (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat |
| Idiomas soportados | ingles (metadatos del Hub: en, ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es microsoft/phi-4, un transformer denso de aproximadamente 14.66 mil millones de parametros. Esta ficha corresponde a una conversion a GGUF y cuantizacion de esos pesos, no a un entrenamiento nuevo; por tanto, la arquitectura, los datos de entrenamiento y el proceso de alineacion (RLHF/DPO, si lo hubo) son los del modelo original de Microsoft y no se detallan en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion con imatrix: el sidecar `phi-4.imatrix` (10.70 MB) se usa para guiar la asignacion de bits por capa y reducir la perdida de calidad. La model card reporta fidelidad frente a BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2 y en un conjunto held-out, lo que permite comparar variantes de cuantizacion de forma cuantitativa. La ejecucion se recomienda con llama.cpp a partir del commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, con soporte para `--jinja` y offload de capas a GPU (`-ngl 99`).

## Capacidades

- Generacion de texto conversacional en ingles, con soporte declarado de coreano en los metadatos del Hub.
- Razonamiento y resolucion de problemas de tipo matematico y logico, heredados del modelo base phi-4.
- Generacion de codigo y asistencia de programacion.
- Uso mediante `llama-cli` y `llama-server`, con plantilla de chat aplicada con `--jinja`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Ejecucion en CUDA, Metal y CPU mediante llama.cpp.
- Contexto de hasta 16K en configuraciones de 16 GB o mas.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente de codigo local: ejecutar `llama-server` con Q5_K_M en una GPU de 16 GB permite integrar phi-4 en un IDE o en un pipeline de revision de codigo sin depender de APIs externas, aprovechando el contexto de hasta 16K para incluir varios ficheros.
- Chatbot de atencion al cliente en ingles: con Q4_K_M (9.059 GB) se puede desplegar en una RTX 4090 o en un Mac con Apple Silicon, gestionando conversaciones multi-turno con historial extenso gracias a la ventana de contexto.
- Generacion de documentacion tecnica: el modelo puede redactar README, comentarios y guias a partir de fragmentos de codigo, con la ventaja de que los pesos cuantizados caben en hardware de consumo.
- Analisis de textos largos en investigacion: con contexto de 16K y Q5_K_M en un equipo de 16 GB se pueden resumir articulos o extraer entidades de documentos extensos sin servicios en la nube.
- Prototipado de agentes conversacionales: usar `llama-server` con `--jinja` para exponer una API compatible con endpoints y conectar el modelo a flujos de razonamiento multi-paso en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar IQ4_XS-imat (8.187 GB) para entornos con VRAM limitada o Q5_K_M (10.500 GB) cuando prima la fidelidad frente a BF16.
- Despliegue en Apple Silicon: la model card indica compatibilidad con Macs de Apple Silicon hasta 16K de contexto, adecuado para equipos de desarrollo sin GPU dedicada.
- Educacion y experimentacion: al ser MIT y ejecutable en CPU, sirve para laboratorios docentes donde no hay acceso a GPUs de datacenter.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16 (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q5_K_M | 10.500 GB | 0.005030 | 96.270% | 0.003265 | 97.118% |
| Xylolabs Q4_K_M | 9.059 GB | 0.015454 | 94.230% | 0.010314 | 95.324% |
| Xylolabs IQ4_XS | 8.253 GB | 0.017707 | 93.613% | 0.012055 | 94.549% |
| Xylolabs IQ4_XS-imat | 8.187 GB | 0.017889 | 93.598% | 0.012414 | 94.471% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta conversion; las cifras anteriores miden fidelidad de la cuantizacion, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: Q5_K_M requiere unos 10.5 GB de pesos, Q4_K_M 9.059 GB, IQ4_XS 8.253 GB e IQ4_XS-imat 8.187 GB; a esto se suman KV cache y overhead de llama.cpp.
- GPU recomendadas: la model card indica que cabe en GPUs de 16 GB o superiores; encajan RTX 4090 (24 GB), RTX 4080 (16 GB), A100 y H100, asi como Apple Silicon Macs.
- GPU de consumo: si, en tarjetas de 16 GB o mas con Q5_K_M, y en tarjetas de 12 GB con IQ4_XS-imat segun el margen disponible para KV cache.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con CUDA, Metal o CPU; el repositorio esta etiquetado como `endpoints_compatible`. No se documentan vLLM, TGI, Ollama ni otros runners en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto: hasta 16K segun la model card; el ejemplo de arranque usa `-c 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-GGUF | 14.66B | hasta 16K | GGUF cuantizado | MIT | Hugging Face, llama.cpp |
| microsoft/phi-4 | 14.66B | no disponible en esta ficha | safetensors (BF16) | MIT | Hugging Face |
| Otras cuantizaciones GGUF de phi-4 | 14.66B | segun configuracion | GGUF | MIT | Hugging Face (no detalladas aqui) |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada; la referencia directa es el modelo base microsoft/phi-4 en BF16, frente al cual esta publicacion reporta las metricas KL y top-1 de la tabla anterior.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar el modelo base, arrastra los sesgos de su entrenamiento original.
- Alucinacion: como todo modelo generativo, puede producir contenido incorrecto; la cuantizacion IQ4_XS reduce el acuerdo top-1 hasta 93.598% en WikiText-2, lo que puede aumentar errores frente a BF16.
- Idioma: la model card declara ingles; los metadatos del Hub anaden coreano, pero no hay evaluacion multilingue publicada.
- Contexto: la ventana maxima documentada es 16K; superarla puede degradar la calidad o provocar fallos en llama.cpp.
- Licencia: MIT, permisiva para uso comercial; el repositorio incluye el fichero `LICENSE`.
- Caveat de produccion: la model card indica que el fichero Q4_K_M fue reemplazado el 2026-12-07; conviene verificar la version descargada.
- Dependencia de version: se recomienda llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones antiguas pueden no soportar el formato o la plantilla.
- No se documentan capacidades de tool calling, vision ni modo de razonamiento explicito; no asumirlas en produccion sin validacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/phi-4-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/phi-4-GGUF/blob/main/BENCHMARKS.md
