# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

Gemma 4 26B A4B IT GGUF es la version cuantizada en formato GGUF de `google/gemma-4-26B-A4B-it`, el modelo multimodal de Google DeepMind de la familia Gemma 4 publicado bajo licencia Apache 2.0. La cuantizacion la ha realizado el usuario Xylolabs (repositorio `Xylolabs/gemma-4-26B-A4B-it-GGUF`) y ofrece 18 variantes GGUF con tamanos que van de 8,29 GB a 26,86 GB, junto con proyectores para entrada de imagen, orientadas a su uso con `llama.cpp` y `llama-server`.

Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 25.233.142.046 parametros totales segun los metadatos del Hub (~26B) y, por el sufijo A4B del nombre, del orden de 4B de parametros activos por token. Es un modelo instruction-tuned de tipo conversacional que acepta texto e imagen como entrada y genera texto, con soporte de razonamiento configurable (modos de "thinking"), function calling nativo y una ventana de contexto de hasta 256K tokens en los modelos medios de la familia.

La relevancia practica reside en que permite ejecutar un MoE multimodal de ~26B en hardware de consumo mediante cuantizaciones de 4 bits (por ejemplo `Q4_K_M` de 17,725 GB) con una fidelidad medida frente al BF16 del 95,6% de acuerdo en top-1, segun la tabla publicada por el cuantizador. El repositorio acumula 38.620 descargas y fue actualizado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, familia Gemma 4 (Transformer; detalles concretos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (inferido de la nomenclatura A4B del modelo base; no confirmado en los metadatos) |
| Longitud de contexto | Hasta 256K tokens en los modelos medios de Gemma 4; la guia de ejecucion recomienda `-c 32768` |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_NL, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0 (18 ficheros) |
| Idiomas soportados | Etiquetas del repo: en y ko; la familia Gemma 4 declara soporte multilingue en mas de 140 idiomas, no verificado especificamente para esta cuantizacion |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con proyectores multimodales para imagen |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un modelo de Google DeepMind de la serie Gemma 4 presentada con arquitecturas densas y MoE. Esta variante 26B A4B es la version MoE: ~26B de parametros totales con un subconjunto de expertos activado por token (~4B, segun la convencion del nombre), lo que reduce el coste computacional por token frente a un denso del mismo tamano. La familia incorpora razonamiento con modos de "thinking" configurables, soporte nativo del rol `system`, resolucion variable de imagenes, video y audio en los modelos E2B, E4B y 12B, y capacidades mejoradas de generacion de codigo y uso de herramientas.

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion proporcionada; la model card enlaza al informe tecnico `arxiv:2607.02770` como fuente. Respecto a la cuantizacion, Xylolabs emplea cuantizacion con matrices de importancia (`imatrix`) y publica curvas de divergencia KL y de acuerdo top-1 frente al BF16 evaluadas sobre cuatro conversaciones en ingles y cuatro en coreano. Para imagen, el repo incluye los proyectores necesarios para `llama-mtmd-cli`.

## Capacidades

- Generacion de texto conversacional en ingles y coreano (idiomas etiquetados en el repo).
- Razonamiento con modo de "thinking" configurable, heredado del modelo base.
- Entrada multimodal de imagen (pipeline `image-text-to-text`) con soporte de aspecto y resolucion variables; la familia Gemma 4 anade video y audio en los modelos E2B, E4B y 12B, no en esta variante.
- Function calling nativo y soporte de agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Codigo y matematicas: la familia declara mejoras en benchmarks de programacion, sin cifras especificas para esta variante en la informacion disponible.
- Despliegue como servidor compatible con API de chat mediante `llama-server` con plantilla Jinja (`--jinja`).

## Casos de uso

- Asistente local multimodal: con un `Q4_K_M` de 17,7 GB se puede ejecutar en una GPU de consumo de 24 GB y atender conversaciones con imagenes (capturas, diagramas, documentos) usando los proyectores incluidos.
- Atencion al cliente automatizada: la ventana de hasta 256K tokens del modelo base permite mantener hilos multi-turno muy largos con historial y documentos adjuntos en el contexto.
- Agente de codigo en local: el function calling nativo y el soporte de la plantilla Jinja en `llama-server` permiten conectarlo a herramientas de edicion y a flujos de CI/CD sin depender de una API externa.
- Procesamiento de documentos y OCR asistido: la entrada de imagen con aspecto variable sirve para extraer texto estructurado de escaneos, formularios o graficos y devolver JSON.
- Despliegue en portatiles y equipos con poca VRAM: las cuantizaciones `IQ2_M` (10,0 GB) o `IQ3_S` (11,3 GB) permiten ejecutar el MoE en GPUs de 12-16 GB o con descarga parcial a CPU mediante `-ngl`.
- Prototipado e investigacion reproducible: las curvas KL y top-1 publicadas permiten elegir la cuantizacion que cumple un presupuesto de calidad y memoria concreto, comparando frente al BF16.
- Servicio de inferencia en ingles y coreano: el cuantizador evalua la fidelidad de la cuantizacion sobre conversaciones en ambos idiomas, lo que respalda su uso en aplicaciones bilingues en/en-ko.

## Benchmarks y rendimiento

La informacion proporcionada no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si se publica una tabla de fidelidad de la cuantizacion frente al BF16 del modelo base:

| Cuantizacion | Tamano (GB) | KL medio vs BF16 | Acuerdo top-1 |
|---|---:|---:|---:|
| IQ1_S | 8,290 | 2,0432 | 46,5% |
| IQ1_M | 8,669 | 1,3802 | 56,8% |
| IQ2_XXS | 9,299 | 1,0193 | 63,1% |
| IQ2_XS | 9,816 | 0,6463 | 72,1% |
| IQ2_S | 9,873 | 0,4617 | 77,2% |
| IQ2_M | 10,013 | 0,2793 | 83,3% |
| IQ3_S | 11,288 | 0,1427 | 87,3% |
| IQ3_XXS | 11,326 | 0,2907 | 82,2% |
| Q2_K | 11,872 | 0,1698 | 86,8% |
| IQ3_M | 12,392 | 0,1388 | 88,7% |
| IQ4_NL | 13,611 | 0,0595 | 92,3% |
| Q3_K_M | 14,386 | 0,0615 | 92,5% |
| IQ4_XS | 14,965 | 0,0301 | 94,2% |
| Q4_K_S | 16,440 | 0,0216 | 95,4% |
| Q4_K_M | 17,725 | 0,0206 | 95,6% |
| Q5_K_M | 19,882 | 0,0128 | 96,7% |
| Q6_K | 23,172 | 0,0082 | 97,1% |
| Q8_0 | 26,860 | 0,0078 | 97,0% |

La evaluacion se realizo sobre cuatro conversaciones en ingles y cuatro en coreano. El autor recomienda `IQ3_S` (11,29 GB) frente a `IQ3_XXS` o `Q2_K` por ser mas pequeno y con menor divergencia. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8,3 GB con `IQ1_S`, 15-16 GB con `IQ4_XS` (14,965 GB), 18-19 GB con `Q4_K_M` (17,725 GB) y ~28-30 GB con `Q8_0` (26,86 GB), anadiendo margen para la cache KV segun el contexto configurado.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para `Q4_K_M` con contexto de 32K; A100/H100 para cuantizaciones altas y contextos largos; GPUs de 12-16 GB para `IQ2_M`, `IQ3_S` o `IQ4_NL`.
- Cabe en GPU de consumo: si, siempre que se elija una cuantizacion acorde al tamano de memoria; como diseno MoE, puede usar descarga parcial de capas a CPU (`-ngl`).
- Opciones de despliegue: `llama.cpp` (compilacion `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior), `llama-server` con `--jinja` para chat, `llama-mtmd-cli` para entrada multimodal. No se proporcionan instrucciones para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B IT GGUF (esta ficha) | ~26B totales, ~4B activos | Hasta 256K (base) | Imagen (texto+imagen); video y audio en variantes E2B, E4B y 12B | Apache-2.0 | GGUF en Hugging Face, compatible con llama.cpp |
| Gemma 4 12B (familia) | 12B | 128K en modelos pequenos | Texto, imagen, video y audio | Apache-2.0 | Pesos abiertos de Google DeepMind |
| Gemma 4 31B (familia) | 31B denso | Hasta 256K | Texto, imagen y video | Apache-2.0 | Pesos abiertos de Google DeepMind |
| Gemma 4 E4B / E2B (familia) | Variantes pequenas | 128K | Texto, imagen, video y audio | Apache-2.0 | Orientados a dispositivo |

La comparativa se limita a los miembros de la propia familia Gemma 4 descritos en la model card; no se dispone de datos de modelos competidores de caracteristicas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion de la model card de la cuantizacion cubre solo 18 GGUF y metricas de fidelidad frente al BF16; no consta que se hayan evaluado tareas especificas como codigo o matematicas tras la cuantizacion.
- Las cuantizaciones por debajo de 3 bits (`IQ1_S` a `IQ2_M`) degradan severamente el acuerdo top-1 (48,9% en el peor caso), por lo que no son recomendables para uso en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se ha cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: la tarjeta etiqueta solo ingles y coreano, aunque la familia base declara mas de 140 idiomas; la calidad en otros idiomas no esta verificada.
- Licencia Apache-2.0, que permite uso comercial con atribucion; debe revisarse el aviso `NOTICE` incluido en el repositorio.
- El repo tiene un tamano total de 252,0 GB por los 18 ficheros; descargar solo la cuantizacion necesaria.
- Requiere una version reciente de `llama.cpp` (commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior) y el uso de `--jinja` para la plantilla de chat.
- El modelo base es un MoE: el rendimiento real depende de la implementacion que active los expertos; la cuantizacion de las tablas de enrutamiento no se detalla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-gguf/
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Fichero de benchmarks complementario: ./BENCHMARKS.md (dentro del repositorio)
