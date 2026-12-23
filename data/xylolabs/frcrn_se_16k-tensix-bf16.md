# Xylolabs/FRCRN_SE_16K-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K de Alibaba (alibabasglab), adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo original es una red neuronal convolucional recurrente de frecuencia completa (FRCRN) orientada a la supresión de ruido y la mejora de habla a 16 kHz, que opera sobre espectros complejos y produce una máscara compleja en lugar de audio directamente.

Esta versión concreta no es un modelo nuevo: los pesos han sido plegados y almacenados en formato bfloat16 (BF16) para su uso con la pila TTNN de Tenstorrent. El paquete incluye únicamente los pesos; la implementación consumidora debe encargarse del enmarcado, la normalización, la aplicación de la máscara y la síntesis. El repositorio ocupa aproximadamente 0,05 GB en BF16.

Su relevancia radica en que permite desplegar mejora de voz en NPUs de Tenstorrent sin depender de GPU convencionales, un nicho en crecimiento para inferencia de audio en el borde. La licencia Apache-2.0 y la disponibilidad de los pesos en safetensors facilitan su integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (red convolucional recurrente de frecuencia completa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada es espectro complejo `[1, 2, 321, 51]`) |
| Tipos de cuantizacion | BF16 (bfloat16); pesos plegados para Tensix |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bf16/`) |

## Arquitectura y entrenamiento

El modelo base FRCRN_SE_16K emplea una arquitectura FRCRN: un encoder convolucional que procesa el espectro complejo de frecuencia completa, seguido de capas recurrentes (tipo GRU/LSTM) que modelan dependencias temporales, y un decoder que reconstruye una máscara compleja. La salida es `tanh(u1) + tanh(u2)` en el mismo formato real/imaginario que la entrada, lo que permite aplicar la máscara al espectro ruidoso y sintetizar la señal limpia mediante IFFT.

La entrada esperada es un espectro complejo normalizado de forma `[1, 2, 321, 51]` para audio a 16 kHz, con FFT de 640 puntos y hop de 320 muestras. Esta versión Tensix conserva la arquitectura y los pesos del original, pero los almacena en BF16 plegados para las NPUs de Tenstorrent. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Supresión de ruido y mejora de voz a 16 kHz sobre espectros complejos.
- Generación de máscaras complejas (real/imaginario) aplicables a espectrogramas ruidosos.
- Operación independiente del idioma, al trabajar sobre representaciones espectrales.
- Inferencia en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Compatible con lectura directa de tensores vía `safetensors`.
- No incluye tool calling, agentes, visión ni capacidades multimodales.

## Casos de uso

- Limpieza de audio en llamadas VoIP: el modelo recibe el espectro complejo del audio entrante y devuelve una máscara que, aplicada antes de la síntesis, reduce el ruido de fondo en tiempo real sobre NPUs Tenstorrent.
- Preprocesado para sistemas de reconocimiento de voz (ASR): integrar la mejora de voz como etapa previa al ASR para aumentar la precisión en entornos ruidosos, aprovechando que el modelo trabaja a 16 kHz, frecuencia estándar de la mayoría de pipelines ASR.
- Grabación y transcripción de reuniones: aplicar la máscara compleja a las pistas de audio capturadas en salas con reverberación o ruido ambiental antes de almacenarlas o transcribirlas.
- Atención al cliente con audio grabado: mejorar la calidad de las grabaciones almacenadas para su posterior análisis, reduciendo el ruido de fondo sin alterar la voz del hablante.
- Dispositivos de borde con NPU Tenstorrent: desplegar mejora de voz en hardware Wormhole o Blackhole sin GPU, usando los pesos BF16 plegados y la pila TTNN.
- Investigación en procesamiento de audio: usar el modelo como referencia para comparar técnicas de supresión de ruido, ya que la model card reporta métricas de SNR de máscara y espectro mejorado frente al modelo original en CPU (27,87/39,12 dB en espectros normalizados held-out; 17,46/17,66 dB en espectros sintéticos).
- Integración en pipelines de comunicación: aplicar la máscara compleja antes de la síntesis en sistemas de conferencia o radio sobre IP para mejorar la inteligibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta comparaciones numéricas de fidelidad frente al modelo original en CPU:

| Metrica | Valor |
|---|---|
| SNR de máscara / espectro mejorado (espectros normalizados held-out) | 27,87 / 39,12 dB |
| SNR de máscara / espectro mejorado (espectros sintéticos) | 17,46 / 17,66 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,05 GB en BF16, por lo que el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no aplica para la versión Tensix; para ejecución en GPU se requeriría el modelo original o una implementación compatible.
- Cabe en consumer GPU: sí, dado el tamaño reducido (0,05 GB en BF16), aunque esta versión está orientada a NPUs Tenstorrent.
- Opciones de despliegue: TTNN sobre Tenstorrent Wormhole/Blackhole; lectura de pesos con `safetensors`; el modelo original puede ejecutarse en CPU/GPU con implementaciones de FRCRN.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tensix-BF16 | no disponible | no aplica (audio) | SNR 27,87/39,12 dB (held-out) | Apache-2.0 | Hugging Face |
| alibabasglab/FRCRN_SE_16K | no disponible | no aplica (audio) | Referencia original | Apache-2.0 | Hugging Face |
| Otros modelos de mejora de voz (p. ej. Demucs, DeepFilterNet) | no disponible | no aplica (audio) | no disponible | variable | Hugging Face / GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Esta versión solo contiene pesos; no incluye el código de enmarcado, normalización, aplicación de máscara ni síntesis, que debe aportar la implementación consumidora.
- El modelo está especializado en audio a 16 kHz con FFT de 640 puntos y hop de 320 muestras; otras frecuencias de muestreo requieren remuestreo previo.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica en sentido textual) ni limitaciones idiomáticas específicas.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con la atribución al repositorio original y los cambios realizados.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- El rendimiento en NPUs Tensix depende de la pila TTNN y de la implementación del consumidor; no se han publicado métricas de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/frcrn_se_16k-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
