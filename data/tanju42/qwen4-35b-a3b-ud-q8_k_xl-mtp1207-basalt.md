# Tanju42/Qwen4-35B-A3B-UD-Q8_K_XL-MTP1207-Basalt

## Resumen
Este repositorio contiene un empaquetado nativo en formato `.basalt` del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) multimodal de 35 mil millones de parametros totales y aproximadamente 3 mil millones activos, desarrollado originalmente por Qwen. El pack lo publica Tanju42 el 11 de diciembre de 2026 y parte de la cuantizacion UD-Q8_K_XL de lukyjay (a su vez derivada del GGUF de Unsloth), a la que anade un proyector de vision en BF16 y una cabeza especulativa MTP-1207 injertada a partir del checkpoint oficial.

El problema que resuelve es el de acelerar la decodificacion de un modelo MoE grande en una GPU de consumo sin degradar la calidad respecto al BF16 de referencia. Segun las mediciones del autor, el pack mantiene un Top-1 del 95,72 % frente al BF16 (la medicion publicada del pack base, ya que el injerto solo anade la cabeza de borrador) y la cabeza MTP aporta un +10,4 % en conversacion y un +11,6 % en prosa frente al borrador DFlash2 por defecto, con especulacion 8.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de injerto de cabezas especulativas sobre cuantizaciones Q8_0 en el motor Basalt, con un unico fichero autocontenido de 62,2 GB que incluye tokenizer, expertos, torre de vision, codebooks DFlash2 y la cabeza MTP. Todo el contenido es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B) con decodificacion especulativa MTP |
| Parametros totales | 35 mil millones (modelo base) |
| Parametros activos | Aproximadamente 3 mil millones (MoE) |
| Longitud de contexto | 262.144 tokens (segun la configuracion recomendada) |
| Tipos de cuantizacion | UD-Q8_K_XL (Q8_0 en densas y expertos enrutados); proyector de vision y cabeza MTP en BF16; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico de 62.234.884.194 bytes) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 35 mil millones de parametros totales y unos 3 mil millones activos por token, con capacidad multimodal de entrada imagen-texto. Este repositorio no entrena el modelo: redistribuye una cuantizacion Q8_0 del mismo y le injerta una cabeza de borrador MTP (multi-token prediction) en BF16 procedente del checkpoint oficial Qwen4-35B-A3B en la revision `e45bb9529f2e6c3f4c2c91926a3e1619f296d`. El injerto se realizo con un script de empalme de secciones derivado de las herramientas oficiales de conversion de Basalt, y el fichero `graft-manifest.json` registra los SHA-256 de cada entrada.

La innovacion tecnica principal es la decodificacion especulativa en dos niveles: el motor incluye por defecto el borrador DFlash2 y el pack anade la cabeza MTP-1207 como alternativa. Con `"drafter": "mtp"` y `"spec": 8` se obtienen las ganancias citadas; sin esa opcion, el motor usa DFlash2. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento general en el modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision y proyector BF16 oficial.
- Decodificacion especulativa con cabeza MTP y con DFlash2, seleccionable por configuracion.
- Ventana de contexto larga de hasta 262.144 tokens segun la configuracion recomendada.
- Capacidad de atender contextos largos con calidad verificada en prueba de aguja en pajar a 46.000 tokens (resultado verde con MTP, ambar con DFlash2).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling, agentes y modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso
- Asistentes conversacionales de contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos y documentos completos en memoria, y el modo MTP mejora la latencia en conversacion (+10,4 % de decodificacion) precisamente en el turno interactivo.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text con proyector BF16, sirve para extraer y resumir informacion de capturas, formularios escaneados o diagramas en un mismo pipeline.
- Generacion de prosa y redaccion asistida: el borrador MTP rinde mejor en prosa (+11,6 %), por lo que es la configuracion adecuada para tareas de redaccion larga donde prima el throughput de decodificacion.
- Analisis de repositorios y documentacion extensa: la ventana de 262k tokens y el prefill medido de 16.981,7 t/s a 16k y 17.759,8 t/s a 64k permiten ingerir grandes volumenes de texto antes de responder.
- Despliegue en estacion de trabajo con GPU de consumo: con una RTX 5090 de 32 GB y 64 GB de DDR5 se carga en 13,1 s (35,0 GiB) usando `"ple-io": "direct"`, lo que habilita prototipado local de un MoE de 35B.
- Evaluacion y benchmarking de decodificacion especulativa: el pack sirve como banco de pruebas reproducible para comparar cabezas MTP y DFlash2 con la misma base de pesos.
- Servicio de inferencia con concurrencia moderada: `"max-running": 32` y KV en int8 permiten atender varias peticiones simultaneas en una sola GPU Blackwell.

## Benchmarks y rendimiento
Calidad frente a la referencia BF16 (suite de calidad de Basalt, cada fila segun la fuente citada):

| Pack | Top-1 vs BF16 | KLD vs BF16 | Incremento de perplejidad |
|---|---|---|---|
| Este pack (UD-Q8_K_XL + injerto MTP) | 95,72 % | no disponible | +0,71 % |
| UD-Q8_K_XL GGUF (BF16 denso) | 95,78 % ± 0,17 | 0,0330 ± 0,0019 | no disponible |
| Basalt MXFP8 (expertos) | 95,37 % ± 0,19 | 0,0390 ± 0,0020 | +1,2 % |
| Basalt NVFP4 (por defecto) | 93,67 % | no disponible | +4,7 % |

Rendimiento medido en RTX 5090 32 GB + 64 GB DDR5 con Basalt 0.7.3:

| Metrica | Valor |
|---|---|
| Decodificacion MTP vs DFlash2 (spec 8) | +10,4 % conversacion, +11,6 % prosa, −3,3 % estructurado |
| Decodificacion preset `community-1` (ponderada) | 681,0 t/s (conv 421,3 / struct 870,5 / prosa 358,4) |
| Prefill a 16k | 16.981,7 t/s |
| Prefill a 64k | 17.759,8 t/s |
| Carga del modelo (64 GB DDR5, `ple-io: direct`) | 35,0 GiB en 13,1 s |

## Requisitos de hardware
- VRAM: el fichero completo ocupa 62,2 GB, por lo que no cabe integro en una GPU de 32 GB; el motor Basalt gestiona el intercambio con RAM del sistema.
- GPU medida: NVIDIA Blackwell, concretamente RTX 5090 de 32 GB.
- RAM del sistema: 128 GB recomendados con `"ple-io": "ram"`; con 64-96 GB libres usar `"ple-io": "direct"` (probado con 64 GB DDR5).
- Motor: Basalt v0.7.2 o superior (construido y medido en 0.7.3), sin parches personalizados.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para el formato `.basalt`.
- Latencia y throughput: ver tabla de benchmarks (681,0 t/s de decodificacion ponderada y hasta 17.759,8 t/s de prefill en el hardware citado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B UD-Q8_K_XL + MTP) | 35B totales / ~3B activos | 262.144 | Top-1 95,72 % | Apache-2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B UD-Q8_K_XL GGUF (lukyjay) | 35B totales / ~3B activos | no disponible | Top-1 95,78 % ± 0,17 | Apache-2.0 | Hugging Face, GGUF |
| Basalt MXFP8 experts pack | 35B totales / ~3B activos | no disponible | Top-1 95,37 % ± 0,19 | Apache-2.0 | Hugging Face |
| Basalt NVFP4 (por defecto) | 35B totales / ~3B activos | no disponible | Top-1 93,67 % | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Dependencia exclusiva del motor Basalt v0.7.2 o superior y de GPU NVIDIA Blackwell; no es un GGUF portable a llama.cpp u Ollama.
- El rendimiento declarado se midio en una unica configuracion (RTX 5090 32 GB + 64 GB DDR5); no hay datos de otras GPU.
- La cabeza MTP mejora conversacion y prosa, pero empeora un 3,3 % en salidas estructuradas frente a DFlash2; conviene elegir el borrador segun la tarea.
- Las cifras de calidad provienen de fuentes distintas (README de lukyjay y documentacion de precision de Basalt), no de una ejecucion estandarizada en un mismo host; el 95,72 % corresponde a la medicion del pack base, no a una reevaluacion tras el injerto.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados no declarados; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Licencia Apache-2.0 heredada de ambos componentes, sin restricciones adicionales conocidas para uso comercial; se recomienda mantener la atribucion a lukyjay, al checkpoint Qwen4-35B-A3B y a Tanju42.
- El repositorio tiene un unico like y 299 descargas, por lo que la validacion por parte de la comunidad es todavia muy limitada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Tanju42/Qwen4-35B-A3B-UD-Q8_K_XL-MTP1207-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de origen (lukyjay): https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de precision de Basalt para Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
- Pull request con la medicion de comunidad: https://github.com/jesdga95/basalt/pull/2286
