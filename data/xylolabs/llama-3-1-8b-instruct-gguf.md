# Xylolabs/Llama-3.1-8B-Instruct-GGUF

## Resumen

Xylolabs/Llama-3.1-8B-Instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.1-8B-Instruct, publicadas por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer decoder-only denso de 8.030.261.312 parametros (~8B) desarrollado por Meta, con una longitud de contexto nativa de 128K tokens (aunque la model card recomienda hasta 64K en configuraciones de 24 GB de VRAM).

El repositorio incluye cuantizaciones K-quant (Q5_K_M, Q4_K_M) e IQ4_XS con matrices de importancia (imatrix), junto con ficheros sidecar `.imatrix` para recalibracion. Su relevancia practica reside en que permite ejecutar un modelo instructivo de 8B con contexto largo en GPU de consumo (24 GB o mas) y en Apple Silicon, con perdidas de calidad medidas frente a BF16 (KL de 0,0067 para Q5_K_M y 0,0138 para Q4_K_M en WikiText-2).

La ficha describe tanto el modelo cuantizado publicado como las caracteristicas heredadas del modelo base de Meta, ya que la model card no documenta cambios en capacidades respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.312 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens en el modelo base; la model card indica hasta 64K en 24 GB+ de VRAM con Q5_K_M |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS-imat (con matrices de importancia) |
| Idiomas soportados | Ingles y coreano (segun metadatos del Hub) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 72,5 GB (incluye todos los ficheros y sidecars) |
| Tamano de ficheros destacados | Q5_K_M: 5,733 GB; Q4_K_M: 4,994 GB; IQ4_XS-imat: 4,448 GB |
| Version minima de llama.cpp | `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior |
| Sidecars | `Llama-3.1-8B-Instruct.imatrix` (10,04 MB), `Llama-3.1-8B-Instruct-Q4_K_M.imatrix` (5,02 MB) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct de Meta, un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE con vocabulario ampliado respecto a Llama 2. La model card de esta publicacion no aporta detalles adicionales sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) mas alla de remitir al informe tecnico de la familia Llama 3 (arXiv:2407.21783) y a la model card original de Meta.

La innovacion tecnica de esta publicacion concreta es el proceso de cuantizacion: Xylolabs genera cuantizaciones K-quant e IQ4_XS calibradas con matrices de importancia (imatrix), y publica metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) tanto en WikiText-2 como en un conjunto held-out. Se incluyen ademas los ficheros `.imatrix` como sidecars para que terceros puedan recalibrar o reproducir el proceso. El sufijo `--jinja` en llama-cli indica que las plantillas de chat se aplican mediante el motor de plantillas Jinja de llama.cpp.

## Capacidades

- Generacion de texto conversacional en modo instruct (chat multi-turno con plantilla Jinja).
- Razonamiento y resolucion de tareas de proposito general heredadas de Llama 3.1 8B Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base; no se detallan en esta model card).
- Soporte de tool calling / function calling: no documentado explicitamente en la model card de esta publicacion; debe verificarse frente a la model card de Meta.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta model card.
- Capacidades multilingues: limitadas segun metadatos a ingles y coreano; el modelo base de Meta soporta oficialmente ocho idiomas, pero esta publicacion solo declara `en` y `ko`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion en CPU, CUDA y Metal mediante llama.cpp, con soporte de contexto extendido (hasta 64K en configuraciones de 24 GB+).

## Casos de uso

- Asistente conversacional local en estacion de trabajo: desplegando `Q5_K_M` con llama-server y `-c 8192` o superior, se obtiene un chatbot instructivo con calidad cercana a BF16 (96,2% de acuerdo top-1 en WikiText-2) sin depender de la nube, adecuado para entornos con requisitos de privacidad.
- Procesamiento de documentos largos en local: con 64K tokens de contexto en una GPU de 24 GB, el modelo puede resumir contratos, informes o transcripciones extensas en una sola pasada, algo inviable en modelos de 7-8B con contexto de 4K-8K.
- Generacion de codigo en IDE o pipelines internos: el modelo base esta ajustado para instrucciones y puede integrarse en flujos de autocompletado o revision de codigo; la cuantizacion Q4_K_M (4,99 GB) permite ejecutarlo en portatiles con GPU de 8-12 GB.
- Prototipado rapido de aplicaciones RAG: al ejecutarse con llama.cpp y plantillas Jinja, se integra facilmente con frameworks de orquestacion (LangChain, LlamaIndex) para responder preguntas sobre corpus internos con contexto de decenas de miles de tokens.
- Evaluacion y benchmarking de cuantizaciones: los ficheros `.imatrix` y las metricas KL/top-1 publicadas permiten a equipos de investigacion comparar estrategias de cuantizacion (K-quant vs IQ4_XS) sobre un modelo de referencia conocido.
- Despliegue en Apple Silicon: la model card indica compatibilidad con Metal, por lo que puede ejecutarse en Macs con memoria unificada de 24 GB o mas para tareas de asistencia y analisis de texto sin GPU dedicada.
- Filtrado y clasificacion de textos en lote: el modelo puede usarse para etiquetado zero-shot o few-shot de documentos en ingles y coreano, aprovechando el throughput de llama.cpp en CPU o GPU de gama media.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q5_K_M | 5,733 GB | 0,006656 | 96,235% | 0,008190 | 95,206% |
| Xylolabs Q4_K_M | 4,994 GB | 0,013757 | 94,721% | 0,017192 | 93,922% |
| Xylolabs IQ4_XS-imat | 4,448 GB | 0,026609 | 92,353% | 0,034046 | 90,961% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a `BENCHMARKS.md` del repositorio para comparativas con otras cuantizaciones rivales, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: Q5_K_M ~5,7 GB de pesos; Q4_K_M ~5,0 GB; IQ4_XS-imat ~4,4 GB. A estos valores hay que sumar la cache KV, que crece con la longitud de contexto (la model card indica que Q5_K_M cabe hasta 64K de contexto en 24 GB+).
- GPU recomendadas: la model card menciona explicitamente GPU de 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, A5000, A100, H100) y Apple Silicon con memoria unificada de 24 GB o mas.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de 8-12 GB con Q4_K_M o IQ4_XS a contextos moderados (4K-8K), y en GPUs de 16 GB con mayor margen de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con soporte de CUDA, Metal y CPU; la model card no menciona otros motores como vLLM, TGI u Ollama, aunque el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card no publica cifras de tokens por segundo.
- Flags de ejemplo: `llama-cli -m Llama-3.1-8B-Instruct-Q5_K_M.gguf --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-GGUF (este) | ~8B denso | 128K nativo; 64K recomendado en 24 GB+ | GGUF cuantizado (Q5_K_M, Q4_K_M, IQ4_XS) | Llama 3.1 Community License | Hugging Face, 13.215 descargas |
| meta-llama/Llama-3.1-8B-Instruct (original) | ~8B denso | 128K | safetensors BF16 | Llama 3.1 Community License | Hugging Face (oficial de Meta) |
| Cuantizaciones GGUF de terceros de Llama 3.1 8B Instruct (por ejemplo, bartowski, lmstudio) | ~8B denso | 128K | GGUF | Llama 3.1 Community License | Hugging Face |
| Llama 3.2 3B Instruct | ~3B denso | 128K | safetensors, GGUF | Llama 3.2 Community License | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento entre estas alternativas en la informacion proporcionada. La ventaja diferencial de esta publicacion frente a otras cuantizaciones GGUF es la publicacion de metricas KL y top-1 frente a BF16, junto con los ficheros `.imatrix` para recalibracion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta model card; el modelo base Llama 3.1 8B Instruct presenta sesgos heredados de sus datos de entrenamiento (no cuantificados aqui).
- Riesgo de alucinacion: presente como en cualquier LLM de 8B; la cuantizacion introduce ademas una perdida adicional medible (KL de 0,0067 a 0,0266 segun cuantizacion).
- Limitaciones de contexto: aunque el modelo base soporta 128K, la model card recomienda hasta 64K en configuraciones de 24 GB+; el rendimiento en contextos muy largos no esta medido en esta publicacion.
- Limitaciones de idioma: los metadatos declaran solo ingles y coreano, aunque el modelo base de Meta soporta ocho idiomas; el rendimiento en castellano no esta verificado en esta publicacion.
- Restricciones de licencia: Llama 3.1 Community License con Acceptable Use Policy; el uso comercial esta permitido con condiciones (atribucion, politicas de uso aceptable, umbral de usuarios activos mensuales para licencias adicionales), que deben revisarse antes de produccion.
- Caveat de version: se requiere llama.cpp `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior; versiones anteriores pueden no cargar correctamente las plantillas Jinja o los ficheros IQ4_XS.
- Caveat de cuantizacion: IQ4_XS-imat reduce el tamano a 4,4 GB pero con un acuerdo top-1 de 92,4% en WikiText-2 y 91,0% en held-out, sensiblemente inferior a Q5_K_M (96,2% y 95,2%); para tareas sensibles a la precision se recomienda Q5_K_M o Q4_K_M.
- La model card no documenta soporte de tool calling ni capacidades de agente; no deben asumirse sin verificar frente a la documentacion de Meta.
- El repositorio ocupa 72,5 GB por incluir multiples cuantizaciones y sidecars; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Informe tecnico de Llama 3: https://arxiv.org/abs/2407.21783
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: `BENCHMARKS.md` (en el propio repo de Hugging Face)
- Licencia: `LICENSE` en el repositorio; politica de uso aceptable: `USE_POLICY.md` en el repositorio
