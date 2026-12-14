# Xylolabs/FRCRN_SE_16K-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K de Alibaba (alibabasglab), empaquetada en bfloat16 y adaptada para su ejecución en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). Lo publica Xylolabs bajo licencia Apache-2.0. No es un modelo nuevo: es un artefacto de despliegue que traslada los pesos originales al ecosistema TTNN/Tensix manteniendo el comportamiento numérico del checkpoint de origen.

El modelo resuelve supresión de ruido y mejora de voz en audio de 16 kHz. Trabaja en el dominio espectral: recibe un espectro complejo normalizado y devuelve una máscara compleja que se aplica sobre la señal de entrada para reconstruir la señal limpia. La implementación consumidora (framing, normalización, síntesis) no forma parte de este repositorio; solo se distribuyen los pesos.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de speech enhancement en hardware Tenstorrent sin tener que convertir manualmente el checkpoint original. El repo es pequeño (0,05 GB en la carpeta bf16) y está pensado para pipelines de audio-to-audio embebidos en aceleradores Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (red convolucional recurrente con máscara compleja); pesos plegados para NPU Tensix |
| Parametros totales | no disponible (el recuento del Hub figura sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa tramas de audio (FFT de 640 puntos, hop de 320 muestras) |
| Tipos de cuantizacion | BF16 (único formato publicado) |
| Idiomas soportados | no disponible (procesamiento de señal, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |
| Frecuencia de muestreo | 16 kHz |
| Entrada | espectro complejo normalizado `[1, 2, 321, 51]` |
| Salida | máscara compleja `tanh(u1) + tanh(u2)` en layout real/imaginario |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

La arquitectura subyacente es FRCRN, un modelo de mejora de voz que combina capas convolucionales y recurrentes para estimar una máscara compleja sobre el espectro de la señal. En esta conversión los pesos se han "plegado" y almacenado en bfloat16 para su consumo por el stack TTNN de Tenstorrent. El repositorio no incluye código de inferencia completo: la implementación que consume los pesos debe aportar el framing, la normalización, la aplicación de la máscara y la síntesis (iSTFT).

No se documentan en la información disponible los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas). Tampoco se describe ningún proceso de fine-tuning sobre el checkpoint base: la model card lo identifica como `base_model:finetune` respecto a alibabasglab/FRCRN_SE_16K, pero el contenido publicado corresponde a una conversión de formato y precisión, no a un reentrenamiento. La única validación numérica reportada compara la SNR de máscara y de espectro mejorado frente al modelo original en CPU: 27,87/39,12 dB sobre espectros normalizados reservados y 17,46/17,66 dB sobre espectros sintéticos.

## Capacidades

- Supresión de ruido en audio de 16 kHz mediante estimación de máscara compleja.
- Mejora de voz (speech enhancement) en el dominio espectral.
- Procesamiento audio-to-audio: entrada de espectro complejo, salida de máscara compleja aplicable a la señal.
- Ejecución en NPU Tensix (Wormhole, Blackhole) a través de TTNN.
- Lectura de pesos individuales con safetensors (`safe_open`), lo que facilita integraciones parciales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de señal, no un LLM.
- No dispone de capacidades multilingües, visión ni audio generativo.
- No incluye modo thinking ni etiquetas think.

## Casos de uso

- Preprocesado de llamadas VoIP: aplicar la máscara estimada sobre el espectro de la señal entrante antes de la transcripción ASR, reduciendo ruido de fondo en tiempo real sobre NPU Tensix.
- Limpieza de audio para reuniones y videoconferencia: integrar el modelo en el pipeline de captura para atenuar ruido ambiental antes de la codificación.
- Acondicionamiento de audio para pipelines de reconocimiento de voz: mejorar la SNR de las señales de entrada a un ASR desplegado en el mismo acelerador, reduciendo la tasa de error en entornos ruidosos.
- Procesamiento por lotes de grabaciones: ejecutar la mejora sobre ficheros WAV de 16 kHz en un servidor con tarjetas Tenstorrent, aplicando framing y síntesis en el código consumidor.
- Investigación en despliegue en hardware no convencional: usar el repo como referencia para portar modelos FRCRN a TTNN y comparar la fidelidad numérica frente al checkpoint original.
- Evaluación de calidad de máscaras: leer tensores concretos (por ejemplo `u1.enc.0.weight`) con safetensors para inspeccionar o comparar pesos entre la versión BF16 y el modelo base.
- Prototipado de auriculares o dispositivos con DSP/NPU: emplear los pesos como base para un pipeline de cancelación de ruido en captura de voz.

## Benchmarks y rendimiento

| Comparación | Máscara SNR | Espectro mejorado SNR |
|---|---|---|
| Espectros normalizados reservados (vs. modelo original en CPU) | 27,87 dB | 39,12 dB |
| Espectros sintéticos (vs. modelo original en CPU) | 17,46 dB | 17,66 dB |

No se han publicado resultados de benchmarks estándar (PESQ, STOI, DNSMOS, MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son las comparaciones de SNR frente al checkpoint original en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; la carpeta `bf16/` ocupa 0,05 GB, por lo que el modelo es muy ligero en memoria.
- GPU recomendadas: no aplica directamente; el artefacto está orientado a NPU Tensix (Wormhole, Blackhole). Para ejecución en CPU/GPU habría que usar el checkpoint original alibabasglab/FRCRN_SE_16K.
- ¿Cabe en GPU de consumo? El tamaño de pesos (0,05 GB en BF16) es compatible con cualquier GPU de consumo, pero este repositorio no incluye el código de inferencia para GPU.
- Opciones de despliegue: stack TTNN de Tenstorrent; lectura de pesos con `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/FRCRN_SE_16K-Tensix-BF16 | FRCRN (speech enhancement) | safetensors BF16 | Apache-2.0 | NPU Tensix | Conversión de pesos, sin código de inferencia |
| alibabasglab/FRCRN_SE_16K | FRCRN (speech enhancement) | checkpoint original | Apache-2.0 (según la card original) | CPU/GPU | Modelo base; referencia numérica de la conversión |
| Demucs / Denoiser (Facebook) | Modelos de separación/denoising | varios | MIT / CC-BY | CPU/GPU | Alternativas generales de denoising; no comparables directamente en métricas con los datos disponibles |

No se dispone de datos suficientes para comparar rendimiento (PESQ, STOI) con alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Solo se publican pesos en BF16; no hay versiones cuantizadas (INT8, GGUF) en este repositorio.
- La implementación consumidora debe aportar framing, normalización, aplicación de máscara y síntesis; el repo no incluye pipeline completo.
- El modelo está pensado para audio de 16 kHz con FFT de 640 puntos y hop de 320 muestras; otros parámetros de análisis requieren adaptación.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de las condiciones evaluadas; las métricas reportadas son únicamente de SNR.
- La licencia Apache-2.0 se hereda del checkpoint original; conviene revisar el `NOTICE` para atribuciones y cambios.
- El nombre del repositorio cambió el 2026-11-27 (de `FRCRN_SE_16K-Tenstorrent-Tensix-BF16` a la denominación actual); los scripts que referencien el nombre antiguo pueden fallar.
- El recuento de parámetros del Hub figura sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.
- El comando de descarga de la model card apunta a `Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix`, que no coincide exactamente con el ID del repositorio; verificar la ruta antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent TTNN: no disponible en la información proporcionada
- Paper de FRCRN: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
