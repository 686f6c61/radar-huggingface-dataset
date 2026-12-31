# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen3-1.7B de Alibaba, empaquetada por Xylolabs en el formato de tiles nativo de los aceleradores Tenstorrent Tensix mediante la libreria `ttnn` y el stack `tt-metal`. El objetivo no es el despliegue en GPU convencional, sino ejecutar el modelo de forma eficiente sobre hardware Blackhole (por ejemplo, un TT-QuietBox 2) utilizando formatos de coma flotante por bloques (`bfloat4_b` y `bfloat8_b`).

El modelo conserva la arquitectura densa de Qwen3-1.7B: 1.700 millones de parametros totales (1.400 millones sin contar embeddings), 28 capas y una ventana de contexto de 32.768 tokens. Se ofrece en dos carpetas empaquetadas: `bfp8-packed` (2,758 GB, KL media de 0,0016 frente al BF16 de referencia) y `bfp4-packed` (2,402 GB, KL media de 0,04263), con la segunda un 7-14 % mas rapida en decodificacion a costa de una mayor degradacion numerica.

Es relevante por ser una de las pocas conversiones publicadas de un modelo generativo de Qwen3 al ecosistema Tenstorrent, con mediciones concretas de rendimiento (hasta 254,79 tok/s sostenidos en configuracion de 2 chips) y energia por token (0,346 J/tok en 1 chip), datos poco frecuentes en distribuciones comunitarias. La licencia Apache 2.0 heredada del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA con 16 cabezas Q y 8 KV, 28 capas |
| Parametros totales | 1.700 millones (1.400 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat8_b` y `bfloat4_b` por bloques (BFP), resto de tensores en BF16; empaquetado en tiles Tensix |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); unpack a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repositorio | 3,9 GB |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al Qwen3-1.7B upstream: un transformer causal denso de 28 capas con atencion de consultas agrupadas (GQA, 16 cabezas de consulta y 8 de clave-valor), 1,7 mil millones de parametros totales y 32.768 tokens de contexto. No se introduce ninguna modificacion estructural en esta distribucion; el trabajo de Xylolabs se limita a la cuantizacion selectiva y al empaquetado con destino al hardware Tensix.

El proceso de cuantizacion emplea formatos de coma flotante por bloques (`bfloat4_b` y `bfloat8_b`) especificos del acelerador. En `bfp8-packed`, las matrices de atencion y MLP se convierten a `bfloat8_b` y el resto de tensores permanece en BF16; en `bfp4-packed`, las matrices gate y up del MLP pasan a `bfloat4_b`, atencion y down del MLP a `bfloat8_b` y el resto a BF16. La calidad se evalua con divergencia KL frente al modelo BF16: 0,0016 para BFP8 y 0,04263 para BFP4 (medida sobre 16.240 posiciones en ingles y coreano). Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan detallados en la informacion proporcionada, aunque el modelo base declara soporte de modo thinking y no-thinking, prefiriendose RLHF y soporte de agentes en su model card upstream.

## Capacidades

- Generacion de texto en modo instructivo, heredada del Qwen3-1.7B base.
- Razonamiento en modo thinking y respuesta directa en modo no-thinking, conmutables mediante etiquetas think.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades declaradas del modelo base.
- Soporte de tool calling y function calling, orientado a integracion con agentes externos.
- Capacidades multilingues: el modelo base declara soporte de mas de 100 idiomas y dialectos; la evaluacion especifica de esta cuantizacion solo se ha publicado sobre ingles y coreano (16.240 posiciones).
- Ejecucion sobre hardware Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels`; decodificacion trazada y sin MTP durante las mediciones.
- Compatibilidad con el ecosistema oTensix bajo el nombre corto `qwen3:1.7b`.
- Nota: no se declaran capacidades de vision, audio ni multimodales.

## Casos de uso

- Servicio de generacion de texto de baja latencia en hardware Tenstorrent: con 1 chip Blackhole `p300c` se obtienen hasta 197,30 tok/s sostenidos con `bfp4-packed` y 172,67 tok/s con `bfp8-packed`, adecuado para asistentes conversacionales en despliegue edge o de laboratorio.
- Chat multi-turno con contexto medio-largo: la ventana de 32.768 tokens permite atender conversaciones extensas o resumir documentos de decenas de miles de tokens sin truncar el historial.
- Despliegue en cluster de 2 chips con escalado de throughput: con `bfp4-packed` en 2 chips se alcanzan 254,79 tok/s sostenidos y 230,64 tok/s en tg128 d=0, un incremento de aproximadamente el 29 % respecto a 1 chip, util para servir varios usuarios concurrentes en un TT-QuietBox 2.
- Procesado batch offline con restriccion energetica: la eficiencia energetica medida es de 0,346 J/tok en 1 chip con `bfp4-packed`; util para entornos con presupuesto de consumo fijo y tareas por lotes.
- Agentes que requieren tool calling: el modelo base soporta llamadas a herramientas, por lo que puede integrarse como planificador en pipelines agente sobre `tensix-runner` y el runtime de oTensix.
- Generacion asistida de codigo en entornos sin GPU NVIDIA: al ejecutarse en blackhole mediante `ttnn`, cubre casos internos de prototipado y generacion de scripts en infraestructura Tenstorrent ya existente.
- Evaluacion de tecnicas de cuantizacion BFP: la publicacion expone divergencia KL y curvas de rendimiento de `bfloat4_b` y `bfloat8_b`, lo que permite comparar el impacto de la cuantizacion sobre la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. Si se publican datos de rendimiento y fidelidad numerica en hardware Blackhole `p300c` (180 W TDP, batch 1, decodificacion trazada, MTP off, `ttnn 0.83.0`, `--kernels`, TP2/TP4 `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 10.049,47 | 178,04 | 140,94 | 197,30 | 68,3 | 0,346 |
| `bfp4-packed/` | 2 | 10.015,56 | 230,64 | 187,95 | 254,79 | 110,5 | 0,433 |
| `bfp4-packed/` | 4 | 7.752,57 | 206,49 | 170,13 | 223,03 | 184,7 | 0,828 |
| `bfp8-packed/` | 1 | 6.411,89 | 158,44 | 131,13 | 172,67 | 69,6 | 0,403 |
| `bfp8-packed/` | 2 | 10.051,21 | 217,54 | 177,83 | 237,90 | 119,7 | 0,503 |
| `bfp8-packed/` | 4 | 9.880,00 | 192,74 | 166,15 | 227,79 | 194,1 | 0,852 |

Datos adicionales:

| Metrica | `bfp4-packed/` | `bfp8-packed/` |
|---|---:|---:|
| Tamano empaquetado (GB) | 2,402 | 2,758 |
| KL media frente a BF16 | 0,04263 | 0,0016 |
| Ahorro de disco frente a BFP8 | 0,4 GB | no aplica |
| Coincidencia con Transformers (greedy) | 32/32 | 31+1/32 en 1 chip; 32/32 en 2 y 4 chips |

## Requisitos de hardware

- Inferencia diseñada para aceleradores Tenstorrent Blackhole (por ejemplo, TT-QuietBox 2); no se documentan requisitos de VRAM en GPU convencional.
- Consumo medido sobre 1 chip `p300c` a 180 W TDP: 68,3 W con `bfp4-packed` y 69,6 W con `bfp8-packed`; con 2 chips, 110,5 W y 119,7 W; con 4 chips, 184,7 W y 194,1 W.
- El modelo requiere `tensix-runner` v0.4.0 o superior y `tensix-kernels` v0.4.0 (clonado ligero con `--branch v0.4.0 --depth 1`).
- La primera ejecucion compila los kernels y lleva mas tiempo que las ejecuciones posteriores.
- Despliegue: `tensix-runner` como ejecutor principal, `oTensix` como cliente/integrador (nombre corto `qwen3:1.7b`) y `tensix_bfp.packed` para descomprimir a BF16 si se necesita inferencia en GPU/CPU.
- Rendimiento esperado: hasta 10.051,21 tok/s en prefilling (pp512) con 2 chips y 254,79 tok/s en decodificacion sostenida con `bfp4-packed` en 2 chips; en single-chip, 197,30 tok/s y 0,346 J/tok.
- No cabe en GPU de consumo sin usar el flujo de unpack a BF16, ya que los pesos están empaquetados en tiles Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix | 1.700 M | 32.768 | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Qwen/Qwen3-1.7B | 1.700 M | 32.768 | Safetensors BF16 | Apache 2.0 | Hugging Face (modelo base upstream) |
| `bfp4-packed/` vs `bfp8-packed/` (misma repo) | 1.700 M | 32.768 | BFP4 o BFP8 | Apache 2.0 | 2,402 GB vs 2,758 GB; KL 0,04263 vs 0,0016 |

No se dispone de comparaciones con otras cuantizaciones (GGUF, AWQ, GPTQ convencionales) del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce degradacion medible: KL media de 0,04263 frente a 0,0016 de BFP8, por lo que BFP4 es preferible solo cuando el throughput o el ahorro de memoria justifican el coste en calidad.
- La evaluacion de KL solo cubre 16.240 posiciones en ingles y coreano; no hay medicion publicada en castellano ni en el resto de los mas de 100 idiomas declarados por Qwen3.
- No hay benchmarks de calidad de tareas (razonamiento, codigo, matematicas) para esta distribucion; el usuario debe asumir el rendimiento del modelo base Qwen3-1.7B, no verificable aqui.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad ni de sesgo; el comportamiento es el del modelo base Qwen3-1.7B.
- Solo funciona en el stack Tenstorrent (`ttnn` 0.83.0, `tensix-runner` >= 0.4.0); fuera de ese stack exige descomprimir a BF16 y perder el ahorro de memoria.
- En hardware `p300c` las mediciones se hicieron con batch 1 y sin MTP; el throughput con batch mayores o con MTP puede diferir y no esta publicado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero copyright y atribucion del modelo base Qwen deben mantenerse; la repo declara un NOTICE con cambios respecto al original.
- Proyecto comunitario no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repo practicamente sin traccion (0 descargas, 0 likes en el momento de la consulta); conviene tener en cuenta la ausencia de soporte de la comunidad.
- Las etiquetas think se pueden insertar en la salida si el prompt no controla adecuadamente el modo thinking/no-thinking; hay que forzar el modo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-tenstorrent-tensix/
- Repo tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repo tensix-kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repo oTensix: https://github.com/XylolabsInc/oTensix
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Chat Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
