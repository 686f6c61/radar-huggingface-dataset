# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit

## Resumen

Qwen2.5-14B-Instruct-1M-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct-1M, publicada por Xylolabs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer decoder-only de 14.770 millones de parametros entrenado para instrucciones con una ventana de contexto extendida hasta 1 millon de tokens. Esta version concreta traduce los pesos originales en BF16 a un esquema de cuantizacion afina de 8 bits (grupo de 64, normas, escalas y sesgos en BF16) optimizado para ejecutarse sobre Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha radica en que permite desplegar un modelo de 14B con contexto de un millon de tokens en hardware de consumo Apple (desde 24 GB de memoria unificada), algo inviable con los pesos BF16 originales. Xylolabs documenta una divergencia KL media de 0,001633 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 97,74%, lo que situa la perdida de calidad por cuantizacion en un rango muy bajo.

Se trata de un artefacto de inferencia, no de un modelo entrenado desde cero: no aporta capacidades nuevas respecto al original, sino una via de ejecucion eficiente en macOS. El repositorio ocupa 15,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), cuantizacion MLX afina de 8 bits |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; en la tabla de hardware del autor se documenta hasta 32K segun memoria (8K con 24 GB) |
| Tipos de cuantizacion | 8-bit affine, grupo de 64, normas/escalas/sesgos en BF16; existe variante hermana de 4 bits con mezcla 4/6/8-bit OBS |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen2.5 es multilingue, pero no se detalla aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repositorio | 15,7 GB |
| Modelo base | Qwen/Qwen2.5-14B-Instruct-1M (commit 620fad32) |
| Fecha de publicacion | 2026-12-03 |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una conversion de pesos. El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only denso de 14.770 millones de parametros, afinado para seguir instrucciones y con soporte de contexto largo hasta 1 millon de tokens. La model card no detalla la composicion del dataset de entrenamiento del modelo original ni si hubo fases de RLHF o DPO; esa informacion corresponde a la documentacion oficial de Qwen, no a este repositorio.

La innovacion tecnica de esta version es el proceso de cuantizacion. Los pesos se transforman a un esquema afina de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16 para preservar estabilidad numerica. El autor reporta que la variante hermana de 4 bits emplea calibracion Hessian OBS con mezcla de precisiones (4/6/8 bits), mientras que esta version de 8 bits es uniforme. La evaluacion de fidelidad se hace contra la referencia BF16 mediante divergencia KL y concordancia top-1 sobre WikiText-2 y prosa reservada, lo que constituye una validacion cuantitativa poco habitual en cuantizaciones comunitarias.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Qwen2.5-14B-Instruct.
- Razonamiento de multiples pasos y contexto muy largo: el modelo base admite hasta 1 millon de tokens, aunque la tabla de hardware del autor limita el contexto practico a 8K-32K segun la memoria disponible.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen2.5-Instruct.
- Soporte multilingue: no documentado en esta model card; depende del modelo base.
- Tool calling y function calling: no documentado explicitamente en esta ficha; debe verificarse contra la documentacion del modelo base.
- Capacidades de agente y razonamiento multi-turno: no documentadas aqui.
- No incluye vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Procesamiento de documentos largos en local: con 32K de contexto en un Mac de 36 GB o mas, se pueden resumir o extraer informacion de contratos, informes o expedientes sin enviar datos a la nube, gracias a la ventana extendida del modelo base.
- Asistente de codigo en el portatil: integrado via mlx_lm en un MacBook Pro, permite autocompletar y explicar codigo en local con 8 bits y una perdida de calidad marginal (97,74% de concordancia top-1).
- Analisis de repositorios completos: la ventana de hasta 1M tokens del modelo base permite cargar varios ficheros de un proyecto y hacer preguntas cruzadas, aunque en la practica conviene limitarse a 32K por memoria.
- Prototipado de chatbots sin GPU dedicada: un Mac mini de 24 GB puede ejecutar el modelo con contexto de 8K, suficiente para pruebas de concepto de atencion al cliente o asistentes internos.
- Investigacion sobre cuantizacion: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de la cuantizacion de 8 bits en modelos de 14B.
- Generacion de resumenes y traduccion en flujos offline: en entornos con requisitos de privacidad (sanidad, legal, defensa) donde no se permite salida a internet, el modelo corre integramente en el dispositivo.
- Evaluacion comparativa de variantes: al existir una version hermana de 4 bits (8,54 GB) y esta de 8 bits (15,69 GB), permite medir el compromiso entre memoria y calidad en el mismo hardware.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo incluye metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (esta version) | 15,69 GB | 0,001633 | 97,74% | 0,000921 | 98,21% |
| MLX 4-bit OBS (hermana) | 8,54 GB | 0,056638 | 90,77% | 0,019256 | 93,36% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: el repositorio pesa 15,7 GB; el autor documenta los siguientes escenarios.
- MacBook Pro / Mac mini con 24 GB: cabe la version 8-bit con contexto de 8K.
- MacBook Pro / Mac mini con 36 GB o mas: contexto de 32K.
- MacBook Pro / Mac Studio con 48, 64, 128 o 256 GB: contexto de 32K documentado (el limite practico puede ser mayor, pero no esta validado por el autor).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. Para CUDA habria que recurrir a los pesos originales o a otras cuantizaciones (GGUF, AWQ, GPTQ).
- Opciones de despliegue: `mlx_lm.generate` (documentado en la model card); tambien es compatible con el ecosistema MLX (mlx_lm.server, mlx-lm en Python). No hay soporte nativo de vLLM, TGI, llama.cpp u Ollama para este formato concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14,77B | 1M (32K practico documentado) | MLX 8-bit, Apple Silicon | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14,77B | 1M (practico menor) | MLX 4-bit mixto, Apple Silicon | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct-1M (original) | 14,77B | 1M | BF16 safetensors, GPU CUDA o Apple | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros fabricantes (Llama 3.1 8B, Mistral Nemo 12B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: introduce una divergencia medible frente al BF16 (KL 0,001633 en WikiText-2), pequena pero no nula. Para tareas de alta precision puede ser preferible el modelo original.
- El contexto practico documentado por el autor es de 32K como maximo, muy por debajo del 1M teorico del modelo base; no hay validacion de contextos mayores en esta version.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU convencional sin reconvertir los pesos.
- Riesgo de alucinacion inherente al modelo base: no se han publicado evaluaciones de factualidad especificas para esta cuantizacion.
- Idiomas soportados no documentados en la model card; no se puede garantizar el comportamiento multilingue sin pruebas propias.
- Sesgos: no documentados en esta ficha; hereda los del modelo base Qwen2.5, que no se detallan aqui.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y las condiciones de atribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes de calidad.
- La fecha de creacion (2026-12-03) es posterior a la fecha actual de muchos entornos; verificar la integridad del artefacto antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Variante hermana de 4 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
