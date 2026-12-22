# Sh1man/mossformer2-se-48k-onnx

## Resumen

`Sh1man/mossformer2-se-48k-onnx` es una exportación a ONNX del modelo de mejora de voz (reducción de ruido) MossFormer2_SE_48K, desarrollado originalmente por los autores de ClearerVoice-Studio y publicado en el repositorio `alibabasglab/MossFormer2_SE_48K`. El modelo procesa audio mono a 48 kHz y devuelve una versión limpia de la señal, eliminando ruido de fondo mediante una máscara espectral estimada por una red neuronal.

La aportación de esta ficha no es un modelo nuevo, sino la conversión completa de la cadena de inferencia a grafos ONNX: extracción de características (Kaldi fbank con delta y delta-delta, más STFT), red neuronal (180 dimensiones de entrada por trama a máscara de 961 bins) y síntesis de forma de onda (ISTFT con overlap-add). De este modo, todo el pipeline se ejecuta con ONNX Runtime sin necesidad de PyTorch ni de la librería `clearvoice`.

Es relevante para desarrolladores que quieran integrar reducción de ruido de alta calidad en pipelines de audio (voz, grabaciones, preprocesado para ASR) con despliegue ligero, reproducible y portable a CPU, CUDA o TensorRT. El repositorio ocupa 0,3 GB y los pesos están en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossFormer2 (red de mejora de voz con atención y máscara espectral; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa ventanas de hasta 3328 tramas, aproximadamente 26,6 s de audio a 48 kHz |
| Tipos de cuantizacion | fp32 (única variante publicada); en TensorRT se recomienda mantener fp32 porque fp16 y bf16 produjeron NaN |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tres grafos: `model.onnx`, `dsp_analysis.onnx`, `dsp_synthesis.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es MossFormer2_SE_48K, un sistema de mejora de voz a 48 kHz de ClearerVoice-Studio. La inferencia se divide en tres grafos ONNX encadenados: `dsp_analysis.onnx` convierte la forma de onda en características (Kaldi fbank de 180 dimensiones por trama con delta y delta-delta, además del espectro STFT de 1922 valores por trama), `model.onnx` estima una máscara espectral de 961 bins a partir de esas características, y `dsp_synthesis.onnx` aplica la máscara al espectro y reconstruye la señal mediante ISTFT con overlap-add.

Todos los tensores son float32 con tamaño de lote 1. El número de tramas se calcula como `T = 1 + (samples - 1920) // 384`. La entrada debe ser audio mono a 48 kHz multiplicado por 32768, y la salida se divide por 32768. La salida puede ser hasta 383 muestras más corta que la entrada, por lo que hay que rellenar con ceros. A diferencia de ClearVoice, el dither aleatorio se ha fijado como constante dentro de `dsp_analysis.onnx`, lo que hace que los resultados sean reproducibles.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original y no se detallan en la información proporcionada.

## Capacidades

- Mejora de voz y reducción de ruido en audio mono a 48 kHz.
- Extracción de características acústicas (Kaldi fbank con delta y delta-delta) y STFT integradas en el propio pipeline ONNX.
- Reconstrucción de forma de onda mediante ISTFT con overlap-add.
- Ejecución completa en ONNX Runtime sin dependencias de PyTorch ni de `clearvoice`.
- Compatibilidad con proveedores de ejecución CUDA, CPU y TensorRT.
- Procesamiento determinista gracias al dither fijado en el grafo de análisis.
- No soporta generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente; es exclusivamente un modelo audio-a-audio.

## Casos de uso

- Preprocesado para sistemas de reconocimiento automático de voz (ASR): aplicar el modelo a grabaciones ruidosas antes de pasarlas a un motor ASR mejora la relación señal-ruido y reduce errores de transcripción en entornos con ruido de fondo.
- Limpieza de grabaciones de voz para podcast o videollamadas: el modelo elimina ruido estacionario y de fondo manteniendo la voz a 48 kHz, calidad adecuada para publicación.
- Atención al cliente con audio grabado: limpiar llamadas telefónicas o grabaciones de soporte antes de analizarlas con modelos de resumen o análisis de sentimiento.
- Pipelines de datos para entrenamiento de modelos de voz: normalizar y limpiar grandes corpus de audio antes de usarlos en el entrenamiento de modelos TTS o ASR.
- Integración en aplicaciones de escritorio o móvil con ONNX Runtime: al no requerir PyTorch, el modelo se puede desplegar en entornos ligeros con CPU o GPU mediante los tres grafos ONNX.
- Procesamiento por lotes en servidores con TensorRT: para volúmenes altos de audio, el proveedor TensorRT acelera la inferencia manteniendo `model.onnx` en fp32.
- Herramientas de accesibilidad auditiva: mejora de audio en tiempo casi real para personas con dificultades de audición en entornos ruidosos, troceando el audio en ventanas de hasta 26,6 s con solapamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (como PESQ, STOI o DNSMOS) en la información disponible. La única métrica proporcionada es la fidelidad de la exportación ONNX frente a la red PyTorch original, comparando la máscara estimada en fp32 sobre CPU con las mismas características:

| Longitud | Diferencia absoluta máxima de la máscara | SNR de la máscara |
|---|---|---|
| 1 s | 6,0e-06 | 122 dB |
| 4 s | 5,0e-05 | 96 dB |
| 15 s | 1,2e-04 | 92 dB |

Estos datos indican que la exportación ONNX reproduce fielmente el comportamiento numérico del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB en fp32, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; el autor ha probado TensorRT 10.16.1 en una RTX 5080. Cualquier GPU con soporte CUDA es apta para el proveedor CUDAExecutionProvider.
- Compatibilidad con GPU de consumo: sí, el tamaño del modelo (0,3 GB) permite ejecutarlo en GPUs de consumo como la RTX 5080 mencionada en la model card; no se detallan otras.
- Opciones de despliegue: ONNX Runtime con CUDAExecutionProvider, CPUExecutionProvider o TensorRTExecutionProvider. `dsp_analysis.onnx` requiere CUDA porque usa `com.microsoft::Rfft`, que no tiene kernel en CPU en ONNX Runtime; `model.onnx` y `dsp_synthesis.onnx` sí pueden ejecutarse en CPU, pero entonces la extracción de características debe calcularse por separado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sh1man/mossformer2-se-48k-onnx | no disponible | hasta 3328 tramas (~26,6 s a 48 kHz) | Apache 2.0 | ONNX (fp32) | Hugging Face |
| alibabasglab/MossFormer2_SE_48K | no disponible | no disponible | Apache 2.0 (según la fuente) | PyTorch | Hugging Face |
| Otros modelos de mejora de voz de ClearerVoice-Studio | no disponible | no disponible | Apache 2.0 | PyTorch | GitHub / ModelScope |

La diferencia principal frente al modelo original es el formato: la versión ONNX elimina la dependencia de PyTorch y `clearvoice`, y añade la extracción de características y la síntesis como grafos ONNX, con dither fijado para reproducibilidad. No se dispone de datos de benchmarks comparativos entre alternativas.

## Limitaciones y advertencias

- Solo procesa audio mono a 48 kHz; otras frecuencias de muestreo requieren remuestreo previo.
- Tamaño de lote fijo a 1 y ventana máxima de 3328 tramas (aproximadamente 26,6 s); audios más largos deben dividirse en ventanas con solapamiento.
- La salida puede ser hasta 383 muestras más corta que la entrada; es necesario rellenar con ceros.
- `dsp_analysis.onnx` requiere el proveedor CUDA por el uso de `com.microsoft::Rfft`; en CPU hay que calcular las características manualmente.
- Con TensorRT, `model.onnx` debe mantenerse en fp32: fp16 y bf16 produjeron NaN en las pruebas del autor (TensorRT 10.16.1, RTX 5080).
- No se han publicado métricas de calidad objetiva (PESQ, STOI, DNSMOS) ni información sobre sesgos o comportamiento en idiomas concretos.
- La licencia Apache 2.0 permite uso comercial, pero los pesos originales son propiedad de los autores de ClearerVoice-Studio; conviene revisar la licencia del modelo base antes de redistribuir.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de artefactos o distorsión en la señal mejorada en condiciones de ruido extremo o señales no vocales; no se documenta en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sh1man/mossformer2-se-48k-onnx
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SE_48K
- Repositorio ClearerVoice-Studio: https://github.com/modelscope/ClearerVoice-Studio
