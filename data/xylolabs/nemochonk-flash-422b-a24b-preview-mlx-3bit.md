# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-3bit es una cuantizacion en 3 bits para MLX del modelo Mistral 5 Flash Preview (NemoChonk), un modelo de mezcla de expertos (MoE) de 422,1B parametros totales y 24,1B activos desarrollado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. La cuantizacion, realizada por Xylolabs, reduce el peso del modelo a 198,48 GB para que quepa en memoria unificada de Apple Silicon de 256 GB, algo imposible con los pesos originales.

El modelo base esta orientado a cargas de trabajo agenticas y de programacion, con una ventana de contexto de 1M de tokens, entrada multimodal (texto e imagen) y tres niveles de esfuerzo de razonamiento (low, high, max). Esta variante MLX emplea 3 bits con cuantizacion afin calibrada (`group_size=64`) en los expertos MoE enrutados, 8 bits en las proyecciones de texto no enrutadas y mantiene los pesos de vision en BF16, logrando un 92,46% de acuerdo top-1 con la referencia MXFP4+BF16.

Es relevante ahora porque permite ejecutar localmente en hardware Apple un modelo de clase frontera de 422B parametros que, en su formato de servicio original, requiere 8xH100, 4xH200, 2xB200 o 2xB300. La licencia es la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, tipo `mistral_large5` |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit afin calibrada (`group_size=64`) en expertos MoE enrutados; 8-bit afin (`group_size=64`) en proyecciones de texto no enrutadas; BF16 en pesos de vision |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | Safetensors MLX, con `tekken.json` y loader propio `mlx_mistral_large5.py` |

Datos adicionales: tamano del repositorio 198,5 GB, 3,76 bits por peso (bpw), tokenizador n4-v6 con vocabulario de ~262k tokens, pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B parametros totales y 24,1B activos, lo que permite un coste de inferencia por token cercano al de un modelo denso de ~24B pese a la capacidad total. Fue preentrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO: esos datos no estan disponibles.

La innovacion principal de esta variante es la estrategia de cuantizacion de Xylolabs: los expertos MoE enrutados se cuantizan a 3 bits con calibracion afin (`group_size=64`), las proyecciones de texto no enrutadas se mantienen en 8 bits para preservar precision, y la torre de vision permanece en BF16. El resultado son 3,76 bpw y 198,48 GB de pesos. Como `mlx-lm` aun no soporta `mistral_large5`, el repositorio incluye un loader Metal independiente (`mlx_mistral_large5.py`). El modelo base expone tres niveles de esfuerzo de razonamiento (low, high, max; por defecto high) seleccionables por peticion.

## Capacidades

- Generacion de texto con razonamiento configurable en tres niveles: low (respuestas rapidas), high (equilibrio, por defecto) y max (razonamiento mas exhaustivo para tareas complejas).
- Programacion y tareas agenticas: la model card destaca fortaleza especifica en cargas de codigo, uso de herramientas multi-paso y tareas de horizonte largo.
- Tool calling y function calling en flujos agenticos multi-paso.
- Entrada multimodal: acepta texto e imagen y produce texto.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Tokenizador n4-v6 con ~262k tokens de vocabulario, gestionado via `mistral-common` y `tekken.json`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Copiloto de programacion local en Mac: con 198,48 GB de pesos cabe en un Apple Silicon de 256 GB de memoria unificada, permitiendo autocompletado y refactorizacion de codigo sin enviar el codigo a la nube, con el nivel de razonamiento ajustable por peticion.
- Agentes autonomos de multiples pasos: la ventana de 1M tokens y el soporte de tool calling permiten mantener sesiones agenticas largas con historial completo de herramientas y resultados sin truncar el contexto.
- Analisis de documentos extensos: informes, expedientes o bases de codigo de cientos de miles de tokens se procesan en una sola pasada gracias al contexto de 1M tokens.
- Procesamiento de capturas y diagramas: la entrada de imagen permite extraer informacion de capturas de pantalla, diagramas de arquitectura o documentacion escaneada y generar texto estructurado a partir de ellas.
- Automatizacion de pipelines de CI/CD: integrado como paso de revision de codigo o generacion de pruebas mediante tool calling, con esfuerzo de razonamiento bajo para tareas rutinarias y max para revisiones complejas.
- Asistentes tecnicos de atencion interna: conversaciones multi-turno sobre documentacion tecnica con contexto largo, ajustando el nivel de razonamiento segun la dificultad de la consulta.
- Investigacion local sin conexion: experimentacion con un modelo de clase frontera en hardware de escritorio Apple, util para entornos con requisitos de privacidad o sin acceso a GPU de datacenter.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a la referencia nativa MXFP4+BF16, medidas sobre WikiText-2, Mistral v15 chat y texto reservado (160x512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 198,48 GB | 3,76 | 0,05525 | 0,07828 | 0,02303 | 0,06443 | 92,46% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 198,48 GB; la model card indica que caben dentro de 256 GB de memoria unificada de Apple Silicon. El margen para KV cache y activaciones con contexto de 1M tokens no esta cuantificado en la informacion disponible.
- Hardware de destino: Apple Silicon con 256 GB de memoria unificada (Mac Studio o Mac Pro de gama alta). No cabe en GPUs de consumo ni en Apple Silicon de 64/128/192 GB.
- El modelo base sin cuantizar requiere, segun la model card, 8xH100, 4xH200, 2xB200 o 2xB300.
- Despliegue: libreria MLX (`pip install mlx mistral-common huggingface-hub`) con el loader incluido `mlx_mistral_large5.py`; `mlx-lm` no soporta aun `mistral_large5`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (total/activos) | Contexto | Precision / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-MLX-3bit | 422,1B / 24,1B | 1M | 3-bit MLX, 198,48 GB | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 230 descargas |
| Mistral 5 Flash Preview (base) | 422,1B / 24,1B | 1M | MXFP4 + BF16 (referencia) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| Otros modelos frontera open-weight | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card del modelo base afirma que iguala el rendimiento frontera de otros modelos open-source con un numero total de parametros menor, pero no se proporcionan nombres ni cifras concretos de los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce divergencia respecto a la referencia: Mean KL de 0,05525 y 92,46% de acuerdo top-1; el 7,54% restante de tokens difiere de la distribucion nativa, con mayor degradacion en WikiText-2 (KL 0,07828) que en chat (0,02303).
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana, segun la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las precauciones habituales de un modelo generativo de este tipo.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- La licencia Mistral 5 Ecosystem Open-Weight License no es una licencia open source estandar; las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en `LICENSE.md`.
- Requiere 256 GB de memoria unificada en Apple Silicon, lo que excluye la mayoria de equipos de consumo.
- Depende de un loader no oficial (`mlx_mistral_large5.py`) porque `mlx-lm` aun no soporta `mistral_large5`; la integracion con ecosistemas de servicio habituales no esta documentada.
- El tamano de parametros del recuento de Hugging Face no esta verificado; las cifras de 422,1B y 24,1B provienen de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-3bit/
- MLX: https://github.com/ml-explore/mlx
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
