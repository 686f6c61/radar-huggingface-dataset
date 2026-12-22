# SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-EXL3

## Resumen

Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-EXL3 es una suite de cuantizacion EXL3 (formato propietario de ExLlamaV3) del modelo fusionado `SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16`, publicado por SharkQuant. El modelo subyacente es un transformer MoE multimodal de Qwen4 con 35B de parametros totales y 3B activos por token, derivado de `nokeepai/Qwen4-35B-A3B-Unbound v2.0` y combinado mediante una fusion ortogonal de tres vias con `ThinkingCap` (reduccion de tokens de razonamiento, ~29% menos) y adaptadores de codigo de Mako Pro.

La relevancia practica de esta publicacion es la eficiencia de memoria: mantiene una tabla PLE (n-gram embedding) compartida en 8 bits de 20,80 GB que puede transmitirse desde NVMe, reduciendo los pesos residentes en GPU de ~72,7 GB en BF16 a entre 20,57 y 29,25 GB segun el bitrate elegido (4,08, 5,08 o 6,08 bpw). Se distribuye en tres ramas autocontenidas, conserva la torre de vision de 27 capas y la cabeza especulativa MTP hibrida, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion lineal GDN, atencion completa QSA con indexer, expertos compartidos y torre de vision de 27 capas |
| Parametros totales | 35B (según denominacion del modelo) |
| Parametros activos | 3B (según denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`, bitrates efectivos 6,08 / 5,08 / 4,08 bpw; mezcladores a 8/7/6 bpw y expertos enrutados a 6/5/4 bpw; PLE compartida en 8 bits (`ng8`); torre de vision a 6 bits; cabeza MTP a 6/5/4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3, requiere version 1.7.5 o superior); repo de 95,5 GB con tres ramas |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen4 con 35B de parametros totales y 3B activos, con atencion lineal GDN (Gated Delta Net, segun la nomenclatura de las proyecciones citadas), atencion completa QSA con indexer y capas MLP de expertos compartidos. Sobre esa base se aplica una fusion ortogonal de tres vias: `Qwen4-35B-A3B-Unbound v2.0` (base sin censura, 33 shards), `ThinkingCap − Stock` (310 tensores, ~29% menos tokens de razonamiento) y los adaptadores de codigo de Mako Pro (`Mako Pro − Swift`, 90 proyecciones GDN procedentes de una mezcla a pesos iguales de Fable 5, DeepSeek V4.1 Flash y Kimi K3). Las ediciones de Swift se excluyen deliberadamente para evitar apilar dos reducciones de razonamiento; la auditoria de solapamiento reporta una interferencia media |cos| ≤ 0,001.

La cuantizacion EXL3 se realiza con `-hq 1`, codebook `mul1`, `--out_scales auto` y autocalibracion de 250 × 2048. La opcion `-hq 1` protege los mezcladores sensibles (proyecciones GDN de atencion lineal, QSA de atencion completa/indexer y MLP de expertos compartidos) subiendolos +2 bpw por encima de los expertos enrutados. La tabla PLE compartida (`ng8`, `mul1` trellis ring, 160M filas × 128-D, 20,80 GB, `rfn = 0.00434`) es identica en las tres ramas y puede transmitirse desde disco. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), con reduccion de tokens de razonamiento heredada de ThinkingCap.
- Generacion y asistencia de codigo, con adaptadores de codigo de Mako Pro integrados.
- Capacidad multimodal de imagen a texto (`image-text-to-text`) mediante torre de vision de 27 capas cuantizada a 6 bits.
- Decodificacion especulativa mediante cabeza MTP hibrida cuantizada a 6/5/4 bits.
- Comportamiento sin censura heredado de `Qwen4-35B-A3B-Unbound v2.0`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local con GPU de 24-32 GB: la rama de 4,08 bpw ocupa 20,57 GB de pesos en GPU (mas 20,80 GB de PLE transmitida desde NVMe), lo que permite ejecutar un MoE de 35B en una RTX 4090 o similar con ExLlamaV3.
- Autocompletado y revision de codigo en pipelines de desarrollo: los adaptadores de Mako Pro y la reduccion de tokens de razonamiento de ThinkingCap disminuyen el coste por peticion en tareas de generacion de codigo.
- Analisis de imagenes con descripcion textual: la torre de vision de 27 capas permite tareas de image-text-to-text, como extraccion de informacion de capturas o documentos escaneados.
- Razonamiento con presupuesto de tokens ajustado: la reduccion de ~29% en tokens de razonamiento de ThinkingCap es util en entornos con latencia o coste por token restrictivos.
- Inferencia con decodificacion especulativa: la cabeza MTP hibrida acelera la generacion en servidores con ExLlamaV3 1.7.5 o superior.
- Despliegue en estaciones de trabajo con NVMe rapido: el streaming de la tabla PLE desde disco reduce la VRAM residente a 20-29 GB, habilitando modelos de 35B en GPUs de gama alta consumer.
- Evaluacion de modelos sin censura en investigacion: la base Unbound permite estudiar comportamientos de rechazo y seguridad, con la advertencia de que no se han ejecutado evaluaciones de tasa de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las suites de evaluacion downstream (codigo, depuracion, reduccion de tokens de razonamiento, tasa de rechazo y vision) sobre los pesos fusionados y cuantizados no se han ejecutado todavia; solo se han realizado pruebas de carga y generacion de texto en ExLlamaV3 y verificacion SHA-256 completa.

Metricas de fidelidad de cuantizacion publicadas:

| Rama | bpw efectivo | Pesos GPU (sin PLE) | Total con PLE | Head / MTP / ViT | SQNR medio |
|---|---:|---:|---:|---:|---:|
| 6.08bpw_h6_ng8 | 6,08 | 29,25 GB | 50,05 GB | 6 / 6 / 6 | 58,94 dB |
| 5.08bpw_h6_ng8 | 5,08 | 24,94 GB | 45,74 GB | 6 / 5 / 6 | 53,93 dB |
| 4.08bpw_h5_ng8 | 4,08 | 20,57 GB | 41,37 GB | 5 / 4 / 6 | 48,54 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: 20,57 GB (4,08 bpw), 24,94 GB (5,08 bpw) o 29,25 GB (6,08 bpw) de pesos en GPU, mas 20,80 GB de tabla PLE que puede residir en disco y transmitirse desde NVMe.
- GPU recomendadas: no se especifican modelos concretos en la informacion; por capacidad de VRAM, las ramas de 4,08 y 5,08 bpw encajan en GPUs de 24 GB (RTX 4090, A5000) y la de 6,08 bpw en GPUs de 32 GB o superiores (A6000, H100, A100).
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB con las ramas de 4,08 o 5,08 bpw usando streaming de PLE desde NVMe.
- Opciones de despliegue: ExLlamaV3 1.7.5 o superior (unica libreria soportada; el repo incluye archivos compatibles con HuggingFace `tokenizers` en la raiz, `tiktoken.model` y scripts de referencia de Qwen4). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables con datos de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No se han ejecutado evaluaciones downstream sobre los pesos fusionados y cuantizados; el rendimiento real en codigo, razonamiento, tasa de rechazo y vision es desconocido.
- El modelo hereda el comportamiento sin censura de `Qwen4-35B-A3B-Unbound v2.0`; la model card advierte de evaluarlo con cuidado antes de desplegarlo en produccion o en flujos autonomos de ejecucion de herramientas.
- La fusion de tres vias puede introducir interferencias no detectadas por la auditoria de cosenos; la propia model card solo reporta la auditoria de solapamiento.
- Requiere ExLlamaV3 1.7.5 o superior; no es compatible con otros motores de inferencia habituales.
- La tabla PLE de 20,80 GB debe residir en GPU o transmitirse desde NVMe; sin almacenamiento NVMe rapido, la latencia puede degradarse.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion; se retiene el NOTICE de `nokeepai/Qwen4-35B-A3B-Unbound` segun la seccion 4(d) de Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-EXL3
- Rama 6.08bpw_h6_ng8: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-EXL3/tree/6.08bpw_h6_ng8
- Rama 5.08bpw_h6_ng8: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-EXL3/tree/5.08bpw_h6_ng8
- Rama 4.08bpw_h5_ng8: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-EXL3/tree/4.08bpw_h5_ng8
- Modelo base BF16: https://huggingface.co/SharkQuant/Mako-Pro-ThinkingCap-Qwen4-35B-A3B-Unbound-BF16
- Base objetivo Unbound v2.0: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
