# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-2bit es una cuantizacion en formato MLX de 2 bits del modelo multimodal Mistral 5 Flash Preview (422,1B parametros totales, 24,1B activos), desarrollado por Mistral AI en pretraining conjunto con NVIDIA dentro de la Nemotron Coalition. La cuantizacion la firma Xylolabs y esta pensada para ejecutar el modelo completo en Apple Silicon con hasta 128 GB de memoria unificada, algo inviable con los pesos originales en BF16/MXFP4.

El modelo emplea una arquitectura de mezcla de expertos (MoE) sparsa con 422,1B de parametros y 24,1B activos, una ventana de contexto de 1 millon de tokens, entrada multimodal (texto e imagen) y soporte de tres niveles de esfuerzo de razonamiento (bajo, alto y maximo). Su foco son cargas agenticas y de programacion: uso de herramientas en multiples pasos y tareas de horizonte largo.

La cuantizacion reduce el repositorio a 125,39 GB (2,38 bits por peso) con 2 bits afin en los expertos enrutados, 4 bits en atencion y FFN compartida, y 8 bits en embeddings, cabeza de salida y capas latentes. Al no existir soporte upstream de `mistral_large5` en `mlx-lm`, el repo incluye un cargador Metal independiente (`mlx_mistral_large5.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia `mistral_large5` |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2-bit afin (`group_size=128`) en expertos enrutados; 4-bit en atencion y FFN compartida; 8-bit en embeddings, cabeza y capas latentes |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (MLX), tokenizador `tekken.json` |

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos sparsa con 422,1B de parametros totales y 24,1B activos por token. El modelo admite entrada de texto e imagen con salida de texto, y utiliza el tokenizador `n4-v6` con un vocabulario aproximado de 262k tokens. Incorpora razonamiento por niveles de esfuerzo (bajo, alto y maximo; por defecto alto), lo que permite ajustar el coste en latencia frente a la precision en cada peticion.

El pretraining se realizo conjuntamente con NVIDIA a traves de la Nemotron Coalition. La model card no detalla numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. La cuantizacion de Xylolabs aplica un esquema mixto segun el tipo de capa: 2 bits afin con grupo de 128 en los expertos enrutados (que concentran la mayor parte del peso), 4 bits en atencion y FFN compartida, y 8 bits en embeddings, cabeza y capas latentes, buscando preservar las capas sensibles a la cuantizacion agresiva.

## Capacidades

- Generacion de texto y razonamiento en un unico paso de inferencia, con niveles de esfuerzo ajustables (bajo, alto, maximo).
- Entrada multimodal: texto e imagen, con salida exclusivamente de texto.
- Capacidad de programacion y uso de herramientas (tool calling) en multiples pasos.
- Orientacion a cargas agenticas: tareas de horizonte largo y ejecucion encadenada de acciones.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Metricas de calidad tras cuantizacion reportadas frente a la referencia nativa MXFP4 + BF16: acuerdo Top-1 del 81,60%, KL media de 0,30885 y verificacion de respuestas correcta en 7 de 7 comprobaciones con decoding greedy.
- Sin datos disponibles sobre cobertura multilingue ni capacidades de audio.

## Casos de uso

- Copilotos de programacion en produccion: con 24,1B parametros activos y soporte de tool calling se puede integrar en pipelines de CI/CD o asistentes de IDE para generacion y refactorizacion de codigo, con la ventaja de ejecutarse localmente en Apple Silicon.
- Agentes autonomos con herramientas: el modelo esta entrenado para uso de herramientas en multiples pasos y tareas de horizonte largo, lo que permite construir agentes que consulten APIs, ejecuten comandos y encadenen decisiones con la ventana de 1M tokens como memoria de sesion.
- Analisis de documentos extensos en local: con 1M tokens de contexto se pueden cargar contratos, informes o codigos completos de forma confidencial en un Mac Studio o Mac Pro, sin enviar datos a terceros.
- Procesamiento de imagenes en flujo de texto: capacidad de entrada texto+imagen permite tareas de descripcion, extraccion de informacion de capturas o asistencia sobre diagramas, con salida de texto.
- Prototipado e investigacion en MLX: el cargador `mlx_mistral_large5.py` y los pesos cuantizados permiten probar inferencia, ablar resultados y experimentar con un MoE de 422B en hardware Apple sin infraestructura de centro de datos.
- Evaluacion de precision frente a cuantizacion: util para investigar cuantizacion mixta 2/4/8 bits comparando divergencia KL y acuerdo Top-1 frente a la referencia BF16 en textos de chat y texto general.
- Asistencia en investigacion comparativa: aprovechando los niveles de esfuerzo de razonamiento para tareas de analisis interactivo donde se prioriza latencia en consultas simples y precision en consultas complejas.

## Benchmarks y rendimiento

Unica tabla publicada en la model card, medida frente a la referencia nativa MXFP4 + BF16 sobre WikiText-2, Mistral v15 chat y texto reservado (160 x 512 tokens):

| Variante | Tamano | bpw | KL media | Wiki KL | Chat KL | Held KL | Top-1 | Verificacion de respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 125,39 GB | 2,38 | 0,30885 | 0,43403 | 0,14865 | 0,34386 | 81,60% | 7/7 |

La model card indica que el desglose completo por corpus y las comprobaciones greedy estan en `BENCHMARKS.md`. No hay resultados publicados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 116,78 GiB de memoria unificada en Apple Silicon segun la model card (repo de 125,39 GB). Requiere equipos con al menos 128 GB de memoria unificada (Mac Studio o Mac Pro configurados con ese maximo), mas el margen necesario para el contexto y estados de inferencia.
- Hardware de ejecucion: Apple Silicon con Metal mediante MLX. No esta previsto para GPU NVIDIA en este repo; el modelo base se sirve sobre 8xH100, 4xH200, 2xB200 o 2xB300.
- Opciones de despliegue: MLX con el cargador `mlx_mistral_large5.py` incluido en el repo; dependencias `mlx`, `mistral-common` y `huggingface-hub`. `mlx-lm` aun no soporta `mistral_large5` de forma upstream.
- No cabe en GPU consumer estandar (RTX 4090, 24 GB) ni en Mac con 64 GB.
- Latencia y throughput: no disponible. El aviso de la model card recuerda que el recuento de parametros no esta verificado y no se infiera tamano de pesos ni VRAM a partir de el.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Calidad reportada |
|---|---|---|---|---|---|---|
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-MLX-2bit | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX), 304 descargas | Top-1 81,60% vs. MXFP4+BF16 en texto y chat |
| Mistral 5 Flash Preview (base) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face | Referencia nativa; precision de servicio no documentada |
| Modelos frontera abiertos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | La model card afirma igualar el rendimiento frontera de otros modelos abiertos sin cifras concretas |

No hay datos de benchmarks de terceros ni de otros modelos de la misma categoria en la informacion disponible para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce perdida medible: KL media de 0,30885 y acuerdo Top-1 del 81,60% frente a la referencia BF16, con mayor divergencia en texto general (WikiText-2, KL 0,43403) que en chat (KL 0,14865).
- El modelo esta marcado como "Preview" y la model card no documenta la precision de servicio; conviene validar la calidad en tarea antes de usarlo en produccion.
- No existe soporte upstream de `mistral_large5` en `mlx-lm`; el repo incluye un cargador independiente no estandar, con el riesgo de mantenimiento que ello implica.
- Sin datos publicados sobre sesgos, composicion del dataset de entrenamiento ni cobertura multilingue.
- Riesgo de alucinacion no cuantificado; el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- La licencia es "other" (Mistral 5 Ecosystem Open-Weight License), con condiciones que hay que revisar en `LICENSE.md` antes de uso comercial.
- El recuento de parametros no esta verificado y el tamanio de los pesos no debe inferirse de el.
- Requiere Apple Silicon con al menos 128 GB de memoria unificada; no hay ruta directa para ejecutarlo en GPU NVIDIA desde este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-2bit/
- ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio XylolabsInc/tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit/blob/main/LICENSE.md
- Pagina de Mistral AI en Hugging Face: https://huggingface.co/mistralai
