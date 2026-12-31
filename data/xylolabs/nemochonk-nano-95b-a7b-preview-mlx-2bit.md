# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit

## Resumen
NemoChonk-Nano-95B-A7B-Preview-MLX-2bit es la cuantizacion a 2 bits en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE multimodal (texto e imagen de entrada, texto de salida) de 95,2B parametros totales y 6,7B activos. La publica Xylolabs, que genera pesos de baja precision optimizados para Apple Silicon mediante su libreria mlx, y reproduce la licencia Mistral 5 Ecosystem Open-Weight License del modelo base.

El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition y esta pensado para servir en una sola GPU H100 o H200 con una ventana de contexto de 1M de tokens y esfuerzo de razonamiento configurable (low, high, max). Esta variante reduce el repositorio a 32,478 GB frente a los 56,618 GB de la version 4-bit, a costa de una divergencia media KL de 0,2322 y un 81,5% de acuerdo top-1 respecto al modelo nativo, por lo que es una opcion de prototipado local mas que de produccion exigente.

Su relevancia radica en que permite ejecutar un MoE fronterizo de casi 100B en Macs con memoria unificada, con el codigo de carga y el tokenizador Tekken incluidos en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, familia Mistral Large 5 (tag `mistral_large5`) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2-bit (esta variante); el autor publica tambien 3-bit y 4-bit; el modelo base usa MXFP4 |
| Idiomas soportados | Aproximadamente 50 (segun la model card del modelo base); no disponible el detalle por idioma |
| Licencia | Mistral 5 Ecosystem Open-Weight License (campo `license: other`) |
| Formato de pesos | MLX safetensors, 32,478 GB en disco |

Otros datos de la ficha: tokenizador n4-v6 / Tekken con vocabulario de unos 262k tokens, pipeline `image-text-to-text`, biblioteca `mlx`, creado el 2026-12-18 y actualizado el 2026-12-28, con 436 descargas registradas.

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Mistral 5 Nano Preview: un transformer MoE con 95,2B parametros totales y 6,7B activos por token, lo que mantiene el coste de inferencia al nivel de un modelo de 7B aunque el conocimiento se distribuya en el conjunto de expertos. Es multimodal, con entrada de texto e imagen y salida solo de texto, y emplea un tokenizador Tekken de aproximadamente 262k entradas. El contexto alcanza 1M de tokens y el esfuerzo de razonamiento se controla por peticion con tres niveles (low, high y max, por defecto high).

El preentrenamiento del modelo base lo realizaron Mistral AI y NVIDIA en el marco de la Nemotron Coalition. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion de Xylolabs transforma los pesos MXFP4/BF16 nativos a 2 bits para MLX; la propia model card y el documento BENCHMARKS.md describen el metodo, que no se detalla en la ficha (no se indica si emplea GPTQ, tecnicas BFP o una combinacion).

## Capacidades
- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max).
- Entrada multimodal: imagenes y texto, con salida unicamente en texto.
- Contexto de 1M tokens, apto para documentos extensos y sesiones agenticas largas.
- Razonamiento multi-paso y uso en agentes, con soporte de formato de chat y `reasoning_effort` en la API de `mistral_common`.
- Multilingue: alrededor de 50 idiomas segun el modelo base.
- Integracion nativa con Apple Silicon mediante la libreria MLX y el script `mlx_mistral_large5.py` incluido en el repositorio.
- No hay informacion disponible en la documentacion proporcionada sobre tool calling, function calling ni ejecucion de codigo.

## Casos de uso
- Prototipado en Mac de un modelo de casi 100B: usando `mlx_mistral_large5.py` y `tekken.json` del repositorio se carga el modelo en memoria unificada de Apple Silicon para experimentar con prompts, esfuerzo de razonamiento y tareas de vision antes de pasar a una GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: la tabla de precision del autor (KL media y acuerdo top-1) permite decidir entre 2, 3 y 4 bits segun la tolerancia a perdida, por ejemplo con 0,2322 de KL media en 2-bit frente a 0,0018 en 4-bit.
- Analisis de documentos largos con contexto de 1M de tokens: el modelo puede ingerir manuales, contratos o informes completos y responder preguntas sobre ellos, aunque la cuantizacion de 2 bits exige revisar las respuestas.
- Comprension de imagenes en flujos de trabajo: extraccion y resumen de informacion a partir de capturas, diagramas o documentos escaneados, devolviendo texto.
- Asistentes conversacionales y copilotos con coste bajo por token gracias a los 6,7B parametros activos, siempre que el despliegue sea en el entorno MLX de una estacion Apple Silicon.
- Investigacion local y ajuste fino posterior: el repositorio de 32,478 GB cabe en una maquina personal, lo que facilita experimentos de prompts, evaluacion de sesgos y pruebas de robustez sin acceso a cluster.
- Simulacion de cargas agenticas: peticiones con `reasoning_effort="max"` para comprobar el comportamiento de razonamiento multi-paso de la familia Mistral 5 Nano antes de invertir en la version sin cuantizar.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los de fidelidad de cuantizacion frente al modelo nativo MXFP4 + BF16, medidos sobre WikiText-2, Mistral v15 chat y prosa reservada:

| Cuantizacion | Tamano (GB) | KL media | Acuerdo top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 2-bit | 32,478 | 0,2322 | 81,5% |
| Xylolabs MLX 3-bit | 48,163 | 0,0374 | 92,7% |
| Xylolabs MLX 4-bit | 56,618 | 0,0018 | 98,4% |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada: el repositorio MLX 2-bit ocupa 32,478 GB en disco; la carga en memoria requiere al menos ese tamano mas el espacio de activaciones y cache KV (no cuantificado en la ficha). Las variantes 3-bit y 4-bit ocupan 48,163 GB y 56,618 GB respectivamente.
- Entorno objetivo: Apple Silicon con MLX; no se indica una configuracion minima de chip ni de memoria unificada.
- GPU recomendadas para el modelo base sin cuantizar: 1x H100 o 1x H200 en FP8 segun la model card de Mistral, donde el modelo activa solo 6,7B parametros por token.
- Cabe en equipos de consumidor de gama alta? Para esta cuantizacion, un Mac con memoria unificada suficiente para 32,5 GB de pesos es el requisito implicito; no se publican pruebas en GPU de consumo con CUDA.
- Opciones de despliegue: MLX para esta variante (script `mlx_mistral_large5.py` + Tekken); vLLM, llama.cpp, Ollama o TGI no se mencionan para estos pesos MLX y el formato de 2 bits especifico no es compatible con ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Formato y despliegue | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-2bit (esta ficha) | 95,2B totales / 6,7B activos | 1M | KL media 0,2322; top-1 81,5% frente al nativo | MLX safetensors, 32,478 GB | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Preview-MLX-3bit | 95,2B / 6,7B activos | 1M | KL media 0,0374; top-1 92,7% | MLX, 48,163 GB | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Preview-MLX-4bit | 95,2B / 6,7B activos | 1M | KL media 0,0018; top-1 98,4% | MLX, 56,618 GB | Mistral 5 Ecosystem Open-Weight |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | 1M | Referencia nativa MXFP4 + BF16 | MXFP4, 1x H100/H200 en FP8 | Mistral 5 Ecosystem Open-Weight |

## Limitaciones y advertencias
- La cuantizacion a 2 bits degrada de forma notable la fidelidad: 0,2322 de KL media y apenas un 81,5% de acuerdo top-1 frente al modelo nativo, con casos de divergencia altos que pueden afectar a respuestas factuales o a formatos estructurados. No se recomienda en produccion sin validacion previa.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, que no es una licencia abierta estandar: hay que leer `LICENSE.md` y `NOTICE` antes de cualquier uso comercial, y la ficha no resume las condiciones.
- La model card del modelo base desaconseja explicitamente su uso en diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- Se desconoce si esta cuantizacion de 2 bits conserva las capacidades de uso de herramientas o de agentes del modelo base; la integrante no las documenta.
- El modelo generativo no esta libre de alucinaciones y no se han publicado evaluaciones independientes de sesgos, robustez o seguridad.
- Compatibilidad limitada: los pesos son MLX y el script de carga es un archivo Python del propio repositorio, no una libreria de terceros estable; el despliegue en GPU NVIDIA no esta cubierto en la informacion disponible.
- En la ficha del modelo base se indica una entrada aproximada de 50 idiomas, pero no se detalla el rendimiento por idioma y no hay datos sobre el impacto de la cuantizacion en idiomas distintos del ingles.
- La model card original aparece truncada, por lo que faltan materiales tan relevantes como las recomendaciones completas de prompting y parte del aviso de uso.

## Enlaces
- Hugging Face (variante 2-bit): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante 3-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md) y aviso de atribucion (NOTICE) en el repositorio de Hugging Face del modelo
- Documento de benchmarks (BENCHMARKS.md) en el repositorio de Hugging Face del modelo
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-mlx-2bit/
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
