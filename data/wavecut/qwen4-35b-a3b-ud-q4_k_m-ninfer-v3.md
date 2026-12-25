# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por Qwen (Alibaba) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La version aqui descrita es un artefacto GGUF cuantizado por Unsloth (UD-Q4_K_M con cuantizacion dinamica) y adaptado por WaveCut para NInfer-all, un fork de NInfer. El modelo integra 40 capas: 30 de Gated DeltaNet y 10 de atencion dispersa (QSA), con 256 expertos enrutados por capa, de los cuales se activan 8 mas un experto compartido.

La relevancia de este artefacto es su capacidad para ejecutarse en GPU de consumo como la RTX 3090 y la RTX A6000, manteniendo la estructura MoE con precision mixta y decodificacion especulativa mediante un bloque MTP (multi-token prediction) y una cabeza de propuesta de 131.072 filas. Ademas, incluye una torre de vision en BF16 (0,9 GB), lo que habilita inferencia multimodal sobre imagenes y video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet, 10 de atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos mas 1 compartido, bloque MTP y torre de vision |
| Parametros totales | 35B (35128 millones, segun nomenclatura) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con precision mixta: Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0 y BF16; bloque MTP con matrices Q5_K re-cuantizadas a Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (estructura de bloques ggml preservada byte a byte) |

## Arquitectura y entrenamiento

El modelo combina 30 capas de Gated DeltaNet (una arquitectura de espacio de estados lineal con compuertas) con 10 capas de atencion dispersa QSA, lo que reduce el coste computacional frente a un transformer denso con atencion completa. Cada capa dispone de 256 expertos enrutados, de los que se activan 8 por token mas un experto compartido, resultando en aproximadamente 3.000 millones de parametros activos sobre un total de 35.000 millones. Incluye un embedding de n-gramas con hashing, una torre de vision para entrada multimodal y un bloque MTP para propuesta de tokens.

Los datos de entrenamiento, el numero de tokens y si hubo fases de RLHF o DPO no se especifican en la informacion disponible. La innovacion tecnica clave de este artefacto es la preservacion de la estructura de bloques ggml de cada tensor del GGUF original de Unsloth, con excepcion de las matrices de hiperconexion del bloque MTP, re-cuantizadas de Q5_K a Q8_0. Las matrices de enrutadores se mantienen en BF16 restauradas desde los valores F32 del GGUF original, y la cabeza de propuesta usa 131.072 filas del cabezal de salida en sus bloques Q8_0 para proyectar los borradores del MTP y validarlos contra la cabeza completa.

## Capacidades

- Generacion de texto y razonamiento multilingue (idiomas concretos no disponibles).
- Generacion de codigo y resolucion de problemas matematicos.
- Procesamiento de imagenes y video mediante la torre de vision incluida (mmproj-BF16, 0,9 GB) con preprocesadores de imagen y video.
- Decodificacion especulativa nativa con bloque MTP y cabeza de propuesta.
- Capacidad de agente y razonamiento multi-paso (inferida de la arquitectura MoE y el bloque MTP, no confirmada explicitamente en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en edicion de codigo en estaciones de trabajo: el modelo cabe en una RTX 3090 o A6000 gracias a la cuantizacion Q4_K_M y a los 3.000 millones de parametros activos, lo que permite autocompletado y refactorizacion con latencia reducida en local.
- Analisis de imagenes tecnicas y diagramas: la torre de vision integrada procesa imagenes y video junto con texto, apropiado para documentacion tecnica o inspeccion visual en pipelines automatizados.
- Generacion aumentada por recuperacion (RAG) con contexto multimodal: el modelo puede combinar fragmentos textuales y capturas de pantalla en un mismo prompt.
- Prototipado rapido de agentes conversacionales multi-turno: el bloque MTP acelera la generacion especulativa, mejorando el tiempo de respuesta en interacciones en tiempo real.
- Inferencia en entornos con recursos limitados: al activar solo 3B de 35B parametros por token, el modelo es adecuado para despliegues en una unica GPU de consumo o de gama profesional media.
- Evaluacion academica y experimental de arquitecturas hibridas Gated DeltaNet + atencion dispersa, al estar disponible en formato GGUF con cuantizacion mixta reproductible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 24,8 GB, lo que corresponde aproximadamente al tamano de los pesos cuantizados UD-Q4_K_M (Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0, BF16) junto con la torre de vision de 0,9 GB.
- GPU recomendadas segun las etiquetas del modelo: RTX 3090 (24 GB) y RTX A6000 (48 GB).
- Es probable que quepa en GPU de consumo con 24 GB de VRAM o mas, dado el tamano del artefacto de 24,8 GB (se requiere margen adicional para el contexto y la cache KV, no cuantificado en la informacion disponible).
- El artefacto solo funciona en NInfer-all, el fork de NInfer mantenido en github.com/iamwavecut/ninfer-all, desde el commit e626020593. Las builds stock de NInfer lo rechazan.
- El despliegue se recomienda via la imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 (o cuda12.9 para Pascal y Volta), o compilando las releases de NInfer-all.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este artefacto, GGUF Q4_K_M NInfer v3) | 35B totales, ~3B activos | No disponible | Benchmarks no disponibles | Apache 2.0 | Hugging Face (este repositorio) |
| Qwen4-35B-A3B (base de Qwen) | 35B totales, ~3B activos | No disponible | Benchmarks no disponibles | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B UD-Q4_K_M (Unsloth GGUF) | 35B totales, ~3B activos | No disponible | Benchmarks no disponibles | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |

No se dispone de datos cuantitativos de rendimiento para comparar directamente con otras alternativas.

## Limitaciones y advertencias

- El artefacto solo es compatible con NInfer-all; las builds stock de NInfer no lo cargan. Requiere el commit e626020593 o posterior de github.com/iamwavecut/ninfer-all.
- El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen (commit e45bb952); las copias descargadas antes de esa fecha contienen el bloque antiguo y deben descargarse de nuevo.
- La cache de contexto en disco y el perfil de expertos registrados con la version anterior del artefacto no son compatibles con la version nueva.
- Los idiomas soportados y la longitud de contexto no se especifican en la informacion disponible, lo que impide garantizar cobertura linguistica o contextos largos.
- Riesgo de alucinacion: habitual en modelos de lenguaje de este tamano; no se recoge informacion especifica sobre mitigaciones.
- La cuantizacion mixta Q4_K_M reduce la fidelidad numerica frente a pesos BF16, especialmente en los expertos enrutados cuantizados a Q4_K en 24 de las 40 capas; puede degradar tareas de razonamiento complejo.
- El modelo autor declara que paga el alquiler de GPU de NInfer-all con fondos propios y busca patrocinadores, lo que supone un riesgo de continuidad en el mantenimiento del fork.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Commit de actualizacion del bloque MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor para patrocinio: https://selit.ski/#contact
