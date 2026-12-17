# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix-BF16 es una conversión de los pesos del modelo de mejora de voz FRCRN_SE_16K (publicado originalmente por alibabasglab) a formato bfloat16 y plegado para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila TTNN. No es un modelo nuevo: reproduce la red de supresión de ruido y estimación de máscara compleja del checkpoint original, adaptada al layout de tensores que esperan las NPU de Tenstorrent.

El modelo opera sobre espectros complejos normalizados de audio a 16 kHz (FFT de 640 puntos, hop de 320 muestras, entrada `[1, 2, 321, 51]`) y devuelve una máscara compleja `tanh(u1) + tanh(u2)` en el mismo layout real/imaginario. La implementación consumidora se encarga del enmarcado, la normalización, la aplicación de la máscara y la síntesis de la señal.

Es relevante porque permite desplegar un modelo de speech enhancement en hardware Tenstorrent sin reentrenar, con pesos en BF16 de solo 0,05 GB y una comparación numérica frente al original en CPU (27,87/39,12 dB SNR de máscara/espectro mejorado en espectros normalizados held-out; 17,46/17,66 dB en espectros sintéticos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (red convolucional recurrente con estimación de máscara compleja); detalles internos no disponibles en la información proporcionada |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada espectral fija `[1, 2, 321, 51]` (16 kHz, FFT 640, hop 320) |
| Tipos de cuantizacion | BF16 (bfloat16) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bf16/`, ~0,05 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva de alibabasglab/FRCRN_SE_16K, un modelo de mejora de voz basado en FRCRN (Frequency Recurrent CRN) que estima una máscara compleja sobre el espectro de la señal de entrada. La conversión de Xylolabs pliega los pesos y los almacena en BF16 para Tensix NPU, manteniendo el comportamiento numérico del original: la model card reporta 27,87/39,12 dB de SNR de máscara y espectro mejorado en espectros normalizados held-out, y 17,46/17,66 dB en espectros sintéticos, medidos frente al modelo original en CPU.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre si se aplicó RLHF/DPO (no aplicable en un modelo de audio de este tipo). Tampoco se documentan innovaciones técnicas adicionales más allá del plegado de pesos para TTNN y el formato BF16.

## Capacidades

- Supresión de ruido y mejora de voz sobre audio a 16 kHz.
- Estimación de máscara compleja (parte real e imaginaria) a partir de espectros normalizados.
- Entrada fija `[1, 2, 321, 51]` con FFT de 640 puntos y hop de 320 muestras.
- Salida de máscara compleja `tanh(u1) + tanh(u2)` en layout real/imaginario.
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) vía TTNN.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio-to-audio especializado.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Limpieza de audio en pipelines de voz: el modelo recibe el espectro normalizado de una señal de 16 kHz y devuelve la máscara compleja que, aplicada por la implementación consumidora, reduce el ruido de fondo antes de enviar el audio a un ASR o a un sistema de diarización.
- Preprocesado para reconocimiento de voz en entornos ruidosos: al mejorar la SNR del espectro de entrada, se reduce la tasa de error de motores ASR en llamadas telefónicas, grabaciones de campo o audio de oficina.
- Despliegue en hardware Tenstorrent: al estar los pesos plegados en BF16 para Tensix, el modelo se integra en flujos de inferencia sobre Wormhole o Blackhole sin reentrenamiento, aprovechando la NPU para tareas de audio en el borde.
- Telefonía y VoIP: supresión de ruido en tiempo real en flujos de 16 kHz, donde la ventana espectral fija (FFT 640, hop 320) encaja con tramas de 20 ms.
- Grabación y postproducción de voz: limpieza de grabaciones de podcasts, entrevistas o notas de voz antes de su publicación o transcripción.
- Investigación en procesamiento de audio: punto de partida para experimentar con máscaras complejas y comparar el comportamiento numérico frente al checkpoint original en CPU.
- Evaluación de portabilidad de modelos: caso de estudio para medir la fidelidad numérica de una conversión BF16 a Tensix frente al modelo de referencia.

## Benchmarks y rendimiento

La model card solo reporta comparaciones numéricas frente al modelo original en CPU, no benchmarks estándar de speech enhancement (PESQ, STOI, SI-SDR):

| Metrica | Valor |
|---|---|
| SNR de máscara / espectro mejorado, espectros normalizados held-out | 27,87 / 39,12 dB |
| SNR de máscara / espectro mejorado, espectros sintéticos | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos en BF16 ocupan ~0,05 GB y están pensados para ejecutarse en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- GPU recomendadas: el checkpoint está orientado a Tenstorrent Tensix; no se documenta soporte para GPU NVIDIA o AMD en la información proporcionada.
- Cabe en GPU consumer: no disponible (el formato está plegado para TTNN, no para CUDA).
- Opciones de despliegue: descarga con `hf download` y carga de tensores con `safetensors`; la ejecución requiere la pila TTNN de Tenstorrent. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix-BF16 | Mejora de voz, FRCRN, BF16 para Tensix | no disponible | Espectro fijo `[1, 2, 321, 51]` | Apache-2.0 | Hugging Face |
| alibabasglab/FRCRN_SE_16K | Mejora de voz, FRCRN original | no disponible | Espectro fijo `[1, 2, 321, 51]` | Apache-2.0 | Hugging Face |
| Otros modelos de speech enhancement | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al checkpoint original, ya que no se han proporcionado datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo nuevo: su comportamiento depende del checkpoint original alibabasglab/FRCRN_SE_16K.
- Los pesos están plegados para Tensix (Wormhole, Blackhole) y TTNN; no son directamente utilizables en GPU convencionales sin una conversión adicional.
- La implementación consumidora debe aportar el enmarcado, la normalización, la aplicación de la máscara y la síntesis de la señal; el checkpoint solo contiene los pesos.
- La entrada está fijada a 16 kHz con FFT de 640 puntos y hop de 320 muestras; no admite otras frecuencias de muestreo sin remuestreo previo.
- No hay datos sobre sesgos, riesgo de alucinación (no aplica en un modelo de máscara) ni evaluación en dominios distintos de los espectros held-out y sintéticos reportados.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el archivo `NOTICE` con la atribución al repositorio original y los cambios realizados.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
