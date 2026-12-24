# sriv95/all-mixer-models

## Resumen

`sriv95/all-mixer-models` es un repositorio de pesos en formato ONNX que sirve como almacén de modelos para la extensión de Chrome [All Mixer!](https://github.com/sriv95/All-Mixer), una herramienta de separación de fuentes musicales (stems) que se ejecuta en el navegador. No se trata de un modelo único, sino de una colección de checkpoints de terceros convertidos a ONNX: varios Mel-Band RoFormer y BS-RoFormer SW de la familia de separación musical, más dos modelos de compatibilidad (UVR MDX-Net 9482 y Spleeter 2-stem) en fp32 para GPU sin soporte de fp16.

El problema que resuelve es el de empaquetar y versionar los pesos que la extensión descarga bajo demanda según el modo elegido (calidad alta, mejor voz, separación instrumental enfocada, guitarra y batería). Cada entrada incluye un `manifest.json` con versiones y tamaños, y metadatos JSON con la disposición de bandas para el código JavaScript que ejecuta STFT, gather de bandas mel, scatter de máscaras e iSTFT en el propio navegador.

Es relevante como ejemplo de despliegue on-device de modelos de separación de audio: el repositorio ocupa 4,5 GB, se actualizó en diciembre de 2026 y redistribuye pesos con licencias heterogéneas (MIT, CC BY-NC 4.0 y otras sin licencia declarada), lo que exige revisión legal antes de cualquier uso fuera de la extensión. El autor indica explícitamente que los archivos no están pensados para otros usos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoFormer (Mel-Band y band-split) y BS-RoFormer SW de 6 stems; modelos auxiliares MDX-Net y Spleeter |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de audio; número de frames STFT arbitrario con chunking en tiempo de ejecución) |
| Tipos de cuantización | fp16 en los RoFormer (entrada/salida fp32); fp32 en los modelos `compat` |
| Idiomas soportados | no disponible (modelos de audio, no de texto) |
| Licencia | Mixta: MIT (UVR MDX-Net, Spleeter), CC BY-NC 4.0 (deux y deux-mem), sin licencia declarada (roformer, guitar, sw) |
| Formato de pesos | ONNX (`.onnx`), más `manifest.json` y `*-meta.json` |

## Arquitectura y entrenamiento

Los modelos principales son variantes de RoFormer aplicadas a separación de fuentes musicales. `roformer` ("High quality") es un fine-tune de `mel_band_roformer_kim_ft_unwa`, a su vez derivado de Kimberley Jensen Mel-Band RoFormer. `deux` es el `mel-band-roformer-deux` de becruily, solo para el stem vocal. `guitar` es el `mel-band-roformer-guitar` de becruily, solo para guitarra. `sw` es BS-RoFormer SW de 6 stems (bass, drums, other, vocals, guitar, piano) con 62 bandas, profundidad 12 y hop STFT 512, publicado como `BS-ROFO-SW-Fixed` por jarredou a partir de un checkpoint cuyo entrenador no se nombra, y redistribuido desde el mirror `FractalSurfer/BS-RoFormer-SW-6stem`.

Los ONNX exportados contienen únicamente el núcleo RoFormer (stack transformer), con pesos fp16 y entrada/salida fp32, aceptando un número arbitrario de frames STFT; la longitud de chunk la decide la extensión en tiempo de ejecución. El STFT, el gather de bandas mel, el scatter de máscaras y el iSTFT corren en JavaScript. Los modelos `compat` son UVR MDX-Net 9482 (eje temporal dinámico) y Spleeter 2-stem, ambos en fp32 y con licencia MIT.

`deux-mem` v4 es un fine-tune de `deux` para chunks cortos, pensado para los retardos de baja latencia del modo Separate en vivo. Se entrenó sobre 86 canciones usando el `deux` original en modo de chunk largo como profesor (auto-destilación), con tasa de aprendizaje 1e-5. Mantiene la licencia CC BY-NC 4.0 de `deux`.

## Capacidades

- Separación de fuentes musicales en stems: voz, batería, bajo, guitarra, piano y "otros".
- Modos de calidad por modelo: "High quality" (`roformer`), "Best Vocal" (`deux`), "Focus Instrumental Splitting" de 6 stems en una pasada (`sw`), splits de batería y guitarra.
- Ejecución en navegador vía ONNX con chunking dinámico; procesado de frames STFT variable.
- Modo de compatibilidad en fp32 para GPU sin soporte de fp16 (`compat`, basado en MDX-Net y Spleeter).
- Modo en vivo de baja latencia con `deux-mem` (chunks de 3 s y 5 s, con memoria de segmento opcional).
- Gestión de versiones y tamaños mediante `manifest.json` y metadatos de disposición de bandas.
- No es un modelo de texto: no se documentan tool calling, agentes ni capacidades multilingües de lenguaje.

## Casos de uso

- Eliminación de voz para karaoke: `deux` o `roformer` aíslan el stem vocal para restarlo de la mezcla y obtener una pista instrumental en el navegador del usuario, sin subir audio a ningún servidor.
- Creación de stems para producción musical: `sw` separa en una sola pasada bajo, batería, otros, voz, guitarra y piano, lo que permite obtener multipistas para mezcla o remezcla.
- Análisis de guitarra: `guitar` extrae la pista de guitarra para transcripción o para practicar sobre acompañamiento.
- Aislamiento de batería para entrenamiento o sampling: el split de batería permite obtener la pista rítmica por separado sin necesidad de GPU dedicada si se usa `compat`.
- Procesado en directo con baja latencia: `deux-mem` v4, con chunks de 3 s o 5 s y memoria de segmento, reduce el retardo en el modo Separate de la extensión, con una mejora de SDR vocal de +0,457 dB (memoria activada, chunk 3 s, IC 95 % [+0,181, +0,733], 47 de 49 canciones mejor) sobre `deux` en el conjunto de test MUSDB.
- Compatibilidad en equipos sin fp16: los pesos `compat` en fp32 (MDX-Net 9482 y Spleeter) permiten ofrecer separación básica en GPU antiguas o sin aceleración fp16.

## Benchmarks y rendimiento

El repositorio solo publica la comparación de `deux-mem` v4 frente a `deux` en SDR vocal sobre 49 canciones de test de MUSDB (intervalo de confianza del 95 % pareado), medida con el chunking propio de la extensión y no con el ajuste de longitud completa del modelo original:

| Chunk | Memoria | Cambio en dB | Canciones mejores / peores |
|---|---|---|---|
| 3 s | activada | +0,457 [+0,181, +0,733] | 47 / 2 |
| 5 s | activada | +0,053 [+0,010, +0,097] | 31 / 18 |
| 3 s | desactivada | +0,618 [+0,437, +0,799] | 47 / 2 |
| 5 s | desactivada | +0,284 [+0,171, +0,398] | 46 / 3 |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni métricas comparativas de otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; los RoFormer usan pesos fp16 con activaciones fp32 y chunking configurable, por lo que el consumo depende de la longitud de chunk elegida.
- Los modelos `deux` y `sw` requieren, según la model card, "una buena GPU"; el modo "Default" (`compat`, fp32) está pensado para GPU sin soporte de fp16.
- No se indica si caben en GPU de consumo concreta; no disponible.
- Despliegue: los pesos son ONNX y se ejecutan dentro de la extensión de Chrome mediante ONNX Runtime Web (el runtime concreto no se detalla en la model card).
- Latencia y throughput: `deux-mem` está optimizado para chunks de 3 s y 5 s en modo en vivo; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Ventana / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `roformer` (este repo) | Mel-Band RoFormer, fine-tune | no disponible | frames STFT arbitrarios, chunk en runtime | sin declarar | ONNX en este repo |
| `deux` / `deux-mem` (este repo) | Mel-Band RoFormer vocal | no disponible | 3 s / 5 s en `deux-mem` | CC BY-NC 4.0 | ONNX en este repo |
| `sw` (este repo) | BS-RoFormer SW 6 stems, 62 bandas, profundidad 12 | no disponible | hop STFT 512 | sin declarar | ONNX en este repo |
| UVR MDX-Net 9482 (`compat`) | MDX-Net | no disponible | eje temporal dinámico, fp32 | MIT | ONNX en este repo |
| Spleeter 2-stem (`compat`) | Spleeter | no disponible | eje temporal dinámico, fp32 | MIT | ONNX en este repo |

No se dispone de datos de parámetros ni de rendimiento de los modelos comparables fuera de este repositorio para elaborar una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de propósito general: el autor indica que los archivos no están pensados para otros usos que la extensión All Mixer!.
- Licencias heterogéneas y en parte sin declarar: `roformer`, `sw` y `guitar` no tienen licencia declarada por el autor original, y `guitar` solo permite uso no comercial según la discusión del autor; `deux` y `deux-mem` son CC BY-NC 4.0 (uso no comercial, atribución a becruily); solo `compat` (MDX-Net y Spleeter) es MIT. Verificar los derechos antes de cualquier uso comercial.
- Los pesos de `sw` se redistribuyen desde un mirror de terceros (`FractalSurfer/BS-RoFormer-SW-6stem`, SHA-256 `24e7d35ee9c64415673d3fd33e06a67cac2c103c5df6267ba1576459c775916e`); los mirrors etiquetan su código de exportación como MIT, no los pesos.
- Las mejoras de SDR de `deux-mem` están medidas sobre el chunking de la extensión, no en el ajuste de longitud completa del modelo; la ganancia con memoria activada y chunk de 5 s es muy pequeña (+0,053 dB) y con 18 de 49 canciones peor.
- El modelo está limitado a separación musical; no hay valoraciones de sesgos, alucinación ni cobertura lingüística porque no es un modelo de texto.
- Si un autor solicita la retirada de un archivo, debe abrir un issue en el repositorio de la extensión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sriv95/all-mixer-models
- Extensión All Mixer! (GitHub): https://github.com/sriv95/All-Mixer
- `pcunwa/Kim-Mel-Band-Roformer-FT`: https://huggingface.co/pcunwa/Kim-Mel-Band-Roformer-FT
- `becruily/mel-band-roformer-deux`: https://huggingface.co/becruily/mel-band-roformer-deux
- `becruily/mel-band-roformer-guitar`: https://huggingface.co/becruily/mel-band-roformer-guitar
- Discusión de licencia de `mel-band-roformer-guitar`: https://huggingface.co/becruily/mel-band-roformer-guitar/discussions/9
- Mirror `FractalSurfer/BS-RoFormer-SW-6stem`: https://huggingface.co/FractalSurfer/BS-RoFormer-SW-6stem
- Repositorio de modelos UVR: https://github.com/TRvlvr/model_repo
- Releases de modelos de separación de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/source-separation-models
