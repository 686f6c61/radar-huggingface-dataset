# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit

## Resumen
NemoChonk-Flash-422B-A24B-Preview-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Mistral 5 Flash Preview (familia NemoChonk), un transformer de tipo mixture-of-experts (MoE) con 422,1B de parametros totales y 24,1B activos por token. El modelo original fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, y esta orientado a cargas de trabajo agente y de programacion con ventana de contexto de 1M de tokens y entrada multimodal (texto e imagen).

Esta version concreta la publica Xylolabs para Apple Silicon: mantiene los expertos enrutados en MXFP4 nativo (bit-exact, `group_size=32`), cuantiza las proyecciones de texto no enrutadas a 8 bits afines calibrados (`group_size=64`) y deja los pesos de vision en BF16, lo que da un repositorio de 236,54 GB y 4,48 bits por peso. Es relevante porque permite ejecutar un modelo frontera de 422B en hardware Apple con Metal, algo que hasta ahora requeria nodos de 8xH100 o 4xH200 en su forma original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), `mistral_large5` |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 4-bit: MXFP4 en expertos enrutados (`group_size=32`), 8-bit affine calibrado en proyecciones de texto no enrutadas (`group_size=64`), BF16 en vision |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | safetensors (MLX), tokenizer `tekken.json` |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Tamano del repositorio | 236,54 GB (4,48 bpw) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 422,1B de parametros totales y 24,1B activos por token, disenado para equilibrar inteligencia frontera, velocidad y coste en produccion. Fue preentrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La cuantizacion de Xylolabs aplica una estrategia mixta: los expertos enrutados conservan el formato OCP MXFP4 nativo sin perdida (bit-exact), las proyecciones de texto no enrutadas se cuantizan a 8 bits afines con calibracion, y los pesos de vision permanecen en BF16. Como `mlx-lm` aun no soporta `mistral_large5`, el repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) para Apple Silicon.

## Capacidades
- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables por peticion (low, high, max).
- Programacion y tareas agente: la model card destaca fortaleza especifica en cargas agenticas y de codigo, incluido uso de herramientas multi-paso y tareas de horizonte largo.
- Entrada multimodal: acepta texto e imagen y produce texto.
- Ventana de contexto de 1M de tokens para documentos largos y sesiones agenticas extendidas.
- Uso de herramientas y function calling en flujos multi-paso.
- Tokenizer n4-v6 con ~262k entradas de vocabulario.

## Casos de uso
- Copiloto de programacion: el modelo puede integrarse en IDE o pipelines de revision de codigo, aprovechando su fortaleza declarada en codigo y su capacidad de tool calling para consultar repositorios, ejecutar tests y proponer parches en varios pasos.
- Flujos agenticos de horizonte largo: con 1M de tokens de contexto y esfuerzo de razonamiento configurable, es adecuado para agentes que mantienen estado durante sesiones extensas de automatizacion (navegacion, extraccion, orquestacion de APIs).
- Analisis de documentos extensos: informes, contratos o bases de codigo que superan la ventana de modelos de 128k-200k pueden procesarse en una sola pasada sin troceado agresivo.
- Procesamiento de documentos con imagenes: al aceptar imagen y texto, sirve para extraccion de informacion de capturas, diagramas o paginas escaneadas combinadas con instrucciones textuales.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y llamadas a herramientas internas (consultas de pedidos, estado de tickets) gracias al contexto de 1M tokens y al soporte de function calling.
- Generacion aumentada por recuperacion (RAG) a gran escala: el contexto de 1M tokens permite inyectar muchos fragmentos recuperados sin reordenacion agresiva, util en busqueda empresarial sobre corpus amplios.
- Evaluacion y prototipado en Apple Silicon: al estar cuantizado en MLX, permite probar un modelo frontera de 422B en estaciones Mac con Metal antes de desplegarlo en infraestructura GPU.

## Benchmarks y rendimiento
La model card de la cuantizacion publica metricas de fidelidad frente a la referencia nativa MXFP4 + BF16 (WikiText-2, Mistral v15 chat y texto reservado, 160x512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,54 GB | 4,48 | 0,00271 | 0,00268 | 0,00169 | 0,00375 | 98,16% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantizacion.

## Requisitos de hardware
- VRAM/unified memory estimada para inferencia: el repositorio pesa 236,54 GB, por lo que se necesita al menos esa cantidad de memoria unificada en Apple Silicon, mas overhead de KV cache (que crece con el contexto; a 1M tokens es considerable).
- Hardware objetivo de esta cuantizacion: Apple Silicon con Metal (Mac Studio/ Mac Pro con memoria unificada de 256 GB o superior). La model card del modelo base indica 8xH100, 4xH200, 2xB200 o 2xB300 para la version sin cuantizar.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en Mac con 64-128 GB de memoria unificada.
- Opciones de despliegue: MLX con el cargador incluido `mlx_mistral_large5.py` (requiere `mlx`, `mistral-common` y `huggingface-hub`). No hay soporte upstream en `mlx-lm` en el momento de publicar la ficha; vLLM, llama.cpp, Ollama o TGI no estan documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-MLX-4bit (esta ficha) | 422,1B totales / 24,1B activos | 1M | texto + imagen | Mistral 5 Ecosystem Open-Weight License | Hugging Face, MLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | 1M | texto + imagen | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de otros proveedores para establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- La model card del modelo base indica explicitamente que no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican las precauciones habituales en modelos de lenguaje de gran escala.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue mas alla de lo que indique el modelo base.
- Licencia "Mistral 5 Ecosystem Open-Weight License": es una licencia `other` con condiciones propias; es necesario revisar `LICENSE.md` antes de uso comercial.
- Esta cuantizacion es especifica de Apple Silicon (MLX + Metal) y depende de un cargador propio incluido en el repositorio; no hay soporte upstream en `mlx-lm` ni en frameworks GPU habituales.
- El requisito de memoria (~236,54 GB solo de pesos) limita el despliegue a equipos de gama muy alta; el KV cache para 1M de tokens anade requisitos adicionales no documentados.
- La cuantizacion introduce una divergencia media KL de 0,00271 y una concordancia top-1 del 98,16% frente a la referencia; en tareas sensibles a precision conviene validar con prompts propios.
- El recuento de parametros indicado por la plataforma no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-4bit/
- MLX (ml-explore): https://github.com/ml-explore/mlx
- Repositorio de assets/calibracion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit/blob/main/LICENSE.md
