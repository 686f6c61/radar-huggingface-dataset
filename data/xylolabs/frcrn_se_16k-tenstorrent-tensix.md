# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K (original de alibabasglab, publicado en el ecosistema ModelScope/Alibaba) al formato bf16 y alineado con el stack de software TTNN para aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo ni de un reentrenamiento: es un artefacto de despliegue que empaqueta los pesos del FRCRN original para su ejecución en NPUs de Tenstorrent, manteniendo la semántica de inferencia del modelo de referencia.

El modelo resuelve una tarea clásica de audio-to-audio: la supresión de ruido y la mejora de voz en señales de 16 kHz. FRCRN (Frequency-Recurrent Convolutional Recurrent Network) es una arquitectura de separación/mejora de habla que opera sobre el espectro complejo de la señal, estimando una máscara compleja que se aplica al espectrograma de entrada. El resultado es una versión limpia de la voz con el ruido de fondo atenuado.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint de FRCRN en un formato poco habitual (bf16 empaquetado para Tensix, no safetensors genérico ni GGUF); por otro, sirve como referencia para quien quiera desplegar mejora de voz en hardware de Tenstorrent. El repo es pequeño (0,0 GB reportados, 0,05 GB de pesos en bf16) y la licencia es Apache-2.0 heredada del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency-Recurrent Convolutional Recurrent Network) sobre espectro complejo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, procesa tramas de espectro) |
| Tipos de cuantizacion | bf16 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo de mejora de voz, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, carpeta `bf16/`) |
| Frecuencia de muestreo | 16 kHz |
| FFT / hop | 640 puntos / 320 muestras |
| Forma de entrada | espectro complejo normalizado `[1, 2, 321, 51]` |
| Forma de salida | máscara compleja `tanh(u1) + tanh(u2)` con layout real/imaginario |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

FRCRN combina bloques convolucionales con capas recurrentes sobre el eje de frecuencias (frequency-recurrent), de ahí su nombre. El modelo procesa el espectro complejo de una señal de voz enmarcada (ventana de 640 puntos, hop de 320 muestras a 16 kHz) y produce una máscara compleja que, multiplicada por el espectro de entrada, da lugar al espectro mejorado. La síntesis final (aplicación de la máscara, reconstrucción de la señal temporal) la realiza la implementación consumidora, no el checkpoint: según la model card, "the consuming implementation supplies framing, normalization, mask application and synthesis".

Los pesos publicados en este repo son los del checkpoint `alibabasglab/FRCRN_SE_16K`, plegados y almacenados en bf16 para Tensix. No hay información en la model card sobre el dataset de entrenamiento original, el número de tokens/audios, ni sobre si hubo RLHF/DPO (no aplica en un modelo de mejora de voz). La innovación técnica de esta release es el empaquetado para NPU: pesos en bf16, carpeta `bf16/` y un script `convert_frcrn.py` (Apache-2.0, de Xylolabs) que documenta la conversión. La model card incluye una comparación numérica frente al modelo original en CPU: SNR de máscara/espectro mejorado de 27,87/39,12 dB en espectros normalizados held-out y de 17,46/17,66 dB en espectros sintéticos.

## Capacidades

- Mejora de voz y supresión de ruido en audio de 16 kHz.
- Estimación de máscara compleja sobre espectro (real e imaginario) con salida `tanh(u1) + tanh(u2)`.
- Procesamiento de tramas con FFT de 640 puntos y hop de 320 muestras.
- Ejecución en NPUs Tensix de Tenstorrent (Wormhole, Blackhole) mediante TTNN.
- Lectura de pesos individuales con `safetensors.safe_open` (framework PyTorch, device CPU).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de audio.
- No soporta visión ni audio de entrada distinto de espectro complejo normalizado.
- Capacidades multilingües: no aplica (procesa señal acústica, no texto).

## Casos de uso

- Preprocesado de voz para ASR en producción: aplicar FRCRN antes de un reconocedor de voz para reducir ruido de fondo en llamadas, grabaciones o micrófonos de campo, mejorando la tasa de acierto del ASR en entornos ruidosos.
- Limpieza de audio para transcripción de reuniones: procesar las pistas de cada participante antes de la diarización y transcripción, reduciendo el ruido de ventiladores, teclados y reverberación.
- Telefonía y VoIP: integración en pipelines de audio en tiempo real (framing de 640 puntos, hop de 320) para mejorar la calidad percibida de la voz en llamadas.
- Despliegue en hardware de Tenstorrent: escenarios donde se dispone de NPUs Wormhole o Blackhole y se quiere ejecutar mejora de voz sin GPU convencional, por ejemplo en appliances de audio o edge servers.
- Investigación en mejora de voz: uso como baseline FRCRN reproducible en bf16 para comparar con modelos más recientes (Demucs, separadores tipo MossFormer, etc.).
- Generación de datasets de audio limpio: aplicar el modelo a corpus ruidosos para producir versiones mejoradas destinadas a entrenamiento de otros sistemas de audio.
- Preprocesado para TTS y clonación de voz: limpiar muestras de referencia antes de alimentar un modelo de síntesis, reduciendo artefactos de ruido en la voz clonada.

## Benchmarks y rendimiento

La model card solo proporciona una comparación numérica frente al modelo original en CPU, no benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a un modelo de audio). Los datos disponibles son:

| Metrica | Original (CPU) | Este checkpoint (bf16) |
|---|---|---|
| SNR mascara, espectros normalizados held-out | 27,87 dB | no disponible por separado |
| SNR espectro mejorado, held-out | 39,12 dB | no disponible por separado |
| SNR mascara, espectros sinteticos | 17,46 dB | no disponible por separado |
| SNR espectro mejorado, sinteticos | 17,66 dB | no disponible por separado |

No se han publicado resultados de benchmarks estandar (PESQ, STOI, SI-SNR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo de pesos ocupa 0,05 GB en bf16, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte bf16 (RTX 30xx/40xx, A100, H100) para ejecución fuera de Tensix; el objetivo declarado es NPU Tensix (Wormhole, Blackhole).
- Cabe en GPU consumer: sí, por el tamaño reducido de los pesos.
- Opciones de despliegue: TTNN sobre Tensix (objetivo principal); en GPU/CPU, la implementación consumidora debe aportar framing, normalización, aplicación de máscara y síntesis. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a audio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix (este) | Mejora de voz FRCRN | 16 kHz | safetensors bf16 | Apache-2.0 | Tensix (Wormhole, Blackhole) |
| alibabasglab/FRCRN_SE_16K | Mejora de voz FRCRN (original) | 16 kHz | no disponible | Apache-2.0 (según card original) | CPU/GPU genérico |
| Demucs (Meta) | Separación de fuentes | 44,1 kHz | PyTorch | MIT | GPU/CPU |
| MossFormer2_SE | Mejora de voz | 16 kHz | PyTorch | no disponible | GPU |

La comparativa es orientativa: los tres alternativos tienen propósitos y arquitecturas distintos, y no se dispone de métricas comunes (PESQ/STOI) para comparar directamente con este checkpoint.

## Limitaciones y advertencias

- Es un artefacto de conversión de pesos, no un modelo nuevo: cualquier limitación del FRCRN original se hereda.
- La implementación consumidora debe aportar framing, normalización, aplicación de máscara y síntesis; el checkpoint por sí solo no produce audio.
- Solo se publica bf16; no hay versiones cuantizadas (int8, fp16, GGUF) en el repo.
- Diseñado para 16 kHz con FFT de 640 puntos y hop de 320; usar otras configuraciones de STFT requiere adaptar la implementación.
- No hay datos sobre sesgos, alucinación (no aplica) ni evaluación perceptual (PESQ/STOI) en la información disponible.
- La licencia Apache-2.0 se hereda del checkpoint original; el `NOTICE` identifica el repo original, la revisión y los cambios. Verificar la licencia del checkpoint base antes de uso comercial.
- El hardware objetivo es Tensix; ejecutarlo en GPU/CPU requiere portar la implementación, no basta con cargar los pesos.
- El repo reporta 0,0 GB de tamaño total, lo que puede indicar que los archivos no están completamente indexados o que el peso real es el de la carpeta `bf16/` (0,05 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Repositorio de Xylolabs (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent TTNN: no disponible en la información proporcionada
- Paper de FRCRN: no disponible en la información proporcionada
