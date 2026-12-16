# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-3.9GB es una cuantizacion extrema del modelo base `thinkingmachines/Inkling-2-Mini`, un modelo MoE de 26.4B parametros totales con 5.4B activos, compilado por el usuario `shinmegamiboson` mediante el metodo LookAtMyQuant v4. El resultado ocupa 3.846 GB de pesos de texto (1.18 bits por parametro, frente a los 18.89 GB originales en BF16) mas una torre de vision BF16 intacta de 636.6 MB, para un total de 4.483 GB en disco. El modelo base emplea un bucle recurrente de tres pasadas sobre las capas 6-17, con 48 visitas logicas de capa.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de 26.4B parametros en hardware de consumo, incluyendo Apple Silicon y GPUs NVIDIA, a costa de una degradacion medible pero acotada en la divergencia KL respecto al profesor BF16. El autor reporta una KL de 0.2590 nats/token en ingles general y 0.3935 nats/token en 13 idiomas, con decodificacion especulativa sin perdida mediante un drafter DSpark de 179 MB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle recurrente de tres pasadas sobre capas 6-17; 48 visitas logicas de capa; torre de vision BF16 separada |
| Parametros totales | 26.4B (texto); torre de vision BF16 adicional de 636.6 MB |
| Parametros activos | 5.4B (a traves de 48 visitas logicas de capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v4 (RCO + QAD de 160 pasos); 1.18 bits por parametro en texto; torre de vision en BF16; drafter DSpark en 4 bits |
| Idiomas soportados | ingles y multilingue (13 idiomas evaluados en la KL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime LookAtMyQuant, libreria `trellis`) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer MoE con un mecanismo de bucle recurrente: las capas 6 a 17 se visitan tres veces, acumulando 48 visitas logicas de capa con 5.4B parametros activos sobre 26.4B totales. La cuantizacion LookAtMyQuant v4 compila el modelo desde una biblioteca candidata compartida de 24 capas y 48 visitas, calibrada sobre secuencias verificadas de prosa en ingles, codigo, 13 idiomas y trazas de razonamiento on-policy. En las tres pasadas del bucle recurrente, cada capa fisica acumula curvatura Hessiana a lo largo de las tres visitas en lugar de aproximarla solo desde la pasada cero, y la optimizacion Rate-Constrained Optimization asigna anchos de bit conjuntamente entre embeddings, proyecciones de atencion, cabeza de salida y buckets de expertos bajo un limite exacto de bytes de texto.

Por debajo de 2 bits por parametro, las tres pasadas del bucle amplifican la deriva de la cuantizacion post-entrenamiento pura. Para compensarlo, el autor aplica 160 pasos de destilacion de vocabulario completo sin coste en bytes (`qad_spine`) sobre los parametros continuos de la espina dorsal (normas, consultas residuales, compuertas de mensaje entre pasadas y convoluciones cortas), routers MoE acotados en L2 y escalas de fila FP16 existentes, sin modificar ningun codigo de peso cuantizado ni anadir bytes a los `.safetensors` distribuidos. La torre de vision BF16 se preserva sin tocar.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con modo de pensamiento de alto esfuerzo.
- Capacidad multimodal limitada a vision: la torre BF16 intacta mantiene 4 de 4 aciertos en preguntas visuales segun el autor.
- Soporte de tool calling y uso agentico (clase `tools` y clase `agentic` evaluadas en la KL por clase).
- Generacion de codigo (clase `code` con la mayor divergencia KL de las seis clases: 0.3426 nats/token).
- Capacidades multilingues en 13 idiomas, aunque la model card declara `en` como idioma principal.
- Decodificacion especulativa sin perdida con el drafter DSpark de 4 bits (179 MB).
- Ejecucion en Apple Silicon (MLX) y NVIDIA CUDA (Triton) mediante el runtime LookAtMyQuant.

## Casos de uso

- Razonamiento matematico de cadena larga en local: el modelo permite resolver problemas tipo AIME o MATH-500 en un portatil o estacion de trabajo sin GPU de datacenter, con modo de pensamiento activado y hasta 8.192 tokens de techo.
- Asistente de codigo en estaciones de desarrollo: con 3.9 GB de pesos de texto, cabe junto a un IDE en una GPU de consumo; la clase `code` tiene la mayor KL (0.3426 nats/token), por lo que conviene validar la salida en pipelines de CI/CD antes de fusionar.
- Agentes con tool calling en entornos con memoria limitada: la clase `tools` presenta una KL de 0.3003 nats/token, aceptable para orquestacion de llamadas a funciones en flujos multi-paso.
- Analisis de imagenes en local: la torre de vision BF16 intacta permite responder preguntas visuales sin cargar el modelo completo en BF16, util para inspeccion de capturas o documentos en equipos Apple Silicon.
- Servicio multilingue de bajo coste: con KL de 0.3935 nats/token en 13 idiomas, es viable para atencion al cliente o resumen en varios idiomas en hardware modesto, aunque el ingles es el idioma declarado oficialmente.
- Evaluacion e investigacion de cuantizacion: el modelo sirve como referencia reproducible para estudiar el impacto de la cuantizacion sub-2-bit en arquitecturas MoE recurrentes, con la suite de KL por clase ya publicada.
- Despliegue edge en Apple Silicon: el runtime MLX y el drafter DSpark permiten chat interactivo en Mac con memoria unificada, sin dependencia de CUDA.

## Benchmarks y rendimiento

El autor publica divergencia KL respecto al profesor BF16 (nats/token) para distintas compilaciones LookAtMyQuant v4:

| Build | Tamano texto (GB) | Bits/param | KL ingles general | KL 13 idiomas | KL 6 clases | KL thinking |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18.89 | 5.80 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| LookAtMyQuant 12.8 GB | 12.739 | 3.91 | 0.0106 | 0.0159 | 0.0597 | 0.0101 |
| LookAtMyQuant 11.2 GB | 11.159 | 3.42 | 0.0166 | 0.0243 | 0.0741 | 0.0151 |
| LookAtMyQuant 8.9 GB | 8.849 | 2.72 | 0.0348 | 0.0497 | 0.0930 | 0.0296 |
| LookAtMyQuant 5.4 GB | 5.378 | 1.65 | 0.1169 | 0.1657 | 0.1591 | 0.1107 |
| LookAtMyQuant 4.7 GB | 4.716 | 1.45 | 0.1735 | 0.2518 | 0.1987 | 0.1506 |
| Este archivo (3.9 GB) | 3.846 | 1.18 | 0.2590 | 0.3935 | 0.2467 | 0.2469 |

Desglose de la KL por clase en el build de 3.9 GB: razonamiento 0.1450, multilingue 0.2405, prosa 0.2082, agentico 0.2438, codigo 0.3426 y tool calling 0.3003 nats/token.

El autor tambien reporta resultados de la suite de evaluacion de 1.206 items con pensamiento de alto esfuerzo (techo de 8.192 tokens, temperatura 1.0) para el build de 5.4 GB frente a la version v5: 938/1.206 resueltos (77.8%) frente a 766/1.206 (63.5%), con AIME de 10.0% a 48.3%, GPQA de 18.7% a 46.0%, MATH-500 de 62.0% a 77.5%, MMLU-Pro de 58.0% a 74.5% y recall multi-needle de 16K de 14/16 a 16/16. Estos datos corresponden al build de 5.4 GB, no al de 3.9 GB, y no se han publicado resultados equivalentes para este ultimo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.5 GB para pesos de texto y vision en disco; el runtime anade cache KV y buffers de trabajo, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y Triton via runtime LookAtMyQuant; Apple Silicon con memoria unificada via MLX.
- Cabe en GPU de consumo: si, dado el tamano de 3.9 GB de pesos de texto; el autor no especifica modelos concretos de GPU de consumo validados.
- Opciones de despliegue: runtime `lookatmyquant` (instalacion via `pip install` desde el repositorio GitHub del autor), con soporte MLX en Apple Silicon y CUDA en NVIDIA; decodificacion especulativa con el drafter DSpark (`shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant 3.9 GB | 26.4B totales, 5.4B activos | no disponible | Apache 2.0 | Hugging Face, runtime LookAtMyQuant |
| Inkling-2-Mini-LookAtMyQuant 5.4 GB | 26.4B totales, 5.4B activos | no disponible | Apache 2.0 | Hugging Face, runtime LookAtMyQuant |
| Inkling-2-Mini-LookAtMyQuant 8.9 GB | 26.4B totales, 5.4B activos | no disponible | Apache 2.0 | Hugging Face, runtime LookAtMyQuant |
| Inkling-2-Mini (BF16 original) | 26.4B totales, 5.4B activos | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. La comparativa se limita a las distintas compilaciones LookAtMyQuant del mismo modelo base, donde el build de 3.9 GB es el mas compacto a costa de una KL mayor (0.2590 frente a 0.0106 nats/token del build de 12.8 GB en ingles general).

## Limitaciones y advertencias

- La cuantizacion a 1.18 bits por parametro introduce una divergencia KL de 0.2590 nats/token en ingles general y 0.3935 en 13 idiomas; la clase de codigo es la mas afectada (0.3426 nats/token), por lo que la calidad en generacion de codigo puede degradarse de forma apreciable.
- Los benchmarks de la suite de 1.206 items (AIME, GPQA, MATH-500, MMLU-Pro) se publicaron para el build de 5.4 GB, no para este build de 3.9 GB; no hay resultados de tareas downstream para este archivo concreto.
- La model card declara `en` como idioma y anade `multilingual` en tags; el soporte multilingue se evalua solo mediante KL, sin benchmarks de tareas por idioma.
- La licencia Apache 2.0 cubre este repositorio, pero la licencia del modelo base `thinkingmachines/Inkling-2-Mini` no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- El runtime requerido es `lookatmyquant` version 0.8.7 o superior, con dependencias CUDA/Triton o MLX; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- La decodificacion especulativa sin perdida depende del drafter DSpark externo (179 MB); sin el, el rendimiento puede ser menor.
- La longitud de contexto no esta especificada; el autor menciona pruebas de recall multi-needle a 16K, pero no confirma el contexto maximo oficial.
- La torre de vision se mantiene en BF16 y anade 636.6 MB al total en disco (4.483 GB), por encima de los 3.846 GB de pesos de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build LookAtMyQuant 12.8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build LookAtMyQuant 11.2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build LookAtMyQuant 8.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build LookAtMyQuant 5.4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build LookAtMyQuant 4.7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
