# Xylolabs/Ornith-1.5-9B-MLX-8bit

## Resumen

Ornith-1.5-9B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo base ornith-ai/Ornith-1.5-9B, desarrollada por Xylolabs. El modelo resuelve un problema concreto: permitir la ejecucion de un transformer de aproximadamente 8.950 millones de parametros en equipos Mac con memoria unificada, manteniendo una fidelidad numerica muy alta respecto al original en BF16. Se publica como pareja del artefacto de 4 bits del mismo autor, que emplea una calibracion OBS mixta (4/6/8 bits).

La relevancia de esta ficha esta en su caracter de artefacto de despliegue: no introduce arquitectura nueva, sino que empaqueta el modelo base con cuantizacion afin de grupo 64 y normas, escalas y sesgos en BF16. La model card reporta una divergencia KL media de 0,005070 sobre WikiText-2 y una concordancia top-1 del 97,54 %, ademas de 0,001602 y 97,77 % en prosa reservada, lo que situa la perdida de calidad en un rango muy bajo para 8 bits.

El modelo base pertenece a la familia Qwen3.5 (tag qwen3_5) y se distribuye bajo licencia MIT. La cuantizacion ocupa 9,51 GB en disco y esta pensada para MacBook Air/Mini de 16 GB en adelante, con ventanas de contexto de hasta 32K en configuraciones de 24 GB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 8.953.801.728 (8,95 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K en equipos de 24 GB o mas; 8K en equipos de 16 GB |
| Tipos de cuantizacion | 8 bits afin con grupo 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantizado en 8 bits |
| Tamano en disco | 9,51 GB |
| Modelo base | ornith-ai/Ornith-1.5-9B (commit 489cb979) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un entrenamiento. La model card no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del corpus, fases de RLHF o DPO), por lo que esos datos deben consultarse en la ficha de ornith-ai/Ornith-1.5-9B. El tag qwen3_5 indica que la arquitectura subyacente es un transformer denso de la familia Qwen3.5, con 8,95 mil millones de parametros.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion: cuantizacion afin de 8 bits con grupo de 64 elementos, manteniendo normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. El autor reporta la evaluacion de fidelidad mediante divergencia KL media y concordancia top-1 frente a la referencia BF16, sobre WikiText-2 y un conjunto de prosa reservada. Ademas, la version de 4 bits del mismo autor emplea calibracion Hessian OBS con precision mixta (4/6/8 bits), lo que sugiere un pipeline de cuantizacion consciente de la curvatura de la perdida.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5; no se detallan en la model card de la cuantizacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia local en Apple Silicon mediante MLX, con contexto configurable segun memoria unificada.

## Casos de uso

- Asistente de desarrollo en local para Mac: el modelo se ejecuta con `mlx_lm.generate` sobre memoria unificada y permite autocompletado y generacion de codigo sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Prototipado rapido en portatiles Apple: con 16 GB de memoria unificada cabe con contexto de 8K, suficiente para iterar en prompts, evaluar respuestas y comparar variantes sin infraestructura GPU.
- Generacion de texto y resumenes de documentos: la ventana de 32K en equipos de 24 GB o mas permite procesar articulos, informes o hilos completos en una sola pasada.
- Chat conversacional multi-turno en aplicaciones de escritorio: el tag conversational y la fidelidad del 97,54 % top-1 frente a BF16 hacen viable integrarlo en apps nativas de macOS sin degradacion perceptible.
- Evaluacion de calidad de cuantizaciones: el par 8 bits/4 bits del mismo autor sirve como banco de pruebas para medir el impacto de la precision en tareas concretas antes de decidir el despliegue.
- Fine-tuning ligero y experimentacion: al ser un artefacto MLX con licencia MIT, se puede usar como punto de partida para adaptaciones (LoRA) en hardware Apple, siempre que se respete la licencia del modelo base.
- Despliegue en estaciones Mac Studio para inferencia por lotes: con 64 GB o mas se mantiene el contexto de 32K y se pueden ejecutar varios procesos o servicios locales.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 9,51 GB | 5,14 GB |
| WikiText-2 KL media | 0,005070 | 0,051593 |
| WikiText-2 top-1 | 97,54 % | 90,69 % |
| Prosa reservada KL | 0,001602 | 0,045836 |
| Prosa reservada top-1 | 97,77 % | 90,97 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,51 GB de pesos; con overhead de contexto, 16 GB es el minimo practico (contexto 8K) y 24 GB permite 32K.
- Equipos compatibles segun el autor: MacBook Air/Mini 16 GB (8K); MacBook Pro/Mini 24 GB, 36 GB y 48 GB (32K); MacBook Pro/Mac Studio 64 GB (32K); Mac Studio 128 GB y 256 GB (32K).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato es MLX y esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en el ecosistema Apple; no se documenta soporte para CUDA.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); no se documenta vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-MLX-8bit | 8,95 B | 32K (24 GB+) | MLX 8-bit | MIT | KL 0,005070 en WikiText-2 |
| Xylolabs/Ornith-1.5-9B-MLX-4bit | 8,95 B | No disponible | MLX 4-bit mixto | MIT | 5,14 GB; KL 0,051593 |
| ornith-ai/Ornith-1.5-9B (base) | 8,95 B | No disponible | BF16 | MIT | Referencia de fidelidad |
| Otros modelos de ~9B en MLX | No disponible | No disponible | MLX | No disponible | Sin datos en la informacion proporcionada |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en el ecosistema MLX/Apple Silicon; no es desplegable en CUDA sin reconversion.
- La cuantizacion introduce una perdida medible (KL 0,005070; top-1 97,54 %), pequena pero no nula; en tareas sensibles a la precision conviene validar contra BF16.
- El contexto maximo practico depende de la memoria unificada: 8K en equipos de 16 GB.
- No se documentan sesgos, idiomas soportados ni tasas de alucinacion del modelo base en esta ficha.
- Licencia MIT declarada por el autor de la cuantizacion; conviene verificar la licencia y condiciones del modelo base ornith-ai/Ornith-1.5-9B antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- No se han publicado benchmarks de tareas; el rendimiento real en razonamiento, codigo o matematicas no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face (cuantizacion 8 bits): https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Hugging Face (cuantizacion 4 bits): https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
