# WaveCut/Flint-UD-Q4_K_XL-NInfer-v3

## Resumen

Flint-UD-Q4_K_XL-NInfer-v3 es un artefacto de inferencia en formato `.ninfer` (v3) del modelo Flint, un modelo de mezcla de expertos (MoE) de 39,8 mil millones de parametros con aproximadamente 2,5 mil millones de parametros activos por token, desarrollado originalmente por RecursiveSI y orientado a agentes de programacion. El artefacto lo publica WaveCut y se construye a partir de la cuantizacion UD-Q4_K_XL en GGUF de Unsloth, sin recuantizar: cada matriz conserva los bloques ggml del GGUF byte a byte y el motor los multiplica en su sitio.

El modelo resuelve el problema de ejecutar localmente un MoE grande de codigo con razonamiento y tool calling en hardware de consumo, manteniendo la fidelidad numerica de la cuantizacion original. Es relevante porque el formato `.ninfer` v3 y la familia Flint solo existen en la linea `iamwavecut/ninfer-all` (fork de NInfer), que anade decodificacion especulativa por busqueda de contexto, salida estructurada, decisiones tipadas y soporte para tool calls con formato GLM-4.7 devueltos como tool calls de OpenAI.

El archivo ocupa 25.109.604.096 bytes (23,4 GiB) y contiene 589 objetos: 293 FP32, 159 Q8_0, 85 Q5_K, 43 IQ4_XS, 3 Q4_K, 1 Q6_K y 1 IQ3_S. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: 49 bloques, 35 de ventana deslizante (513 posiciones, RoPE) y 14 de atencion completa (sin codificacion posicional) |
| Parametros totales | 39,8B |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | No disponible (ventana deslizante de 513 posiciones en 35 de los 49 bloques; longitud maxima no especificada) |
| Tipos de cuantizacion | Q8_0, Q5_K, IQ4_XS, Q4_K, Q6_K, IQ3_S (segun bloque, tal como eligio el GGUF); router, normas, QK norms y attention sinks en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (un unico archivo de 23,4 GiB, SHA-256 `601165e76d16a6e9abe46a0cbec007215b47936cc8085a463a872d9fc37d8d97`) |

Detalles adicionales del contenido: 2 bloques densos con MLP SwiGLU (6144) en Q8_0; 47 bloques MoE con 256 expertos enrutados, 6 por token, puntuaciones sigmoid renormalizadas, y un experto compartido (1024) por bloque MoE; tabla de tokens y cabeza no atada (150.144 tokens) en Q8_0.

## Arquitectura y entrenamiento

Flint es un transformer de mezcla de expertos con atencion hibrida: 35 de los 49 bloques usan atencion de ventana deslizante de 513 posiciones con RoPE, y 14 bloques usan atencion completa sin codificacion posicional. Los dos primeros bloques son densos (MLP SwiGLU de 6144) y los 47 restantes son MoE con 256 expertos enrutados, activando 6 por token con puntuaciones sigmoid renormalizadas, mas un experto compartido de 1024 en cada bloque MoE. La cabeza de salida no esta atada a la tabla de tokens (150.144 tokens).

El artefacto no entrena el modelo: convierte el GGUF `flint-UD-Q4_K_XL.gguf` de Unsloth (revision `20468edf`) a formato `.ninfer` v3 mediante la receta `flint_gguf` del repositorio `iamwavecut/ninfer-all` en la revision `25fda583`, tomando tokenizer, chat template y generation config de `RecursiveSI/flint` en la revision `2a247be0`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un canal propio del modelo (el motor separa el razonamiento en su canal).
- Programacion y agentes de codigo: el modelo esta etiquetado como `coding`, `agent` y `reasoning`.
- Tool calling / function calling con formato GLM-4.7, devuelto como tool calls de OpenAI.
- Salida estructurada y decisiones tipadas.
- Decodificacion especulativa por busqueda de contexto.
- Prompt-prefix reuse y de 1 a 8 peticiones concurrentes.
- Expertos enrutados ejecutables en GPU, en memoria de host fijada o leidos directamente del archivo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede encadenar pasos de razonamiento y tool calls (formato GLM-4.7) para tareas de edicion de codigo, ejecucion de comandos y verificacion, con hasta 8 peticiones concurrentes y reutilizacion de prefijos de prompt.
- Asistentes integrados en IDE: con ~2,5B parametros activos por token, la generacion es rapida aunque el modelo tenga 39,8B totales, lo que permite autocompletado y refactorizacion interactiva en estaciones de trabajo con GPU consumer.
- Pipelines de CI/CD con salida estructurada: el soporte de structured output y decisiones tipadas permite integrar el modelo en validaciones automaticas, generacion de parches y revision de codigo con respuestas parseables.
- Servicio de atencion tecnica a desarrolladores: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar documentacion o repositorios, siempre que el contexto efectivo se mantenga dentro de la ventana deslizante de 513 posiciones de los bloques locales.
- Despliegue privado en local: al ser Apache 2.0 y ejecutarse sobre el fork NInfer-all, se puede usar en entornos sin salida a Internet, con los expertos enrutados en memoria de host fijada si la VRAM es limitada.
- Evaluacion comparativa de cuantizaciones: al conservar los bloques ggml byte a byte, sirve para medir el impacto de la cuantizacion UD-Q4_K_XL frente a otras recetas sin introducir una segunda recuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo completo ocupa 23,4 GiB; con los expertos enrutados en memoria de host fijada o leidos del archivo, la VRAM necesaria puede ser inferior, pero no se especifica la cifra exacta en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor menciona que paga alquileres de GPU para probar NInfer-all, sin detallar modelos.
- GPU consumer: no se confirma compatibilidad ni modelos concretos; el requisito de 23,4 GiB de pesos completos supera la VRAM de las GPU consumer habituales salvo que se usen las opciones de expertos en host o streaming desde archivo.
- Opciones de despliegue: exclusivamente NInfer-all (`iamwavecut/ninfer-all`, rama `master`, build `2026-12-17.4` o posterior a `e1f2d961`), disponible en releases de GitHub o en la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este archivo.
- Latencia y throughput: no disponible. Se menciona soporte de decodificacion especulativa por busqueda de contexto y de 1 a 8 peticiones concurrentes, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Flint-UD-Q4_K_XL-NInfer-v3 | 39,8B totales, ~2,5B activos | No disponible (ventana deslizante de 513 en 35 bloques) | Apache 2.0 | `.ninfer` v3, solo NInfer-all |
| RecursiveSI/flint (original) | 39,8B totales, ~2,5B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/flint-GGUF (UD-Q4_K_XL) | 39,8B totales, ~2,5B activos | No disponible | Apache 2.0 | GGUF, ejecutable en motores ggml |

No se dispone de datos de rendimiento para comparar numericamente con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all; las builds estandar de NInfer lo rechazan. La familia Flint y los formatos `gguf_*` solo existen en esa linea desde el commit `25fda583`.
- Builds anteriores a `e1f2d961` decodifican algunos prompts como basura; es obligatorio usar una build igual o posterior.
- El autor advierte que el archivo publicado se genero con una revision anterior de la misma receta de conversion.
- Ventana de atencion local de 513 posiciones en 35 de los 49 bloques: las tareas que requieran contexto largo dependen de los 14 bloques de atencion completa, y la longitud maxima efectiva no esta documentada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni benchmarks.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- Dependencia de un fork mantenido por una sola persona que solicita patrocinadores para costear el alquiler de GPU; riesgo de continuidad del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Flint-UD-Q4_K_XL-NInfer-v3
- Modelo base: https://huggingface.co/RecursiveSI/flint
- GGUF de origen: https://huggingface.co/unsloth/flint-GGUF
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
