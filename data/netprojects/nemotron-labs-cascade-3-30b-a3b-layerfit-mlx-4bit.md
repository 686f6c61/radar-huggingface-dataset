# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer de mezcla de expertos (MoE) de 30.000 millones de parametros totales con unos 3.000 millones activos por token. Lo distribuye el usuario netprojects en formato MLX y safetensors, pensado para ejecutarse en Apple Silicon con la libreria mlx-lm. El modelo base esta orientado a programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1 millon de tokens.

La relevancia de esta variante concreta reside en la receta de cuantizacion LayerFit v3, que combina busqueda del rango de redondeo por grupo de pesos con retroalimentacion de error estilo GPTQ. Segun la model card, a igual tamano (18,9 GB) reduce la divergencia KL frente a los pesos BF16 originales de 0,020 a 0,012 en respuestas propias del modelo y de 0,054 a 0,040 en documentos. Los expertos se cuantizan a 4 bits, mientras que atencion, Mamba, expertos compartidos, embeddings y capa de salida se mantienen a 8 bits; routers y normalizaciones permanecen en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida tipo nemotron_h (atencion + Mamba + capas de expertos) |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun nombre del modelo) |
| Longitud de contexto | Hasta 1M tokens (segun model card del base) |
| Tipos de cuantizacion | 4-bit (expertos), 8-bit (atencion, Mamba, expertos compartidos, embeddings, salida), BF16 (routers y norms); GPTQ con LayerFit v3 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (OpenMDW License Agreement v1.1) |
| Formato de pesos | MLX + safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE con 23 capas de expertos, cada una con 128 expertos, y arquitectura hibrida que combina capas de atencion con capas Mamba (state space model). El tag `nemotron_h` y la referencia a Mamba en la model card confirman esta mezcla. La ventana de contexto alcanza 1M tokens, lo que permite tareas de codigo y agentes con historiales extensos.

Esta variante no reentrena el modelo: aplica una cuantizacion post-entrenamiento. LayerFit v3 busca el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de muestra, y luego redondea con retroalimentacion de error GPTQ (Frantar et al., ICLR 2023). En las capas de expertos, cada uno de los 128 expertos se redondea sobre el texto que realmente se enruta hacia el, y se conserva el redondeo mas cercano al original en texto de validacion. El texto de calibracion mezcla respuestas del propio modelo, texto general, codigo y varios idiomas, incluido el conjunto oMLX (Apache-2.0). La receta completa esta en `layerfit-recipe.json` del repositorio.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think); se desactiva con `enable_thinking=False`.
- Programacion agentica y generacion de codigo.
- Uso de herramientas (tool calling / function calling) via `mlx_lm.server` con API compatible con OpenAI.
- Razonamiento multi-paso para agentes.
- Capacidades multilingues: la model card menciona calibracion con varios idiomas, pero no se detallan los idiomas soportados.
- Ventana de contexto de hasta 1M tokens en el modelo base.

## Casos de uso

- Asistente de programacion local en Mac: con 18,9 GB de pesos y 20,8 GB de memoria pico medida, cabe en Macs de 32 GB o mas y permite generar y revisar codigo sin salir del equipo, usando `mlx_lm.chat` o la API Python de mlx-lm.
- Agentes con tool calling en flujos de trabajo locales: `mlx_lm.server` expone una API compatible con OpenAI con soporte de llamadas a herramientas, adecuada para integrar el modelo en pipelines de agentes que consultan APIs o ejecutan scripts.
- Razonamiento sobre documentacion tecnica extensa: la ventana de hasta 1M tokens permite cargar repositorios o documentacion completa y hacer preguntas sobre ellos; la model card reporta 92,2% de coincidencia en el siguiente token sobre documentos frente a BF16.
- Atencion al cliente o chat multi-turno: el modo conversacional y el razonamiento interno permiten mantener dialogos largos con contexto extenso en despliegues on-device.
- Prototipado e investigacion en Apple Silicon: al ejecutarse en mlx-lm estandar, sirve para evaluar modelos MoE grandes en entornos sin GPU NVIDIA, comparando la calidad de la cuantizacion con los pesos BF16.
- Tareas de matematicas y razonamiento: en GSM8K (50 preguntas) obtiene 46/50, lo que lo hace util para problemas aritmeticos de varios pasos en local.
- Generacion de codigo en pipelines de CI/CD: mediante la API compatible con OpenAI se puede invocar desde scripts de integracion para generar tests o revisiones de codigo, siempre que el entorno disponga de Apple Silicon.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un MacBook Pro M5 Max (128 GB) el 19 de diciembre de 2026 contra los pesos BF16 de NVIDIA ejecutados en MLX, sobre texto no usado para construir las cuantizaciones:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 4-bit (este build) | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| Plain 4-bit, mismo tamano | 18,9 GB | 95,6% | 90,8% | 0,020 | 0,054 | 48/50 | 20,8 GB |
| oQ4e (build publico de dsif2012) | 18,9 GB | 96,7% | 92,1% | 0,012 | 0,040 | no disponible | no disponible |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| Plain 3-bit, mismo tamano | 15,2 GB | 92,7% | 85,5% | 0,060 | 0,130 | 45/50 | 17,2 GB |
| oQ3.5e (build publico de masaomi346) | 15,2 GB | 94,7% | 88,7% | 0,032 | 0,084 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida en las pruebas de la model card: 20,8 GB para el build 4-bit y 17,2 GB para el 3-bit.
- Mac recomendado: 32 GB o mas para el build 4-bit (18,9 GB de pesos); 24 GB para el build 3-bit (15,2 GB).
- Pruebas realizadas en un MacBook Pro M5 Max de 128 GB; no hay datos de rendimiento en otros chips Apple Silicon.
- Despliegue: mlx-lm (chat, generacion Python y servidor compatible con OpenAI); existen ficheros GGUF para llama.cpp en un repositorio separado.
- VRAM y latencia/throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit | 30B (3B activos) | hasta 1M tokens | MLX 4-bit (LayerFit v3) | openmdw-1.1 | Hugging Face (netprojects) |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit | 30B (3B activos) | hasta 1M tokens | MLX 3-bit (LayerFit v3) | openmdw-1.1 | Hugging Face (netprojects) |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ4e | 30B (3B activos) | hasta 1M tokens | 4-bit (oQ4e) | no disponible | Hugging Face (dsif2012) |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF | 30B (3B activos) | hasta 1M tokens | GGUF (varias) | openmdw-1.1 | Hugging Face (netprojects) |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de ~30B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: 96,7% de coincidencia en el siguiente token sobre respuestas propias y 92,2% sobre documentos, con KL de 0,012 y 0,040 respectivamente.
- En GSM8K el build 4-bit obtiene 46/50 frente a 48/50 del 4-bit plano, por lo que la cuantizacion no mejora todos los benchmarks.
- Riesgo de alucinacion propio de los modelos de lenguaje; no hay datos especificos publicados para este build.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue concreta.
- Licencia OpenMDW 1.1: es necesario revisar `LICENSE` y `NOTICE` del repositorio para condiciones de uso comercial; la model card indica que se redistribuye bajo los mismos terminos que el modelo de NVIDIA.
- El modelo base incluye notas de NVIDIA sobre sesgos, explicabilidad, privacidad y seguridad que acompanan a esta redistribucion.
- Solo funciona en Apple Silicon con mlx-lm; para otros entornos hay que usar los GGUF o los pesos originales.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- No afiliado a NVIDIA; build mantenido por netprojects.
- El modelo activa el modo de pensamiento por defecto, lo que aumenta el consumo de tokens; para respuestas directas hay que pasar `enable_thinking=False`.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Ficheros GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Paper GPTQ (Frantar et al., ICLR 2023): https://arxiv.org/abs/2210.17323
- Codigo original GPTQ: https://github.com/IST-DASLab/gptq
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
