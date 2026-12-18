# WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3

## Resumen

Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3 es un artefacto cuantizado en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, un transformer con arquitectura de bucle (*looped transformer*) y mezcla de expertos (MoE) de 26.400 millones de parametros totales y 3.400 millones activos por token. Lo publica WaveCut como cuantizacion de referencia de Unsloth (UD-Q8_K_XL) empaquetada para NInfer, un motor de inferencia propio, en su variante NInfer-all.

El modelo original combina vision, razonamiento, *tool calling* y decodificacion especulativa con dos drafters (DSpark de la release y DFlash2 de incoai). La particularidad de este artefacto es que conserva los bloques GGML o palabras BF16 byte a byte, salvo los expertos enrutados de las capas 20-23, cuyos valores BF16 son exactamente representables en MXFP8 y se almacenan como filas MXFP8 (codigos E4M3 con una escala E8M0 por cada 32 valores). No se recuantiza nada del modelo: el motor multiplica las filas almacenadas *in place*.

Es relevante porque demuestra una via de cuantizacion sin perdida para bancos de expertos MoE y porque el ecosistema de ejecucion es muy especifico: solo funciona en NInfer-all, el fork de WaveCut, con builds posteriores al 2026-11-25.3. El repositorio ocupa 92,4 GB, con 2.675 descargas y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (*looped transformer*) y mezcla de expertos (MoE); 24 capas almacenadas ejecutadas como 48 visitas |
| Parametros totales | 26,4 B (26.400 millones) |
| Parametros activos | 3,4 B (3.400 millones) por token |
| Longitud de contexto | No disponible de forma explicita; la atencion usa una tabla aprendida de 1.024 distancias y ventana de 1.024 posiciones en la mayoria de capas, con atencion global en las capas 5, 11, 17 y 23 |
| Tipos de cuantizacion | UD-Q8_K_XL (BF16 en todo salvo expertos enrutados de capas 0-19 en NVFP4); en este artefacto, expertos de capas 20-23 en MXFP8, torre de vision en Q8_0, DFlash2 en Q8_G32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato NInfer v3, libreria `ninfer`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle: 24 capas almacenadas que se ejecutan como 48 visitas, divididas en preludio (capas 0-5), nucleo (capas 6-17, repetido tres veces con los mismos pesos) y coda (capas 18-23). Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y *sinks* de atencion; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre 1.024. El bloque MoE tiene 128 expertos (el dato se corta en la model card disponible).

El artefacto incluye la torre de vision de la release en Q8_0, el drafter DSpark para decodificacion especulativa y el drafter DFlash2 de incoai (sus proyecciones pasan de BF16 a filas de 8 bits en grupos de 32, Q8_G32). Los expertos enrutados de las capas 20-23 se almacenan como filas MXFP8 exactas, sin perdida respecto al BF16 original. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con bloques de razonamiento propios (etiquetas think).
- Procesamiento de imagen y texto (*image-text-to-text*) mediante la torre de vision de la release.
- *Tool calling* y *function calling*: los bloques JSON de llamada a herramienta se devuelven como llamadas de herramienta compatibles con OpenAI, con argumentos estrictos.
- Salida estructurada y decisiones tipadas, ademas de reranking.
- Razonamiento multi-paso y uso como agente.
- Decodificacion especulativa con DSpark (activa por defecto con una sola peticion) o DFlash2 (`--spec dflash2`), y tambien por busqueda en contexto.
- Concurrencia de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Ejecucion de expertos enrutados en GPU, en memoria de host fijada o leidos desde el archivo.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con reutilizacion de prefijo de prompt y hasta ocho peticiones concurrentes, y devuelve llamadas a herramientas compatibles con OpenAI para consultar sistemas de back-office.
- Agentes con *tool calling* en produccion: los bloques JSON de llamada se exponen como llamadas de herramienta estandar, lo que permite integrarlo en orquestadores que ya hablan el protocolo de OpenAI sin adaptadores propios.
- Analisis de imagenes con texto: la torre de vision en Q8_0 permite tareas de descripcion, extraccion de datos de documentos o preguntas sobre capturas, con el mismo modelo que genera la respuesta textual.
- Razonamiento asistido con modo *thinking*: util para tareas que requieren descomposicion en pasos, como planificacion o diagnostico, con los bloques de razonamiento separados de la respuesta final.
- Reranking y decisiones tipadas: el soporte de reranking y de decisiones tipadas lo hace apto para pipelines de recuperacion y clasificacion de baja latencia.
- Despliegue en servidor con decodificacion especulativa: con DSpark activo para una peticion o DFlash2 para varias, se reduce la latencia de generacion en entornos con GPU unica.
- Evaluacion de cuantizacion sin perdida: como referencia para comparar el impacto de MXFP8 frente a BF16 en los bancos de expertos de las capas 20-23.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que UD-Q8_K_XL es la cuantizacion mas grande de Unsloth y la referencia de sus mediciones de divergencia KL, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 92,4 GB; el archivo con bancos en BF16 ocupa 24.421.141.504 bytes (unos 24,4 GB) y el archivo sin drafter DFlash2, 23.785.597.440 bytes (unos 23,8 GB). La variante con expertos MXFP8 no tiene tamano publicado, pero al ser exacta respecto a BF16 ocupa un espacio comparable.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en GPU de 24 GB o mas con los expertos en host o en archivo, y en GPU de 40-80 GB (A100, H100) si se mantienen en VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, siempre que los expertos enrutados se coloquen en memoria de host fijada o se lean del archivo.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), en builds posteriores al 2026-11-25.3; imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este archivo.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DSpark o DFlash2 esta pensada para reducir la latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3 | 26,4 B totales / 3,4 B activos | No disponible (ventana de 1.024 + capas globales) | Sin benchmarks publicados | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini (base, thinkingmachines) | 26,4 B totales / 3,4 B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-GGUF (unsloth) | 26,4 B totales / 3,4 B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF estandar |
| Otras variantes NInfer-all (UD-IQ1_M, UD-Q2_K_XL, UD-Q3_K_XL, UD-IQ4_XS, APEX-I MiniPlus V2.1) | 26,4 B totales / 3,4 B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | Solo NInfer-all |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all, el fork de WaveCut; las builds estandar de NInfer lo rechazan y las anteriores al 2026-11-25.3 fallan con `unknown tensor format: mxfp8`.
- Dependencia de un motor mantenido por una sola persona, que ademas solicita patrocinio para costear las GPU de pruebas; riesgo de continuidad.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Contexto limitado en la mayoria de capas (ventana de 1.024 posiciones, con atencion global solo en las capas 5, 11, 17 y 23); no hay longitud de contexto maxima declarada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los artefactos derivados deben conservar los avisos correspondientes.
- El drafter DFlash2 es el unico componente recuantizado (Q8_G32), por lo que la decodificacion especulativa con el puede diferir ligeramente de la del modelo original.
- La model card esta parcialmente truncada en la descripcion del bloque MoE (se indica 128 expertos, sin detalle completo).

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Variantes NInfer-all: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all
