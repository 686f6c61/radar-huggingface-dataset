# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es una coleccion de cuantizaciones GGUF calibradas del modelo abliterated Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, a su vez derivado de mistralai/NemoChonk-Flash-422B-A24B-Preview. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 422,1B parametros totales y 24,1B activos, desarrollado por Mistral con preentrenamiento conjunto con NVIDIA en el marco del Nemotron Coalition, y orientado a cargas de trabajo agenticas y de codigo.

La modificacion de Xylolabs ortogonaliza unicamente 106 escritores del flujo residual en BF16 (bloques 8 a 49) contra el subespacio de rechazo, dejando intactos los expertos enrutados en MXFP4. El repositorio ofrece siete niveles de cuantizacion desde 4,42 bpw (233,34 GB) hasta 1,74 bpw (91,70 GB), con metricas de divergencia KL y concordancia top-1 medidas frente a la referencia nativa. Es relevante porque permite ejecutar un modelo frontera de 422B con ventana de contexto de 1M tokens en hosts con memoria limitada mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido GDN + DSA (segun requisitos de llama.cpp), con expertos enrutados en MXFP4 nativo |
| Parametros totales | 422.234.747.987 (~422,1B) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens en el modelo base; el ejemplo de despliegue usa 32.768 |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta Hub: other) |
| Formato de pesos | GGUF (multishard, 3 a 6 ficheros por nivel) |
| Tokenizer | n4-v6 (~262k vocabulario), tokenizacion tekken de Mistral v15 |
| Modalidades | Texto e imagen como entrada, texto como salida (segun modelo base) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Tamano del repo | 1061,4 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 422,1B parametros totales y 24,1B activos, lo que reduce el coste computacional por token frente a modelos densos de tamano comparable. La model card del cuantizador indica que requiere una build de llama.cpp con soporte hibrido GDN + DSA para el modelo nemochonk, lo que apunta a una combinacion de atencion lineal (GDN) y atencion dispersa (DSA) en lugar de atencion densa clasica. El preentrenamiento se realizo de forma conjunta entre Mistral y NVIDIA dentro del Nemotron Coalition.

La variante Uncensored aplica abliteration selectiva: solo 106 escritores del flujo residual en BF16, situados en los bloques 8 a 49, se ortogonalizan contra el subespacio de rechazo, mientras que los expertos enrutados en MXFP4 no se modifican. Las cuantizaciones se generaron con calibracion imatrix y se evaluaron con llama-perplexity sobre 160x512 tokens en WikiText-2, chat Mistral v15 y texto reservado. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con ventana de contexto de hasta 1M tokens en el modelo base.
- Razonamiento con tres niveles de esfuerzo configurables (Low, High, Max) por peticion.
- Codigo y tareas agenticas: la model card del base destaca fortaleza en cargas agenticas y de programacion.
- Uso de herramientas y tareas de horizonte largo, incluido multi-step tool use.
- Entrada multimodal de texto e imagen con salida de texto (segun el modelo base).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo sin censura por abliteration selectiva, con el comportamiento de rechazo reducido en los bloques modificados.

## Casos de uso

- Copiloto de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y asistentes de IDE para generacion, refactorizacion y revision de codigo, aprovechando su fortaleza declarada en tareas de programacion y su soporte de tool calling.
- Flujos agenticos multi-paso: con 1M tokens de contexto y niveles de esfuerzo de razonamiento, es adecuado para agentes que mantienen estado largo entre llamadas a herramientas y descomponen tareas complejas.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar informes, expedientes o bases de codigo completas sin troceado agresivo.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo, donde el nivel de esfuerzo Low reduce la latencia en consultas simples y High o Max se reserva para casos complejos.
- Procesamiento de capturas y documentos escaneados: la entrada de imagen del modelo base habilita extraccion de informacion de pantallas, diagramas o formularios con salida en texto.
- Despliegue en hosts con memoria limitada: los niveles IQ2_XXS (120,30 GB) e IQ1_M (104,62 GB) permiten ejecutar el modelo en maquinas que no admiten la cuantizacion completa de 233,34 GB, con la perdida de calidad documentada en la tabla de KL.
- Investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar el efecto de la ortogonalizacion selectiva del subespacio de rechazo en el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card del cuantizador si publica metricas de fidelidad de cuantizacion frente a la referencia nativa (MXFP4 + BF16 abliterated), medidas con llama-perplexity sobre 160x512 tokens:

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 233,34 GB | 4,42 | 0,00263 | 98,14% | 7/7 |
| Q3_K_XL | 196,70 GB | 3,73 | 0,07213 | 91,33% | 7/7 |
| IQ3_XXS | 175,21 GB | 3,32 | 0,12733 | 87,91% | 7/7 |
| IQ2_XS | 138,22 GB | 2,62 | 0,48408 | 75,47% | 7/7 |
| IQ2_XXS | 120,30 GB | 2,28 | 0,69838 | 70,07% | 7/7 |
| IQ1_M | 104,62 GB | 1,98 | 0,85075 | 67,60% | 7/7 |
| IQ1_S | 91,70 GB | 1,74 | 1,15191 | 61,78% | 7/7 |

Los niveles por debajo de 4,5 bits por peso estan pensados para hosts con memoria limitada; la degradacion es apreciable a partir de IQ2_XS (KL 0,484, top-1 75,47%).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 91,70 GB (IQ1_S) y 233,34 GB (MXFP4_MOE) solo para pesos, mas el overhead de contexto KV y buffers de llama.cpp.
- Hardware recomendado para el modelo base: 8xH100, 4xH200, 2xB200 o 2xB300 segun la model card de Mistral.
- No cabe en GPU de consumo: incluso el nivel mas agresivo (IQ1_S, 91,70 GB) supera la VRAM de una RTX 4090 (24 GB); requeriria configuraciones multi-GPU o descarga parcial a RAM/SSD.
- Opciones de despliegue: llama.cpp y llama-server con soporte nemochonk (hibrido GDN + DSA). El ejemplo de la model card usa `-ngl 99 -fa on -fit off --special -c 32768`; con tokenizacion tekken de Mistral v15 hay que pasar `-fit off` y `--special`.
- Los ficheros divididos de un mismo nivel deben mantenerse en el mismo directorio; los checksums estan en MANIFEST.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | 422,1B | 24,1B | 1M (base) | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | Pesos originales en Hugging Face |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B | 24,1B | 1M (base) | Mistral 5 Ecosystem Open-Weight | Pesos abliterated en Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo en los bloques 8 a 49; puede aumentar la probabilidad de generar contenido inapropiado o no alineado con politicas de uso.
- Riesgo de alucinacion inherente a modelos de lenguaje; la model card del base desaconseja su uso en diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- Las cuantizaciones por debajo de 4,5 bpw presentan degradacion medible: IQ1_S alcanza un KL medio de 1,15191 y solo 61,78% de concordancia top-1 frente a la referencia.
- El modelo base no esta disenado para diagnosticos medicos, asesoramiento legal ni decisiones de alto impacto sin supervision humana.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones que deben revisarse en LICENSE.md y NOTICE antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El despliegue exige una build especifica de llama.cpp con soporte nemochonk; no funciona con versiones estandar sin ese soporte.
- Idiomas soportados no disponibles en la informacion proporcionada.
- El contexto de 1M tokens del modelo base puede no estar soportado integramente en todas las configuraciones de llama.cpp; el ejemplo documentado usa 32.768 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo abliterated de origen: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/LICENSE.md
- Aviso legal: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/NOTICE
- Manifest de checksums: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/MANIFEST
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
