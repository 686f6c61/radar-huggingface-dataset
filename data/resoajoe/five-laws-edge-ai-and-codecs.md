# resoajoe/five-laws-edge-ai-and-codecs

## Resumen
`resoajoe/five-laws-edge-ai-and-codecs` es un repositorio de investigación publicado por el usuario `resoajoe` que recopila resultados empíricos, pesos abiertos y modos de fallo documentados de más de 30 experimentos con datos reales en tres áreas: IA en el borde (edge AI), códecs de vídeo y control de calidad (QC) en fabricación. No se trata de un único modelo de lenguaje, sino de una colección de artefactos pequeños (redes ONNX de entre 216 KB y 1,47 MB, módulos WebAssembly de criptografía post-cuántica y códecs personales) orientados a tareas de inspección y compresión de vídeo en tiempo real.

El material destaca por su enfoque metodológico: cada resultado se evalúa sobre sujetos, imágenes o materiales estrictamente no vistos frente a líneas base escalares, de plantilla o H.264, con puertas de calidad previas a la publicación. El repositorio documenta tanto los logros como los experimentos bloqueados, lo que resulta relevante para desarrolladores que necesitan evaluar soluciones de inspección de vídeo y QC industrial sin GPU y con requisitos de privacidad estrictos.

La licencia es MIT y el repositorio no declara idiomas soportados ni un pipeline de Hugging Face asignado. La información disponible describe componentes concretos (modelos ONNX, demos en Spaces y utilidades WASM) más que un modelo monolítico con parámetros y contexto definidos al uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos CNN ONNX (DCT de bloques 8x8, Siamese multi-escala, códec personal con bottleneck STE int8), más módulo WASM de criptografía post-cuántica ML-DSA-65 (NIST FIPS-204) |
| Parámetros totales | No disponible como cifra única; los artefactos individuales ocupan entre 216 KB y 1,47 MB en disco (por ejemplo, 216 KB para el CNN DCT de un fotograma, 222 KB para el temporal, 1,19 MB para la pirámide QC, 1,47 MB para el códec personal) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el CNN temporal procesa pares de fotogramas `[qDCT(t-1), qDCT(t), |ΔqDCT|]`) |
| Tipos de cuantización | Pesos ONNX; el códec personal usa un cuello de botella STE int8 de 28 bytes (32 B/fotograma); no se detallan esquemas de cuantización adicionales |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | ONNX, WASM (`resoa_pq.wasm`), artefactos de demo en Spaces |

## Arquitectura y entrenamiento
El repositorio agrupa varias arquitecturas especializadas. En inspección de vídeo se emplean CNN convolucionales pequeños que operan directamente sobre coeficientes DCT cuantizados de bloques 8x8 de fotogramas I, sin decodificar a RGB. La variante temporal amplía la entrada a pares de fotogramas con la diferencia absoluta `|ΔqDCT|`. En QC industrial se usa una red Siamese que compara un parche de test con un parche de referencia dorado mediante diferencias de características a múltiples escalas, con una pirámide de 128x128 en la versión `universal-golden-qc-v1`. En compresión de vídeo personal se co-adapta un codificador personal y un decodificador de warp/residual por usuario, con un cuello de botella int8 de 28 bytes mediante straight-through estimator.

El entrenamiento se describe como empírico sobre datos reales, con evaluación sobre sujetos o materiales no vistos y comparación frente a líneas base baratas (escalares, plantillas, H.264). No se detallan en la información disponible el número de tokens o muestras de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO (no procede en estos modelos). El material menciona experimentos bloqueados por puertas de calidad, como el detector de face-swap en píxel real con AUC 0,6679 o el detector de defectos de un solo parche con AP 0,4788, que no se publicaron.

## Capacidades
- Detección de vídeo generado por IA, face-swaps y fallos de flujo en SFU directamente sobre paquetes DCT comprimidos, sin decodificación RGB, con 0,9478 de Macro ROC-AUC en cinco cabezas y 0,9765 de AUC zero-shot sobre SDXL-Turbo.
- Detección temporal con pares de fotogramas DCT: 0,9980 de Macro ROC-AUC global, 0,9994 de AUC y 1,82% de EER en parpadeo de borde o color de face-swap, y 0,9935 de AUC en ataques de repetición congelada.
- Verificación de identidad en vivo mediante desafío de destello óptico de 300 ms, chirrido acústico de eco en 18-20 kHz y recibos JSON firmados con ML-DSA-65 en WASM (298 KB), ejecutable en navegador sin servidor y sin almacenar biometría.
- Compresión de vídeo personal a menos de 10 kbps: 30,99 dB PSNR y 0,9131 SSIM a 7,68 kbps y 30 fps con decodificación en CPU a 59,3 fps, frente a 18,35 dB de `talkcodec-50k-v2` y 22,09 dB de `ffmpeg libx264`.
- Superresolución de audio para Opus a 8 kbps (`opus-superres-nano`, 556 KB) con mejora de -5,55 dB en LSD de banda alta.
- Inspección de QC industrial zero-shot sobre 9 categorías de material no vistas, con 0,9606 de Macro-AP y 0,9850 de ROC-AUC bajo vibración de cámara (±4 px, ±3°, ±18% de iluminación) a 1,55 ms por par en CPU.
- Robusteza declarada frente a inclinación de perspectiva de ±15°, escala de ±12% e iluminación de ±20% en tejidos estampados.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso
- Inspección de flujos en directo en SFU (Zoom, Discord, LiveKit, 4kChat): el CNN DCT de 216 KB procesa 6.230 fotogramas por segundo en un núcleo de CPU, lo que permite vigilar más de 5.000 flujos concurrentes en un servidor de unos 50 dólares al mes sin asignar GPU ni decodificar RGB.
- Detección de deepfakes en tiempo real en navegador o servidor: la variante temporal de 222 KB consume pares de fotogramas DCT a 4.837 pares por segundo en CPU y detecta parpadeos de borde y ataques de repetición con AUC superior a 0,99.
- Verificación de identidad en videollamadas o banca: el desafío de destello óptico y eco acústico firmado con ML-DSA-65 impide cámaras y micrófonos virtuales sin almacenar datos biométricos, con coste cero de servidor.
- Videollamada full-duplex por satélite o 2G: el códec personal de 1,47 MB a 7,68-12,9 kbps unido a la superresolución de Opus permite llamadas por debajo de 16 kbps con calidad de 29-31 dB PSNR en vídeos humanos reales.
- Control de calidad en fábrica con teléfono móvil: la red Siamese de referencia dorada de 1,19 MB inspecciona tejidos estampados sin entrenamiento previo y bajo movimiento de mano, con 1,55 ms por par en CPU.
- Auditoría de contenido en plataformas de vídeo: la inspección sobre DCT permite revisar archivos ya comprimidos sin recodificar ni almacenar fotogramas, reduciendo costes de ancho de banda y cómputo.
- Medición de latencia y fallos de red en sistemas de videoconferencia: el modelo de un fotograma detecta artefactos de compresión y anomalías de flujo directamente en el dominio comprimido.

## Benchmarks y rendimiento

| Tarea / componente | Métrica | Resultado | Referencia o línea base |
|---|---|---|---|
| CNN DCT un fotograma (216 KB) | Macro ROC-AUC (5 cabezas) | 0,9478 | Decodificación JPEG→RGB 4,47 veces más lenta |
| CNN DCT un fotograma | AUC zero-shot SDXL-Turbo | 0,9765 | No disponible |
| CNN DCT temporal (222 KB) | Macro ROC-AUC | 0,9980 | No disponible |
| CNN DCT temporal | AUC face-swap (EER) | 0,9994 (1,82%) | No disponible |
| CNN DCT temporal | AUC ataque de repetición | 0,9935 | No disponible |
| Detector face-swap en píxel real (bloqueado) | AUC | 0,6679 | No publicado por puerta de calidad |
| Códec personal (1,47 MB) | PSNR / SSIM a 7,68 kbps | 30,99 dB / 0,9131 | talkcodec-50k-v2: 18,35 dB a 15,36 kbps; libx264: 22,09 dB a 28,55 kbps |
| Códec personal en vídeo Xiph real | PSNR a 12,9 kbps (akiyo) | 31,41 dB / 0,9402 SSIM | libx264 a 20,6-34,4 kbps: +3,7 a +6,8 dB a favor |
| Superresolución Opus (556 KB) | Mejora LSD banda alta | -5,55 dB | Opus a 8 kbps |
| QC golden-sample un solo parche (bloqueado) | Macro-AP en tejidos estampados | 0,4788 | No publicado |
| QC Siamese (`resoa/golden-sample-qc-nano`) | Macro-AP | 0,9494 | +0,4706 sobre detector de un parche |
| QC pirámide multi-escala (`universal-golden-qc-v1`, 1,19 MB) | Macro-AP / ROC-AUC | 0,9606 / 0,9850 | Diferencia de píxel: 0,1820 AP |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que los artefactos no son modelos de lenguaje.

## Requisitos de hardware
- Inferencia en CPU: los modelos DCT de 216-222 KB se ejecutan en un solo núcleo de CPU (0,1605 ms/fotograma, 6.230 fps; 4.837 pares/s), por lo que no requieren GPU.
- Códec personal: 1,47 MB con decodificación en CPU a 59,3 fps a 30 fps de salida.
- QC industrial: 1,55 ms por par en CPU para `universal-golden-qc-v1`.
- Módulo WASM de ML-DSA-65: 298 KB ejecutado en navegador, sin servidor.
- GPU recomendadas: no se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la información disponible; el diseño está orientado explícitamente a evitar su uso.
- Cabe en GPU de consumo: no aplica, el despliegue previsto es CPU o navegador.
- Opciones de despliegue: ONNX Runtime para los modelos, WebAssembly para `resoa_pq.wasm`, además de demos en Hugging Face Spaces (`zero-decode-sfu-demo`, `verifyme-pq-live`, `dialup-video-16k-demo`).
- Latencia y throughput: 0,1605 ms por fotograma (6.230 fps), 4.837 pares por segundo y 59,3 fps de decodificación del códec personal; no se aportan cifras de throughput en GPU porque no se emplea.

## Comparativa con modelos similares

| Modelo / enfoque | Tamaño | Tarea | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resoajoe/five-laws-edge-ai-and-codecs` (CNN DCT temporal) | 222 KB | Detección de deepfake y face-swap en vídeo comprimido | 0,9980 Macro AUC; 4.837 pares/s en CPU | MIT | Hugging Face + Spaces |
| `resoajoe/zero-decode-sfu-suite` | 216 KB | Detección de vídeo IA en flujos DCT | 0,9478 Macro AUC; 6.230 fps/CPU | MIT (según repo padre) | Hugging Face |
| `resoajoe/talkcodec-personal-lora` | 1,47 MB | Compresión personal de vídeo | 30,99 dB a 7,68 kbps | MIT (según repo padre) | Hugging Face |
| `resoajoe/opus-superres-nano` | 556 KB | Superresolución de audio Opus | -5,55 dB LSD a 8 kbps | MIT (según repo padre) | Hugging Face |
| `reso/universal-golden-qc-v1` | 1,19 MB | QC industrial zero-shot | 0,9606 Macro-AP / 0,9850 AUC | No disponible en la ficha | Hugging Face |
| Modelos de visión en píxel (no especificados) | No disponible | Detección de deepfakes en RGB | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables de terceros en la información proporcionada, más allá de las líneas base citadas (`talkcodec-50k-v2`, `libx264`, diferencia de píxel).

## Limitaciones y advertencias
- Los detectores en píxel real de face-swap con compresión `ffmpeg libx264` cayeron a 0,6679 de AUC y fueron bloqueados por la puerta de calidad; no sirven como solución aislada.
- El códec personal falla ante oclusiones súbitas de mano sobre el rostro (`suzie`), que requieren un fotograma clave o un cambio de modo a H.264.
- El detector de defectos de un solo parche colapsa en tejidos con estampados vistosos (0,4788 de Macro-AP); es obligatorio usar referencia dorada.
- Las cifras de detección zero-shot sobre SDXL-Turbo y de QC sobre 9 categorías no vistas se refieren a conjuntos muy específicos; su generalización a otros generadores, materiales o condiciones no está demostrada en la información disponible.
- No hay datos sobre sesgos, idiomas, contexto ni evaluación de alucinación, porque no es un modelo generativo de texto.
- Licencia MIT declarada: permite uso comercial y modificación, pero el repositorio no detalla restricciones adicionales ni garantías.
- Las demos en Spaces y los módulos WASM dependen de navegador y de permisos de cámara y micrófono; el despliegue en producción exige validar la latencia real de red y la compatibilidad.
- Los modelos se han evaluado en dominios concretos (vídeo de videollamada, tejidos, audio Opus); no se documenta su comportamiento fuera de esos dominios.

## Enlaces
- Hugging Face principal: https://huggingface.co/resoajoe/five-laws-edge-ai-and-codecs
- `resoajoe/zero-decode-sfu-suite`: https://huggingface.co/resoajoe/zero-decode-sfu-suite
- `resoajoe/zero-decode-temporal-sfu`: https://huggingface.co/resoajoe/zero-decode-temporal-sfu
- Demo `resoajoe/zero-decode-sfu-demo`: https://huggingface.co/spaces/resoajoe/zero-decode-sfu-demo
- Demo `resoajoe/verifyme-pq-live`: https://huggingface.co/spaces/resoajoe/verifyme-pq-live
- `resoajoe/talkcodec-personal-lora`: https://huggingface.co/resoajoe/talkcodec-personal-lora
- `resoajoe/opus-superres-nano`: https://huggingface.co/resoajoe/opus-superres-nano
- Demo `resoajoe/dialup-video-16k-demo`: https://huggingface.co/spaces/resoajoe/dialup-video-16k-demo
- `resoa/golden-sample-qc-nano`: https://huggingface.co/resoa/golden-sample-qc-nano
- `resoa/universal-golden-qc-v1`: https://huggingface.co/resoa/universal-golden-qc-v1
- Referencia a estándar NIST FIPS-204 (ML-DSA-65): no se incluye enlace directo en la información disponible
