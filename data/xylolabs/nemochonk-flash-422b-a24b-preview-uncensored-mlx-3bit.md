# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit es una cuantizacion en 3 bits para Apple Silicon (formato MLX) del modelo Mistral 5 Flash Preview, un transformer de tipo mixture-of-experts (MoE) con 422,1B parametros totales y 24,1B parametros activos por token. Lo publica Xylolabs sobre el modelo base Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, que a su vez deriva del checkpoint nativo mistralai/NemoChonk-Flash-422B-A24B-Preview, entrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition. La variante "Uncensored" incorpora una modificacion de tipo abliteration que elimina las direcciones de rechazo del modelo original.

La relevancia de esta publicacion es doble: por un lado, demuestra que un MoE de 422B puede comprimirse a 3,76 bits por peso (198,48 GB) y ejecutarse en un Mac con 256 GB de memoria unificada manteniendo un 91,23% de coincidencia top-1 con el modelo de referencia; por otro, el modelo conserva la ventana de contexto de 1M tokens, la entrada multimodal texto-imagen y los niveles de esfuerzo de razonamiento (low, high, max) del original.

Al tratarse de una cuantizacion derivada, sus caracteristicas funcionales son las del modelo base: orientado a cargas agenticas y de codigo, con soporte de tool calling multi-paso y tareas de horizonte largo. La licencia es la Mistral 5 Ecosystem Open-Weight License, que no es una licencia abierta estandar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia mistral_large5 |
| Parametros totales | 422,1B (segun model card del modelo base) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 3-bit afin calibrada (group_size=64) en expertos enrutados; 8-bit (group_size=64) en proyecciones de texto no enrutadas; vision en BF16 |
| Idiomas soportados | 50 idiomas declarados en los tags: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors MLX + tekken.json (tokenizer); tamano del repo 198,5 GB |
| Tokenizer | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | low / high / max (por defecto high) |
| Bits por peso efectivos | 3,76 bpw |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 422,1B parametros totales y 24,1B activos, lo que situa su coste de inferencia por token en el orden de un modelo denso de ~24B. La model card del modelo base indica que fue preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; la informacion proporcionada no los incluye.

La innovacion tecnica destacable de esta publicacion concreta es el esquema de cuantizacion mixta: los expertos enrutados se cuantizan a 3 bits con cuantizacion afin calibrada y group_size=64, las proyecciones de texto no enrutadas se mantienen a 8 bits con el mismo group_size, y los pesos de vision se conservan en BF16. El resultado son 3,76 bits por peso efectivos y 198,48 GB de pesos, lo que permite cargar el modelo en 184,85 GiB de memoria unificada de Apple Silicon. Ademas, como el soporte upstream de mlx-lm para mistral_large5 estaba pendiente en el momento de la publicacion, el repositorio incluye un cargador Metal independiente (mlx_mistral_large5.py) junto con los safetensors MLX estandar y el tekken.json. La variante Uncensored anade una modificacion de abliteration cuyo efecto se mide en los benchmarks de calidad publicados.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables por peticion (low, high, max), lo que permite intercambiar latencia por precision.
- Entrada multimodal: acepta texto e imagenes y produce texto (pipeline image-text-to-text).
- Codigo y cargas agenticas: la model card del base declara "particular strength in agentic and coding workloads", incluyendo uso de herramientas multi-paso y tareas de horizonte largo.
- Tool calling y function calling en flujos multi-paso.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Multilingue: 50 idiomas declarados en los tags, con cobertura amplia de lenguas europeas, asiaticas y de Oriente Medio.
- Modo de razonamiento explicito con etiquetas think gestionadas mediante el parametro reasoning_effort.
- Variante sin censura (abliterated): el modelo no aplica los filtros de rechazo del checkpoint original.

## Casos de uso

- Copiloto de codigo en produccion: con 24,1B parametros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores, manteniendo un coste por token propio de un modelo de ~24B pese a tener 422B de parametros totales.
- Agentes autonomos de horizonte largo: la ventana de 1M tokens permite mantener en contexto el historial completo de una sesion agentica con decenas de llamadas a herramientas sin truncar ni resumir, y el nivel de esfuerzo max se reserva para los pasos criticos.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagen, puede procesar informes de cientos de paginas con figuras y tablas escaneadas en una sola pasada, extrayendo datos y respondiendo preguntas sobre el contenido.
- Atencion al cliente automatizada multi-turno: el contexto de 1M tokens permite arrastrar el historial completo de una conversacion y documentacion de producto, reduciendo la perdida de informacion en sesiones largas.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar el efecto de eliminar direcciones de rechazo en un modelo frontera, comparando respuestas con el checkpoint nativo.
- Despliegue local en estaciones de trabajo Apple Silicon: con 198,48 GB de pesos, un Mac Studio de 256 GB puede ejecutar un modelo de clase frontera sin GPU dedicada, util para prototipado confidencial o entornos sin acceso a la nube.
- Generacion aumentada por recuperacion (RAG) sobre corpus muy grandes: la ventana de 1M tokens permite insertar muchos fragmentos recuperados en una sola llamada en lugar de encadenar resumenes.

## Benchmarks y rendimiento

Los unicos datos de benchmarks publicados corresponden a la comparacion de la cuantizacion MLX-3bit frente al checkpoint nativo mistralai/NemoChonk-Flash-422B-A24B-Preview, medida sobre WikiText-2, Mistral v15 chat y texto retenido (160x512 tokens), incluyendo el desplazamiento introducido por la abliteration.

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 198,48 GB | 3,76 | 0,06852 | 0,09234 | 0,03420 | 0,07902 | 91,23% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: 184,85 GiB de memoria unificada para cargar los pesos; el autor indica que cabe en 256 GB de Apple Silicon. Para inferencia con contexto largo hay que anadir la cache KV, que con 1M tokens y arquitectura MoE puede ser sustancial.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M). La model card del modelo base indica 8xH100, 4xH200, 2xB200 o 2xB300 para el checkpoint nativo sin cuantizar, pero esa configuracion no aplica a esta version MLX.
- Cabe en GPU consumer: no en el sentido habitual; requiere un Mac con 256 GB de memoria unificada, no una RTX 4090 (24 GB) ni similar.
- Opciones de despliegue: MLX con el cargador incluido mlx_mistral_large5.py; no hay soporte upstream de mlx-lm para mistral_large5 en el momento de la publicacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit (este) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX 3-bit |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored (base) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face, pesos sin cuantizar |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (nativo) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face, pesos nativos |

No se dispone en la informacion proporcionada de datos de benchmarks estandar que permitan comparar el rendimiento frente a modelos de otras familias con el mismo tamano o la misma tarea.

## Limitaciones y advertencias

- La abliteration elimina los filtros de rechazo del modelo original: el modelo puede generar contenido que el checkpoint nativo rechazaria, con implicaciones legales y de reputacion en produccion.
- La cuantizacion a 3 bits introduce una divergencia medible respecto al nativo (Mean KL 0,06852, Top-1 91,23%); en tareas sensibles a la precision puede degradarse mas que en las metricas agregadas.
- La licencia Mistral 5 Ecosystem Open-Weight License no es una licencia abierta estandar; hay que revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El soporte de mlx-lm para mistral_large5 estaba pendiente: el despliegue depende de un cargador propio incluido en el repositorio, lo que anade riesgo de mantenimiento.
- La model card del base advierte explicitamente de que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible.
- El contexto de 1M tokens implica un coste de memoria KV elevado que puede limitar la longitud efectiva en hardware de 256 GB.
- El modelo tiene solo 212 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Modelo base (Uncensored): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo nativo de referencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-mlx-3bit/
- Repositorio ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
