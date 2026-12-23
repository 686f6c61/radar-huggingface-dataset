# unamedai/Kate-tokenizer-preview

## Resumen

KateSRCodec-44k es un tokenizador neuronal de audio de banda completa a 44,1 kHz desarrollado por unamedai. Convierte audio en una secuencia de tokens discretos (codebook VQ de 8192 entradas, 13 bits por token) y reconstruye el espectrograma log-mel de 128 bandas que espera un vocodificador NVIDIA BigVGAN-v2 congelado, que sintetiza la onda final. El modelo tiene aproximadamente 20,2 millones de parametros y se distribuye en safetensors bajo licencia MIT.

Su relevancia practica esta en la tasa de compresion: genera 172,27 tokens por segundo a un bitrate de 2,239 kbps, unas 315 veces menos que PCM mono de 16 bits a 44,1 kHz. Eso lo hace util como representacion discreta para modelos generativos de audio, pipelines de compresion neuronal y tareas de feature extraction sobre audio de banda completa.

Es un componente de infraestructura, no un modelo de lenguaje: no genera texto ni mantiene conversaciones. Requiere codigo propio (`katesrcodec.py`, `encode_audio.py`) en lugar de una clase estandar de `transformers`, y el vocodificador no esta incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder/decoder convolucional 2D sobre espectrograma log-mel, con cuantizador VQ esferico de un solo codebook |
| Parametros totales | 20.245.793 (~20M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; tasa de frames latentes de 10,7666 frames/s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y `ema.pt` |
| Frecuencia de muestreo | 44,1 kHz mono, banda completa (0-22,05 kHz) |
| Front-end mel | 128 bandas, `n_fft=2048`, `win_length=2048`, `hop_length=512` |
| Codebook | 8192 codigos, 13 bits por token |
| Rejilla latente | 16 celdas de frecuencia por frame latente (`128/8`) |
| Tasa de frames latentes | 10,7666 frames/s (`44100/(512*8)`) |
| Tasa de tokens | 172,2656 tokens/s |
| Bitrate | 2,239 kbps (`172,2656 * 13`) |
| Compresion | ~315x frente a PCM mono 16 bits a 44,1 kHz |
| Vocodificador | `nvidia/BigVGAN_v2_44khz_128band_512x` congelado (122M parametros), no incluido |
| Contenedor de tokens | `.kcd` v2: cabecera de 21 bytes + 26 bytes por frame latente |

## Arquitectura y entrenamiento

El tokenizador usa un encoder y un decoder convolucionales 2D que operan sobre el espectrograma log-mel de 128 bandas. El cuantizador es un VQ esferico de un unico codebook con 8192 entradas, actualizaciones EMA y mecanismo de revival de codigos muertos. La rejilla latente tiene 16 celdas de frecuencia por frame temporal, lo que fija la tasa de frames en 10,7666 por segundo y la tasa de tokens en 172,27 por segundo.

El entrenamiento se realizo sobre una mezcla de datos de voz y audio ambiental: `ashraq/esc50` (ESC-50), `CSTR-Edinburgh/vctk` (VCTK) y `philgzl/fma-medium` (FMA-medium). Se ejecutaron 60.000 pasos con un objetivo de reconstruccion compuesto por L1 de log-mel por subbandas, perdida de detalle espectrotemporal y perdida de energia de amplitud, ademas de un discriminador mel 2D. Los pesos publicados son una media movil exponencial de checkpoints guardados cada 2.000 pasos entre los pasos 38.000 y 58.000, con decaimiento de 0,8 por instantanea. No se documenta entrenamiento con RLHF ni DPO, ya que no es un modelo generativo de texto.

El vocodificador BigVGAN-v2 se carga congelado en tiempo de inferencia y no forma parte del repositorio. La reconstruccion de la fase de la onda y la fidelidad a nivel de muestra dependen de ese vocodificador, no del tokenizador.

## Capacidades

- Codificacion de audio a tokens discretos: convierte audio mono a 44,1 kHz en una secuencia de tokens de 13 bits con un codebook de 8192 entradas.
- Reconstruccion de espectrograma log-mel de 128 bandas a partir de los tokens, con decodificacion a onda mediante BigVGAN-v2 congelado.
- Compresion de audio a 2,239 kbps, aproximadamente 315 veces menor que PCM mono de 16 bits a 44,1 kHz.
- Roundtrip completo mediante `encode_audio.py --roundtrip`, que codifica, decodifica y reporta metricas de reconstruccion.
- Inferencia del vocodificador en fp16 en CUDA mediante la opcion `--vocoder-half`.
- Feature extraction de audio, segun el pipeline declarado en el Hub (`feature-extraction`).
- Contenedor de tokens `.kcd` v2 con cabecera de 21 bytes y 26 bytes por frame latente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de modo thinking, vision ni audio de salida directo sin vocodificador externo.

## Casos de uso

- Compresion neuronal de audio en archivos y transmision: el tokenizador reduce audio mono de 44,1 kHz a 2,239 kbps, util para almacenar locuciones largas o transmitir voz en entornos con ancho de banda muy limitado, reconstruyendo en destino con el vocodificador BigVGAN-v2.
- Representacion discreta para modelos generativos de audio: la secuencia de 172,27 tokens/s con vocabulario de 8192 codigos sirve como entrada o salida de modelos autorregresivos o de difusion sobre audio, al estilo de los codecs neuronales usados en TTS y generacion musical.
- Preprocesado de datasets de voz y audio ambiental: permite tokenizar corpus como VCTK, ESC-50 o FMA-medium en un formato compacto de 26 bytes por frame latente para entrenamiento de modelos posteriores o analisis de datos.
- Extraccion de caracteristicas para clasificacion de audio: los tokens discretos y el espectrograma reconstruido pueden alimentar clasificadores de eventos sonoros o de voz sin necesidad de mantener el audio PCM original.
- Evaluacion de calidad de reconstruccion en pipelines de investigacion: las metricas diagnosticas (Mel L1, sub-band mel L1, high-band mel L1, detail loss, energy loss) permiten comparar checkpoints y configuraciones de cuantizacion en un flujo reproducible.
- Prototipado de codecs neuronales: al ser un modelo de ~20M parametros con codigo propio y licencia MIT, es adecuado como base para experimentar con variantes de codebook, tasas de frame o funciones de perdida en investigacion academica.
- Archivado de grabaciones de campo: la tasa de 2,239 kbps facilita almacenar horas de audio ambiental (por ejemplo, grabaciones tipo ESC-50) con un coste de almacenamiento reducido, aceptando artefactos de reconstruccion.

## Benchmarks y rendimiento

Metricas diagnosticas de reconstruccion sobre un clip de voz de test reservado, con el checkpoint EMA publicado:

| Metrica | Valor |
|---|---:|
| Mel L1 | 0,2822 |
| Sub-band mel L1 | 0,2944 |
| High-band mel L1 | 0,2455 |
| Detail loss | 0,2614 |
| Energy loss | 0,1846 |

El autor advierte explicitamente de que se trata de diagnosticos de reconstruccion sobre un unico clip y no de un benchmark perceptual. No se han publicado resultados de benchmarks comparativos (por ejemplo, MOS, PESQ, STOI) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tokenizador tiene ~20M parametros; en fp32 ocupa aproximadamente 80 MB de pesos y en fp16 unos 40 MB. El vocodificador BigVGAN-v2 congelado anade 122M parametros, es decir, unos 490 MB en fp32 o unos 245 MB en fp16 con `--vocoder-half`.
- GPU recomendadas: cualquier GPU CUDA con al menos 1-2 GB de VRAM libre es suficiente para el tokenizador y el vocodificador en fp16. No se requieren A100 ni H100; una RTX 4090 o incluso GPUs consumer de gama media son adecuadas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con soporte CUDA. El script admite `--device cuda` y, presumiblemente, CPU, aunque no se documenta el rendimiento en CPU.
- Opciones de despliegue: el modelo no usa clases estandar de `transformers`; se ejecuta con el codigo propio del proyecto (`katesrcodec.py` y `encode_audio.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codec de audio.
- Latencia y throughput estimados: no disponible. No se publican cifras de tiempo de codificacion o decodificacion por segundo de audio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor cita el vocodificador `nvidia/BigVGAN_v2_44khz_128band_512x` (122M parametros, congelado), pero no es un tokenizador equivalente sino el componente de sintesis de onda. No se han publicado comparativas con otros codecs neuronales de audio en la informacion disponible.

## Limitaciones y advertencias

- El repositorio contiene solo el tokenizador; para producir audio es imprescindible un vocodificador BigVGAN-v2 congelado compatible, que no se incluye.
- El modelo reconstruye espectrogramas mel; la fase de la onda y la fidelidad exacta a nivel de muestra las sintetiza el vocodificador, no el tokenizador.
- El codebook es un unico VQ de 8192 entradas; la reconstruccion puede mostrar artefactos en audio no visto durante el entrenamiento.
- Se requiere codigo propio (`katesrcodec.py` y `encode_audio.py`); no es compatible con una clase estandar de `transformers`, lo que anade friccion de integracion en produccion.
- Las metricas publicadas son diagnosticos de reconstruccion sobre un unico clip de test, no un benchmark perceptual; no hay MOS, PESQ ni STOI disponibles.
- No se documentan sesgos conocidos ni evaluacion multilingue; al ser un codec de audio, el idioma no aplica directamente, pero la cobertura de datos se limita a ESC-50, VCTK y FMA-medium.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el vocodificador BigVGAN-v2 tiene su propia licencia, que debe verificarse por separado antes de un despliegue comercial.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub, con 0 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.
- No se documentan tipos de cuantizacion alternativos (GGUF, INT8, INT4) ni soporte para despliegue en entornos sin CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/unamedai/Kate-tokenizer-preview
- Vocodificador requerido: https://huggingface.co/nvidia/BigVGAN_v2_44khz_128band_512x
- Dataset ESC-50: https://huggingface.co/datasets/ashraq/esc50
- Dataset VCTK: https://huggingface.co/datasets/CSTR-Edinburgh/vctk
- Dataset FMA-medium: https://huggingface.co/datasets/philgzl/fma-medium
