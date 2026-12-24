# ridloabelian/nusaspeak-speecht5-id

## Resumen

NusaSpeak v1.0 es un modelo de síntesis de voz neuronal (text-to-speech) para indonesio, publicado por el usuario ridloabelian bajo el identificador `ridloabelian/nusaspeak-speecht5-id`. Se trata de un ajuste fino de `microsoft/speecht5_tts` con el vocoder `microsoft/speecht5_hifigan`, entrenado exclusivamente sobre grabaciones humanas reales del corpus `google/fleurs` en la variante `id_id` (CC-BY-4.0), sin datos sintéticos con licencia no comercial. El objetivo es ofrecer una alternativa TTS en indonesio con licencia permisiva (MIT) apta para uso comercial.

El modelo se distribuye con pesos PyTorch en formato safetensors y con grafos ONNX con caché KV para inferencia en CPU y en el navegador mediante WebAssembly, además de un normalizador de texto indonesio determinista sin dependencias. Incluye presets de voz multi-hablante extraídos de x-vectors de clips humanos de FLEURS.

Su relevancia radica en la combinación de licencia MIT, cadena de procedencia de datos verificable y artefactos ONNX listos para producción, con un RTF en CPU cercano a 1 (0,9829), lo que permite despliegues sin GPU en aplicaciones de atención al cliente, banca o administración pública en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder tipo transformer con HiFi-GAN vocoder) |
| Parametros totales | no disponible (repo de 1,2 GB; encoder ONNX 353,96 MB, decoder ONNX 200,19 MB, vocoder 52,86 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repo incluye grafos ONNX en FP32 y pesos safetensors, y referencia el base model cuantizado `microsoft/speecht5_hifigan` |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (encoder, decoder con cache KV y postnet/vocoder) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SpeechT5 de Microsoft: un encoder-decoder de tipo transformer con attention y un vocoder HiFi-GAN (`microsoft/speecht5_hifigan`) para convertir los espectrogramas mel en audio. El ajuste fino se realizó sobre el checkpoint `microsoft/speecht5_tts`.

El entrenamiento se llevó a cabo en una Tesla T4 (14,56 GB de VRAM) con 1.348 clips humanos reales de FLEURS (`id_id`) para entrenamiento y 190 para validación, durante 16 épocas (2.704 pasos, `lr=4e-05`, 2.192,1 segundos), alcanzando un mejor `val_loss` de 0,3813. No se emplearon datos sintéticos con licencia no comercial. Los presets de hablante se extrajeron mediante clustering de x-vectors (`speechbrain/spkrec-xvect-voxceleb`) sobre clips del split de entrenamiento de FLEURS, con cuatro voces: `wanita_standar` (F0 media de 196,23 Hz), `pria_standar` (136,32 Hz), `cs_ramah` (279,56 Hz) y `narator_edukasi` (113,69 Hz).

La innovación técnica destacable es la exportación a grafos ONNX con caché KV: encoder (353,96 MB, `max_diff=6.68e-06`), decoder con KV cache (200,19 MB, `max_mel_diff=1.67e-06`) y postnet/vocoder (52,86 MB, `e2e_wav_diff=3.81e-03`). Una prueba de paridad ONNX frente a PyTorch sobre 24 clips obtuvo un WER de 29,21 % en ONNX frente a 30,99 % en PyTorch.

## Capacidades

- Síntesis de voz en indonesio a partir de texto, con pipeline `text-to-speech` compatible con la librería `transformers`.
- Normalización de texto indonesio determinista sin dependencias: convierte cifras monetarias (`Rp1.250.000,50`), porcentajes, fechas, horas con zonas `WIB/WITA/WIT`, números de teléfono, números romanos y acrónimos (`KTP`, `NIK`, `NPWP`, `BPJS`, `UMKM`, `PPN`, `SNBT`, `CPNS`, `QRIS`) en formas habladas.
- Soporte multi-hablante mediante cuatro presets de voz derivados de x-vectors de hablantes humanos reales.
- Inferencia en CPU y en navegador mediante grafos ONNX con caché KV y compatibilidad con WebAssembly.
- Verificación de integridad de artefactos mediante `checksums.sha256`.
- No dispone de capacidades de visión, audio de entrada, tool calling ni razonamiento multi-paso; es un modelo estrictamente de texto a audio.

## Casos de uso

- Atención al cliente automatizada para empresas indonesias: síntesis de respuestas en tiempo real con las voces `cs_ramah` o `wanita_standar` en sistemas de respuesta de voz interactiva, aprovechando la inferencia en CPU y el formato ONNX para desplegar en servidores sin GPU.
- Lectura de avisos financieros y administrativos: el normalizador convierte importes como `Rp1.250.000,50`, fechas y acrónimos como `BPJS` o `NPWP` antes de la síntesis, lo que permite generar audio comprensible para notificaciones de deudas, facturas o trámites con entidades públicas.
- Accesibilidad para personas con discapacidad visual en aplicaciones indonesias: lectura de noticias, correos o documentos con los presets `narator_edukasi` o `pria_standar`, integrándolo en clientes de escritorio o web mediante los grafos ONNX.
- Asistentes de voz en el navegador: los grafos ONNX compatibles con WebAssembly permiten ejecutar la síntesis en el cliente sin enviar texto a un servidor, útil para aplicaciones de privacidad sensible.
- Integración en sistemas IVR y call centers de PYMEs (UMKM): generación de avisos pregrabados dinámicamente para menús telefónicos y confirmaciones de transacciones, dado el bajo coste de inferencia en CPU (RTF de 0,9829).
- Locución automatizada para contenidos educativos y normativos: con el preset `narator_edukasi` se pueden generar explicaciones de regulaciones, materiales de formación o avisos públicos con una voz estable.
- Generación de audio para aplicaciones de transporte y comercio electrónico: lectura de direcciones, estados de pedidos y avisos de entrega con cifras y acrónimos normalizados correctamente.
- Investigación en TTS de bajo recurso: el modelo y su benchmark `nusaspeak-bench` permiten reproducir evaluaciones de modelos TTS en indonesio con métricas estandarizadas.

## Benchmarks y rendimiento

Evaluación round-trip con `openai/whisper-small` (`language="indonesian"`) sobre `nusaspeak-bench` (n = 300), junto con auditoría de salud de audio y de pronunciación de entidades indonesias:

| Split / Metrica | Muestras | Base `microsoft/speecht5_tts` | NusaSpeak v1.0 |
|---|---:|---:|---:|
| WER round-trip global (↓) | 300 | 64,61 % | 33,73 % |
| CER round-trip global (↓) | 300 | 22,86 % | 17,33 % |
| WER en `test_fleurs_unseen` (↓) | 150 | 63,38 % | 21,09 % |
| CER en `test_fleurs_unseen` (↓) | 150 | 19,88 % | 8,29 % |
| WER en `test_domain_umkm_finance_gov` (↓) | 150 | 65,07 % | 38,41 % |
| CER en `test_domain_umkm_finance_gov` (↓) | 150 | 24,16 % | 21,30 % |
| Recuperación de pronunciación de entidades (↑) | 150 | 4,94 % | 33,37 % |
| Tasa de aprobación de calidad de audio (↑) | 300 | 100,00 % | 100,00 % |

Paridad y rendimiento en CPU:

| Prueba | Resultado |
|---|---|
| RTF de latencia en CPU | 0,9829 (40,259 s de CPU para 40,96 s de audio) |
| WER PyTorch en sonda de 24 clips | 30,99 % |
| WER ONNX en sonda de 24 clips | 29,21 % |
| `max_diff` encoder ONNX | 6,68e-06 |
| `max_mel_diff` decoder ONNX con cache KV | 1,67e-06 |
| `e2e_wav_diff` postnet/vocoder ONNX | 3,81e-03 |

## Requisitos de hardware

- El entrenamiento se realizó en una Tesla T4 con 14,56 GB de VRAM; no se especifican requisitos de VRAM para inferencia en la información disponible.
- El repositorio pesa 1,2 GB, con lo que los pesos caben en GPU de gama media y en memoria de sistema convencional; el encoder ONNX es de 353,96 MB, el decoder de 200,19 MB y el vocoder de 52,86 MB.
- Opciones de despliegue: los grafos ONNX permiten inferencia en CPU sin GPU y en navegador mediante WebAssembly; la librería `transformers` es compatible con los pesos safetensors. No se confirma compatibilidad con vLLM, llama.cpp u Ollama, ya que no son aplicables a un modelo TTS.
- Rendimiento en CPU: RTF de 0,9829, es decir, velocidad aproximadamente en tiempo real en CPU (40,259 s de cómputo para 40,96 s de audio). No se proporcionan datos de latencia o throughput en GPU.
- Se recomienda, si se dispone de GPU, una tarjeta con al menos 4-6 GB de VRAM para alojar el modelo y el vocoder en FP32, aunque no es un dato verificado en la información disponible.

## Comparativa con modelos similares

No se ha encontrado información sobre modelos comparables en la documentación proporcionada. El único punto de comparación documentado es el modelo base sin ajustar:

| Modelo | Idiomas | Licencia | WER global (nusaspeak-bench) | CER global | Recuperación de entidades |
|---|---|---|---|---|---|
| `microsoft/speecht5_tts` (sin ajustar) | múltiples (no indonesio específico) | MIT | 64,61 % | 22,86 % | 4,94 % |
| NusaSpeak v1.0 (`ridloabelian/nusaspeak-speecht5-id`) | indonesio (id) | MIT | 33,73 % | 17,33 % | 33,37 % |

No hay datos de otros sistemas TTS en indonesio en la información disponible.

## Limitaciones y advertencias

- El modelo solo exporta pesos y grafos para indonesio; no se ha evaluado su comportamiento en otros idiomas.
- El WER en el dominio específico `test_domain_umkm_finance_gov` es del 38,41 %, considerablemente peor que en el conjunto general de FLEURS (21,09 %), por lo que la calidad en textos densos en entidades, cifras y acrónimos administrativos puede ser insuficiente sin revisión humana.
- La recuperación de pronunciación de entidades es del 33,37 %, lo que indica que más de dos tercios de las entidades indonesias especializadas pueden pronunciarse de forma incorrecta.
- La evaluación se realizó con `openai/whisper-small` como transcripción automática, lo que introduce error de medición y no equivale a una evaluación perceptual humana.
- Riesgo de alucinación o artefactos de audio no cuantificado, aunque la tasa de aprobación de calidad de audio reportada es del 100 % en las comprobaciones de no silencio y no clipping.
- El modelo se entrenó con solo 1.348 clips de entrenamiento, un volumen bajo que puede limitar la cobertura de estilos, emociones y acentos regionales del indonesio.
- Los presets de voz se derivan de un número muy reducido de clips (5 por preset), lo que puede producir voces con poca variabilidad natural.
- La licencia MIT de los pesos es permisiva, pero los datos de entrenamiento son CC-BY-4.0 y exigen atribución a `google/fleurs` en caso de redistribución de derivados.
- El pip install del quickstart (`pip install -e ".[dev,onnx]"`) corresponde al repositorio de código del autor, no al propio Hub; no se detalla la versión mínima de las bibliotecas.
- El código de ejemplo está truncado en la model card (la función `normalize_for_tts` aparece cortada), por lo que la API puede requerir consultar el repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaspeak-speecht5-id
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusaspeak-bench
- Playground (HF Space): https://huggingface.co/spaces/ridloabelian/nusaspeak-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaspeak
- Paper referenciado (arXiv:2612.31735): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
