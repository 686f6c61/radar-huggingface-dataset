# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K, originalmente publicado por Alibaba (alibabasglab), adaptada por Xylolabs para su ejecución en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo de lenguaje, sino un modelo de audio-a-audio especializado en supresión de ruido y mejora de habla a 16 kHz, con pesos plegados y almacenados en bfloat16.

El modelo original FRCRN (Frequency-Recurrent Convolutional Recurrent Network) opera sobre espectros complejos normalizados: recibe una representación `[1, 2, 321, 51]` correspondiente a audio de 16 kHz con FFT de 640 puntos y salto de 320 muestras, y devuelve una máscara compleja calculada como `tanh(u1) + tanh(u2)` en el mismo formato real/imaginario. La implementación consumidora debe encargarse del enmarcado, la normalización, la aplicación de la máscara y la síntesis.

Su relevancia radica en que permite desplegar un modelo de mejora de voz consolidado sobre hardware NPU de Tenstorrent, una alternativa emergente a GPU en inferencia de borde y centros de datos. El repositorio contiene únicamente los pesos en BF16 (0,05 GB), sin el código de preprocesado ni de síntesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency-Recurrent Convolutional Recurrent Network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada es espectro complejo `[1, 2, 321, 51]`) |
| Tipos de cuantizacion | BF16 (bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bf16/`) |

## Arquitectura y entrenamiento

FRCRN es una red convolucional recurrente diseñada para estimación de máscaras espectrales en mejora de habla. Combina capas convolucionales con recurrencia en la dimensión de frecuencia, lo que permite modelar dependencias entre bandas espectrales a lo largo del tiempo. La salida se obtiene como suma de dos ramas con activación tangente hiperbólica (`tanh(u1) + tanh(u2)`), que produce una máscara compleja aplicable al espectro de entrada.

Los detalles de entrenamiento del modelo original (número de tokens o horas de audio, composición del dataset, uso de RLHF/DPO u otras técnicas) no están disponibles en la información proporcionada. La conversión realizada por Xylolabs consiste en plegar los pesos y almacenarlos en bfloat16 para su ejecución en NPUs Tensix; el script de conversión `convert_frcrn.py` es obra de Xylolabs bajo Apache-2.0. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Supresión de ruido y mejora de habla en audio de 16 kHz.
- Estimación de máscara compleja a partir de espectros normalizados (FFT de 640 puntos, salto de 320 muestras).
- Procesamiento de audio-a-audio (pipeline `audio-to-audio`).
- Ejecución en NPUs Tensix de Tenstorrent (Wormhole, Blackhole) mediante el stack TTNN.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Limpieza de audio en llamadas VoIP y videoconferencia: el modelo recibe el espectro del audio entrante y devuelve una máscara que atenúa el ruido de fondo antes de la síntesis, mejorando la inteligibilidad en entornos ruidosos.
- Preprocesado para sistemas de reconocimiento automático de habla (ASR): aplicar la máscara antes de alimentar el audio a un motor ASR reduce la tasa de error en condiciones de ruido, y puede ejecutarse en NPU Tensix para liberar GPU.
- Grabación y transcripción en dispositivos de borde: al ser un modelo pequeño (0,05 GB en BF16), cabe en hardware con recursos limitados y permite mejora de voz en tiempo real en equipos con NPU Tenstorrent.
- Atención al cliente y centros de contacto: limpieza de grabaciones y audio en directo para mejorar la calidad percibida y la precisión de la transcripción posterior.
- Producción de podcast y contenido audiovisual: reducción de ruido ambiental en pistas de voz antes de la mezcla final, con procesado por lotes sobre espectros.
- Investigación en procesamiento de audio: banco de pruebas para evaluar el rendimiento de NPUs Tensix en cargas de mejora de habla, comparando la máscara y el espectro mejorado frente a la ejecución en CPU.
- Integración en pipelines de audio en tiempo real: al operar sobre tramas de 320 muestras a 16 kHz, el modelo puede encadenarse en un flujo de streaming con enmarcado y síntesis propios.

## Benchmarks y rendimiento

La model card proporciona una comparación numérica de la máscara y el espectro mejorado (SNR) frente al modelo original en CPU:

| Metrica | Valor |
|---|---|
| SNR de máscara / espectro mejorado en espectros normalizados reservados | 27,87 / 39,12 dB |
| SNR de máscara / espectro mejorado en espectros sintéticos | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estándar (como PESQ, STOI o MMLU) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan 0,05 GB en BF16; el consumo adicional depende del enmarcado y de los buffers de espectro.
- GPU recomendadas: el modelo está orientado a NPUs Tensix de Tenstorrent (Wormhole, Blackhole); no se especifican GPU concretas.
- Cabe en GPU de consumo: sí, por tamaño (0,05 GB), aunque la implementación publicada está pensada para TTNN y no incluye el código de preprocesado ni síntesis.
- Opciones de despliegue: descarga con `hf download` y lectura de tensores con `safetensors`; la ejecución en NPU requiere el stack TTNN de Tenstorrent. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix | no disponible | no aplica | SNR 27,87/39,12 dB (reservados), 17,46/17,66 dB (sintéticos) | Apache-2.0 | Hugging Face, pesos BF16 para Tensix |
| alibabasglab/FRCRN_SE_16K | no disponible | no aplica | Referencia original | Apache-2.0 | Hugging Face |
| Otros modelos de mejora de voz (p. ej. Demucs, DeepFilterNet) | no disponible | no aplica | no disponible | variable | Hugging Face / GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos; el enmarcado, la normalización, la aplicación de la máscara y la síntesis deben implementarse aparte.
- La entrada debe respetar exactamente el formato `[1, 2, 321, 51]` para audio de 16 kHz con FFT de 640 puntos y salto de 320 muestras; otras configuraciones no están soportadas.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- No se documentan sesgos, tasas de alucinación ni cobertura de idiomas; al ser un modelo de audio, el concepto de idioma no aplica directamente, pero no se especifica el dominio de entrenamiento del modelo original.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el `NOTICE` y citar el modelo original `alibabasglab/FRCRN_SE_16K`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El rendimiento en NPU Tensix no está cuantificado en la información disponible (solo se reporta la comparación numérica de SNR frente a CPU).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Repositorio de assets y script de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
