# SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3

## Resumen

Qwen4-35B-A3B Uncensored MTP + DFlash2 Vision — NInfer v3 es una conversión comunitaria del checkpoint Heretic de synthetic0x, empaquetada por SPK1337 para inferencia local en una única RTX 4090. Se trata de un modelo Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos por token, derivado de la familia Qwen4, al que se le han aplicado técnicas de abliteration (eliminación de rechazos) y se le ha acoplado decodificación especulativa nativa (MTP) junto con un drafter DFlash2 y un proyector de visión en BF16. El resultado es un artefacto cuantizado en formato propietario `.ninfer` que prioriza velocidad de decodificación sobre fidelidad bit a bit respecto al original.

La relevancia del modelo radica en su perfil de rendimiento: el autor reporta hasta 319,2 tokens/s en decodificación sobre una RTX 4090 de 24 GB, manteniendo 238,4 tokens/s con 200.000 tokens de prompt real. Esto se consigue mediante offloading de expertos a RAM del sistema (64 GB recomendados), caché de expertos de 12.000 MiB, KV cache en INT8 y una tabla Engram separada que se descarga como artefacto adicional. Es, por tanto, un modelo pensado para despliegue local de un solo usuario con contexto muy largo, no para serving multiusuario de alta concurrencia.

La ficha describe un artefacto con licencia mixta y componentes cuya redistribución no está del todo verificada (el drafter DFlash2 carece de licencia explícita en su repositorio origen a fecha de diciembre de 2026). No es una release oficial de Qwen y el autor lo declara explícitamente como conversión comunitaria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de Qwen4; incluye proyector de visión BF16 y cabezas MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 204.800 tokens configurados (`--max-context 204800`); probado hasta 200.000 tokens de prompt real |
| Tipos de cuantizacion | UD-IQ3_S (artefacto principal), IQ4_NL (tabla Engram), Q8_0 (drafter DFlash2); también existen variantes SMX3_XL heredadas |
| Idiomas soportados | no disponible |
| Licencia | `mixed-component-licensing` (licencia `other`); componentes con licencia no verificada (DFlash2) |
| Formato de pesos | `.ninfer` (formato propietario del runtime NInfer); no safetensors ni GGUF en este repo |
| Tamano del repo | 111,7 GB |
| Tamano del artefacto principal | 19,73 GB (UD-IQ3_S) + 11,52 GB (tabla Engram IQ4_NL) |
| Runtime requerido | NInfer v0.1.15 Stable (Windows/Linux, SM89, CUDA 12.9/13.4) |
| Modelo base | synthetic0x/Qwen4-35B-A3B-Heretic-GGUF (revision cfb9486) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts de la familia Qwen4 con 35B parámetros totales y 3B activos por token, lo que permite que un artefacto cuantizado a ~3 bits quepa en los 24 GB de una RTX 4090 manteniendo los expertos no activos en RAM del sistema. Sobre esa base, SPK1337 no entrena nada: realiza una conversión de perfil (profile-matched) del checkpoint Heretic de synthetic0x, usando los tipos por tensor y la importance matrix de `unsloth/Qwen4-35B-A3B-GGUF` en la revision 85a5118. Según la model card, los 912 tensores coinciden en nombre, forma y tipo con el perfil objetivo, pero el autor aclara explícitamente que no reclama identidad bit a bit con la cuantización original de Unsloth.

La innovación técnica del artefacto está en el runtime y en los componentes acoplados. Se incluyen cabezas MTP (multi-token prediction) nativas para decodificación especulativa, un drafter DFlash2 en Q8_0 derivado de `RadixArk/Qwen4-35B-A3B-Dflash2`, y una tabla Engram separada en IQ4_NL que se carga en RAM (`--ngram-residency ram`). El servidor permite configurar `--spec dflash2 --draft-tokens 6 --draft-min-p 0.6`, `--kv-dtype int8`, `--expert-residency host`, `--expert-cache-mib 12000` y `--prefill-chunk 1024`. El proyector de visión se incluye en BF16. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; el proceso de abliteration lo aplicó synthetic0x en el checkpoint Heretic, no SPK1337.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (la model card menciona "thinking on" en el benchmark de coding, con etiquetas think).
- Generación de código: el benchmark incluye una prueba de coding con thinking activado a 314,2 tok/s.
- Procesamiento de visión: incluye proyector de visión BF16 y el runtime soporta visión para artefactos compatibles; la calidad de visión no está validada según el autor.
- Decodificación especulativa nativa mediante MTP y DFlash2, con verificación de que el SHA256 de salida coincide entre modos especulativos para el mismo prompt.
- Soporte de contexto largo: probado con 200.000 tokens de prompt real dentro de un límite de 204.800.
- Salida estructurada (`--structured-output` en la configuración de servidor propuesta).
- Modelo "uncensored"/abliterated: se espera menor tasa de rechazos, aunque no se documenta una evaluación formal de este comportamiento.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponibles; el autor advierte que los resultados no establecen rendimiento sostenido en agentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código local con contexto de repositorio completo: con 204.800 tokens de ventana y 314,2 tok/s en modo coding con thinking, se puede cargar un monorepo mediano y mantener conversaciones de refactorización sin truncar archivos. La decodificación especulativa DFlash2 K6 reduce la latencia percibida en respuestas largas.
- Análisis de documentos extensos en una sola pasada: contratos, informes o expedientes de hasta 200.000 tokens caben en el contexto probado; el prefill de 9.560 tok/s a 200K permite ingerir el documento en minutos y luego consultar sobre él con 238,4 tok/s de decodificación.
- Resumen y extracción estructurada sobre corpus largos: el modo `--structured-output` y la ventana de 200K permiten generar JSON validado a partir de transcripciones o logs extensos, con salida reproducible (el autor verificó SHA256 idéntico entre modos especulativos).
- Prototipado de pipelines de visión-lenguaje en local: al incluir proyector BF16 y soporte de visión en el runtime, sirve para experimentar con descripción de imágenes o extracción de información de capturas, asumiendo que la calidad de visión no está validada por el autor.
- Investigación sobre alineación y abliteration: al ser un modelo Heretic uncensored, es útil para estudiar diferencias de comportamiento respecto al Qwen4 base en tareas sensibles, siempre con las cautelas de licencia y sesgo que se detallan abajo.
- Despliegue personal de un único usuario con GPU de consumo: la configuración recomendada (RTX 4090 24 GB + 64 GB RAM) hace viable tener un modelo de 35B MoE con contexto de 200K en un equipo de sobremesa, a costa de `--max-concurrency 1`.
- Generación de documentación técnica y changelogs a partir de diffs grandes: el contexto largo y la velocidad sostenida a 128K (267,4 tok/s con DFlash2 K6) permiten procesar historiales de commits completos en una sola llamada.

## Benchmarks y rendimiento

Los datos publicados por el autor son de velocidad de decodificación (tok/s) en una RTX 4090 con Ryzen 9 9950X3D, 64 GB DDR5, Windows, KV INT8, caché de expertos de 12.000 MiB, expertos en host, tabla IQ4_NL en RAM, prefill chunk 1024, greedy y una ejecución por celda. No se publican resultados de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Tokens de prompt reales | MTP K2 | MTP K3 | DFlash2 K4 | DFlash2 K6 |
|---:|---:|---:|---:|---:|
| 133 | 267,6 | 263,5 | 307,3 | **319,2** |
| 8.000 | **260,2** | 253,3 | 241,8 | 243,9 |
| 32.768 | **243,7** | 235,5 | 235,0 | 206,5 |
| 65.130 | 220,6 | 221,3 | 237,4 | **248,5** |
| 128.000 | 242,1 | 234,6 | 256,5 | **267,4** |
| 200.000 | 230,3 | 211,9 | 233,7 | **238,4** |
| 132 (coding, thinking on) | 279,0 | — | — | **314,2** |

Prefill medido: 9.560 tok/s con DFlash2 K6 a 200K tokens de prompt. El autor advierte que estos resultados no establecen calidad de respuesta, estabilidad con 204.800 tokens completamente ocupados, calidad de visión ni rendimiento sostenido en agentes.

## Requisitos de hardware

- VRAM: el artefacto principal UD-IQ3_S ocupa 19,73 GB y la tabla Engram 11,52 GB; la configuración recomendada usa `--expert-cache-mib 12000` y `--host-cache-mib 4096`, por lo que el grueso de expertos reside en RAM del sistema.
- RAM del sistema: 64 GB recomendados por el autor para la RTX 4090.
- GPU: RTX 4090 (24 GB) es el objetivo declarado; el runtime NInfer v0.1.15 soporta SM89 con CUDA 12.9/13.4 en Windows y Linux. No se documenta soporte para A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 con 24 GB, apoyándose en offloading de expertos a host.
- Despliegue: exclusivamente mediante el runtime NInfer (`ninfer-serve.exe`) en su versión v0.1.15 Stable. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Latencia y throughput: hasta 319,2 tok/s en decodificación con prompt corto y 238,4 tok/s a 200K tokens de prompt; prefill de 9.560 tok/s a 200K. Configuración de un solo usuario (`--max-concurrency 1`).
- Advertencia del autor: los binarios v0.1.15 publicados no han sido probados de forma independiente en GPU, aunque el código fuente fusionado pasó pruebas locales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored NInfer v3 (este) | 35B totales / 3B activos | 204.800 | 319,2 tok/s decodificación en RTX 4090; sin benchmarks de calidad | Mixta, componentes no verificados | Hugging Face, runtime NInfer propietario |
| synthetic0x/Qwen4-35B-A3B-Heretic (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face, formato GGUF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos (drafter) | no disponible | no disponible | sin licencia explícita a diciembre de 2026 | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de especificaciones de contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Licencia mixta y no verificada: el repositorio declara `mixed-component-licensing`, y el drafter DFlash2 carece de licencia de redistribución explícita a fecha de 5 de diciembre de 2026. El uso comercial requiere revisión legal componente a componente.
- Modelo abliterated/uncensored: se espera una menor tasa de rechazos ante peticiones sensibles, lo que traslada al despliegue la responsabilidad de filtrado y moderación externos.
- Sin benchmarks de calidad: el autor no publica MMLU, HumanEval, GSM8K ni evaluaciones de alucinación; los datos disponibles son solo de velocidad.
- Contexto: aunque se configura a 204.800 tokens, la prueba real llegó a 200.000 de prompt más 256 generados; la estabilidad con la ventana completamente ocupada no está establecida.
- Visión no validada: el proyector BF16 está incluido, pero el autor advierte que la calidad de visión no ha sido evaluada.
- Agentes: el rendimiento sostenido en flujos multi-paso no está demostrado; la configuración recomendada limita la concurrencia a 1.
- Dependencia de runtime propietario: el formato `.ninfer` solo se ejecuta con NInfer, lo que ata el despliegue a un proyecto comunitario con binarios no probados independientemente en GPU.
- Idiomas: no se documenta la cobertura lingüística del modelo base ni del derivado.
- Reproducibilidad: la cuantización es "profile-matched" y el propio autor descarta identidad bit a bit con la referencia de Unsloth.
- Sesgos: no disponibles en la información proporcionada; deben asumirse los del checkpoint Qwen4 subyacente y los introducidos por la abliteration.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3
- Modelo base (Heretic): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Referencia de cuantización Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Builds Heretic V2 (Unsloth IQ3_S / IQ4_XS): https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Notas de benchmark V2: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3/blob/main/BENCHMARKS-V2.md
- Runtime NInfer v0.1.15 Stable: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.15
- Guía de configuración Qwen4 en NInfer: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Proyecto NInfer RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Resultados estructurados de benchmark: benchmarks-ud-iq3_s-200k.json (en el repositorio del modelo)
