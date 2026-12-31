# Spacebeam/Ming-3.0-tts-tiny-XTQ-GGUF

## Resumen

Ming-3.0-tts-tiny-XTQ-GGUF es un artefacto GGUF lossless del modelo de síntesis de voz inclusionAI/Ming-3.0-tts-tiny, publicado por Spacebeam. No es un modelo nuevo: es una conversión sin pérdida (BF16/F32, sin recuantización) del modelo base a un formato empaquetado en manifiesto JSON más cinco shards GGUF, producido por el conversor XTQ F6 bajo el esquema `ming-gguf-v1`.

El modelo original integra un backbone de arquitectura `bailingmoe3` (geometría Ling V3 tiny/Ming) con expertos fusionados en arrays y un sidecar TTS que contiene el VAE de audio, el DiT, el CFM, el agregador y las cabezas de síntesis. En total son 8.981.004.468 parámetros y 17.962.089.128 bytes de tensores, empaquetados en un repositorio de 18,0 GB.

Su relevancia es de infraestructura más que de modelado: permite ejecutar un TTS MoE de ~9.000 millones de parámetros en un formato compactado y verificable (SHA-256 por shard y manifiesto firmado), con soporte declarado para chino, inglés y español. Un caveat importante: no es un GGUF de un solo archivo para llama.cpp y necesita el codificador de altavoz externo `campplus.onnx` para sintetizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `bailingmoe3` (MoE, geometría Ling V3 tiny/Ming) + sidecar TTS (VAE de audio, DiT, CFM, agregador y cabezas) |
| Parametros totales | 8.981.004.468 (metadatos del Hub: 7.893.392.800 para los pesos del backbone) |
| Parametros activos | no disponible (el backbone declara 128 expertos fusionados en arrays, sin dato de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LGUF lossless únicamente (BF16 en su mayoría y F32 en 59 tensores); no se publican artefactos Q8/Q4; los experimentos Q8_0 fallaron las puertas de calidad de audio (ASR/log-mel) y no se publicaron |
| Idiomas soportados | zh, en, es |
| Licencia | MIT (herencia de inclusionAI/Ming-3.0-tts-tiny; ver LICENSE y NOTICE) |
| Formato de pesos | GGUF en formato manifest-first F6: `ming-tts.sidecar.json` + 4 shards de backbone + 1 shard de sidecar TTS |

## Arquitectura y entrenamiento

El artefacto no reentrena ni modifica el modelo base. La conversión parte de la revisión `4eda056fd56d6e368514b6f0aac6271f6e486f6c` de inclusionAI/Ming-3.0-tts-tiny (10.285 tensores, 17.962.089.128 bytes, 10.226 BF16 + 59 F32) y la reempaqueta en 1.528 tensores de artefacto. El backbone tiene 526 tensores (467 BF16 + 59 F32) y mapea 10.226 tensores BF16 y 59 F32 de origen: los 128 expertos se fusionan en arrays de expertos y `kv_b_proj` se divide en `attn_k_b`/`attn_v_b`, sin cambio de dtype ni recuantización. El sidecar TTS tiene 1.002 tensores, todos BF16, conservando los nombres originales del repositorio de Hugging Face.

Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada. El paquete embebe la configuración completa (170 claves), las tablas del tokenizador (157.177 tokens reales más padding, con semántica literal de tipo 4) y el contrato de protocolo de prompt/tarea denominado `thinking_v1`. El layout es manifest-first: un manifiesto JSON canónico (`sharding.backbone.shard_count = 4`, `sharding.tts_sidecar.shard_count = 1`, `shard_max_bytes = 4294967296`, alineación 32) más directorios `backbone/` y `sidecar/` cuyas rutas relativas deben mantenerse intactas. La verificación se realiza con el verificador de manifiestos de XTQ (por ejemplo, `python3 tools/gguf/verify_manifest.py --dir ... --expect-manifest-sha256 3ec3a219...`), que debe reportar `ming-verify-manifest: OK`.

## Capacidades

- Síntesis de voz (text-to-speech) con salida de audio, pipeline `text-to-speech`.
- Síntesis multilingüe en chino, inglés y español.
- Control de locutor mediante el codificador de altavoz externo `campplus.onnx`.
- Protocolo de prompt y tarea definido por contrato (`thinking_v1`), aunque su comportamiento funcional no se detalla en la documentación.
- Verificación de integridad criptográfica por shard (SHA-256) y por manifiesto.
- Carga determinista desde 5 shards GGUF con alineación 32 y conjuntos de tensores preservados sin cambios de precisión.
- No se documentan capacidades de tool calling, function calling, agentes, visión, razonamiento long-context ni modos de audio adicionales.

## Casos de uso

- Doblaje y locución multimedia offline: el paquete de 18 GB y 5 shards se puede montar en un servidor local y alimentar con guiones; al ser lossless en BF16/F32, preserva exactamente la calidad numérica del modelo original, algo crítico en producción de audio.
- Aplicaciones de lectura en voz alta en español, chino e inglés: un mismo artefacto cubre los tres idiomas declarados, reduciendo a un solo despliegue la gestión de varios motores TTS de pago.
- Pipelines de verificación de cadena de suministro: los SHA-256 listados en `SHA256SUMS` y el manifiesto con digest `3ec3a219409efca1626b76626df11108854b11bdd56eb8be4f184d96c77f4be7` permiten auditar en CI la integridad de los pesos antes de desplegarlos, algo posible solo porque el formato embebe las huellas.
- Empaquetado y distribución en entornos air-gapped: los 4 shards de backbone (cada uno por debajo de los 4.295.718.496 bytes) encajan en límites de archivos de 4 GiB, facilitando copias en sistemas de ficheros o repositorios con esa restricción.
- Experimentación con modelos TTS MoE de ~9.000 millones de parámetros desde Python: los scripts de conversión y verificación viven en `tools/gguf/` del motor XTQ y permiten inspeccionar la correspondencia tensor a tensor entre origen y artefacto.
- Bases de referencia para evaluaciones de cuantización: al actuar como artefacto de referencia lossless, sirve para medir la degradación ASR/log-mel de futuras variantes cuantizadas, que en este caso Q8_0 no superó las puertas de calidad.
- Integración en servicios compatibles con endpoints: el tag `endpoints_compatible` indica que el repositorio puede consumirse desde el backend de endpoints de Hugging Face, útil para pruebas remotas sin montar el motor local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto ocupa 17.962.089.128 bytes de tensores (18,0 GB de repositorio) en BF16/F32; como referencia de orden de magnitud, la carga completa de los pesos supera los 17 GB de memoria, más las estructuras de activación no documentadas.
- No existe versión cuantizada: no hay Q8/Q4 publicados, por lo que no se pueden dar cifras de VRAM reducida. Los intentos Q8_0 fallaron las puertas de calidad de audio (ASR/log-mel).
- GPU recomendadas: no disponible. La verificación documentada se realizó en un host sin GPU («red CPU-only host»), lo que confirma que el formato puede manipularse sin acelerador, pero no se publican requisitos de inferencia.
- ¿Cabe en GPU de consumo? No disponible. Con más de 17 GB en BF16, no cabe en tarjetas de 16 GB ni en configuraciones de 24 GB sin material externo o particionado no documentado.
- Opciones de despliegue: exclusivamente el cargador/verificador GGUF F6 de XTQ (esquema `ming-gguf-v1`). No es compatible con llama.cpp ni con cargadores GGUF genéricos, y no se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Dependencia externa obligatoria: el frontend de audio requiere `campplus.onnx` (28.303.423 bytes, SHA-256 `a6ac6a63997761ae2997373e2ee1c47040854b4b759ea41ec48e4e42df0f4d73`), que no se redistribuye en el repositorio y debe obtenerse del paquete original. El paquete de seis archivos por sí solo no puede sintetizar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de longitud de contexto para comparar frente a alternativas comparables. La información proporcionada solo identifica el modelo base y una convención de nombres de otros artefactos del mismo motor.

| Modelo | Parametros | Contexto | Lenguas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Ming-3.0-tts-tiny-XTQ-GGUF (este) | 8.981.004.468 | no disponible | zh, en, es | MIT | GGUF F6 manifest-first (manifiesto + 5 shards) | Hugging Face, 1535 descargas, 1 like, publicado el 2026-12-28 |
| inclusionAI/Ming-3.0-tts-tiny (modelo base) | no disponible | no disponible | no disponible en la información | MIT (herencia) | pesos HF de origen (BF16/F32) | Hugging Face |
| Ling-3.2-air-Maya-GGUF (referencia de convención de nombres) | no disponible | no disponible | no disponible | no disponible | GGUF del motor Maya | no disponible |
| gemini/spacebeam/speach.samuel159 Analisis | | | | | | |

## Limitaciones y advertencias

- No es un GGUF estándar: los archivos esperan un layout manifest-first dentro del mismo directorio (`ming-tts.sidecar.json` + `backbone/` + `sidecar/`); el loading en llama.cpp, Ollama o cualquier cargador GGUF genérico fallará.
- Requiere un asset externo no incluido (`campplus.onnx`, ~28,3 MB) para la síntesis; sin él, el bundle de seis archivos no produce audio.
- El modelo es solo lossless: no se han publicado variantes cuantizadas y los experimentos Q8_0 no superaron las puertas de calidad ASR/log-mel, por lo que el despliegue exige la huella completa de ~18 GB.
- El artefacto no cambia el modelo, por lo que hereda íntegramente los sesgos de datos de entrenamiento, los riesgos de alucinación en la prosodia o en la lectura de texto y las limitaciones idiomáticas del modelo base; estas no están documentadas en la información disponible.
- No se proporciona longitud de contexto, número de parámetros activos ni datos de latencia, lo que impide dimensionar despliegues de producción con cifras propias.
- La verificación documentada se ejecutó en un host sin GPU; no hay evidencia publicada de inferencia end-to-end en aceleradores.
- Licencia MIT heredada del upstream: permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE`; el asset `campplus.onnx` tiene sus propios términos y debe obtenerse del repositorio original.
- Metadatos incompletos en el Hub: el campo de idiomas figura como «no disponibles» a nivel de repositorio aunque la model card declara `zh`, `en` y `es`; el campo `base_model` tampoco aparece en los metadatos devueltos aunque sí en el README.
- Repositorio muy reciente (creado el 2026-12-28, 1 like, 1535 descargas): no existe historial de uso en producción ni issues públicos recogidos en la información.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/Spacebeam/Ming-3.0-tts-tiny-XTQ-GGUF
- Commit de publicación: https://huggingface.co/Spacebeam/Ming-3.0-tts-tiny-XTQ-GGUF/commit/83b589ac2eb60e557106668f894030527e0c4ec5
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny
- Revisión del modelo base: 4eda056fd56d6e368514b6f0aac6271f6e486f6c
- Conversor XTQ: `tools/gguf/ming_convert.py` (commit `030d263e481dc30410bcd0985a82581a323635cd`)
- Verificador de manifiestos XTQ: `tools/gguf/verify_manifest.py`
- Convención de nombres de referencia: Ling-3.2-air-Maya-GGUF (sin URL en la información disponible)
- Asset externo exigido: `campplus.onnx` (SHA-256 `a6ac6a63997761ae2997373e2ee1c47040854b4b759ea41ec48e4e42df0f4d73`, no redistribuido)
