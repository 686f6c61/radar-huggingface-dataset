# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por NVIDIA, del cual Xylolabs publica una cuantizacion GGUF Q4_K_M para su uso con llama.cpp. El modelo base cuenta con 31.577.940.288 parametros totales (aproximadamente 31,6 mil millones) y, segun la nomenclatura "A3B", activa alrededor de 3 mil millones de parametros por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia.

La arquitectura combina capas transformer con componentes Mamba2, segun las etiquetas de la model card, lo que lo situa en la categoria de modelos hibridos orientados a eficiencia en contextos largos. El modelo esta entrenado principalmente para generacion de texto en ingles y coreano, y su licencia es la NVIDIA Nemotron Open Model License, que impone condiciones especificas para uso comercial.

Esta ficha se centra en la version GGUF Q4_K_M publicada por Xylolabs, que ocupa 22.422 GB y esta pensada para ejecutarse en GPUs de consumo como la RTX 4090 (24 GB) o la RTX 5090 (32 GB), con soporte de contexto de hasta 32K tokens segun la tabla de hardware del autor. Es relevante ahora porque permite desplegar un modelo MoE de 30B en hardware asequible sin renunciar a una calidad de cuantizacion verificada mediante metricas de divergencia KL frente a los pesos BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Mamba2 (MoE) |
| Parametros totales | 31.577.940.288 (aprox. 31,6B) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor); 8192 en el ejemplo de llama-cli |
| Tipos de cuantizacion | Q4_K_M (unico archivo de pesos publicado en este repo); se comparan otras cuantizaciones de terceros en la tabla de precision |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | NVIDIA Nemotron Open Model License (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp), con tokenizer y chat template originales |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con componentes Mamba2, segun las etiquetas de la model card, lo que sugiere una arquitectura hibrida que combina atencion transformer con capas de espacio de estados (SSM) para mejorar la eficiencia en secuencias largas. La nomenclatura "A3B" indica que se activan aproximadamente 3 mil millones de parametros por token sobre un total de 31,6 mil millones, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del repo cuantizado no incluye esta informacion; se referencia el modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 y dos papers (arXiv:2512.20848 y arXiv:2512.20856) que probablemente contienen los detalles tecnicos, pero su contenido no esta disponible en esta ficha. La cuantizacion Q4_K_M se ha generado con una imatrix (imatrix.gguf, 55.326 MB) y se ha validado con metricas de divergencia KL y top-1 frente a los pesos BF16 en WikiText-2.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento multi-turno gracias al soporte de chat template original y contexto de hasta 32K tokens.
- Inferencia eficiente mediante arquitectura MoE con aproximadamente 3B parametros activos.
- Compatibilidad con llama.cpp mediante el flag `--jinja` para aplicar el chat template.
- Soporte de offload de expertos a CPU con `--n-cpu-moe` para ajustar el modelo en GPUs de 24 GB.
- Capacidad de ejecucion en hardware de consumo (RTX 4090, RTX 5090) y en sistemas Apple Silicon con memoria unificada.
- No se dispone de informacion sobre soporte de tool calling, function calling, vision, audio ni modo thinking en la documentacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede mantener conversaciones multi-turno con contexto de hasta 32K tokens, adecuado para despliegues en estaciones de trabajo con una RTX 4090 o RTX 5090 sin depender de la nube.
- Generacion de texto en aplicaciones de escritorio: al ejecutarse con llama.cpp y un unico archivo GGUF de 22,4 GB, se integra facilmente en herramientas de escritorio que requieran inferencia local sin conexion.
- Prototipado de agentes conversacionales: la ventana de contexto de 32K permite incluir historiales largos y documentos de referencia en el prompt, util para pruebas de concepto de asistentes especializados.
- Procesamiento de documentos en coreano e ingles: el soporte bilingue permite resumir o extraer informacion de textos en ambos idiomas en un mismo pipeline.
- Despliegue en servidores con una sola GPU H100 o H200: la cuantizacion Q4_K_M de 22,4 GB deja margen de VRAM para el contexto y permite servir peticiones concurrentes con llama-server.
- Evaluacion comparativa de cuantizaciones: la tabla de precision incluida (KL y top-1 frente a BF16) permite elegir el nivel de cuantizacion adecuado segun el compromiso entre tamano y calidad para un caso concreto.
- Experimentacion en Apple Silicon: con memoria unificada de 128 GB o superior (Mac Studio M5 Max/Ultra), el modelo se ejecuta integramente en GPU sin necesidad de hardware NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente metricas de fidelidad de cuantizacion frente a los pesos BF16 en WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q4_K_M (Xylolabs) | 22.422 GB | 0.009271 | 95.534% | 0.011444 | 95.363% |
| Q8_0 (ggml-org) | 33.586 GB | 0.004560 | 97.010% | 0.006003 | 96.647% |
| Q6_K (llama.cpp) | 33.508 GB | 0.006065 | 96.544% | 0.008143 | 96.098% |
| Q5_K_M (bartowski) | 26.151 GB | 0.010633 | 95.402% | 0.013928 | 95.078% |
| Q4_K_M (bartowski) | 24.656 GB | 0.016228 | 93.877% | 0.021382 | 93.588% |
| Q3_K_M (llama.cpp) | 19.849 GB | 0.090981 | 86.779% | 0.091236 | 86.706% |

La cuantizacion Q4_K_M de Xylolabs muestra una divergencia KL de 0.009271 y un acuerdo top-1 del 95.534% frente a BF16, comparable a otras cuantizaciones Q4_K_M de terceros y claramente superior a cuantizaciones de 2 y 3 bits en fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,4 GB para los pesos Q4_K_M, mas memoria adicional para el contexto KV (variable segun longitud y configuracion).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) con offload parcial; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) mediante offload de expertos a CPU con `--n-cpu-moe 52`, y en RTX 5090 (32 GB) de forma mas holgada.
- Opciones de despliegue: llama.cpp (version cd959ba o posterior), llama-cli y llama-server. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Sistemas Apple Silicon: Mac Studio M5 Max (128 GB unificada), M5 Ultra (256 GB y 512 GB unificada) y DGX Spark (128 GB unificada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card unicamente compara la cuantizacion Q4_K_M de Xylolabs con otras cuantizaciones del mismo modelo base (bartowski, ggml-org, llama.cpp), no con otros modelos. Por tanto, la comparativa con alternativas de la misma categoria se indica como no disponible.

## Limitaciones y advertencias

- Idiomas limitados: el modelo solo declara soporte para ingles y coreano; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia restrictiva: la NVIDIA Nemotron Open Model License impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE y el NOTICE antes de desplegar en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion en la informacion disponible.
- Contexto limitado a 32K tokens segun la tabla de hardware; el ejemplo de llama-cli usa 8192, por lo que configuraciones superiores requieren ajuste manual.
- Cuantizacion Q4_K_M: aunque la fidelidad frente a BF16 es alta (KL 0.009271, top-1 95.534%), existe una perdida medible de calidad respecto al modelo original en BF16.
- Offload de expertos a CPU: en GPUs de 24 GB es necesario recurrir a `--n-cpu-moe`, lo que reduce el throughput frente a una ejecucion completamente en GPU.
- No se dispone de informacion sobre sesgos conocidos, soporte de tool calling ni capacidades multimodales.
- El repositorio tiene 0 likes y 700 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF/blob/main/LICENSE
- llama.cpp (version cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Paper 1: https://arxiv.org/abs/2512.20848
- Paper 2: https://arxiv.org/abs/2512.20856
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
