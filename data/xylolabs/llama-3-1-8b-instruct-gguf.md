# Xylolabs/Llama-3.1-8B-Instruct-GGUF

## Resumen
Llama-3.1-8B-Instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. El modelo subyacente es un transformer denso de 8.030.261.312 parametros entrenado por Meta para instrucciones, razonamiento, codigo y conversacion multilingue, con una ventana de contexto nativa de 128.000 tokens.

El principal valor de esta publicacion es practico: ofrece 18 variantes cuantizadas (desde Q8_0 de 8,537 GB hasta IQ1_S de 2,020 GB) verificadas frente al BF16 original mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out, de modo que el usuario puede elegir el compromiso entre calidad y peso. Esta disenada para ejecutarse con llama.cpp en CUDA, Metal o CPU, lo que permite desplegar un modelo de 8B en equipos de consumo.

Su relevancia actual radica en que Xylolabs ha aplicado tecnicas de cuantizacion mas alla de la simple re-armonizacion (block OBS/GPTQ en el Q5_K_M reconstruido el 6 de diciembre de 2026), con lo que los formatos intermedios (Q5_K_M, Q4_K_M) conservan entre un 95% y un 96% de acuerdo top-1 con BF16. El repositorio acumula 27.608 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, decoder-only (familia Llama 3.1, con GQA segun el informe tecnico de Llama 3) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; la orden de arranque de la model card usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Declarados en el Hub: ingles (en) y coreano (ko). El modelo base de Meta es multilingue, pero la ficha no detalla la lista completa |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy en `USE_POLICY.md`) |
| Formato de pesos | GGUF (tamano del repo: 72,5 GB, que contiene todas las variantes) |

## Arquitectura y entrenamiento
El modelo base es Llama 3.1 8B Instruct, un transformer denso decoder-only de Meta. La model card de esta cuantizacion no detalla la composicion del dataset ni el proceso de alineacion (SFT, RLHF/DPO); simplemente remite al informe tecnico de la familia Llama 3 en arXiv:2407.21783 y a la model card original de Meta.

La innovacion atribuible a esta publicacion es la metodologia de cuantizacion. Ademas de los formatos K-quant estandar e IQ con tablas de importancia (imatrix, visible en la etiqueta y en la variante IQ4_XS-imat), el autor indica que el Q5_K_M fue reconstruido el 6 de diciembre de 2026 con "block OBS/GPTQ", una tecnica de optimizacion por bloques orientada a compensar el error de redondeo. La card publica curvas de precision y un archivo `BENCHMARKS.md` con los rivales comparados.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles y coreano.
- Razonamiento y resolucion de problemas de codigo y matematicas, heredados del modelo Instruct de Meta.
- Tool calling y function calling mediante la plantilla de chat Jinja (la orden de arranque usa `--jinja`).
- Uso como modelo de agente: la card incluye una seccion "Quickstart with agents" pensada para que un agente de programacion ejecute directamente el modelo.
- Capacidades multilingues del modelo base de Meta (la lista declarada en el Hub se limita a en y ko).
- Inferencia local en CPU, GPU (CUDA) y Apple Silicon (Metal) via llama.cpp.
- Compatible con endpoints, segun la etiqueta `endpoints_compatible`.

## Casos de uso
- Asistente de programacion en local: con Q5_K_M o Q4_K_M (~5 GB) se puede integrar en un IDE o en un agente de CLI que ejecute comandos sobre un portatil o una estacion de trabajo sin GPU dedicada, usando `llama-server` como backend compatible con API de chat.
- Atencion al cliente en produccion: el modelo base soporta hasta 128.000 tokens de contexto (la orden de arranque usa 8.192), adecuado para conversaciones multi-turno con historial extenso o documentos adjuntos; la cuantizacion Q5_K_M conserva ~95-96% de acuerdo top-1 con BF16.
- Chatbot multilingue ingles-coreano: la ficha declara explicitamente en y ko, lo que permite desplegar un asistente bilingue en un servidor de CPU o GPU pequena sin depender de servicios en la nube.
- Generacion de codigo con tool calling en pipelines internos: el soporte de plantilla Jinja y de function calling permite conectarlo a herramientas (`llama-server` expone API OpenAI-compatible) para tareas de formateo, extraccion de datos o consultas a bases de datos.
- Prototipado e investigacion con hardware restringido: las variantes IQ2_M (2,95 GB) o Q3_K_M (4,01 GB) permiten correr un 8B en tarjetas de 4-6 GB o incluso en CPU; el autor recomienda IQ2_M sobre Q2_K por ser mas pequeno y fiel al original.
- Despliegue embebido o en edge: la variante IQ1_S (2,02 GB) o IQ2_XXS (2,40 GB) ocupa poca RAM/vRAM, aunque con perdida notable de fidelidad (26,5% y 55,4% de acuerdo top-1), util solo en tareas de filtrado o generacion muy acotada.
- Evaluacion comparativa de cuantizaciones: las tablas KL y top-1 de la card permiten a investigadores elegir el cuant optimo para una restriccion de memoria dada sin revalidar cada formato.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad respecto a BF16, que reproducimos:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,537 GB | 0,000677 | 98,647% | 0,000880 | 98,549% |
| Q6_K | 6,594 GB | 0,003118 | 97,245% | 0,003774 | 96,922% |
| Q5_K_M | 5,733 GB | 0,006656 | 96,235% | 0,008190 | 95,206% |
| Q4_K_M | 4,994 GB | 0,013757 | 94,721% | 0,017192 | 93,922% |
| Q4_K_S | 4,685 GB | 0,023826 | 92,892% | 0,030007 | 91,549% |
| IQ4_NL | 4,677 GB | 0,025548 | 92,676% | 0,033011 | 91,245% |
| IQ4_XS-imat | 4,448 GB | 0,026609 | 92,353% | 0,034046 | 90,961% |
| Q3_K_M | 4,012 GB | 0,064559 | 88,387% | 0,086122 | 86,078% |
| IQ3_M | 3,785 GB | 0,080567 | 87,485% | 0,109095 | 84,108% |
| IQ3_S | 3,682 GB | 0,085581 | 87,010% | 0,121445 | 83,010% |
| IQ3_XXS | 3,275 GB | 0,147650 | 82,985% | 0,204729 | 78,824% |
| Q2_K | 3,178 GB | 0,292226 | 75,794% | 0,425605 | 70,941% |
| IQ2_M | 2,948 GB | 0,264734 | 77,373% | 0,375642 | 71,696% |
| IQ2_S | 2,758 GB | 0,351512 | 73,343% | 0,530607 | 67,461% |
| IQ2_XS | 2,606 GB | 0,455993 | 70,495% | 0,725378 | 62,402% |
| IQ2_XXS | 2,399 GB | 0,678817 | 63,676% | 1,071558 | 55,431% |
| IQ1_M | 2,162 GB | 1,218936 | 54,108% | 1,929748 | 40,206% |
| IQ1_S | 2,020 GB | 2,050134 | 42,667% | 3,021455 | 26,529% |

## Requisitos de hardware
- VRAM aproximada: igual al tamano del archivo mas el KV cache. Para Q8_0 (~8,5 GB) se necesitan ~10 GB en contexto 8K; Q5_K_M (~5,7 GB) cabe en GPU de 8 GB; Q4_K_M (~5,0 GB) en GPU de 6-8 GB; las variantes IQ2/IQ3 (~2-3 GB) caben en GPU de 4 GB.
- El KV cache crece linealmente con el contexto: con 128.000 tokens las necesidades de memoria aumentan drasticamente respecto a los 8.192 tokens usados por defecto en la orden de la card.
- GPUs recomendadas: cualquier NVIDIA Ampere/Ada/Hopper con suficiente VRAM (RTX 3060 12 GB, RTX 4090 24 GB, A10, L4, A100, H100). El modelo es lo bastante pequeno como para no requerir GPUs de datacenter.
- Cabe en GPU de consumo: si, en tarjetas de 6-12 GB segun cuantizacion (Q4_K_M en 6-8 GB; Q5_K_M o Q6_K en 8-12 GB).
- Apple Silicon: soportado via Metal (`-ngl 99` en la orden de la card).
- CPU pura: soportada (llama.cpp), con rendimiento dependiente del ancho de banda de memoria.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por formato GGUF tambien Ollama, LM Studio u otros runtimes basados en llama.cpp. El autor exige llama.cpp `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia |
|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-GGUF | 8,03B | 128K (base) | 18 variantes, con KL y top-1 publicadas | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B-Instruct (original) | 8,03B | 128K | Solo safetensors; sin GGUF | Llama 3.1 Community |
| Quantizaciones comunitarias de Llama 3.1 8B (p. ej. bartowski, TheBloke) | 8,03B | 128K | GGUF con Q4/Q5/Q6/IQ | Llama 3.1 Community |

La ventaja de esta publicacion frente a otras cuantizaciones comunitarias es la documentacion exhaustiva de fidelidad (KL y top-1 en dos conjuntos) y la reconstruccion del Q5_K_M con block OBS/GPTQ. No se dispone de datos comparativos de rendimiento aguas abajo (MMLU, HumanEval) entre estas variantes.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se documenta en la ficha; el comportamiento tipico de un 8B Instruct es alucinar en tareas factuales o con contexto muy largo, y las variantes IQ1/IQ2 amplifican los errores.
- Cuantizaciones extremas: IQ1_S pierde mas del 70% de acuerdo top-1 con BF16 (26,5%) y KL de 3,02; no son adecuadas para produccion ni para tareas que dependan de precision.
- Idiomas: la lista declarada en el Hub se limita a en y ko; no hay validacion publicada para castellano ni para otros idiomas del modelo base, por lo que el soporte multilingue debe verificarse empíricamente.
- Licencia: Llama 3.1 Community License, no Apache/MIT; su uso comercial esta sujeto a la Acceptable Use Policy y a la clausula de atribucion "Built with Llama".
- Contexto: aunque el modelo base admite 128K tokens, la orden de arranque de la card usa `-c 8192`; el uso de contextos muy largos implica KV cache grande y riesgo de degradacion.
- Version de llama.cpp: el autor exige una version concreta o posterior (`cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones anteriores pueden fallar con cuantizaciones IQ.
- Tool calling: depende de que el cliente respete la plantilla Jinja (`--jinja`); sin ella el comportamiento de function calling no esta garantizado.
- Sin likes ni validacion comunitaria: el repositorio tiene 0 likes en el momento de la ficha; la calidad de las cuantizaciones solo esta respaldada por las metricas del propio autor.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Informe tecnico de la familia Llama 3: https://arxiv.org/abs/2407.21783
- Run guide de Xylolabs: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets/tecnicas de cuantizacion de Xylolabs (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
