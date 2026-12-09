# smdesai/DPDFNet

## Resumen

DPDFNet es un modelo de mejora del habla (speech enhancement) y reduccion de ruido en tiempo real, publicado originalmente por Ceva-IP y redistribuido en este repositorio por smdesai como builds precompilados de CoreML en formato `.mlmodelc`. No se trata de un modelo de lenguaje, sino de un modelo de audio-audio que opera sobre representaciones STFT de senal de voz a 16 kHz mono y devuelve el espectro mejorado listo para reconstruccion mediante `irfft` y solapamiento-adicion con ventana Vorbis.

El modelo base es DPDFNet (Deep Filter-based Predictive Filtering Network), una arquitectura causal de filtrado profundo que combina caracteristicas ERB, STFT de banda completa y estado recurrente empaquetado. Este repositorio ofrece cinco variantes compiladas para Apple Silicon (iOS 16+ / macOS 13+), con tamanos entre 3,1 MB y 15 MB, y declara paridad numerica completa con los checkpoints ONNX originales en FP32 (hasta 133,2 dB de SNR frente al upstream).

Su relevancia practica radica en que permite ejecutar denoising de voz en tiempo real en dispositivos Apple sin dependencias de servidor, con latencia de grupo causal de 50 ms (800 muestras) y throughputs declarados de hasta 284x tiempo real en CPU con batch de 8. Es una pieza util para pipelines de captura de audio en apps iOS/macOS, llamadas VoIP, transcripcion en el dispositivo y asistentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (deep filtering causal sobre STFT + ERB; bloques DPRNN en la variante DPDFNet-8) |
| Parametros totales | no disponible (el repositorio solo publica tamanos de bundle: 3,1 MB a 15 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa chunks de 10 ms (T=1) o 100 ms (T=10) con estado recurrente persistente |
| Tipos de cuantizacion | FP32 y FP32 + GRU INT8 (variante `gru_int8`) |
| Idiomas soportados | no disponible (modelo de senal de voz, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` (MLProgram compilado); modelo base original en ONNX |
| Frecuencia de muestreo | 16.000 Hz mono |
| STFT | FFT de 320 puntos, hop de 160 muestras (10 ms), ventana Vorbis de 320 puntos |
| Latencia de grupo causal | 5 frames = 800 muestras (50 ms) |
| Estado recurrente empaquetado (S) | 58.828 (DPDFNet-8) / 30.156 (baseline) |
| Unidades de computo recomendadas | `MLComputeUnits.cpuOnly` (AMX/BNNS FP32) |

## Arquitectura y entrenamiento

DPDFNet es una red de mejora de habla causal que trabaja en el dominio espectral. La variante DPDFNet-8 emplea 8 bloques DPRNN (dual-path recurrent neural network) sobre caracteristicas ERB y STFT de banda completa; la variante baseline es una version mas ligera con menor coste computacional. La red consume tres entradas (`erb_feat`, `spec_feat`, `spec_scaled`) y un vector de estado empaquetado que transporta el estado recurrente y los buffers circulares entre chunks, devolviendo el STFT mejorado y el estado actualizado. Esto la hace apta para streaming estricto con estado persistente, sin necesidad de reprocesar el historico.

La pipeline incluye normalizacion EMA causal de las energias ERB y de las magnitudes espectrales, una mascara ERB con 2 frames de retardo y un filtro profundo con 2 frames de centrado, lo que resulta en la latencia de grupo total de 50 ms. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF/DPO (no aplicable en un modelo de senal). La innovacion tecnica destacable es la exportacion a CoreML `MLProgram` con paridad numerica FP32 verificada frente a ONNX (error maximo absoluto de 6,6e-7 en DPDFNet-8) y la inclusion de las constantes DSP (banco de filtros ERB, estados EMA iniciales, tamano de chunk y tamano de estado) dentro de `userDefinedMetadata` del propio bundle.

## Capacidades

- Mejora de voz y supresion de ruido en tiempo real sobre audio mono a 16 kHz.
- Procesamiento causal en streaming con estado recurrente persistente entre chunks (T=1 o T=10).
- Salida en dominio STFT lista para `irfft` y solapamiento-adicion con ventana Vorbis.
- Soporte de batch hasta B=16 en la variante `dpdfnet_baseline_bt_t10_fp32`.
- Ejecucion en Apple Silicon (iOS 16+ / macOS 13+) mediante CoreML, con CPU-only como configuracion recomendada.
- Variante cuantizada con GRU INT8 para reducir el bundle a 3,1 MB a costa de menor SNR de paridad (44-54 dB).
- No soporta tool calling, agentes, vision, audio generativo ni capacidades multilingues en el sentido de modelos de lenguaje.

## Casos de uso

- Llamadas VoIP en apps iOS/macOS: el modelo procesa chunks de 100 ms con latencia de grupo de 50 ms, adecuado para suprimir ruido de fondo en tiempo real sin salir del dispositivo.
- Transcripcion en el dispositivo: preprocesar el audio con DPDFNet antes de pasarlo a un motor ASR local mejora la relacion senal-ruido y reduce errores en entornos ruidosos.
- Asistentes de voz embebidos: la variante baseline con 175x tiempo real en CPU permite ejecutar denoising continuo en segundo plano con consumo minimo.
- Grabacion de reuniones y notas de voz: el modo offline con reflect-pad y recorte `[800 : 800 + orig_len]` permite alinear sin retardo la senal mejorada con la original.
- Pipelines de batch en servidor Apple: la variante `bt_t10` con B=8 y 284x tiempo real sirve para procesar lotes de audio en Macs con Apple Silicon.
- Apps de accesibilidad auditiva: reduccion de ruido en tiempo real en auriculares conectados a iPhone o Mac, con bundles de 3,1 MB (INT8) que caben en cualquier dispositivo.
- Integracion en frameworks de captura de audio (AVAudioEngine, Core Audio): el estado empaquetado y las constantes DSP embebidas simplifican el ciclo de inicializacion y el streaming por chunks.

## Benchmarks y rendimiento

Los datos publicados en la model card son de paridad numerica frente a ONNX y de throughput en CPU de Apple Silicon, no benchmarks de calidad de mejora del habla (PESQ, STOI, DNSMOS), que no se han publicado en la informacion disponible.

| Variante | Precision | Tamano | Paridad vs. ONNX | Throughput (CPU Apple Silicon) |
|---|---|---:|---:|---:|
| `dpdfnet8_b1_t10_fp32` | FP32 | 15 MB | 133,2 dB SNR (max abs err 6,6e-7) | 8,2x RT |
| `dpdfnet_baseline_b1_t10_fp32` | FP32 | 8,7 MB | 129-134 dB SNR | 175x RT |
| `dpdfnet_baseline_b1_t10_fp32_gru_int8` | FP32 + GRU INT8 | 3,1 MB | 44-54 dB SNR | 173x RT |
| `dpdfnet_baseline_b1_t1_fp32` | FP32 | 8,4 MB | >125 dB SNR | 61,5x RT |
| `dpdfnet_baseline_bt_t10_fp32` | FP32 | 8,7 MB | 129-134 dB SNR | 284x RT (B=8) |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU (AMX/BNNS) o en GPU/Neural Engine via CoreML, con bundles de 3,1 a 15 MB.
- GPU recomendadas: no se especifican; la configuracion recomendada por el autor es `MLComputeUnits.cpuOnly`.
- Cabe en cualquier dispositivo Apple Silicon (iPhone, iPad, Mac con M1 o superior), dado el tamano de los bundles.
- Opciones de despliegue: CoreML nativo en Swift (`MLModel(contentsOf:configuration:)`), integrable en apps iOS/macOS; el modelo base original se distribuye en ONNX para otras plataformas.
- Latencia: 50 ms de retardo de grupo causal (800 muestras) en streaming.
- Throughput: 8,2x a 284x tiempo real segun variante y batch, medido en CPU de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DPDFNet (este repo, CoreML) | Mejora de voz causal | 3,1-15 MB | chunk 10-100 ms, estado persistente | Apache 2.0 | Hugging Face (CoreML) |
| Ceva-IP/DPDFNet (upstream) | Mejora de voz causal | no disponible | chunk 10-100 ms | Apache 2.0 | Hugging Face (ONNX) |
| DeepFilterNet | Mejora de voz causal | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion |
| RNNoise | Supresion de ruido | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks de calidad (PESQ, STOI, DNSMOS) para establecer una comparacion cuantitativa con alternativas; la comparativa anterior se limita a categoria, formato y licencia.

## Limitaciones y advertencias

- Modelo especifico de senal de voz a 16 kHz mono; no procesa otros tipos de audio ni otras frecuencias de muestreo sin remuestreo previo.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La paridad numerica con ONNX es alta en FP32, pero la variante GRU INT8 baja a 44-54 dB de SNR, lo que puede introducir artefactos perceptibles.
- La latencia de grupo de 50 ms debe compensarse en aplicaciones que requieran alineacion exacta con la senal original (reflect-pad y recorte documentados).
- Solo se distribuyen builds para Apple Silicon (iOS 16+ / macOS 13+); no hay builds para otras plataformas en este repositorio.
- No se documentan sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez frente a distintos tipos de ruido.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y atribucion del modelo base Ceva-IP/DPDFNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/DPDFNet
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion de CoreML: https://developer.apple.com/documentation/coreml
