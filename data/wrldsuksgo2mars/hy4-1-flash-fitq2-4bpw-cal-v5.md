# wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw-cal-v5

## Resumen

Hy4.1-flash-FITQ2-4bpw-cal-v5 es una cuantizacion de 4.00 bits por peso (bpw) en formato FITQ 2.0 del modelo multimodal tencent/Hy4.1-flash, realizada por el usuario wrldsuksgo2mars mediante el cuantizador Morrowmake/fitq v2.0.3. El pipeline del modelo es image-text-to-text, de modo que acepta imagenes y texto como entrada y genera texto conversacional. El modelo base pertenece a la familia Hy4.1 de Tencent y emplea una arquitectura hy_v4_flash con mezcla de expertos (MoE), vision tower y un drafter DFly2 para decodificacion especulativa.

La relevancia de esta ficha radica en que reduce el peso en GPU del modelo base hasta unos 75,52 GiB (73,546 GiB en pesos de texto) mediante cuantizacion selectiva por rol de tensor: los expertos MoE se reparten entre fq1p25 y fq5p5, mientras que atencion, router, normas y el drafter DFly2 se mantienen en precision exacta BF16. Ademas, se conservan sin compresion las tablas Engram en BF16 (118,02 GiB en host), lo que hace que el repo ocupe 207,9 GB en disco aunque la carga en GPU sea mucho menor.

El modelo esta publicado con 0 descargas y 1 like en el momento de la consulta, y se distribuye bajo la licencia tencent-hy-1.0 (etiquetada como "other" en el Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hy_v4_flash: transformer MoE con vision tower, tablas Engram y drafter DFly2; 41 capas MoE con 512 expertos por capa; capa L0 densa |
| Parametros totales | 88.176.524.670 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la calibracion uso filas de 8192 tokens, sin dato oficial de ventana maxima) |
| Tipos de cuantizacion | FITQ 2.0 a 4.00 bpw promedio: fq1p25, fq1p5, fq1p75, fq2, fq2p5, fq3, fq3p5, fq4, fq4p5, fq5, fq5p5, fq6, plain8, int8row (embedding), exact BF16/F32/I32; activaciones A8 dinamicas por bloque de 128 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (etiqueta Hub: other) |
| Formato de pesos | safetensors FITQ 2.0 (v2, 30 shards); 65.363 registros en fitq_manifest.json |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash (revision 0db369642c550cab91645d0c4a6bc1739da2ac0c) presenta una arquitectura hy_v4_flash de tipo MoE con 41 capas de mezcla de expertos y 512 expertos por capa, una torre de vision para entrada image-text-to-text, tablas Engram en las capas 1, 11, 21 y 31, y un drafter DFly2 (model.dfly_layers.*) para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion se realizo con Morrowmake/fitq v2.0.3 en modo full-auto sobre el panel de calibracion wrldsuksgo2mars/agentic-quant-panel-fitq-v1, con vision en fq6 y tablas Engram en precision exacta (--table exact). La cobertura de calibracion incluye 104/104 filas de pensamiento ajeno con 32.839 tokens de razonamiento puntuados por KL, 1.068 filas base, 24 x 8192 filas de contexto largo y cobertura automatica de MoE: 0 de 20.992 expertos sin enrutar en las 41 capas y 0 de 32.243.712 neuronas muertas. Se preservaron integras todas las metricas de verificacion (fitq verify PASS con 65.363 hashes y 100.118.384 escalas finitas).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Procesamiento multimodal image-text-to-text mediante torre de vision cuantizada en fq6.
- Razonamiento interno de tipo "modo pensamiento" (preservado en la calibracion con etiquetas think).
- Especializacion para cargas agenticas: el panel de calibracion es agentic-quant-panel, orientado a flujos de agente.
- Decodificacion especulativa mediante el drafter DFly2 en BF16 exacto.
- Capacidades detectadas en el manifiesto de cuantizacion: router con pesos exactos F32/BF16, capa densa L0, proyecciones ple_proj e indexer, cabecera lm_head en fq6.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Despliegue de un modelo multimodal de gran tamano en una sola GPU de 96-141 GB: al reducir los pesos de GPU a 75,52 GiB (frente al tamano completo del modelo base), permite alojar texto, vision y drafter en una unica GPU H100-80GB con offload de tablas Engram o en una H200/B200 de mayor VRAM.
- Inferencia conversacional con imagenes en servidores dedicados: el pipeline image-text-to-text y la torre de vision en fq6 habilitan asistentes que responden preguntas sobre documentos escaneados, capturas o diagramas sin recargar el modelo completo.
- Flujos agenticos de varios pasos: la calibracion se realizo sobre un panel agentico con 104 filas de razonamiento preservadas, lo que orienta el modelo a tareas de planificacion y ejecucion iterativa donde la calidad del razonamiento interno es critica.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir manifiesto completo con 65.363 registros, codigos por tensor y verificacion criptografica, sirve como referencia reproducible para estudiar el impacto de cuantizacion mixta MoE en calidad.
- Servicio de generacion asistida en entornos con presupuesto de memoria en host: las tablas Engram exactas en BF16 (118,02 GiB) residen en memoria del host, permitiendo separar el coste de almacenamiento del coste de VRAM.
- Complemento para decodificacion especulativa: el drafter DFly2 en BF16 exacto puede integrarse en motores de inferencia compatibles para acelerar la generacion sin degradar la fidelidad del borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos de GPU: 75,52 GiB totales (73,546 GiB en pesos de texto + 0,39 GiB de vision fq6 + 1,59 GiB del drafter DFly2 en BF16).
- Memoria host adicional para tablas Engram exactas: 118,02 GiB (126,72 GB) en BF16.
- Compatibilidad de tensor paralelismo: TP=1 nativo (rot_in_sharded_max=128).
- GPU recomendadas: H100 80GB (cabe con offload parcial de tablas Engram), H200 141GB y B200 180GB o superiores como opciones comodas; A100 80GB requiere offload y puede ser ajustada.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas consumer; el modelo requiere hardware de datacenter.
- Opciones de despliegue: no disponible en la informacion proporcionada sobre motores concretos (vLLM, llama.cpp, Ollama, TGI); al tratarse de safetensors con formatos propietarios FITQ 2.0 y codigos personalizados, se necesita soporte del cuantizador fitq.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-FITQ2-4bpw-cal-v5 | 88.176.524.670 | no disponible | tencent-hy-1.0 | Hub (0 descargas) | Cuantizacion 4 bpw FITQ 2.0 del modelo base, 75,52 GiB en GPU |
| tencent/Hy4.1-flash (modelo base) | no disponible en la informacion | no disponible | tencent-hy-1.0 | Hub | Version sin cuantizar; mayor peso en GPU y disco |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables con datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4,00 bpw promedio introduce perdida de precision frente al modelo base; aunque los expertos mas sensibles se asignan a codigos mas altos (hasta fq5p5) y los componentes criticos permanecen exactos en BF16, no se han publicado evaluaciones de calidad que cifren la degradacion.
- El repo ocupa 207,9 GB (193,60 GiB de payload) por las tablas Engram exactas, lo que exige un almacenamiento y una memoria host considerables.
- La licencia tencent-hy-1.0 (etiqueta Hub other) puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- No se declara la lista de idiomas soportados, por lo que la cobertura multilingue es incierta.
- No se conoce la ventana de contexto oficial; la calibracion uso filas de 8192 tokens y no garantiza comportamiento fiable en contextos mayores.
- No se dispone de benchmarks publicados que validen razonamiento, codigo, matematicas ni vision tras la cuantizacion.
- El modelo tiene 0 descargas y 1 like, lo que indica que no ha sido validado de forma independiente por la comunidad.
- Los formatos propietarios FITQ 2.0 pueden no ser compatibles directamente con los motores de inferencia estandar; el despliegue depende del soporte del cuantizador Morrowmake/fitq.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw-cal-v5
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-fitq-v1
- Dataset de sensibilidad y H_out: https://huggingface.co/datasets/wrldsuksgo2mars/Hy4.1-flash-sensitivity-FITQ-2.0.3-agentic-v1
- Cuantizador Morrowmake/fitq v2.0.3: https://github.com/Morrowmake/fitq/releases/tag/v2.0.3
- Pull request #152 de fitq: https://github.com/Morrowmake/fitq/pull/152
