# wrldsuksgo2mars/Ling-3.3-flash-FITQ2-2bpw

## Resumen

Ling-3.3-flash-FITQ2-2bpw es una cuantizacion agresiva del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por el usuario wrldsuksgo2mars. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura `bailing_moe_v3_vl` que procesa texto e imagenes (pipeline `image-text-to-text`), comprimido mediante el metodo FITQ 2.0 a una anchura media de 2,01 bits por peso.

El modelo base cuenta con aproximadamente 42.126 millones de parametros en los metadatos del Hub (42,1 B) y la cuantizacion reduce el peso total en GPU a 141,65 GiB (0,32 GiB corresponden a la torre de vision), con un tamano en disco de 152,19 GB repartido en 38 fragmentos. La relevancia de esta ficha radica en que ilustra una tecnica de cuantizacion mixta muy agresiva (bits por peso entre 0,75 y 8) disenada especificamente para el motor CuteAFD, no para `transformers` ni vLLM.

Es importante senalar que este repositorio no es directamente utilizable con los runtimes habituales: requiere FITQ v2.0.1 y CuteAFD para cargar los pesos. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, tipo `bailing_moe_v3_vl` |
| Parametros totales | 42.126.503.963 (42,1 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 mixto: `fq0p75` (0,75 bpw) a `plain8` (8,00 bpw), media 2,01 bpw; activaciones en `A8` dinamico por bloques de 128; embeddings en `int8row` (8 bits con escala FP16 por fila); torre de vision en `fq6` y BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (38 fragmentos, 152,19 GB en disco) con manifiesto `fitq_manifest.json` |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE multimodal `bailing_moe_v3_vl`. La model card detalla que el componente de lenguaje incluye 68 capas MoE con 512 expertos enrutados por capa, lo que da 69.632 matrices de expertos (con `gate_up_proj` y `down_proj` fusionados). Ademas hay proyecciones densas centrales, `lm_head`, embeddings de tokens, torre de vision (`model.visual.*` y `linear_proj.*`), normas, routers, sesgos y convoluciones cortas.

La cuantizacion FITQ 2.0 asigna codigos de precision variable segun el tipo de tensor. Los expertos enrutados usan mayoritariamente `fq2` (36,3 % del peso total), `fq2p5` (25,8 %) y `fq1p25` (11,0 %), con una cola de precision muy baja (`fq0p75`, `fq1`) y otra alta (`fq3`, `fq3p5`). Las proyecciones densas y `lm_head` se codifican con mayor precision (`fq4` a `fq6` y `plain8` para `lm_head`). Normas, routers, sesgos y tensores pequenos se conservan exactos (956 tensores). La torre de vision combina `fq6` (111 tensores) y BF16 exacto (222 tensores).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) ni sobre innovaciones tecnicas concretas mas alla de la propia cuantizacion. El repositorio copia sin cambios el tokenizador, el procesador y el codigo del modelo desde la revision origen `dc830a57e4d00d675978946b7a48f33115a6af6c`.

## Capacidades

- Generacion de texto y conversacion multi-turno (el pipeline declarado es `image-text-to-text`).
- Procesamiento conjunto de texto e imagen: entrada multimodal con torre de vision incluida en el paquete cuantizado.
- Razonamiento y generacion de codigo: no confirmable con la informacion disponible, aunque el modelo base pertenece a la familia Ling orientada a tareas generales.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub esta vacio.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue experimental de modelos MoE de 42 B en hardware limitado: la cuantizacion a 2,01 bpw reduce el peso en GPU a 141,65 GiB, permitiendo estudio en configuraciones TP=1 o TP=2 con el motor CuteAFD.
- Investigacion en cuantizacion mixta: el manifiesto `fitq_manifest.json` con codigos y checksums por tensor sirve para evaluar el impacto de precisones entre 0,75 y 8 bpw sobre el rendimiento del modelo.
- Analisis de fidelidad multimodal: la torre de vision se conserva en BF16/fq6, lo que permite comparar tareas de descripcion de imagen o VQA frente al modelo base sin cuantizar.
- Validacion de integridad de pesos en pipelines de MLOps: el comando `fitq verify .` y los SHA-256 permiten auditar la integridad de los 38 fragmentos antes de servir el modelo.
- Prototipado de asistentes conversacionales con entrada de imagen: integrable via CuteAFD como backend para demos internas de image-text-to-text.
- Benchmark de motores de inferencia alternativos: util como muestra para comparar CuteAFD frente a vLLM o `transformers` (que no cargan este formato directamente) en terminos de soporte y rendimiento.
- Reproducibilidad academica: el `cuteafd.json` fija el repositorio origen, la revision y el `weights_sha256`, facilitando replicar experimentos sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 141,65 GiB de pesos en GPU (incluidos 0,32 GiB de vision); como activaciones en A8 dinamico por bloques de 128 requieren memoria adicional no especificada, el requisito real sera mayor.
- GPU recomendadas: hardware multi-GPU con capacidad agregada superior a ~142 GiB, por ejemplo combinaciones de H100, A100 80GB o similares; la compatibilidad nativa declarada es TP=1 (un nodo con al menos 141,65 GiB de memoria de GPU) y TP=2.
- Consumer GPU: no cabe en tarjetas consumer individuales como RTX 4090 (24 GiB) ni en configuraciones habituales de varias tarjetas consumer por el volumen de pesos.
- Opciones de despliegue: exclusivamente CuteAFD (motor para el que esta construido). `transformers`, vLLM y otros runtimes no pueden cargar directamente este repositorio FITQ 2.0.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / MHW | Licencia | Runtime |
|---|---|---|---|---|
| Ling-3.3-flash-FITQ2-2bpw | 42,1 B | 2,01 bpw (FITQ 2.0) | MIT | CuteAFD |
| Ling-3.3-flash-FITQ2-4bpw | 42,1 B (base) | 4,01 bpw (FITQ 2.0) | MIT | CuteAFD |
| inclusionAI/Ling-3.3-flash | 42,1 B (base) | precision completa (no disponible) | MIT | `transformers` y otros estandares |

La version de 4,01 bpw ofrece el doble de anchura media, por lo que previsiblemente conserva mejor la calidad a costa de un tamano en disco mayor. El modelo base sin cuantizar es el punto de referencia para medir la perdida de rendimiento. No se dispone de datos de benchmarks para comparar numericamente ninguna de las tres versiones.

## Limitaciones y advertencias

- Requiere herramientas especificas: solo carga con FITQ v2.0.1 y CuteAFD; no funciona con `transformers`, vLLM ni llama.cpp.
- Cuantizacion muy agresiva (2,01 bpw): con un 48,6 % del peso en codigos de 2 bits o menos, la degradacion de calidad frente al modelo base es esperable, aunque no cuantificada en la informacion disponible.
- Idiomas soportados no declarados: la model card no especifica cobertura linguistica, por lo que no se puede garantizar calidad fuera de los idiomas del modelo base.
- Sesgos de generacion y riesgo de alucinacion: no disponibles en la informacion proporcionada, pero aplicables por tratarse de un LLM generativo.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.3-flash.
- Estado del repositorio: 0 descargas y 0 likes, creado el 27 de diciembre de 2026 y actualizado apenas 23 minutos despues; no hay evidencia de validacion comunitaria ni de evaluacion de calidad de la cuantizacion.
- Sin benchmarks publicados: no hay datos objetivos de rendimiento que respalden el uso en produccion.
- Compatibilidad de contexto: la longitud de contexto del modelo base no se detalla en la informacion de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-2bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Repositorio hermano (4 bpw): https://huggingface.co/wrldsuksgo2mars/Ling-3.3-flash-FITQ2-4bpw
- Toolkit de cuantizacion FITQ: https://github.com/Morrowmake/fitq
- Motor de inferencia CuteAFD: https://github.com/tpurtell/cuteafd
