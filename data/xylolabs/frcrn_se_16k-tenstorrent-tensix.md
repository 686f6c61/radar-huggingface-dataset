# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K de Alibaba, adaptada por Xylolabs para ejecutarse en aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo de lenguaje, sino de un modelo de procesamiento de audio cuyo objetivo es la supresión de ruido y la mejora de señales de voz a 16 kHz. Resuelve el problema clásico de limpiar grabaciones de voz contaminadas por ruido de fondo antes de tareas posteriores como ASR, diarización o transcripción.

El modelo original emplea una arquitectura FRCRN (Frequency-Recurrent Convolutional Recurrent Network) que opera en el dominio espectral: recibe un espectro complejo normalizado de 640 puntos FFT con salto de 320 muestras y produce una máscara compleja que se aplica sobre la señal. La conversión de Xylolabs empaqueta los pesos en bfloat16 para su uso con la pila TTNN de Tenstorrent, con el objetivo de habilitar inferencia de mejora de voz sobre hardware NPU alternativo a GPU.

Su relevancia actual es doble: por un lado, permite desplegar un modelo de speech enhancement consolidado sobre hardware Tensix; por otro, la licencia Apache-2.0 y la disponibilidad de los pesos en safetensors facilitan su integración en pipelines de audio. La información pública sobre parámetros, contexto y benchmarks es limitada, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency-Recurrent Convolutional Recurrent Network), dominio espectral complejo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de procesamiento por tramas (FFT de 640 puntos, salto de 320 muestras a 16 kHz) |
| Tipos de cuantizacion | BF16 (unica variante publicada) |
| Idiomas soportados | no disponible (procesamiento de voz independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); tamano del repo 0.05 GB |

## Arquitectura y entrenamiento

La arquitectura FRCRN combina capas convolucionales con módulos recurrentes que modelan dependencias a lo largo de las bandas de frecuencia. El modelo opera sobre espectrogramas complejos: la entrada es un tensor de forma `[1, 2, 321, 51]` correspondiente a la parte real e imaginaria de un espectro de 16 kHz con FFT de 640 puntos y salto de 320 muestras. La salida es una máscara compleja calculada como `tanh(u1) + tanh(u2)`, que se aplica sobre el espectro de entrada para reconstruir la señal limpia.

Los detalles sobre el dataset de entrenamiento original (número de horas, composición, estrategias de aumento de datos) no están disponibles en la información proporcionada. La conversión de Xylolabs no reentrena el modelo: pliega los pesos del checkpoint original de Alibaba y los almacena en BF16 para su consumo mediante TTNN. La implementación consumidora debe aportar el enmarcado, la normalización, la aplicación de la máscara y la síntesis, tal como indica la model card.

## Capacidades

- Supresión de ruido en señales de voz a 16 kHz mediante estimación de máscara compleja en el dominio espectral.
- Mejora de la relación señal-ruido (SNR) de espectros normalizados, con mejoras reportadas de 27,87/39,12 dB en espectros retenidos y 17,46/17,66 dB en espectros sintéticos frente al modelo original en CPU.
- Procesamiento de audio a audio (pipeline `audio-to-audio`).
- Independiente del idioma a nivel de procesamiento de señal (no realiza reconocimiento de voz).
- Ejecución en hardware Tensix (Wormhole, Blackhole) mediante TTNN.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Preprocesado para ASR: limpiar el audio antes de pasarlo a un sistema de reconocimiento de voz para reducir la tasa de error en entornos ruidosos (oficinas, coches, call centers).
- Transcripción de reuniones y llamadas: aplicar el modelo a las pistas de audio capturadas con micrófonos de consumo antes de la transcripción o el resumen automático.
- Diarización de hablantes: mejorar la señal para que los embeddings de hablante sean más discriminativos en presencia de ruido estacionario.
- Pipelines de voz en el borde con NPU: desplegar la mejora de voz sobre aceleradores Tenstorrent en lugar de GPU, reduciendo coste energético en servidores de inferencia de audio.
- Limpieza de grabaciones de campo: procesar entrevistas, podcasts o grabaciones periodísticas capturadas en condiciones adversas.
- Preprocesado en sistemas de videoconferencia: integrar la máscara espectral en el pipeline de captura para reducir ruido de fondo antes de la codificación.
- Investigación en speech enhancement: usar los pesos BF16 como referencia para comparar implementaciones sobre Tensix frente a CPU/GPU.

## Benchmarks y rendimiento

La model card reporta una comparación numérica de SNR de máscara y espectro mejorado frente al modelo original ejecutado en CPU:

| Conjunto | SNR mascara (dB) | SNR espectro mejorado (dB) |
|---|---|---|
| Espectros retenidos normalizados | 27,87 | 39,12 |
| Espectros sinteticos | 17,46 | 17,66 |

No se han publicado resultados de benchmarks estándar (PESQ, STOI, SI-SNR, MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de datos de latencia ni throughput sobre Tensix.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,05 GB en BF16, por lo que la huella de pesos es mínima (decenas de MB); la memoria adicional depende del buffer de audio y del framework consumidor.
- GPU: cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de referencia.
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante TTNN.
- Despliegue: la model card solo documenta la descarga y lectura de tensores con `safetensors`; la implementación de framing, normalización, máscara y síntesis corre a cargo del consumidor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix | FRCRN speech enhancement | no disponible | tramas de 640 FFT / 320 hop | Apache-2.0 | Tensix (Wormhole, Blackhole) |
| alibabasglab/FRCRN_SE_16K | FRCRN speech enhancement | no disponible | tramas de 640 FFT / 320 hop | Apache-2.0 (segun card original) | CPU/GPU |
| Demucs / Denoiser (Meta) | Modelos de separacion/denoising | no disponible | no disponible | MIT / CC-BY | GPU |

La comparación con modelos de la misma categoría (por ejemplo, variantes de FRCRN en otros repositorios o modelos de denoising como Demucs) no está disponible en la información proporcionada. La única comparación documentada es frente al checkpoint original en CPU, con las cifras de SNR indicadas arriba.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; cualquier uso en ese sentido es inválido.
- La model card no documenta sesgos; al operar sobre señal de voz, puede amplificar o atenuar componentes según el tipo de ruido y el dominio de entrenamiento original.
- Riesgo de artefactos musicales o distorsión en señales con ruido no estacionario o con voz solapada.
- Los datos de entrenamiento originales no están disponibles, lo que limita la evaluación de sesgos acústicos (idioma, acento, género, tipo de micrófono).
- La implementación consumidora debe aportar el enmarcado, la normalización y la síntesis; un uso incorrecto del formato `[1, 2, 321, 51]` produce resultados erróneos.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el `NOTICE` con la atribución al repositorio original y a los cambios de Xylolabs.
- Solo se publica BF16; no hay variantes cuantizadas a INT8/INT4 ni GGUF.
- El soporte está ligado a la pila TTNN de Tenstorrent; no se documenta compatibilidad con otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Script de conversion: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/bf16/convert_frcrn.py
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
