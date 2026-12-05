# SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3

## Resumen

Qwen4-35B-A3B Uncensored MTP + DFlash2 Vision — NInfer v3 es una conversión comunitaria del modelo Qwen4-35B-A3B en su variante Heretic (abliterated), empaquetada en formato propietario NInfer v3 por el usuario SPK1337. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada para inferencia local en una única GPU RTX 4090 de 24 GB, con decodificación especulativa nativa (MTP y DFlash2) y torre de visión incluida. El modelo base es `synthetic0x/Qwen4-35B-A3B-Heretic-GGUF`, una versión abliterated de Qwen4 con arquitectura MoE de 35B parámetros totales y 3B activos.

La relevancia de esta ficha radica en su enfoque: llevar un MoE de 35B con contexto de hasta 131.072 tokens a hardware de consumo mediante offload de expertos a host y cuantización mixta SMX3_XL. El autor reporta hasta 194,2 tokens/s en decodificación con una sola RTX 4090, cifra que debe interpretarse con cautela porque corresponde a una única ejecución sobre un prompt corto de 36 tokens y sin evaluación de calidad.

Se distribuye como artefacto `.ninfer` listo para ejecutar con el runtime NInfer v3, no como checkpoint GGUF o Transformers. La licencia es mixta (`mixed-component-licensing`), lo que obliga a revisar los términos de cada componente antes de cualquier uso comercial. El modelo es explícitamente "uncensored" y "abliterated", lo que implica la eliminación de mecanismos de rechazo y conlleva riesgos de seguridad y alineación significativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con MTP y torre de visión; conversión NInfer v3 |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 131.072 tokens (techo configurable en runtime) |
| Tipos de cuantizacion | SMX3_XL mixed precision; variantes MTP y DFlash2 Q8_0; KV cache int8 o rk4v4 |
| Idiomas soportados | no disponible |
| Licencia | mixed-component-licensing (other) |
| Formato de pesos | `.ninfer` (artefacto propietario NInfer v3; no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos por token, lo que permite un throughput alto a costa de un footprint de pesos grande. La conversión de SPK1337 aplica precisión mixta SMX3_XL (procedente de synthetic0x) con un bloque MTP nativo separado y una torre de visión en BF16. Incluye además una tabla n-gram re-codificada de Q5_0 a Q8_0 preservando la magnitud de escala de bloque y los valores enteros con signo, con verificación de 12.288 bloques para valores decodificados idénticos.

No hay información sobre el dataset de entrenamiento, número de tokens, composición ni procesos de RLHF/DPO del modelo base. La variante Heretic implica un proceso de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones), pero el autor no documenta la metodología. La innovación técnica destacable es el soporte nativo de decodificación especulativa mediante MTP (multi-token prediction) y DFlash2 con draft tokens configurables, además de offload de expertos a host y residencia de la tabla n-gram en disco o RAM.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4.
- Generación de código: el ejemplo de la model card es una función Python para fusionar listas ordenadas y explicar su complejidad.
- Capacidades de visión: la torre de visión está incluida, aunque el autor indica que la inferencia de imagen/vídeo no ha sido validada.
- Decodificación especulativa nativa con MTP (hasta 3 draft tokens) y DFlash2 (hasta 6 draft tokens con `draft-min-p` configurable).
- Servidor compatible con API OpenAI (`/v1`) mediante `ninfer-serve.exe`.
- Contexto largo configurable hasta 131.072 tokens.
- Modo "uncensored"/abliterated: ausencia de rechazos, lo que constituye una capacidad y un riesgo a la vez.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 4090: el offload de expertos a host y la caché configurable permiten ejecutar el modelo en 24 GB de VRAM, algo inviable con un checkpoint BF16 completo.
- Generación de código asistida en estación de trabajo: el ejemplo de la model card y el throughput reportado lo hacen adecuado para autocompletado y explicación de código en local, sin depender de la nube.
- Prototipado de aplicaciones con API OpenAI local: `ninfer-serve.exe` expone `/v1`, lo que permite conectar clientes existentes sin reescribir integraciones.
- Experimentación con decodificación especulativa: las variantes MTP y DFlash2 permiten comparar métodos y parámetros (draft tokens, `draft-min-p`) sobre el mismo modelo.
- Procesamiento de documentos largos: el techo de 131.072 tokens con KV int8 o rk4v4 habilita resúmenes y análisis de contextos extensos, aunque sin evaluación de calidad a esa longitud.
- Investigación sobre alineación y abliteration: al ser una variante Heretic, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.
- Evaluación de pipelines multimodales: la torre de visión incluida permite experimentar con imagen/vídeo, asumiendo que el autor no ha validado esa ruta.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de velocidad en una RTX 4090 24 GB con Ryzen 9 9950X3D y 64 GB DDR5, runtime NInfer 2026-12-04.4, un prompt de 36 tokens y hasta 128 tokens generados, una ejecución por configuración. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) ni evaluación de visión o contexto largo.

| Spec | Drafts | Contexto | KV | Expert cache MiB | N-gram RAM MiB | Decode t/s | Prefill t/s | VRAM libre GiB |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| mtp | 3 | 8.192 | int8 | 12000 | 0 | 158,8 | 314,0 | 5,18 |
| mtp | 3 | 131.072 | int8 | 12000 | 0 | 158,8 | 368,2 | 3,13 |
| dflash2 | 4 | 8.192 | int8 | 12000 | 0 | 180,4 | 348,9 | 4,80 |
| dflash2 | 6 | 8.192 | int8 | 12000 | 0 | 189,3 | 353,7 | 4,82 |
| dflash2 | 6 | 8.192 | int8 | 14000 | 0 | 194,2 | 339,6 | 3,27 |
| dflash2 | 6 | 8.192 | int8 | 12000 | 4096 | 190,2 | 313,6 | 4,79 |
| dflash2 | 6 | 8.192 | int8 | 12000 | 8192 | 148,1 | 288,0 | 4,79 |
| dflash2 | 6 | 131.072 | rk4v4 | 12000 | 4096 | 179,9 | 319,9 | 2,98 |

## Requisitos de hardware

- GPU objetivo: RTX 4090 de 24 GB; el autor optimiza explícitamente para ella.
- VRAM: los artefactos ocupan 39,97 GB (MTP) y 40,51 GB (DFlash2 Q8_0), por lo que requieren offload de expertos a host y caché configurable (`--expert-cache-mib` entre 12.000 y 14.000 MiB en los ejemplos).
- RAM del sistema: 64 GB DDR5 en el banco de pruebas; la residencia de la tabla n-gram puede ir a disco o a RAM (`--ngram-ram-mib`).
- No cabe en GPUs de consumo con menos VRAM sin offload agresivo; no hay datos para otras GPU.
- Despliegue: runtime NInfer v3 (CLI `ninfer.exe` y servidor `ninfer-serve.exe` compatible con API OpenAI). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser GGUF ni safetensors.
- Latencia/throughput: 148–194 t/s en decodificación y 288–368 t/s en prefill según configuración; cifras de una sola ejecución y un solo prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored NInfer v3 (este) | 35B totales / 3B activos | 131.072 | `.ninfer` | mixed-component-licensing | NInfer v3 en RTX 4090 |
| synthetic0x/Qwen4-35B-A3B-Heretic-GGUF (base) | 35B totales / 3B activos | no disponible | GGUF | no disponible | llama.cpp y afines |
| Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | no disponible | safetensors/GGUF | no disponible | vLLM, TGI, llama.cpp |

No se dispone de datos de rendimiento de calidad para comparar; la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": se han eliminado los mecanismos de rechazo, lo que aumenta el riesgo de contenido dañino, sesgos y usos indebidos.
- Sin evaluación de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares; el rendimiento reportado es solo de velocidad.
- La ruta de visión no ha sido validada por el autor; la inferencia de imagen/vídeo puede fallar o dar resultados incorrectos.
- Los benchmarks provienen de una única ejecución por configuración, con un prompt corto y sin evaluación de contexto largo sostenido.
- Formato propietario `.ninfer`: dependencia total del runtime NInfer v3; builds anteriores (incluida RTX4090 v0.1.10) no lo soportan.
- Licencia mixta (`mixed-component-licensing`): es obligatorio revisar los términos de cada componente antes de uso comercial; no es una licencia open source estándar.
- Idiomas soportados no documentados.
- Riesgo de alucinación inherente al modelo base, agravado por la ausencia de evaluación.
- Conversión comunitaria no oficial de Qwen; el autor lo declara explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3
- Proyecto y documentación NInfer RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Descarga variante MTP: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3/resolve/main/Qwen4-35B-A3B-Heretic-SMX3_XL-Vision-MTP-ninfer-v3.ninfer
- Descarga variante DFlash2 Q8_0: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3/resolve/main/Qwen4-35B-A3B-Heretic-SMX3_XL-Vision-DFlash2-Q8_0-ninfer-v3.ninfer
- Checksums: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3/blob/main/SHA256SUMS
