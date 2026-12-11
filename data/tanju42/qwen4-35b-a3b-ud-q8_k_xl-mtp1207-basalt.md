# Tanju42/Qwen4-35B-A3B-UD-Q8_K_XL-MTP1207-Basalt

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (de ahi el sufijo A3B). Este repositorio concreto, publicado por el usuario Tanju42, no es el modelo original sino un empaquetado cuantizado en formato Basalt (`.basalt`) a precision UD-Q8_K_XL, con la cabeza de decodificacion especulativa MTP-1207 injertada a partir del checkpoint oficial en BF16.

El paquete es autocontenido: incluye tokenizer, pesos densos, expertos, secciones hc8, torre de vision, codebooks DFlash2 y las secciones MTP. Se construyo el 11 de diciembre de 2026 en un equipo con una RTX 5090 de 32 GB y 64 GB de DDR5, y esta pensado para el motor de inferencia Basalt (version 0.7.1/0.7.3). Su relevancia radica en que combina una cuantizacion de alta calidad (Q8) con una cabeza de drafter que acelera la decodificacion especulativa sin sacrificar fidelidad respecto al modelo original.

La licencia es Apache-2.0, heredada tanto de la cuantizacion base (obra de lukyjay) como del checkpoint oficial de Qwen. El pack mide 62.234.884.194 bytes (unos 58 GiB) y ocupa 35,0 GiB en carga segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | aproximadamente 3 mil millones (3B) por token |
| Longitud de contexto | 262.144 tokens (segun configuracion recomendada) |
| Tipos de cuantizacion | UD-Q8_K_XL (unica incluida en este pack); el modelo base ofrece tambien MXFP8 y NVFP4 en otros packs |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), contenedor propio del motor Basalt; incluye secciones densas, expertos, hc8, vision, DFlash2 y MTP |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35B parametros totales y unos 3B activos por token, lo que permite un coste de computo por token comparable a un modelo denso de ~3B manteniendo la capacidad de representacion de un 35B. Incluye una torre de vision (el pack configura `vision: dynamic`), lo que lo convierte en un modelo multimodal. El checkpoint oficial incorpora una cabeza MTP (Multi-Token Prediction) que actua como drafter para decodificacion especulativa.

Este repositorio no entrena el modelo: parte de una cuantizacion UD-Q8_K_XL ya empaquetada en Basalt (con las secciones `nextn` eliminadas) y le injerta las capas draft MTP en BF16 procedentes del checkpoint oficial de Qwen4-35B-A3B (revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`). El injerto se realizo con un script de empalme de secciones derivado de las herramientas oficiales de conversion, y se documenta cada SHA-256 de entrada en `graft-manifest.json`. El motor Basalt >= 0.7.2 permite repetir el proceso con `tools/convert/convert.py --mtp-source <dir>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original, ya que la model card de este repositorio solo documenta el proceso de cuantizacion e injerto.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo Qwen4-35B-A3B.
- Procesamiento de vision: el pack incluye torre de vision y se configura con `vision: dynamic`.
- Decodificacion especulativa mediante cabeza MTP injertada, con ganancias medidas de +10,4 % en conversacion y +11,6 % en prosa frente al drafter DFlash2 por defecto.
- Contexto largo: soporta hasta 262.144 tokens en la configuracion recomendada, con buen comportamiento en needle-in-haystack a 46k tokens (estado "green" con MTP).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque es esperable en la familia Qwen4; debe verificarse con el checkpoint original.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana y decodificacion especulativa MTP, es adecuado para dialogos multi-turno extensos donde el historial completo debe permanecer en contexto, con una mejora medida de +10,4 % en velocidad de decodificacion conversacional.
- Analisis de documentos extensos con vision: al incluir torre de vision y contexto de 262k, puede procesar informes, contratos o papers con figuras y tablas en una sola pasada.
- Generacion de prosa y redaccion asistida: el drafter MTP rinde especialmente bien en prosa (+11,6 %), por lo que es una opcion solida para tareas de redaccion larga donde prima el throughput.
- RAG sobre corpus grandes: el comportamiento "green" en needle-in-haystack a 46k tokens lo hace apto para recuperacion aumentada con muchos fragmentos inyectados en contexto.
- Despliegue en estacion de trabajo con GPU consumer: con 35,0 GiB de carga y una RTX 5090 de 32 GB mas 64 GB de DDR5, es viable en hardware de gama alta no enterprise, lo que facilita prototipado local de agentes y pipelines.
- Evaluacion comparativa de cuantizaciones: con KLD 0.0330 y Top-1 95,78 %, sirve como referencia de calidad frente a packs MXFP8 y NVFP4 del mismo modelo en estudios de compresion.
- Inferencia de baja latencia con salida estructurada: aunque DFlash2 lidera en salida estructurada (+3,3 %), el pack sigue siendo valido para JSON y formatos reglados cuando se prioriza la coherencia global.

## Benchmarks y rendimiento

| Metrica | Este pack (UD-Q8_K_XL + MTP) | MXFP8 oficial | NVFP4 oficial |
|---|---|---|---|
| KLD | 0,0330 | 0,0390 | 0,0711 |
| Top-1 | 95,78 % | 95,37 % | 93,67 % |

| Prueba de decodificacion (spec 8, RTX 5090) | MTP injertado | DFlash2 por defecto |
|---|---|---|
| Conversacion | +10,4 % | referencia |
| Prosa | +11,6 % | referencia |
| Salida estructurada | referencia | +3,3 % |
| Needle-in-haystack 46k | green | amber |

| Medida de sistema | Valor |
|---|---|
| Carga | 35,0 GiB en 13,1 s (Basalt 0.7.3) |
| Tamano del archivo | 62.234.884.194 bytes |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 35,0 GiB en carga con UD-Q8_K_XL; el autor lo ejecuta en una RTX 5090 de 32 GB apoyandose en 64 GB de DDR5 (el autor del pack base uso 128 GB).
- GPU recomendadas: RTX 5090 (32 GB) segun las mediciones del autor; para evitar offload a RAM se necesitarian GPUs con 40-48 GB o mas (A100 80 GB, H100, RTX 6000 Ada).
- Cabe en GPU consumer: si, en RTX 5090 con 64 GB de RAM del sistema; en GPUs de 24 GB requeriria offload intensivo y no esta medido.
- Opciones de despliegue: motor Basalt >= 0.7.3 (formato `.basalt` propietario); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: carga de 35,0 GiB en 13,1 s; ganancias de decodificacion de +10,4 % (conversacion) y +11,6 % (prosa) con MTP a spec 8. No se proporcionan tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B UD-Q8_K_XL + MTP) | 35B totales / 3B activos | 262.144 | 0,0330 / 95,78 % | Apache-2.0 | Basalt, RTX 5090 |
| Qwen4-35B-A3B MXFP8 oficial | 35B / 3B | no disponible | 0,0390 / 95,37 % | Apache-2.0 | checkpoint oficial |
| Qwen4-35B-A3B NVFP4 oficial | 35B / 3B | no disponible | 0,0711 / 93,67 % | Apache-2.0 | checkpoint oficial |
| Qwen4-35B-A3B GGUF UD-Q8_K_XL (lukyjay) | 35B / 3B | no disponible | no disponible | Apache-2.0 | GGUF/Basalt sin MTP |

No se dispone de datos de benchmarks estandar para comparar con modelos de otras familias; la comparativa se limita a las variantes de cuantizacion del mismo modelo documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia (11 de diciembre de 2026): es un artefacto reciente y sin validacion comunitaria independiente.
- El formato `.basalt` es propietario del motor Basalt; no es portable a vLLM, llama.cpp, Ollama ni TGI sin conversion.
- El injerto MTP se realizo con un script derivado de las herramientas oficiales en Basalt 0.7.1, no con el flujo oficial de 0.7.2; aunque se documentan los SHA-256, conviene verificar `graft-manifest.json` antes de uso en produccion.
- DFlash2 supera al MTP en salida estructurada (+3,3 %), por lo que para JSON estricto o generacion reglada puede ser preferible el drafter por defecto.
- En needle-in-haystack a 46k el estado con MTP es "green" pero con DFlash2 es "amber": el rendimiento en contexto muy largo depende del drafter elegido.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica en la model card; deben evaluarse con el checkpoint original de Qwen4-35B-A3B.
- La licencia Apache-2.0 permite uso comercial, pero requiere atribucion a lukyjay (cuantizacion base), a Qwen (checkpoint MTP) y a Tanju42 (injerto y mediciones).
- Las mediciones de rendimiento provienen de un unico host (RTX 5090 + 64 GB DDR5) y pueden no reproducirse en otros equipos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tanju42/Qwen4-35B-A3B-UD-Q8_K_XL-MTP1207-Basalt
- Pack base (lukyjay): https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Checkpoint oficial Qwen4-35B-A3B (revision referenciada): `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`
- Motor Basalt: repositorio no enlazado en la informacion disponible
- Paper, blog o demo: no disponible
