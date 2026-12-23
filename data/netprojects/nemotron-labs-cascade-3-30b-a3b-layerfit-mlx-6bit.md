# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, preparada por netprojects para ejecutarse en Macs con Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un transformer de mezcla de expertos (MoE) de 30.000 millones de parametros totales, de los que aproximadamente 3.000 millones permanecen activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de 1 millon de tokens.

La particularidad de esta ficha es la receta de cuantizacion LayerFit v3, una tecnica propietaria de NetProjects que ajusta el rango de redondeo de cada grupo de pesos segun su importancia en texto de calibracion. En Cascade 3, cada una de las 23 capas de expertos contiene 128 expertos, y LayerFit redondea cada experto con el texto que realmente se enruta hacia el, seleccionando el redondeo mas cercano al original en texto reservado. El resultado es un peso de 26,2 GB que cabe en un Mac de 48 GB y reduce la divergencia KL respecto a la cuantizacion ingenua de 6 bits de 0,009 a 0,006 en respuestas propias del modelo y de 0,025 a 0,019 en documentos.

El modelo es relevante porque permite ejecutar localmente en hardware de consumo Apple un MoE de 30B con soporte de tool calling y contexto de 1M tokens, algo que en GPU de consumo equivalente exigiria cuantizaciones mas agresivas. La arquitectura combina capas Mamba con capas de expertos, un hibrido poco comun que reduce el coste de atencion en secuencias largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con capas Mamba y atencion, tipo `nemotron_h` |
| Parametros totales | 30B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B por token (MoE, 128 expertos en 23 capas de expertos) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 6-bit LayerFit v3 (expertos 6-bit; atencion, Mamba, expertos compartidos, embeddings y capa de salida 8-bit; routers y normas en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 26,2 GB |
| Libreria | mlx, mlx-lm |
| Hardware objetivo | Apple Silicon (Mac) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

Cascade 3 es un modelo de mezcla de expertos con 30.000 millones de parametros totales y unos 3.000 millones activos por token. La arquitectura, etiquetada como `nemotron_h`, combina capas Mamba (modelos de espacio de estados) con capas de atencion y 23 capas de expertos, cada una con 128 expertos. Esta mezcla reduce el coste computacional de la atencion en contextos muy largos, lo que permite sostener la ventana de 1 millon de tokens. El modelo base fue desarrollado por NVIDIA y esta orientado a programacion agentica, uso de herramientas y razonamiento.

La version aqui descrita no es el modelo original, sino una cuantizacion de 6 bits realizada con la receta LayerFit v3 de NetProjects. LayerFit busca el rango de redondeo optimo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de calibracion. En Cascade 3, al haber 128 expertos por capa, cada experto se redondea con el texto que efectivamente se enruta hacia el, y se conserva el redondeo con menor error en texto reservado. El conjunto de calibracion mezcla respuestas del propio modelo, texto general, codigo y varios idiomas, incluido el conjunto de calibracion de oMLX (Apache-2.0). Los expertos se cuantizan a 6 bits, mientras que atencion, Mamba, expertos compartidos, embeddings y capa de salida se mantienen en 8 bits; routers y normas permanecen en BF16. La receta completa esta en `layerfit-recipe.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), segun las etiquetas del modelo.
- Programacion agentica y generacion de codigo.
- Soporte de tool calling y function calling, confirmado como funcional en esta build.
- Uso en agentes con contexto muy largo (hasta 1M tokens).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agente de programacion local en Mac: el modelo puede ejecutar tareas de edicion de codigo y tool calling dentro de un flujo agentico en un Mac de 48 GB, gracias a sus ~3B parametros activos y a la ventana de 1M tokens para mantener el estado de repositorios grandes.
- Asistente de terminal con acceso a herramientas: con tool calling funcional y ejecucion via `mlx-lm`, se puede integrar en scripts de shell o IDEs para consultar archivos, ejecutar comandos y razonar sobre resultados.
- Analisis de documentos extensos: la ventana de 1M tokens permite cargar libros, informes o expedientes completos y hacer preguntas sobre ellos sin troceado, con la ventaja de privacidad de ejecucion local.
- Prototipado de agentes multi-paso en investigacion: util para experimentar con planificacion y razonamiento multi-paso en Apple Silicon sin depender de APIs externas.
- Chat de atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion muy extensos o bases de conocimiento inyectadas en el prompt.
- Evaluacion de cuantizaciones: esta build sirve como referencia para medir el impacto de LayerFit v3 frente a cuantizaciones ingenuas de 6 bits, con metricas de KL y coincidencia de siguiente token ya publicadas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en Mac, evita el envio de datos a servicios en la nube, adecuado para codigo propietario o datos sensibles.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion respecto al modelo original, no benchmarks estandar de capacidad. La unica prueba de capacidad publicada es GSM8K con 50 preguntas.

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit (esta build) | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| Plain 6-bit, mismo tamano | 26,2 GB | 97,0% | 93,7% | 0,009 | 0,025 | 48/50 | 28,2 GB |
| oQ6e (dsif2012) | 26,2 GB | 97,8% | 94,8% | 0,006 | 0,019 | no disponible | no disponible |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| Plain 4-bit, mismo tamano | 18,9 GB | 95,6% | 90,8% | 0,020 | 0,054 | 48/50 | 20,8 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 26,2 GB de pesos; memoria pico medida de 28,2 GB en las pruebas del autor.
- Hardware objetivo: Apple Silicon. El autor recomienda esta build de 6 bits para Macs de 48 GB.
- Macs de 64 GB o mas: build de 8 bits (33,6 GB).
- Macs de 32 GB: build de 4 bits (18,9 GB).
- Macs de 24 GB: builds de 3 bits (15,2 GB) o 2,5 bits (13,4 GB).
- Macs de 18 GB: builds de 2,5 bits TCQ (11,4 GB, requiere `--trust-remote-code`) o 2 bits (11,5 GB).
- Macs de 16 GB con prompts cortos: build TCQ de 1,75 bits (9,1 GB, requiere `--trust-remote-code`).
- Despliegue: libreria `mlx-lm` en la version estandar; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build concreta. Existe una version GGUF para llama.cpp enlazada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento (KL respuestas propias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LayerFit 6-bit (esta build) | 30B MoE (~3B activos) | 1M | 6-bit MLX | 0,006 | openmdw-1.1 | Hugging Face (netprojects) |
| Plain 6-bit, mismo tamano | 30B MoE (~3B activos) | 1M | 6-bit MLX | 0,009 | openmdw-1.1 | no disponible como repo publico |
| oQ6e (dsif2012) | 30B MoE (~3B activos) | 1M | 6-bit MLX | 0,006 | openmdw-1.1 | Hugging Face (dsif2012) |
| LayerFit 8-bit | 30B MoE (~3B activos) | 1M | 8-bit MLX | 0,0058 | openmdw-1.1 | Hugging Face (netprojects) |
| LayerFit 4-bit | 30B MoE (~3B activos) | 1M | 4-bit MLX | 0,012 | openmdw-1.1 | Hugging Face (netprojects) |

Las alternativas comparadas son otras cuantizaciones del mismo modelo base, no modelos distintos. No se dispone de datos de modelos de otra familia con arquitectura y contexto comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base esta orientado a razonamiento y tool calling, pero no se publican tasas de alucinacion.
- Limitacion de idiomas: la model card no lista idiomas soportados; el conjunto de calibracion incluye varios idiomas, pero no se garantiza cobertura.
- Licencia: openmdw-1.1 (etiquetada como `other` en Hugging Face). Es necesario revisar los terminos de OpenMDW 1.1 antes de uso comercial; no se detallan restricciones concretas en la informacion disponible.
- La cuantizacion de 6 bits introduce una divergencia KL de 0,006 en respuestas propias y 0,019 en documentos respecto al modelo original; en GSM8K (50 preguntas) obtiene 47/50 frente a 48/50 de la cuantizacion ingenua de 6 bits, por lo que no hay mejora en esa prueba concreta.
- El modelo requiere `mlx-lm` y hardware Apple Silicon; no es portable a GPU NVIDIA/AMD sin conversion.
- Las builds TCQ (2,5 bits y 1,75 bits) requieren `--trust-remote-code`.
- El recuento de parametros de Hugging Face no esta verificado; los datos de tamano y VRAM proceden del autor de la cuantizacion.
- La arquitectura `nemotron_h` con capas Mamba y `custom_code` puede requerir versiones recientes de `mlx-lm` para cargar correctamente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- LayerFit 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- LayerFit 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- LayerFit TCQ 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- LayerFit TCQ 1,75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Build publica oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build publica oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build publica oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build publica oQ3.5e: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
