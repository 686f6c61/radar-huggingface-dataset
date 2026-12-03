# RTorney/Inkling-2-Mini-Kurhah3090-GGUF

## Resumen

Inkling-2-Mini-Kurhah3090-GGUF es una familia de cuantizaciones GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el desarrollador independiente RTorney (Ruben Torney) bajo licencia Apache-2.0. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 26.070.390.272 parametros totales, orientado a generacion de texto, razonamiento agentico y tareas de ingenieria de software. La aportacion de esta publicacion no es el modelo en si, sino un conjunto de pesos cuantizados ajustados especificamente al hardware de una unica NVIDIA RTX 3090 (24 GB de VRAM, arquitectura Ampere SM 86), con variantes que priorizan la fidelidad respecto al BF16 original o la velocidad y la longitud de contexto.

La publicacion incluye tres artefactos principales: una variante "Tier 1" de 15,46 GiB con cuantizacion NativeNVFP4-Q5K-Q8 y un factor K=8, una variante "Tier 2" de 11,32 GiB con CoreNVFP4-K46-UMoLT y factores K=6 y K=4, y un drafter especulativo bilingue de 384 MiB (dspark-NativeNVFP4-K8-Bilingual-Q8_0) disenado para emparejarse con las dos anteriores. El autor reporta que la variante Tier 1 mantiene una divergencia KL de 0,00610 frente al modelo oficial en BF16-NVFP4, con un 97,47 % de coincidencia en Top-1, y que permite cache KV exacta en q8_0 de hasta 640k tokens en una sola RTX 3090.

El interes practico de esta ficha es que demuestra un patron de despliegue local de un MoE de 26B parametros en hardware de consumo, con decodificacion especulativa integrada y metricas de coste electrico comparadas con una API en la nube. Es relevante para desarrolladores que quieran ejecutar agentes de codigo o asistentes multi-turno sin depender de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, segun etiquetas del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con cache KV exacta en q8_0 en la variante Tier 2; hasta 640k en la variante Tier 1 en una RTX 3090 |
| Tipos de cuantizacion | GGUF con esquemas NativeNVFP4-Q5K-Q8 (Tier 1) y CoreNVFP4-K46-UMoLT con K=6 y K=4 (Tier 2); drafter en Q8_0 |
| Idiomas soportados | no disponible en la metadata; el drafter se describe como bilingue (ingles y frances) ademas de codigo, edicion y tool calling |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo para el conteo de parametros del modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio (moe, inkling2). El autor de la cuantizacion no documenta el numero de capas, la dimension oculta, el numero de expertos ni el numero de parametros activos por token, por lo que esos datos no estan disponibles en la informacion proporcionada. Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del corpus ni si el modelo base paso por fases de RLHF o DPO.

La innovacion tecnica de esta publicacion reside en la capa de cuantizacion y en el drafter especulativo. El autor aplica esquemas propietarios denominados NativeNVFP4 y CoreNVFP4 con factores K (K=8, K=6, K=4) que controlan el compromiso entre fidelidad y tamano, y anade UMoLT en la variante Tier 2. Sobre esa base se acopla un drafter DSpark bilingue de 384 MiB entrenado para decodificacion especulativa, lo que permite generar varios tokens por paso del modelo grande. El autor reporta velocidad de prefill de 2.939 tok/s en la Tier 1 y hasta 3.934 tok/s en la Tier 2 con K=4 sobre una RTX 3090, y de 9.016 a 11.918 tok/s en una RTX PRO 6000 Blackwell (sm_120). No se documenta el proceso de calibracion ni el dataset usado para el drafter.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contexto muy largo (hasta 1M tokens en la variante Tier 2).
- Razonamiento agentico y resolucion de tareas de ingenieria de software en varios pasos, segun el benchmark OpenCode de 10 tareas del autor (bugfix en Python, refactor multi-fichero, pruebas unitarias, resolución de grafos, scraping FinOps en HTML, landing page oscura verificada en Chrome headless, analitica SQLite, forense de logs en Bash, memo FinOps en frances y un Mini-Minecraft 3D en voxels).
- Tool calling y function calling, con una tasa de acierto reportada del 100 % en acc1 para el drafter bilingue.
- Generacion y edicion de codigo, incluyendo tareas de edicion (metrica "edit" del drafter con valores de 335,3 a 388,3 tok/s).
- Capacidades bilingues ingles-frances en el drafter, ademas de codigo, edicion y herramientas.
- Decodificacion especulativa integrada mediante el drafter DSpark, que acelera la generacion en produccion local.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue detras de APIs compatibles con OpenAI.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agente de codigo en local para un unico desarrollador: la variante Tier 1 permite ejecutar tareas de bugfix y refactor multi-fichero en una RTX 3090 con una tasa de exito del 90 % en el benchmark OpenCode del autor, sin coste por token y con datos que no salen de la maquina.
- Asistente de atencion al cliente con contexto largo: gracias a la cache KV exacta de hasta 640k tokens (Tier 1) o 1M (Tier 2), el modelo puede mantener historiales de conversacion muy extensos o adjuntar documentacion completa de producto sin truncar.
- Procesamiento de documentacion tecnica y contratos: la ventana de 1M tokens permite ingerir manuales, normativas o expedientes completos y hacer preguntas sobre ellos en una sola pasada, con cuantizacion Tier 2 para maximizar contexto a costa de algo de fidelidad.
- Automatizacion de tareas de FinOps y analitica: el benchmark del autor incluye scraping de costes, analitica SQLite y memorandos financieros, lo que sugiere su uso en pipelines internos de reporting donde el coste electrico (0,0073 EUR por tanda de 10 tareas) es marginal frente a una API cloud.
- Generacion de tests y mutacion: la tarea de "unit tests + mutant killing" del benchmark OpenCode encaja con un uso en CI/CD donde el modelo propone pruebas y verifica mutantes antes de fusionar.
- Despliegue de agentes multi-paso en estaciones de trabajo con GPU consumer: con el drafter DSpark acoplado, el modelo puede sostener bucles de razonamiento y tool calling con latencias de 175 a 210 tok/s de media, adecuadas para flujos interactivos.
- Prototipado de asistentes bilingues (ingles-frances) en entornos con requisitos de soberania de datos, usando el drafter bilingue para acelerar la generacion en ambos idiomas.

## Benchmarks y rendimiento

Los datos siguientes proceden del autor de la cuantizacion y se midieron con un protocolo ciego de 100 fragmentos (corpus-eval.txt) contra el modelo oficial en BF16-NVFP4, sobre una unica RTX 3090 de 24 GB.

| Modelo (1x RTX 3090) | Tamano | KLD ciego | Top-1 | Prefill pp2048 | Decodificacion simple | DSpark bilingue en vivo |
|---|---:|---:|---:|---:|---:|---:|
| Oficial BF16-NVFP4 (referencia) | 22,60 GiB | 0,00000 | 100,00 % | 2.504 tok/s | OOM a 4k con drafter | N/A |
| Unsloth UD-Q4_K_XL (llama-server) | 16,42 GiB | 0,00595 | 97,34 % | 1.036 tok/s | 53,4 a 48,0 tok/s (OOM a 128k) | ninguno |
| Kurhah Tier 1 NativeNVFP4-Q5K-Q8 (K=8) | 15,46 GiB | 0,00610 | 97,47 % | 2.939 tok/s | 115,5 a 64,4 tok/s a 640k | 210,7 media / 335,3 edicion |
| Kurhah Tier 2 CoreNVFP4-K46-UMoLT (K=6) | 11,32 GiB | 0,06113 | 92,04 % | 3.428 tok/s | 130,7 a 54,3 tok/s a 1M | 175,6 media / 338,2 edicion |
| Kurhah Tier 2 CoreNVFP4-K46-UMoLT (K=4) | 11,32 GiB | 0,08966 | 90,39 % | 3.934 tok/s | 140,7 a 55,8 tok/s a 1M | 179,2 media / 388,3 edicion |

Benchmark OpenCode de 10 tareas (opencode v2.0.27), con coste electrico medido a 300 W y 0,20 EUR/kWh:

| Modelo (1x RTX 3090) | Tasa de exito | Tiempo total | Throughput efectivo | Electricidad local | Frente a Sonnet en cloud (3/15 USD) |
|---|---:|---:|---:|---:|---:|
| Kurhah Tier 1 NativeNVFP4-Q5K-Q8 (K=8) | 9/10 (90 %) | 438,9 s | 75,4 tok/s | 0,0073 EUR | unas 357 veces mas barato (2,61 USD) |
| Unsloth UD-Q4_K_XL (llama-server) | 7/10 (70 %) | 1.322,1 s | 22,5 tok/s | 0,0228 EUR | unas 115 veces mas barato |
| Kurhah Tier 2 CoreNVFP4-K46-UMoLT (K=6) | 3/10 (30 %) | 685,4 s | 28,7 tok/s | 0,0110 EUR | compromiso agresivo de cuantizacion |
| Kurhah Tier 2 CoreNVFP4-K46-UMoLT (K=4) | 2/10 (20 %) | 746,3 s | 21,4 tok/s | 0,0116 EUR | compromiso agresivo de cuantizacion |

Verificacion en Blackwell (sm_120, RTX PRO 6000 de 96 GB GDDR7): Tier 1 alcanza pp2048 de 9.016,1 tok/s (227,1 ms) con 1.530,8 GB/s de lectura maxima y cache KV q8_0 exacta de 1M tokens (18,49 GB); Tier 2 (K=6 y K=4) alcanza 10.674,7 y 11.918,6 tok/s respectivamente (171,8 ms).

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante Tier 1 ocupa 15,46 GiB de pesos y la Tier 2 11,32 GiB; a ello hay que sumar la cache KV. Con q8_0 exacta, la Tier 1 admite hasta 640k tokens de contexto en 24 GB y la Tier 2 hasta 1.048.576 tokens.
- GPU objetivo principal: una NVIDIA RTX 3090 (24 GB, Ampere SM 86). El autor declara compatibilidad multi-arquitectura CUDA con SM 75, 86, 89 y 120.
- GPU recomendadas: RTX 3090 para el escenario de referencia; RTX PRO 6000 Blackwell (96 GB) verificada con prestaciones muy superiores; el modelo oficial en BF16-NVFP4 (22,60 GiB) provoca OOM a 4k en una 3090 con drafter.
- Cabe en GPU consumer: si, en RTX 3090 y previsiblemente en cualquier GPU con 24 GB o mas; en tarjetas de 16 GB solo cabria la Tier 2 con contexto reducido, extremo no verificado por el autor.
- Opciones de despliegue: llama.cpp / llama-server (usado en las comparativas), endpoints compatibles con OpenAI (etiqueta endpoints_compatible) y el ecosistema GGUF habitual. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: en RTX 3090, prefill de 2.939 a 3.934 tok/s y decodificacion de 115,5 a 140,7 tok/s al inicio del contexto, degradandose hasta 54,3-64,4 tok/s a 640k-1M tokens. Con el drafter DSpark, 175,6-210,7 tok/s de media y 335,3-388,3 tok/s en tareas de edicion. En Blackwell, prefill de 9.016 a 11.918 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto maximo en 1x 3090 | KLD ciego | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kurhah Tier 1 (esta publicacion) | 26,07B totales (MoE) | 640k con KV q8_0 exacta | 0,00610 | 97,47 % | Apache-2.0 | GGUF en Hugging Face |
| Kurhah Tier 2 (esta publicacion) | 26,07B totales (MoE) | 1.048.576 con KV q8_0 exacta | 0,06113 (K=6) / 0,08966 (K=4) | 92,04 % / 90,39 % | Apache-2.0 | GGUF en Hugging Face |
| Inkling-2-Mini oficial BF16-NVFP4 | 26,07B totales (MoE) | OOM a 4k con drafter en 3090 | 0,00000 | 100,00 % | Apache-2.0 | Pesos oficiales |
| Unsloth UD-Q4_K_XL (llama.cpp) | 26,07B totales (MoE) | OOM a 128k | 0,00595 | 97,34 % | Apache-2.0 | GGUF en Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar. Frente a la referencia oficial, la Tier 1 pierde 0,00610 de KLD y 2,53 puntos de Top-1, pero gana viabilidad en 24 GB. Frente a Unsloth UD-Q4_K_XL, la Tier 1 es ligeramente mejor en Top-1 (97,47 % frente a 97,34 %) y muy superior en velocidad y contexto, aunque algo peor en KLD (0,00610 frente a 0,00595).

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor de la cuantizacion y no han sido replicados de forma independiente; deben interpretarse como indicativos.
- Las variantes Tier 2 con K=6 y K=4 degradan mucho el rendimiento agentico: 30 % y 20 % de exito en OpenCode frente al 90 % de la Tier 1, pese a su mayor velocidad de prefill y contexto. No son adecuadas para tareas de codigo complejas.
- El modelo base es un MoE de 26B parametros; los parametros activos y la arquitectura interna no estan documentados en esta publicacion, lo que dificulta estimar costes reales de inferencia en otros hardware.
- La ventana de 1M tokens solo es alcanzable con cache KV q8_0 exacta y en configuraciones de VRAM muy concretas; en GPUs de 16 GB o menos el contexto efectivo sera mucho menor.
- El drafter DSpark esta entrenado para ingles, frances, codigo, edicion y tool calling; el rendimiento fuera de esos dominios no esta verificado.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la documentacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion ni sobre la calidad de las cuantizaciones agresivas.
- El repositorio tiene 0 likes y 886 descargas en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.
- La fecha de creacion indicada (2026-12-02) es futura respecto al momento habitual de consulta; conviene verificar la vigencia de los artefactos antes de desplegarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Inkling-2-Mini-Kurhah3090-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://rubentorney.com
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs tecnicos, repositorios de codigo ni demos adicionales.
