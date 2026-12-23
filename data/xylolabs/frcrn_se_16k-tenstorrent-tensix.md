# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix es una conversión de pesos del modelo de mejora de voz alibabasglab/FRCRN_SE_16K, adaptada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila ttnn y tt-metal. El modelo original implementa una red convolucional recurrente de refinamiento de máscaras de frecuencia (FRCRN) que opera sobre espectrogramas complejos para suprimir ruido de fondo en audio de 16 kHz.

La relevancia de esta ficha radica en que no se distribuye un modelo nuevo, sino un checkpoint cuantizado en bfloat16 (0,05 GB) con los pesos plegados para NPU, acompañado de un script de conversión (convert_frcrn.py) y métricas de comparación numérica frente al modelo original. El consumo de la arquitectura (enmarcado, normalización, aplicación de máscara y síntesis) corre a cargo de la implementación cliente, no del checkpoint.

El modelo resuelve un problema concreto de procesamiento de audio: la supresión de ruido en tiempo real o casi real sobre señales de 16 kHz, con entrada de espectro complejo normalizado de forma [1, 2, 321, 51] (FFT de 640 puntos, hop de 320 muestras) y salida de máscara compleja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (convolucional recurrente con refinamiento de máscara) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio, ventana de 640 muestras FFT / hop 320) |
| Tipos de cuantizacion | bfloat16 (BF16) |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

FRCRN_SE_16K es una red de mejora de voz basada en FRCRN (Frequency Recurrent Convolutional Recurrent Network) que procesa espectrogramas complejos. La entrada es un espectro complejo normalizado con forma [1, 2, 321, 51] para audio a 16 kHz, calculado con una FFT de 640 puntos y un hop de 320 muestras. La salida es una máscara compleja definida como tanh(u1) + tanh(u2) en el mismo formato real/imaginario. La implementación consumidora debe encargarse del enmarcado, la normalización, la aplicación de la máscara y la síntesis.

Esta versión de Xylolabs no modifica la arquitectura: pliega los pesos y los almacena en BF16 para NPU Tenstorrent Tensix (Wormhole, Blackhole). El repositorio incluye convert_frcrn.py (Apache-2.0, de Xylolabs) y un NOTICE que identifica el repositorio original, la revisión y los cambios. No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Supresión de ruido y mejora de voz sobre audio de 16 kHz.
- Procesamiento de espectrogramas complejos con máscara compleja de salida (tanh(u1) + tanh(u2)).
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Carga de tensores individuales con safetensors (por ejemplo, u1.enc.0.weight).
- No es un modelo generativo de texto: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües, visión ni audio generativo.
- No dispone de modo de razonamiento (etiquetas think) ni decodificación especulativa.

## Casos de uso

- Limpieza de llamadas VoIP y videoconferencia: el modelo suprime ruido de fondo sobre audio de 16 kHz, adecuado para pipelines de telefonía y conferencia web donde la señal ya está muestreada a 16 kHz.
- Preprocesado para ASR: aplicar la máscara compleja antes de un motor de reconocimiento de voz reduce el ruido y mejora la tasa de acierto en entornos ruidosos.
- Captura de voz en dispositivos embebidos con NPU Tenstorrent: la versión BF16 (0,05 GB) cabe en Wormhole o Blackhole y permite inferencia en el borde sin GPU.
- Higiene de audio en grabaciones de campo o entrevistas: procesar espectrogramas de 640 puntos con hop de 320 para atenuar ruido estacionario antes de la transcripción.
- Integración en cadenas de audio-to-audio: el pipeline audio-to-audio del repositorio permite encadenar el modelo con etapas de normalización y síntesis propias del cliente.
- Validación numérica de portes a NPU: el repositorio incluye comparativas de SNR de máscara y espectro mejorado (27,87/39,12 dB en espectros normalizados retenidos; 17,46/17,66 dB en espectros sintéticos) que sirven para verificar la fidelidad de la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí incluye comparativas numéricas frente al modelo original en CPU:

| Metrica | Valor |
|---|---|
| SNR de máscara / espectro mejorado, espectros normalizados retenidos | 27,87 / 39,12 dB |
| SNR de máscara / espectro mejorado, espectros sintéticos | 17,46 / 17,66 dB |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el checkpoint BF16 ocupa 0,05 GB en disco y se ejecuta en NPU Tensix.
- GPU recomendadas: no aplica; el destino son aceleradores Tenstorrent Wormhole y Blackhole.
- Cabe en consumer GPU: no disponible (el repositorio está orientado a NPU Tensix; no se documenta ejecución en GPU de consumo).
- Opciones de despliegue: pila ttnn y tt-metal de Tenstorrent; carga de pesos con safetensors; guía de ejecución en modelzoo.xylolabs.com.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix (este) | no disponible | no aplica (audio 16 kHz) | SNR 27,87/39,12 dB (retenido) | Apache-2.0 | Hugging Face, NPU Tensix |
| alibabasglab/FRCRN_SE_16K (base) | no disponible | no aplica (audio 16 kHz) | Referencia original | Apache-2.0 | Hugging Face |
| Otros modelos de mejora de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint no incluye la implementación completa: el enmarcado, la normalización, la aplicación de la máscara y la síntesis deben aportarse en el cliente.
- No se documentan sesgos conocidos; al ser un modelo de audio, el riesgo de alucinación no aplica como en modelos de lenguaje, pero sí puede introducir artefactos en la señal mejorada.
- Limitación de dominio: entrenado para audio de 16 kHz con FFT de 640 puntos y hop de 320; otras frecuencias de muestreo requieren remuestreo previo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el NOTICE debe conservarse y el proyecto es independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- El repositorio tiene un tamaño de 0,0 GB y solo 36 descargas; la madurez y el soporte de la conversión son limitados.
- No hay información sobre latencia, throughput ni comportamiento en producción más allá de las métricas de SNR publicadas.
- El modelo se renombró el 2026-11-27 desde FRCRN_SE_16K-Tenstorrent-Tensix-BF16; los enlaces antiguos pueden apuntar a rutas obsoletas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/frcrn_se_16k-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de conversión (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
