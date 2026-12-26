# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF es una cuantizacion GGUF de precision mixta del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de arquitectura mixture-of-experts (MoE) de 422.1B parametros totales y 24.1B activos, con una ventana de contexto de 1M tokens y soporte multimodal de entrada (texto e imagen). Fue preentrenado conjuntamente por Mistral y NVIDIA a traves de la Nemotron Coalition.

La contribucion de esta ficha es la cuantizacion: Xylolabs aplica asignacion de precision basada en Fisher-KL y refinamiento discreto de pesos (GSQ-RCO) sobre los 72 tensores de expertos MoE enrutados, generando cuatro variantes (Q3_K_XL, IQ3_XXS, IQ2_XS e IQ2_XXS) que comprimen los pesos nativos BF16 + OCP MXFP4 hasta 124.7 GB en el caso mas agresivo, permitiendo ejecutar un modelo de frontera en hardware con ~140 GB de memoria combinada.

Es relevante porque reduce el coste de despliegue de un MoE de 422B a formatos consumibles en estaciones de trabajo con H200 o configuraciones multigpu, manteniendo un acuerdo top-1 del 84-91% frente a las log-probabilities de referencia en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 72 tensores de expertos enrutados |
| Parametros totales | 422.234.747.987 (422.1B) |
| Parametros activos | 24.1B |
| Longitud de contexto | 1M tokens (modelo base); el ejemplo de llama.cpp usa -c 8192 |
| Tipos de cuantizacion | GSQ-RCO mixed-precision: Q3_K_XL (3.64 bpw), IQ3_XXS (3.32 bpw), IQ2_XS (2.62 bpw), IQ2_XXS (2.36 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp), con archivos sharded (p. ej. IQ2_XS en 4 partes) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts: 422.1B parametros totales con 24.1B activos por token, distribuidos en 72 tensores de expertos enrutados. Se preentreno conjuntamente por Mistral y NVIDIA mediante la Nemotron Coalition. El tokenizer es n4-v6 con un vocabulario de aproximadamente 262k tokens. El modelo base acepta texto e imagen como entrada y produce texto, y expone tres niveles de esfuerzo de razonamiento (low, high, max; high por defecto).

Sobre el modelo base, Xylolabs genera pesos GGUF de precision mixta con asignacion de precision basada en Fisher-KL y refinamiento discreto de pesos por tensor (GSQ-RCO), aplicado a los 72 tensores de expertos. Las asignaciones por tensor estan documentadas en el directorio `tensor-allocation/` del repositorio. Los pesos de referencia para evaluar la cuantizacion son BF16 + OCP MXFP4 nativos, y la fidelidad se mide como divergencia KL media y acuerdo top-1 frente a esas log-probabilities. No se indica en la information disponible si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max) mediante `reasoning_effort` en la peticion.
- Coding y tareas agenticas de largo horizonte, con especial enfasis del modelo base en multi-step tool use.
- Entrada multimodal de texto e imagen (el modelo base soporta imagen; el chat template GGUF es de texto).
- Ventana de contexto de 1M tokens en el modelo base para documentos largos y sesiones agenticas prolongadas.
- Multi-step reasoning y uso de herramientas (tool calling) segun las capacidades declaradas del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think integradas en el chat template (`chat_template.jinja`), con las que se controla el razonamiento a traves de `reasoning_effort`.

## Casos de uso

- Copilotos de codigo en produccion: el modelo base esta optimizado para coding; la variante GGUF permite ejecutarlo en llama.cpp con `-fa on`, integrarlo en pipelines de CI/CD o en editores a traves de una API local de `llama-server`.
- Flujos agenticos multi-paso: la combinacion de 24.1B parametros activos, tool calling y contexto de 1M tokens permite mantener sesiones de agente largas con historial extenso sin reentrenar.
- Analisis de documentos largos: la ventana de 1M tokens hace viable procesar informes, expedientes o bases de codigo completas en una sola pasada, ajustando `-c` al presupuesto de memoria.
- Revision de codigo automatizada: el modelo puede consumir diffs y contexto de repositorio y emitir comentarios estructurados; la variante IQ3_XXS (175.2 GB) reduce el coste de VRAM manteniendo un acuerdo top-1 del 89.13%.
- Despliegue en infraestructura de H200/B200: las variantes de 124.7-192.1 GB caben en una H200 (141 GB) o en configuraciones de 2 GPUs, permitiendo servir un MoE de frontera sin adquisicion de nodos de 8xH100.
- Asistencia tecnica con razonamiento configurable: seleccionar `reasoning_effort=low` para respuestas rapidas en atencion al cliente y `max` para tareas de diagnostico complejas, equilibrando latencia y precision por peticion.
- Evaluacion comparativa de cuantizaciones: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten elegir el punto de la curva tamano-fidelidad (KL media de 0.267 a 0.104 y top-1 de 84.39% a 91.11%) segun las restricciones de hardware.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a log-probabilities de referencia en BF16 + OCP MXFP4, medidas en NVIDIA H200 con llama.cpp (`-ngl 99 -fa on -fit off`) sobre WikiText-2 (80x512), Mistral v15 chat (40x512) y texto reservado (40x512):

| Quant | Tamano | bpw | Mean KL | Mean top-1 | Answers | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs GSQ-RCO Q3_K_XL | 192.104 GB | 3.64 | 0.103771 | 91.11% | 7/7 | 5/5 |
| Xylolabs GSQ-RCO IQ3_XXS | 175.192 GB | 3.32 | 0.154896 | 89.13% | 7/7 | 4/5 |
| Xylolabs GSQ-RCO IQ2_XS | 138.198 GB | 2.62 | 0.268870 | 85.08% | 7/7 | 5/5 |
| Xylolabs GSQ-RCO IQ2_XXS | 124.707 GB | 2.36 | 0.292692 | 84.39% | 7/7 | 5/5 |

La model card indica ademas que las variantes estandar IQ3_XXS y Q3_K_XL de Xylolabs (en otro repo) obtienen una KL media menor (0.126 frente a 0.155, y 0.071 frente a 0.104), mientras que las GSQ-RCO se acercan mas al original en WikiText-2 y se alejan en texto reservado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 124.7 GB (IQ2_XXS), 138.2 GB (IQ2_XS), 175.2 GB (IQ3_XXS) y 192.1 GB (Q3_K_XL) solo para pesos; hay que sumar KV cache y buffers de llama.cpp para el contexto configurado (`-c 8192` en el quickstart).
- GPU recomendadas: el modelo base declara 8xH100, 4xH200, 2xB200 o 2xB300; para las cuantizaciones, la medicion se hizo en H200 y, en niveles por encima de 140 GB, con offload a CPU de expertos enrutados de la capa superior en una sola GPU.
- Una H200 (141 GB) puede alojar IQ2_XS (138.2 GB) dejando poco margen para KV cache; IQ2_XXS (124.7 GB) deja mas espacio. Q3_K_XL (192.1 GB) exige al menos dos GPU o offload.
- No cabe en GPU de consumo (RTX 4090, 24 GB): el modelo mas pequeno ocupa 124.7 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, b13445 o superior) con `-ngl 99 -fa on` y chat template Jinja externo; tambien es compatible con endpoints (tag `endpoints_compatible`).
- Soporte de imatrix en la cuantizacion, segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF | 422.1B (24.1B activos) | 1M tokens | Mistral 5 Ecosystem Open Weight License | GGUF en HF (este repo), 4 cuantizaciones, 630.2 GB en total |
| NemoChonk-Flash-422B-A24B-Preview-GGUF (Xylolabs, cuantizacion estandar) | 422.1B (24.1B activos) | 1M tokens | Mistral 5 Ecosystem Open Weight License | GGUF en HF; IQ3_XXS y Q3_K_XL con menor KL media (0.126 y 0.071) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422.1B (24.1B activos) | 1M tokens | Mistral 5 Ecosystem Open Weight License | Pesos nativos BF16 + OCP MXFP4; requiere 8xH100, 4xH200 o 2xB200/B300 |

## Limitaciones y advertencias

- Los ficheros GGUF no incluyen chat template: sin `--jinja` y `--chat-template-file chat_template.jinja` las respuestas no terminan correctamente.
- Las cuantizaciones GSQ-RCO tienen mayor divergencia KL que las estandar IQ3_XXS y Q3_K_XL en el conjunto global; la card advierte que se acercan al original en WikiText-2 pero se alejan mas en texto reservado, un riesgo de generalizacion fuera de dominio.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no disponible como dato cuantificado; aplica el riesgo general de la generacion de texto en modelos de este tipo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura linguistica.
- Licencia: Mistral 5 Ecosystem Open Weight License, con condiciones especificas (ver `LICENSE.md` del modelo base y de este repo); no es una licencia permisiva generica.
- Memoria muy elevada: el repositorio completo ocupa 630.2 GB; en despliegues de una sola GPU por encima de 140 GB se depende de offload a CPU de expertos, con impacto en latencia no documentado.
- La cuantizacion IQ3_XXS obtiene 4/5 en la prueba de sanity frente a 5/5 del resto de variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizaciones estandar de Xylolabs: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-gsq-rco-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat template: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF/blob/main/chat_template.jinja
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF/blob/main/LICENSE.md
