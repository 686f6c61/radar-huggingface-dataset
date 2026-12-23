# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit es una compilación cuantizada a 4 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, preparada por NetProjects para su ejecución en Macs con Apple Silicon mediante la librería mlx-lm. El modelo original es un mixture-of-experts (MoE) de 30.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, diseñado por NVIDIA para programación agéntica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1 millón de tokens.

La particularidad de esta compilación es la receta LayerFit v3, que ajusta el rango de redondeo de cada grupo de pesos en función de la importancia de cada entrada sobre texto de muestra. En concreto, los 128 expertos de cada una de las 23 capas de expertos se redondean con el texto que realmente se enruta a cada uno, lo que reduce la divergencia KL respecto al modelo original en comparación con un redondeo uniforme. El resultado es un paquete de 18,9 GB que cabe en un Mac de 32 GB de memoria unificada y que mantiene operativo el soporte de tool calling en la versión estándar de mlx-lm.

La relevancia de esta ficha radica en que permite ejecutar localmente en hardware de consumo Apple un modelo MoE de 30B con contexto de 1M y capacidades de agente, algo que con cuantizaciones convencionales de 4 bits degradaba notablemente la calidad. Aquí se documentan las especificaciones, la receta de cuantización, los benchmarks internos publicados por el autor y las alternativas disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas Mamba y atención; tipo `nemotron_h` |
| Parametros totales | 30B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | Hasta 1.000.000 tokens (según model card) |
| Tipos de cuantizacion | 4-bit LayerFit v3 (expertos 4-bit; atención, Mamba, expertos compartidos, embeddings y capa de salida 8-bit; routers y normas en BF16) |
| Idiomas soportados | No disponible (la model card menciona texto multilingüe en el conjunto de calibración, pero no lista idiomas) |
| Licencia | OpenMDW 1.1 (`other`, con enlace a openmdw.ai) |
| Formato de pesos | MLX safetensors (librería `mlx`, `mlx-lm`) |
| Tamano del repo | 18,9 GB |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Pico de memoria en pruebas del autor | 20,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de tipo `nemotron_h` con mezcla de expertos: 128 expertos por capa en cada una de las 23 capas de expertos, de los cuales se activan aproximadamente 3B parámetros por token sobre un total de 30B. La arquitectura combina capas Mamba (state space models) con atención y capas MoE, lo que permite manejar contextos muy largos (hasta 1M tokens) con un coste de atención reducido. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esa información corresponde al modelo original de NVIDIA y no se reproduce aquí.

La innovación técnica de esta compilación es LayerFit v3, una receta de cuantización desarrollada por NetProjects. En lugar de redondear cada peso de forma independiente, LayerFit busca el rango de redondeo de cada grupo de pesos usando la importancia de cada entrada medida sobre texto de muestra. Para los expertos MoE, cada uno de los 128 expertos por capa se redondea con el texto que realmente se enruta a él y se elige el redondeo más cercano al original sobre texto retenido. El conjunto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, e incluye el conjunto de calibración oMLX (Apache-2.0). Según el autor, a igual tamaño esto reduce la KL de 0,020 a 0,012 en las respuestas propias del modelo y de 0,054 a 0,040 en documentos, frente al redondeo independiente. La receta exacta está en `layerfit-recipe.json` y el código en el repositorio de LayerFit.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso y modo de razonamiento (la model card menciona "reasoning" y etiquetas think).
- Programación agéntica: el modelo está orientado por NVIDIA a *agentic coding*.
- Tool calling / function calling: la model card indica explícitamente que "tool calls work" en mlx-lm estándar.
- Soporte de agentes y razonamiento multi-paso.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: no se detalla la lista de idiomas, aunque el conjunto de calibración incluye varios idiomas.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación agéntico en local: el modelo puede ejecutar bucles de tool calling (leer ficheros, ejecutar tests, editar código) en un Mac de 32 GB, gracias a sus 3B parámetros activos y a su ventana de 1M tokens para mantener el contexto de un repositorio completo.
- Atención al cliente multi-turno: la ventana de 1M tokens permite arrastrar historiales largos y documentación de producto sin truncar, y el soporte de tool calling habilita consultas a bases de datos o APIs internas.
- Análisis de documentos extensos: resumen, extracción de entidades y preguntas sobre contratos, informes o expedientes de cientos de miles de tokens en un equipo de sobremesa Apple, sin depender de la nube.
- Automatización de pipelines CI/CD: integrado vía mlx-lm en scripts de revisión de código o generación de parches, con llamadas a herramientas para consultar el estado del repositorio.
- Generación de código en producción: el modelo puede integrarse en un servidor local MLX para autocompletado y revisión, con la ventaja de que la cuantización 4-bit LayerFit mantiene el 96,7 % de coincidencia en el siguiente token respecto al original en respuestas propias.
- Prototipado de agentes de investigación: razonamiento multi-paso con contexto largo para descomponer preguntas, buscar en fuentes locales y sintetizar respuestas, todo en local y sin coste de API.
- Evaluación y benchmarking de cuantizaciones: este paquete sirve como referencia para comparar recetas de cuantización (LayerFit frente a redondeo plano) en hardware Apple, con métricas de KL y GSM8K publicadas.

## Benchmarks y rendimiento

La model card publica una tabla de calidad interna (no benchmarks estándar de terceros) que compara compilaciones del mismo tamaño. Los datos disponibles para esta compilación de 4 bits son:

| Metrica | LayerFit 4-bit (esta) | Plain 4-bit (mismo tamano) | oQ4e (dsif2012) |
|---|---|---|---|
| Tamano | 18,9 GB | 18,9 GB | 18,9 GB |
| Mismo siguiente token, respuestas propias | 96,7 % | 95,6 % | 96,7 % |
| Mismo siguiente token, documentos | 92,2 % | 90,8 % | 92,1 % |
| KL respuestas propias | 0,012 | 0,020 | 0,012 |
| KL documentos | 0,040 | 0,054 | 0,040 |
| GSM8K (50 preguntas) | 46/50 | 48/50 | – |
| Pico de memoria en pruebas | 20,8 GB | 20,8 GB | – |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible para esta compilación. Los datos de GSM8K son de una muestra de 50 preguntas y no deben interpretarse como una evaluación completa.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20,8 GB de pico en las pruebas del autor; el paquete pesa 18,9 GB en disco.
- Hardware objetivo: Macs con Apple Silicon. La model card recomienda esta compilación de 4 bits para Macs de 32 GB.
- Cabe en GPU de consumo: sí, en Macs de 32 GB de memoria unificada (M1/M2/M3/M4 Pro o Max según configuración). No está pensada para GPU NVIDIA; para esas plataformas existe la versión GGUF para llama.cpp.
- Opciones de despliegue: `mlx-lm` (librería estándar), y para llama.cpp la compilación GGUF enlazada por el autor. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo activa ~3B parámetros por token, lo que en Apple Silicon suele traducirse en velocidades de decodificación interactivas, pero no hay cifras publicadas en la model card.
- Alternativas de menor tamaño para equipos con menos memoria: LayerFit 3-bit (15,2 GB, 24 GB de RAM), 2,5-bit (13,4 GB), 2-bit (11,5 GB) y TCQ 1,75-bit (9,1 GB, requiere `--trust-remote-code`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit (esta) | 30B totales / ~3B activos | 1M | OpenMDW 1.1 | MLX 4-bit, 18,9 GB | Cuantización LayerFit v3; GSM8K 46/50 en muestra de 50 |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit | 30B / ~3B | 1M | OpenMDW 1.1 | MLX 8-bit, 33,6 GB | 97,8 % coincidencia en respuestas propias; GSM8K 47/50 |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit | 30B / ~3B | 1M | OpenMDW 1.1 | MLX 6-bit, 26,2 GB | Para Macs de 48 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e (dsif2012) | 30B / ~3B | 1M | OpenMDW 1.1 | MLX 4-bit, 18,9 GB | KL 0,012 / 0,040, idéntico a LayerFit 4-bit |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF (NetProjects) | 30B / ~3B | 1M | OpenMDW 1.1 | GGUF para llama.cpp | Alternativa para plataformas no Apple |

Todas las alternativas comparadas son variantes de cuantización del mismo modelo base de NVIDIA, por lo que la comparación se centra en tamaño, receta de cuantización y calidad medida. No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de calidad medible: la coincidencia en el siguiente token baja al 92,2 % en documentos frente al 95,1 % del 8-bit, y la KL en documentos sube a 0,040.
- El resultado de GSM8K (46/50) es inferior al del redondeo plano de 4 bits (48/50) en esa muestra de 50 preguntas; la diferencia puede no ser significativa por el tamaño de la muestra, pero conviene validar en la tarea concreta.
- La licencia OpenMDW 1.1 es una licencia abierta con condiciones específicas; es necesario revisar el texto completo en openmdw.ai antes de uso comercial.
- El modelo está pensado para Apple Silicon y la librería mlx-lm; no es directamente portable a GPU NVIDIA sin usar la versión GGUF.
- No se detallan los idiomas soportados ni el rendimiento por idioma; el soporte multilingüe está mencionado solo de forma genérica en la calibración.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- La arquitectura híbrida Mamba + atención con 1M de contexto puede consumir memoria adicional en prompts muy largos; el pico de 20,8 GB corresponde a pruebas con prompts moderados y no garantiza margen para 1M tokens en un Mac de 32 GB.
- La model card advierte de que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos o la VRAM.
- Algunas variantes (TCQ) requieren `--trust-remote-code`, lo que implica ejecutar código personalizado del repositorio.

## Enlaces

- Hugging Face (esta compilación): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Compilación GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Índice de compilaciones para Mac: https://huggingface.co/netprojects
- Alternativa oQ8e (dsif2012): https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Alternativa oQ6e (dsif2012): https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Alternativa oQ4e (dsif2012): https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Alternativa oQ3.5e (masaomi346): https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
