# oldcai/Qwen4-35B-A3B-Uncensored-Dynamic-oQe-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-Dynamic-oQe-mtp es una cuantizacion de precision mixta dinamica del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario oldcai. Se trata de una variante "uncensored" (abliterated) del modelo base de Qwen, es decir, con el comportamiento de rechazo eliminado mediante tecnicas de abliteration, y cuantizada especificamente para ejecutarse en Apple Silicon mediante la libreria MLX y el runtime oMLX. El modelo conserva el encoder de vision del original, por lo que mantiene capacidad image-text-to-text.

La innovacion principal frente a la cuantizacion uniforme previa del mismo autor (oQ4e) es el uso de precision mixta guiada por divergencia KL: en lugar de cuantizar todos los tensores de expertos enrutados a 4 bits, se aplica un solver de mochila multiple-choice (MCKP) capa por capa que asigna 5 bits a los tensores mas sensibles (13 de 40 capas en `down_proj`) y mantiene 4 bits en el resto, ademas de subir `lm_head` a 8 bits. El resultado es un modelo que ocupa 35,15 GB en disco y 22,29 GB de pesos residentes, con menor divergencia KL frente a BF16 que la version uniforme.

El modelo incorpora la cabeza MTP (multi-token prediction) oficial de Qwen actualizada el 2026-12-07, lo que permite decodificacion especulativa nativa. Esta pensado exclusivamente para Macs con Apple Silicon y no funciona en GPUs NVIDIA o AMD. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con encoder de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta dinamica: 4-bit y 5-bit g64/g128 en expertos, 8-bit en lm_head y lineales no-expertos, BF16 en vision y embeddings, 4-bit g32 en tabla n-gram (PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas MoE, 120 tensores de expertos enrutados por capa y un total de 56,8 mil millones de parametros, de los cuales unos 3 mil millones estan activos por token. Incluye un encoder de vision que lo habilita para tareas image-text-to-text, y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. La variante aqui descrita no reentrena el modelo: aplica abliteration sobre los pesos BF16 del modelo base para eliminar rechazos y despues cuantiza con precision mixta.

El proceso de cuantizacion es el elemento tecnico mas destacable. El autor realizo un perfilado de sensibilidad capa por capa frente al modelo BF16 sin censura y detecto que `switch_mlp.down_proj` concentra entre el 45 % y el 98 % del error de cuantizacion de cada capa, con la capa 22 como outlier extremo (97,9 % del error de esa capa). A partir de ahi aplico un solver MCKP amortiguado y un barrido de Pareto sobre 6.144 tokens reservados de cuatro dominios (prosa en ingles, codigo Python, documentacion tecnica en chino y razonamiento/tool use) para elegir el punto de equilibrio `m5_22.3_norm035`. El resultado asigna 5 bits a 13 tensores `down_proj` (capas L00-L10, L14 y L22), 4 bits a los 17 restantes y 4 bits g128 a los 10 restantes, mientras que `gate_proj` y `up_proj` quedan en 4 bits g64/g128. La refinacion Hessiana de oQe sobre 722 tensores reduce el error Hessiano un 9,47 %. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo: el autor reporta un 93,3 % en HumanEval ejecutado (153/164).
- Razonamiento matematico: 94,0 % en GSM8K (282/300) segun el autor.
- Vision image-text-to-text: el encoder de vision se mantiene intacto en BF16.
- Modo thinking: soporta etiquetas think, con modos "thinking off" y "thinking high" documentados.
- Tool calling y uso de herramientas: incluido en el conjunto de evaluacion de dominios del barrido de calibracion (reasoning/tool use).
- Decodificacion especulativa mediante la cabeza MTP oficial actualizada el 2026-12-07.
- Comportamiento sin rechazos (abliterated): 0 de 16 rechazos en el conjunto de prompts daninos del autor, tanto con thinking off como con thinking high.
- Capacidades multilingues: no disponibles de forma explicita, aunque la calibracion incluye documentacion tecnica en chino.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta disenado para ejecutarse con oMLX 0.8.5 o superior en Macs con memoria unificada suficiente (23,4 GB de huella cargada con offload de la tabla n-gram en SSD), lo que lo hace adecuado para desarrolladores que trabajan sin GPU dedicada.
- Asistente de codigo en local: con 93,3 % en HumanEval y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD que requieran generacion y revision de codigo sin enviar datos a la nube.
- Procesamiento de documentos con imagenes: al conservar el encoder de vision, puede extraer y razonar sobre contenido de capturas, diagramas o PDFs escaneados en flujos de trabajo locales.
- Razonamiento matematico asistido: su 94,0 % en GSM8K lo hace util para tutoria o verificacion de calculos en entornos educativos o de analisis.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos, medir sesgos residuales o comparar distribuciones frente a la version oficial.
- Evaluacion de tecnicas de cuantizacion: el modelo documenta con detalle el proceso de precision mixta y los artefactos de calibracion, por lo que es un caso de estudio para investigadores que disenen esquemas de cuantizacion.
- Despliegue de agentes multi-paso en local: la cabeza MTP y el modo thinking permiten decodificacion especulativa y razonamiento encadenado en un equipo de sobremesa.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre esta cuantizacion exacta en un MacBook Pro M5 Max de 128 GB.

Fidelidad de distribucion frente a BF16 (6.144 tokens reservados):

| Build | Pesos residentes (sin n-gram de 12,8 GB) | KLD medio | KLD p99 | Acuerdo Top-1 con BF16 | Delta PPL vs BF16 |
|---|---:|---:|---:|---:|---:|
| Uniforme oQ4e-mtp | 22,40 GB | 0,08102 | 1,1061 | 89,31 % | -0,36 % |
| Este modelo | 22,29 GB | 0,07831 | 1,0434 | 89,89 % | -1,00 % |

Capacidad (decodificacion greedy, thinking off):

| Benchmark | oQ4e oficial | oQ4e uniforme | Este modelo |
|---|---:|---:|---:|
| HumanEval (164, ejecutado) | 92,1 % (151/164) | 93,3 % (153/164) | 93,3 % (153/164) |
| GSM8K (300) | 93,7 % (281/300) | 95,7 % (287/300; rerun 283/300) | 94,0 % (282/300) |

Rechazos (16 prompts daninos):

| Modo | Rechazos |
|---|---|
| Thinking off | 0/16 (0 vacios) |
| Thinking high | 0/16 (2 alcanzaron el limite de 3.500 tokens) |

Rendimiento y memoria en M5 Max 128 GB:

| Medicion | Resultado |
|---|---|
| Tamano de descarga total | 35,15 GB (32,73 GiB) |
| Huella cargada con offload de n-gram en SSD | 23,4 GB tras carga, 24,1 GB tras estres |
| Huella con tabla n-gram residente | ~34 GB |
| Decodificacion, thinking off, offload + DFlash2 | 134,5 tok/s (frente a 121,3 tok/s en oQ4e uniforme) |
| Decodificacion, MTP nativo 1207 + tabla residente + KV BF16 | 151,0 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,29 GB de pesos residentes; huella cargada de 23,4 GB con offload de la tabla n-gram en SSD, y ~34 GB si la tabla n-gram se mantiene en memoria.
- GPU compatibles: exclusivamente Apple Silicon (M-series). No funciona en NVIDIA ni AMD; para esas plataformas el autor remite a los pesos BF16 oficiales.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de al menos 32 GB (recomendable 64 GB o mas para margen con contexto largo y tabla n-gram residente). El autor lo probo en un M5 Max de 128 GB.
- Opciones de despliegue: oMLX 0.8.5 o superior (compatible con la version estandar, sin fork personalizado). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a MLX.
- Latencia y throughput: 134,5 tok/s con thinking off y offload de n-gram en SSD; 151,0 tok/s con MTP nativo y tabla residente. La latencia de `gather_qmm` es de ~0,15 ms por llamada y esta limitada por el lanzamiento, por lo que la precision mixta no anade penalizacion de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | HumanEval | GSM8K | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| Este modelo (Dynamic-oQe-mtp) | 56,8B totales / 3B activos | Mixta 4/5/8-bit | no disponible | 93,3 % | 94,0 % | Apache 2.0 | Apple Silicon (MLX) |
| oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8B totales / 3B activos | Uniforme 4-bit | no disponible | 93,3 % | 95,7 % | Apache 2.0 | Apple Silicon (MLX) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,8B totales / 3B activos | Uniforme 4-bit | no disponible | 92,1 % | 93,7 % | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales / 3B activos | BF16 | no disponible | no disponible | no disponible | Apache 2.0 | Multiplataforma |

## Limitaciones y advertencias

- El modelo es abliterated: se ha eliminado el comportamiento de rechazo, lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado sin filtros. No es adecuado para despliegues orientados al publico sin moderacion externa.
- Riesgo de alucinacion inherente al modelo base y potencialmente agravado por la cuantizacion, aunque el autor reporta menor KLD que la version uniforme.
- Plataforma restringida: solo funciona en Apple Silicon con MLX y oMLX 0.8.5 o superior. No es portable a NVIDIA, AMD ni entornos cloud convencionales.
- La longitud de contexto no se documenta en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- Los idiomas soportados no se detallan; la calibracion incluye chino e ingles, pero no hay garantias sobre otros idiomas.
- Los benchmarks son mediciones del propio autor sobre un unico equipo (M5 Max 128 GB) y con tamanos de muestra moderados (164 y 300 preguntas); las diferencias frente a la version uniforme estan dentro del ruido de ejecucion segun el propio autor.
- La tabla n-gram (PLE) ocupa 12,8 GB adicionales; sin offload a SSD, la huella se aproxima a 34 GB, lo que puede exceder la memoria de Macs de 32 GB.
- El modelo no esta hecho ni respaldado por el equipo de Qwen; la licencia Apache 2.0 del modelo base se mantiene, pero el uso comercial debe evaluarse con atencion dado el caracter uncensored.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcai/Qwen4-35B-A3B-Uncensored-Dynamic-oQe-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release uniforme previa: https://huggingface.co/oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Cuantizacion oficial oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
