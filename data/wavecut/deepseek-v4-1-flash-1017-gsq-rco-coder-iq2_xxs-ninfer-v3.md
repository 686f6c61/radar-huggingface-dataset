# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder IQ2_XXS NInfer v3 es un artefacto de inferencia empaquetado por WaveCut para el motor NInfer-all, derivado de la cuantizacion GGUF publicada por ISTA-DASLab sobre DeepSeek-V4.1-Flash-1017. El modelo original es un transformer de tipo mezcla de expertos (MoE) con vision, orientado a codigo y uso agentico, del que ISTA-DASLab podo 192 de los 384 expertos enrutados de cada uno de los 40 bloques mediante el criterio RCO, conservando las capacidades de codigo, tool use, contexto largo y vision. Se mantienen seis expertos activos por token, como en la release original.

El artefacto no es un GGUF al uso: es un fichero unico de 71,85 GiB en formato propietario de NInfer que conserva los bloques ggml de cada tensor byte a byte y los multiplica en el propio motor. La propuesta practica es servir un modelo de escala grande en una sola GPU de 24 GB, manteniendo los expertos enrutados en memoria de host fijada (61,50 GiB) o en streaming desde disco, mientras la GPU retiene unos 5,85 GiB de tensores densos. Incluye torre de vision, drafter especulativo DSpark y soporte de tool calling DSML traducido a llamadas OpenAI.

Es relevante ahora porque demuestra una via concreta para ejecutar modelos MoE podados de gran tamano en hardware de consumo (RTX 4090), a costa de sacrificar capacidades fuera del dominio de calibracion del pruning. La licencia es MIT, lo que facilita su integracion comercial, aunque el motor NInfer-all es un requisito estricto: las builds estandar de NInfer rechazan este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion latente, vision tower, tabla Engram y drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos enrutados por token (de 192 por bloque tras el pruning, 40 bloques) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: IQ1_M (44 de 80 bancos de expertos), IQ2_XXS (25), IQ2_XS (11), Q5_K (expertos compartidos, proyecciones Engram, token table, output head), Q8_0 (query y latent down-projections), FP32 (router, compresores, indexers, matrices hyper-connection, normas, attention sinks, sesgos de vision), BF16 (matrices de la torre de vision), STQ trellis uint16 + FP16 Hadamard (drafter) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` propietario de NInfer v3 (bloques ggml conservados byte a byte); GGUF como base de origen |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con atencion latente, 40 bloques y 384 expertos enrutados por bloque en la release original. ISTA-DASLab elimino 192 expertos por bloque mediante RCO, un criterio de seleccion calibrado para preservar codigo, uso agentico de herramientas, contexto largo y vision; los 192 restantes conservan la cuantizacion por tensor del build IQ2_XXS. Cada token activa seis expertos. La arquitectura incorpora ademas una tabla Engram (descrita por el SHA-256 de sus filas, `36ee7d37…6b41a5`, y servida como descarga separada), compresores e indexers en FP32, y un drafter especulativo DSpark de tres bloques (`mtp.0..2`) procedente del pack Sushi STQ de beamster.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la release original. La innovacion tecnica destacable de este artefacto es el diseno de inferencia: los expertos enrutados residen en memoria de host fijada o se transmiten por streaming, y el motor calcula en CPU una parte de los expertos faltantes de cada llamada de decodificacion mientras la GPU copia el resto. El drafter DSpark permite decodificacion especulativa con verificacion que conserva los tokens de la decodificacion plana. La torre de vision se toma del `mmproj` BF16 de ISTA-DASLab, con sesgos de routing de imagen (`exp_probs_b_vl.bias`, 192 valores por bloque) en FP32.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento (etiquetas think) soportado por el motor.
- Generacion de codigo, con el pruning calibrado especificamente para preservar esta capacidad.
- Tool calling: las llamadas DSML del modelo se devuelven como tool calls en formato OpenAI.
- Uso agentico y razonamiento multi-paso, con soporte de contexto largo.
- Vision: pipeline image-text-to-text, con torre y aligner BF16 del `mmproj` original.
- Salida estructurada (structured output).
- Decodificacion especulativa mediante DSpark (`--spec dspark`) y context-lookup drafting.
- Hasta ocho peticiones concurrentes y reutilizacion de prefijo de prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre RTX 4090: el pruning RCO conserva codigo y tool use, y el artefacto cabe en 24 GB de VRAM con expertos en host, lo que permite un asistente de programacion privado sin dependencia de la nube.
- Agentes de refactorizacion multi-paso: el soporte de tool calls en formato OpenAI y la reutilizacion de prefijo de prompt facilitan pipelines donde el modelo inspecciona ficheros, edita y verifica en varias iteraciones.
- Revision de codigo con capturas: la torre de vision permite enviar diagramas, errores en pantalla o capturas de UI junto al codigo para diagnosticos contextuales.
- Automatizacion de CI/CD: la salida estructurada y las tool calls permiten integrar el modelo en pasos de generacion de tests, triaje de fallos o resumen de diffs, con hasta ocho peticiones concurrentes.
- Prototipado de agentes con contexto largo: la ventana de contexto larga del modelo base, combinada con prefix reuse, sirve para mantener conversaciones o repositorios extensos en memoria de trabajo.
- Investigacion sobre pruning y cuantizacion mixta: el artefacto es un caso de estudio reproducible de como afecta eliminar el 50% de los expertos a distintas tareas, con el build sin podar disponible para comparacion.
- Despliegue en entornos con GPU unica y mucho almacenamiento: el streaming de expertos desde disco permite servir el modelo en nodos sin VRAM agregada, a cambio de latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 5,85 GiB de tensores densos en GPU, mas 3,58 GiB adicionales para el drafter DSpark cuando se activa y 0,90 GiB para la torre de vision con `--vision`.
- Memoria de host: 61,50 GiB de expertos enrutados en memoria fijada si se opta por esa via; alternativamente, streaming desde el fichero de 71,85 GiB.
- GPU recomendada: una RTX 4090 de 24 GB es el objetivo declarado del artefacto; no se especifican otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090 con el esquema de expertos en host o streaming.
- Despliegue: exclusivamente mediante NInfer-all (rama `master` de iamwavecut/ninfer-all); las builds estandar de NInfer rechazan el fichero.
- Latencia y throughput: no disponibles; dependen del reparto entre CPU y GPU y del ancho de banda de host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder IQ2_XXS NInfer v3 (este) | MoE podado al 50%, 6 expertos activos | no disponible | sin benchmarks publicados | MIT | NInfer-all, 71,85 GiB |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (sin podar) | MoE completo, 384 expertos por bloque | no disponible | sin benchmarks publicados | no disponible en la informacion | GGUF, recomendado para uso general |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3 | MoE sin podar, cuantizacion IQ1_M | no disponible | sin benchmarks publicados | MIT | NInfer-all, mayor compresion |
| DeepSeek-V4.1-Flash-1017 (release original) | MoE completo | no disponible | sin benchmarks publicados | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El pruning elimina el 50% de los expertos enrutados: ISTA-DASLab advierte que se pierde capacidad fuera de los dominios de calibracion (codigo, tool use, contexto largo, vision) y recomienda las releases sin podar para uso general.
- Requiere NInfer-all; las builds estandar de NInfer no cargan el fichero, lo que limita la portabilidad frente a GGUF convencional.
- La tabla Engram no esta incluida: es una descarga separada (WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3) y el modelo no funciona sin ella.
- El drafter DSpark fue entrenado para el modelo sin podar; la verificacion conserva los tokens de la decodificacion plana, pero la ganancia especulativa puede no ser la optima para este build.
- La plantilla de chat es una transcripcion propia de NInfer del `encoding.py` de la release, no una plantilla Jinja oficial, con riesgo de divergencias sutiles en el formato.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas para este artefacto.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Rendimiento dependiente del hardware de host y del almacenamiento: el streaming de expertos introduce latencia variable y puede degradar el throughput en produccion.
- Licencia MIT declarada, lo que permite uso comercial, pero conviene verificar la cadena de licencias del modelo base original.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Release original sin podar: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- GGUF sin podar de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Artefacto IQ1_M de WaveCut: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Pack Sushi STQ de beamster: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649
