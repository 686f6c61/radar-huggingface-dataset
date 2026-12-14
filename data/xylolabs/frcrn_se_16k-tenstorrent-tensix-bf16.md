# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K, originalmente publicado por alibabasglab, adaptada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo checkpoint FRCRN con los pesos plegados y almacenados en bfloat16 para su consumo desde el stack ttnn.

FRCRN (Frequency-Recurrent Convolutional Recurrent Network) es una arquitectura de supresión de ruido y mejora de habla que opera en el dominio espectral. El modelo recibe un espectro complejo normalizado de audio a 16 kHz (FFT de 640 puntos, salto de 320 muestras) y devuelve una máscara compleja que, aplicada al espectro de entrada, produce la señal limpia. Es relevante para quienes despliegan pipelines de audio en hardware Tenstorrent y necesitan un componente de preprocesado de voz sin depender de GPU convencionales.

El paquete es deliberadamente mínimo: solo contiene los pesos en formato safetensors (aproximadamente 0,05 GB en bf16). La implementación consumidora debe aportar el enventanado, la normalización, la aplicación de la máscara y la síntesis temporal. La licencia es Apache-2.0, heredada del checkpoint original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency-Recurrent Convolutional Recurrent Network), dominio espectral |
| Parámetros totales | no disponible (el recuento del repo no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada espectral [1, 2, 321, 51]) |
| Tipos de cuantización | bfloat16 (único formato publicado) |
| Idiomas soportados | no disponible (independiente del idioma; opera sobre señal de voz) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bf16/`) |

Parámetros adicionales relevantes:

| Parámetro | Valor |
|---|---|
| Frecuencia de muestreo | 16 kHz |
| FFT | 640 puntos |
| Salto (hop) | 320 muestras |
| Entrada | espectro complejo normalizado [1, 2, 321, 51] (real/imaginario) |
| Salida | máscara compleja `tanh(u1) + tanh(u2)` en el mismo layout real/imaginario |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Stack de ejecución | ttnn |
| Tamaño del repo | ~0,0 GB (0,05 GB en bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es FRCRN, una red convolucional recurrente con recurrencia en el eje de frecuencia. Combina bloques convolucionales para modelar patrones locales en el espectro con capas recurrentes que propagan información a lo largo de las bandas de frecuencia, lo que permite estimar máscaras espectrales coherentes incluso en presencia de ruido no estacionario. El modelo trabaja sobre espectrogramas de fase corta (STFT) y predice una máscara compleja que se aplica al espectro de entrada.

Esta release concreta no incluye información sobre el dataset de entrenamiento original, el número de tokens o muestras de audio, ni sobre el uso de RLHF/DPO (no aplicable en un modelo de mejora de voz). Lo que sí documenta el autor de la conversión es el proceso de adaptación: los pesos del checkpoint original se pliegan y se almacenan en bf16 para su consumo desde Tensix. El script `convert_frcrn.py`, obra de Xylolabs bajo Apache-2.0, realiza dicha conversión. La validación numérica reportada compara la máscara y el espectro mejorado frente al modelo original en CPU: SNR de 27,87/39,12 dB sobre espectros normalizados reservados y 17,46/17,66 dB sobre espectros sintéticos.

## Capacidades

- Mejora de voz y supresión de ruido en audio a 16 kHz.
- Estimación de máscara espectral compleja (parte real e imaginaria) a partir del espectro normalizado.
- Procesamiento en dominio de frecuencia con FFT de 640 puntos y salto de 320 muestras.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante el stack ttnn.
- Carga de pesos individuales vía `safetensors.safe_open` para integración en pipelines propios.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente audio-a-audio.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Preprocesado de voz en pipelines de ASR: el modelo limpia la señal antes de pasarla a un reconocedor, reduciendo la tasa de error en entornos ruidosos; su naturaleza espectral lo hace adecuado para llamadas telefónicas y grabaciones de campo.
- Cancelación de ruido en dispositivos edge con NPU Tenstorrent: al ejecutarse sobre Wormhole o Blackhole con pesos bf16 de ~0,05 GB, encaja en despliegues de bajo consumo donde no hay GPU disponible.
- Videoconferencia y VoIP: integrado como etapa de mejora antes de la codificación, mejora la inteligibilidad en tiempo real gracias al procesamiento por tramas de 320 muestras.
- Limpieza de datasets de audio: aplicable en lote para normalizar corpus de entrenamiento de modelos de voz, eliminando ruido de fondo de forma consistente.
- Sistemas de captura en robótica y domótica: mejora de comandos de voz captados por micrófonos lejanos antes de la interpretación.
- Herramientas de accesibilidad: mejora de audio para personas con dificultades auditivas, aplicando la máscara estimada sobre grabaciones existentes.
- Investigación en procesamiento de señal: referencia reproducible para comparar implementaciones de FRCRN en hardware alternativo, con métricas SNR documentadas frente al original.

## Benchmarks y rendimiento

El autor reporta únicamente comparaciones numéricas de la máscara y el espectro mejorado frente al modelo original ejecutado en CPU:

| Conjunto de evaluación | SNR máscara (dB) | SNR espectro mejorado (dB) |
|---|---|---|
| Espectros normalizados reservados | 27,87 | 39,12 |
| Espectros sintéticos | 17,46 | 17,66 |

No se han publicado resultados de benchmarks estándar (PESQ, STOI, SI-SDR) ni comparativas con otros modelos de mejora de voz en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido convencional; el modelo está pensado para NPU Tensix. El checkpoint bf16 ocupa ~0,05 GB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponibles para esta release; el objetivo declarado son NPU Tenstorrent Wormhole y Blackhole.
- ¿Cabe en GPU consumer? Los pesos son muy pequeños (~0,05 GB), pero esta conversión está orientada a ttnn; para GPU convencional conviene usar el checkpoint original `alibabasglab/FRCRN_SE_16K`.
- Opciones de despliegue: stack ttnn sobre Tensix; carga de tensores con la librería `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix-BF16 (este) | FRCRN, máscara espectral | 16 kHz | safetensors bf16 | Apache-2.0 | NPU Tensix |
| alibabasglab/FRCRN_SE_16K | FRCRN, máscara espectral | 16 kHz | checkpoint original | Apache-2.0 | CPU/GPU |
| Demucs / Denoiser (Facebook) | Modelos de separación/denoising | variable | varios | MIT / CC | CPU/GPU |

La comparativa con otros modelos de mejora de voz (por ejemplo, variantes de DeepFilterNet o RNNoise) no está disponible en la información proporcionada; los datos de rendimiento de esta release solo se refieren a la fidelidad numérica frente al checkpoint original.

## Limitaciones y advertencias

- Solo se publican pesos en bf16; no hay versiones cuantizadas a int8 ni GGUF.
- El paquete no incluye el código de inferencia completo: el consumidor debe implementar enventanado, normalización, aplicación de máscara y síntesis.
- El modelo está diseñado exclusivamente para 16 kHz, FFT de 640 puntos y salto de 320; usarlo con otras configuraciones de STFT requiere adaptación.
- No hay información sobre sesgos del dataset de entrenamiento original ni sobre su comportamiento con acentos o idiomas concretos.
- Riesgo de artefactos o distorsión en señales muy degradadas o con ruido no estacionario; la validación reportada se limita a SNR sobre espectros sintéticos y reservados.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el archivo `NOTICE` con la atribución al repositorio original y a los cambios realizados.
- El autor indica que la release fue renombrada el 2026-11-27 (antes `FRCRN_SE_16K-Tenstorrent-Tensix-BF16`); verificar rutas de descarga en integraciones existentes.
- No apto para tareas de generación de texto, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Repositorio del conversor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent ttnn: no disponible en la información proporcionada.
