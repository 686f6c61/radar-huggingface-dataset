# Ryan5453/unblend

## Resumen

unblend es un repositorio de artefactos de modelos (pesos y grafos ONNX listos para navegador) para la biblioteca de separación de fuentes de audio [unblend](https://github.com/Ryan5453/unblend), desarrollada por Ryan5453. No se trata de un modelo único, sino de una colección de checkpoints que cubren cuatro arquitecturas de separación de fuentes musicales: HTDemucs (Meta), BS-RoFormer, Mel-Band RoFormer y SCNet. Su función es dividir una mezcla musical estéreo a 44,1 kHz en pistas o stems independientes (batería, bajo, voz, otros, y en algunos casos guitarra y piano).

El interés del repositorio reside en que unifica modelos dispersos en un único registro con metadatos verificables (tamaños y SHA-256), ofrece exportaciones ONNX para ejecución en el navegador mediante ONNX Runtime Web y WebGPU, y documenta con inusual franqueza el estado legal de cada checkpoint. Varios de los pesos carecen de licencia explícita, lo que condiciona seriamente su uso comercial.

El tamaño del repositorio es de 20,8 GB, lo que refleja la acumulación de variantes FP32 y FP16 en Safetensors y ONNX. La licencia global del repositorio figura como "other", pero cada checkpoint arrastra sus propios términos, que van desde MIT hasta GPL-3.0 o la ausencia total de concesión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: HTDemucs (híbrido transformer/convolutional), BS-RoFormer, Mel-Band RoFormer, SCNet |
| Parametros totales | no disponible (varía por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por segmentos de audio; no aplica contexto de texto) |
| Tipos de cuantizacion | FP32 y FP16 (Safetensors y ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Mixta por checkpoint: MIT, GPL-3.0 y "unlicensed" (ver sección de limitaciones) |
| Formato de pesos | Safetensors y ONNX (variantes `*_fp32.onnx` y `*_fp16.onnx`) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro familias arquitectónicas distintas. HTDemucs es un modelo híbrido que combina componentes convolucionales y de atención (transformer) sobre representaciones tiempo-frecuencia; sus pesos originales de Meta se distribuyeron en FP16 y los Safetensors de este repositorio preservan esa precisión, aunque la inferencia puede ejecutarse en FP32 según dispositivo y `dtype`. BS-RoFormer y Mel-Band RoFormer son variantes de RoFormer orientadas a separación de fuentes, con pesos en FP32. SCNet es una arquitectura y framework de entrenamiento independiente, también en FP32.

No se detalla en la información disponible el número de tokens ni la composición exacta de los datasets de entrenamiento. La model card sí indica que los pesos de HTDemucs se entrenaron sobre MUSDB18-HQ y material propietario adicional. El procesamiento es por segmentos: cada grafo ONNX contiene únicamente la red neuronal, mientras que la STFT previa y la iSTFT posterior se ejecutan en el cliente con parámetros embebidos en los metadatos del archivo y verificados en tiempo de carga. Las exportaciones ONNX se trazan con batch estático, lo que limita su uso a inferencia de un segmento por vez.

## Capacidades

- Separación de fuentes musicales en stems: batería, bajo, voz y "otros"; `htdemucs_6s` y `bs_roformer_sw` añaden guitarra y piano.
- Procesamiento de audio estéreo a 44,1 kHz.
- Ejecución en Python mediante la biblioteca `unblend` y en navegador mediante ONNX Runtime Web (WebGPU o WASM como respaldo).
- Variantes especializadas en voz: `bs_roformer_anvuew` y `melband_roformer_kim` producen únicamente voz y "otros".
- Ensamblados: `roformer_vocals_ensemble` (voz) y `htdemucs_scnet_ensemble` (cuatro stems), solo en Python.
- `htdemucs_ft` es un ensamblado de cuatro checkpoints especialistas, también exclusivo de Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto o visión.

## Casos de uso

- Producción musical y remezclas: extraer stems limpios de una mezcla para reeditar batería o voz sin acceso a las pistas originales; el modelo procesa audio estéreo a 44,1 kHz, la frecuencia estándar de trabajo en estudio.
- Karaoke y eliminación de voz: `melband_roformer_kim` o `bs_roformer_anvuew` aíslan la pista vocal para generar versiones instrumentales, con la ventaja de su licencia MIT en el primer caso.
- Aplicaciones web sin servidor: los grafos ONNX permiten ejecutar la separación íntegramente en el navegador del usuario vía WebGPU, evitando subir audio a un backend y reduciendo costes de infraestructura.
- Herramientas de muestreo y DJ: separar en tiempo casi real pistas de batería y bajo para loops o mashups, usando las variantes FP16 que reducen a la mitad la descarga.
- Investigación en separación de fuentes: el repositorio sirve como banco de comparación entre cuatro arquitecturas bajo una misma interfaz y con verificación de integridad por SHA-256.
- Archivado y restauración de grabaciones: aislar voces o instrumentos en material histórico mono o estéreo para su limpieza o remasterización.
- Pipelines de accesibilidad y subtitulado musical: detectar y separar voces para transcripción automática sobre la pista vocal aislada.

## Benchmarks y rendimiento

La model card menciona que, sobre MUSDB18-HQ, los archivos FP16 y FP32 obtienen el mismo SDR, y aporta cifras de SNR de las variantes FP16 respecto a FP32 por stem: SCNet en torno a 53-74 dB, `melband_roformer_kim` 45-65 dB, `bs_roformer_sw` 15-50 dB y `bs_roformer_anvuew` unos 37 dB. Los checkpoints FP16 de HTDemucs son idénticos bit a bit a los FP32. No se publican valores absolutos de SDR, SIR ni SAR por modelo en la información disponible.

| Modelo | Variante | SNR FP16 vs FP32 (por stem) | SDR en MUSDB18-HQ |
|---|---|---|---|
| htdemucs | fp16 | idéntico bit a bit a fp32 | no disponible |
| scnet_small / scnet_xl_wide_v5 | fp16 | 53-74 dB | no disponible |
| melband_roformer_kim | fp16 | 45-65 dB | no disponible |
| bs_roformer_sw | fp16 | 15-50 dB | no disponible |
| bs_roformer_anvuew | fp16 | ~37 dB | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del checkpoint y del tamaño de segmento. El repositorio completo ocupa 20,8 GB, pero cada modelo individual es una fracción de esa cifra.
- Las variantes FP16 de ONNX reducen a la mitad la descarga respecto a FP32, lo que sugiere requisitos de memoria moderados para modelos individuales.
- GPU de consumo: la ejecución en navegador vía WebGPU funciona en GPUs compatibles; la computación FP16 en WebGPU requiere la extensión `shader-f16`, ausente en algunas GPUs y navegadores, en cuyo caso la biblioteca carga los archivos FP32 o recurre a WASM.
- Despliegue en servidor: la biblioteca Python `unblend` gestiona la descarga y verificación de pesos; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Stems | Ejecución navegador | Licencia de pesos | Disponibilidad |
|---|---|---|---|---|---|
| unblend (htdemucs) | HTDemucs | 4 | Sí | sin licencia | Hugging Face + GitHub |
| unblend (melband_roformer_kim) | Mel-Band RoFormer | 2 (voz, otros) | Sí | MIT | Hugging Face + GitHub |
| unblend (bs_roformer_anvuew) | BS-RoFormer | 2 (voz, otros) | Sí | GPL-3.0 | Hugging Face + GitHub |
| Demucs original (Meta) | HTDemucs | 4 | No | sin licencia sobre pesos | Repositorio demucs (código MIT) |

La comparación con alternativas externas al repositorio no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencias heterogéneas y en varios casos inexistentes: `htdemucs`, `htdemucs_ft`, `htdemucs_6s`, `bs_roformer_sw`, `scnet_small` y `scnet_xl_wide_v5` no tienen concesión de licencia identificada; no debe asumirse permiso de uso, y menos aún comercial.
- `bs_roformer_anvuew` es GPL-3.0, con copyleft aplicado a pesos cuya validez legal no está probada; `melband_roformer_kim` es MIT.
- Los ensamblados (`htdemucs_ft`, `roformer_vocals_ensemble`, `htdemucs_scnet_ensemble`) no pueden exportarse a ONNX y quedan restringidos a Python; además heredan los términos de cada miembro.
- La ejecución FP16 en WebGPU depende de `shader-f16`; sin ella se degrada a FP32 o WASM, con mayor coste computacional.
- Los grafos ONNX usan batch estático, lo que impide procesar varios segmentos en paralelo en una sola llamada.
- Riesgo de artefactos y confusión entre instrumentos en mezclas densas o con instrumentación atípica; no se documentan métricas de sesgo ni evaluaciones fuera de MUSDB18-HQ.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones; cualquier expectativa en ese sentido es un error de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/Ryan5453/unblend)
- [Repositorio GitHub del proyecto](https://github.com/Ryan5453/unblend)
- [README y guía rápida en Python](https://github.com/Ryan5453/unblend/blob/main/readme.md)
- [Referencia de la API Python](https://github.com/Ryan5453/unblend/blob/main/api.md)
- [Notas de exportación ONNX y runtime](https://github.com/Ryan5453/unblend/blob/main/onnx.md)
- [API del paquete de navegador/npm](https://github.com/Ryan5453/unblend/blob/main/web/unblend/README.md)
- [Registro de metadatos y licencias](https://github.com/Ryan5453/unblend/blob/main/unblend/metadata.yaml)
- [Registro de artefactos ONNX del paquete web](https://github.com/Ryan5453/unblend/blob/main/web/unblend/src/model-artifacts.ts)
