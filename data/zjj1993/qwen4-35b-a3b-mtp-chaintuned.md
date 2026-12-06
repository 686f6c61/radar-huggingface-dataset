# zjj1993/Qwen4-35B-A3B-MTP-ChainTuned

## Resumen

Qwen4-35B-A3B-MTP-ChainTuned es una cabeza de prediccion multi-token (MTP, multi-token prediction) afinada especificamente para el modelo Qwen4-35B-A3B de Alibaba. No es un modelo generativo autonomo, sino un componente auxiliar de decodificacion especulativa: sustituye la capa MTP integrada del modelo base para que sus borradores encadenados (pasos 2, 3 y 4 de una ventana especulativa) se acepten con mucha mas frecuencia. Lo desarrolla el usuario zjj1993 y se publica bajo licencia Apache-2.0.

El modelo base Qwen4-35B-A3B es un transformer MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token, pero la cabeza MTP que aqui se distribuye es un bloque pequeno de 1.875.743.488 parametros (de los cuales solo 52 millones son entrenables y no pertenecientes a expertos). El resultado practico es un incremento de velocidad de decodificacion del 9-10 % en una RTX 3090 Ti con el motor Strata, sin alterar la distribucion de salida del modelo objetivo.

Su relevancia es acotada pero tecnica: demuestra que afinar solo los pasos encadenados de una cabeza MTP (y no solo el primer paso) produce ganancias medibles en aceptacion de borradores, siguiendo la receta del paper FastMTP (arXiv 2509.18362). Es util para quien ya sirve Qwen4-35B-A3B con decodificacion especulativa y quiere exprimir mas throughput sin cambiar de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP (multi-token prediction) para Qwen4-35B-A3B: mezcla de hiperconexion, atencion QSA con puerta y RoPE parcial, MoE de 256 expertos + experto compartido |
| Parametros totales | 1.875.743.488 (cabeza MTP; el modelo base Qwen4-35B-A3B tiene 35B) |
| Parametros activos | 52M entrenables en el bloque MTP (expertos, embedding y cabeza de salida congelados); modelo base ~3B activos |
| Longitud de contexto | 262.144 tokens (segun la configuracion de Strata del autor; heredada del modelo base) |
| Tipos de cuantizacion | Q4_0 (expertos en runtime Strata), Q8_0 (GGUF de la cabeza); modelo base en UD-Q4_K_XL (Unsloth) |
| Idiomas soportados | Ingles y chino (vocabulario de borrador de 108.810 tokens); no se declaran otros |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) y directorio runtime Strata (`dense.bin`, `experts.bin`, `draft_vocab.bin`) |

## Arquitectura y entrenamiento

La cabeza replica el grafo MTP de Qwen4 en llama.cpp: mezcla de hiperconexion, atencion QSA con puerta y RoPE parcial, y una capa MoE de 256 expertos mas un experto compartido. Lee el estado de hiperconexion de 8192 dimensiones (`h_nextn`) que produce el modelo objetivo y emite una distribucion sobre el siguiente token. En esta publicacion solo se entrenan los 52 millones de parametros no pertenecientes a expertos; los 256 expertos, el embedding y la cabeza de salida permanecen congelados.

El entrenamiento es por autodestilacion: se generaron 3.132 secuencias (2,6 millones de tokens) con Qwen4-35B-A3B en UD-Q4_K_XL respondiendo prompts en ingles, chino y codigo, la mitad con modo thinking. Para cada posicion se volcaron el estado `h_nextn` y la distribucion top-20 del modelo objetivo, y se entreno con entropia cruzada suave contra esa distribucion. Los pasos encadenados se entrenan tal como el motor los genera: el paso j lee el residuo del paso anterior y atiende al contexto aceptado mas su propia cadena. La version v2 uso 2 pasos encadenados, 3 epocas y lr 5e-5; la v3 partio de v2 con 4 pasos encadenados, peso de perdida 0,6^(j-1), 1 epoca y lr 3e-5. Todo el entrenamiento cupo en una RTX 3090 en menos de una hora. El puerto a PyTorch reproduce el grafo de llama.cpp con coincidencia top-1 del 100 % en posiciones cortas y del 98,5 % en posiciones de 2K tokens.

## Capacidades

- Aceleracion de decodificacion especulativa: sustituye la capa MTP integrada de Qwen4-35B-A3B y aumenta la aceptacion de borradores encadenados.
- Generacion de borradores multi-paso: emite hasta 4 tokens de borrador por ventana especulativa con aceptacion creciente en pasos 2 a 4.
- Preservacion exacta de la distribucion del modelo objetivo: al usar aceptacion exacta en decodificacion especulativa, el texto generado es identico al del modelo base.
- Soporte bilingue de borradores: vocabulario de 108.810 tokens que cubre ingles, chino y los tokens que Qwen4 genera habitualmente.
- Compatibilidad con prompts con y sin modo thinking (la mitad del dataset de entrenamiento incluia thinking).
- Integracion con el motor Strata mediante el flag `--mtp DIR`.
- Exportacion a GGUF con el mismo layout que el sidecar MTP de Unsloth, para construir runtimes propios.
- No realiza tool calling, agentes ni vision por si misma: esas capacidades pertenecen al modelo base.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B con mayor throughput: en un despliegue Strata existente, apuntar `--mtp` al directorio `strata/` eleva la decodificacion de ~216 a ~237-239 tok/s en una RTX 3090 Ti sin cambiar el modelo ni el hardware.
- Edicion de codigo asistida con muchos tokens copiados: en cargas con edicion intensiva en copia, el autor mide ~389-391 tok/s frente a ~372-376 del stock, lo que reduce la latencia percibida en herramientas de autocompletado y refactorizacion.
- Chat interactivo con prompts cortos: con esta cabeza, la decodificacion en prompts cortos alcanza ~268 tok/s (media geometrica 251-255), adecuada para asistentes conversacionales de baja latencia.
- Procesamiento de contextos largos: con `--max-context 262144` y prefill de 8192, un prompt de 150K tokens se lee en ~43 s, util para analisis de documentos extensos o repositorios completos.
- Investigacion en decodificacion especulativa: el codigo, la herramienta de volcado y los scripts A/B publicados permiten reproducir el experimento y probar variantes de entrenamiento encadenado.
- Despliegue bilingue ingles-chino: el vocabulario de borrador y los datos de entrenamiento cubren ambos idiomas, con ganancias de aceptacion medidas en los dos (paso 4: 56,5 % en ingles y 51,7 % en chino frente a ~20 % del stock).
- Construccion de runtimes propios: el GGUF Q8_0 sirve como fuente para generar un runtime Strata alternativo con `tools/qwen4_mtp_rt.py`.

## Benchmarks y rendimiento

Datos del autor en RTX 3090 Ti, Strata 0.1.75.1, UD-Q4_K_XL, `--spec 4 --spec-min-p 0.35`, 800 tokens de salida, temperatura 1.0 / top-p 0.95 / top-k 20, prompts no vistos:

| Cabeza MTP | Global (tok/s) | Ingles | Chino | Edicion con copia | Prompts cortos (gmean) | Borradores aceptados |
|---|---:|---:|---:|---:|---:|---:|
| Stock | 216,2 / 216,9 / 216,8 | 218-221 | 214-215 | 372-376 | 224-235 | 56-61 % |
| Esta cabeza (v3) | 239,4 / 236,8 | 243-246 | 232-234 | 389-391 | 251-255 | 63-64 % |

Aceptacion esperada por paso encadenado (probabilidad del token top de la MTP bajo el objetivo):

| | Paso 1 | Paso 2 | Paso 3 | Paso 4 |
|---|---:|---:|---:|---:|
| Stock, ingles | 78,4 % | 47,5 % | ~29 % | ~20 % |
| v3, ingles | 78,0 % | 69,5 % | 62,5 % | 56,5 % |
| Stock, chino | 73,2 % | 44,1 % | ~29 % | ~20 % |
| v3, chino | 72,8 % | 63,7 % | 56,9 % | 51,7 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; al tratarse de una cabeza de decodificacion especulativa con aceptacion exacta, la calidad de salida es la del modelo base.

## Requisitos de hardware

- VRAM estimada: la cabeza ocupa 2,5 GB en el repositorio (Q8_0 GGUF y runtime Strata con expertos Q4_0); se suma a la del modelo base Qwen4-35B-A3B en UD-Q4_K_XL.
- GPU recomendadas: el autor valida en una unica RTX 3090 Ti (24 GB) con el modelo base cuantizado; no hay datos publicados para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 3090 Ti con el modelo base en UD-Q4_K_XL y Strata.
- Opciones de despliegue: motor Strata (validado), llama.cpp (el GGUF sigue el layout del sidecar de Unsloth pero no se ha probado en llama.cpp), y construccion de runtimes propios con `tools/qwen4_mtp_rt.py`.
- Latencia y throughput: ~237-239 tok/s global, ~243-246 tok/s en ingles, ~232-234 tok/s en chino, ~389-391 tok/s en edicion con copia y ~268 tok/s en prompts cortos; prefill de 150K tokens en ~43 s.
- Configuracion de referencia: `--kv fp16 --kv-grow --max-context 262144 --expert-cache auto --prefill 8192 --lookup-chain 4 --ple-io direct --spec 4 --spec-min-p 0.35`. Con `--spec 5` y `--spec 6` el rendimiento baja (230 y 224 tok/s frente a 237).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput (RTX 3090 Ti) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B MTP stock (integrada) | Cabeza MTP original | 1.875.743.488 | 262.144 | ~216 tok/s | Apache-2.0 | Incluida en el modelo base |
| Qwen4-35B-A3B-MTP-ChainTuned (este) | Cabeza MTP afinada | 1.875.743.488 | 262.144 | ~237-239 tok/s | Apache-2.0 | Hugging Face (zjj1993) |
| Sidecar MTP de Unsloth | Cabeza MTP empaquetada | no disponible | no disponible | no disponible | no disponible | Hugging Face (Unsloth) |

No se dispone de datos de otras cabezas MTP comparables con mediciones publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Qwen4-35B-A3B y un motor con decodificacion especulativa (Strata) no genera texto por si mismo.
- Solo validado en Strata 0.1.75.1 sobre una RTX 3090 Ti; el autor no lo ha probado en llama.cpp ni en otras GPU o motores.
- Cobertura limitada a ingles y chino; no se declaran otros idiomas y el vocabulario de borrador esta sesgado a esos dos idiomas y al codigo.
- Las cifras de aceptacion de los pasos 3 y 4 del stock proceden de una muestra menor, segun el propio autor.
- El rendimiento depende de la configuracion especulativa: `--spec 5` y `--spec 6` son mas lentos que `--spec 4` en la GPU de referencia.
- Riesgo de alucinacion: no aplica a la cabeza (aceptacion exacta preserva la distribucion del objetivo); el riesgo es el del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los GGUFs de Unsloth utilizados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.
- Entrenado con datos autogenerados por el propio Qwen4, lo que puede heredar sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/zjj1993/Qwen4-35B-A3B-MTP-ChainTuned
- Repositorio de codigo, herramienta de volcado y scripts A/B: https://github.com/zengjiajun0623/qwen4-mtp-chaintune
- Motor Strata: https://github.com/Niko1221/Strata
- Paper FastMTP: https://arxiv.org/abs/2509.18362
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
