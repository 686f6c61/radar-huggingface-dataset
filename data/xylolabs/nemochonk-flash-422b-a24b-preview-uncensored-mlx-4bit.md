# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, publicado por Xylolabs. El modelo subyacente es una version "abliterated" (sin mecanismos de rechazo) de Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI en pretraining conjunto con NVIDIA a traves de Nemotron Coalition.

El modelo original cuenta con 422,1B parametros totales y 24,1B parametros activos, con una ventana de contexto de 1M tokens y entrada multimodal (texto e imagen). Esta variante cuantizada reduce el peso del repositorio a 236,53 GB (4,48 bits por peso) manteniendo los expertos enrutados en MXFP4 nativo, las proyecciones de texto no enrutadas en 8 bits afines calibrados y los pesos de vision en BF16.

Su relevancia radica en que permite ejecutar un modelo de escala frontier en hardware Apple Silicon mediante MLX, algo inviable con los pesos originales en BF16. Sin embargo, la licencia Mistral 5 Ecosystem Open-Weight License impone restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia mistral_large5 |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits MLX (expertos enrutados en MXFP4, group_size=32; proyecciones de texto no enrutadas en 8 bits afines, group_size=64; vision en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors (MLX), tokenizer tekken.json |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos con 422,1B parametros totales y 24,1B activos por token. El modelo fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de Nemotron Coalition. El tokenizer es n4-v6 con un vocabulario de aproximadamente 262k tokens, y el modelo soporta entrada de texto e imagen con salida de texto.

La cuantizacion aplicada por Xylolabs mantiene los expertos enrutados en MXFP4 nativo (formato OCP, group_size=32) para preservar la precision en las rutas criticas, mientras que las proyecciones de texto no enrutadas usan cuantizacion afín de 8 bits con group_size=64 y los pesos de vision permanecen en BF16. La variante "uncensored" ha sido sometida a abliteration, es decir, se han eliminado los mecanismos de rechazo del modelo base, lo que introduce un desplazamiento de comportamiento respecto al original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con multiples niveles de esfuerzo (low, high, max; por defecto high).
- Generacion de codigo y tareas de programacion, con especial enfasis en cargas agenticas y de codigo.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Uso de herramientas y function calling en tareas de multiples pasos y horizonte largo.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modo de razonamiento configurable por peticion para intercambiar latencia por precision.
- Etiquetas think soportadas mediante el parametro reasoning_effort.

## Casos de uso

- Copilotos de codigo en produccion: el modelo puede integrarse en entornos de desarrollo para autocompletar, refactorizar y explicar codigo, aprovechando su fortaleza en cargas de codigo y su soporte de tool calling para consultar documentacion o ejecutar pruebas.
- Flujos agenticos de multiples pasos: con 1M tokens de contexto y function calling, puede mantener sesiones largas de agentes que encadenan llamadas a herramientas, gestionan estado intermedio y completan tareas de horizonte largo sin perder el hilo.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar informes, expedientes o bases de codigo completas en una sola pasada, con razonamiento de esfuerzo max para tareas complejas.
- Procesamiento de documentos con imagenes: la entrada multimodal permite extraer informacion de capturas, diagramas o documentos escaneados y combinarla con texto para generar resumenes o respuestas.
- Asistentes de investigacion y extraccion estructurada: el modelo puede leer grandes volumenes de texto y devolver salidas estructuradas, con el nivel de esfuerzo ajustable segun la precision requerida.
- Evaluacion de escenarios sin censura: al estar abliterated, puede emplearse en investigacion sobre seguridad, red teaming o analisis de contenido sensible donde el modelo base rechazaria peticiones, siempre dentro de los limites legales y de la licencia.
- Despliegue local en Apple Silicon: la cuantizacion MLX 4 bits permite ejecutar el modelo en estaciones de trabajo Mac con memoria unificada suficiente, util para prototipado y entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la fidelidad de la cuantizacion frente al modelo nativo sin modificar (mistralai/NemoChonk-Flash-422B-A24B-Preview), medidos sobre WikiText-2, Mistral v15 chat y texto retenido (160x512 tokens), incluyendo el desplazamiento por abliteration.

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,53 GB | 4,48 | 0,01869 | 0,01922 | 0,01551 | 0,02132 | 95,09% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 236,53 GB en 4 bits; la inferencia requiere memoria unificada o VRAM del orden del tamano de los pesos mas overhead de activaciones y cache KV, que con 1M tokens de contexto puede ser muy elevada.
- Hardware de referencia del modelo original: 8xH100, 4xH200, 2xB200 o 2xB300 (para el modelo sin cuantizar).
- Esta variante esta pensada para Apple Silicon con MLX y Metal; cabe en Mac con memoria unificada de gran capacidad (no se especifica el minimo exacto).
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamano de los pesos.
- Despliegue: MLX con un loader propio incluido en el repositorio (mlx_mistral_large5.py), ya que el soporte upstream de mlx-lm para mistral_large5 esta pendiente. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para esta variante MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX, 4 bits) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (pesos base sin cuantizar) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo original de Mistral) |

Las tres variantes comparten arquitectura y tamano; difieren en la cuantizacion, en la eliminacion de mecanismos de rechazo (abliteration) y en el hardware objetivo. No se dispone de comparativas con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base, por lo que puede generar contenido que el modelo original bloquearia; esto incrementa el riesgo en produccion y requiere filtros propios.
- Riesgo de alucinacion: no se documentan tasas especificas, pero es un caveat habitual en modelos de este tipo; el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- La cuantizacion introduce una divergencia medible respecto al modelo nativo (Mean KL 0,01869, Top-1 95,09%), que se suma al desplazamiento por abliteration.
- La licencia Mistral 5 Ecosystem Open-Weight License no es una licencia permisiva estandar; deben revisarse sus terminos antes de uso comercial.
- El soporte upstream de mlx-lm para mistral_large5 esta pendiente, por lo que el despliegue depende de un loader propio incluido en el repositorio.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingue.
- El contexto de 1M tokens implica un coste de memoria elevado para la cache KV, lo que puede limitar el despliegue en equipos con memoria unificada ajustada.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo base (sin cuantizar): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-mlx-4bit/
- MLX (ml-explore): https://github.com/ml-explore/mlx
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit/blob/main/LICENSE.md
