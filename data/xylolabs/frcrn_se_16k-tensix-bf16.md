# Xylolabs/FRCRN_SE_16K-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K de Alibaba (alibabasglab) a formato BF16 empaquetado para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., y su propósito es permitir la ejecución del modelo de supresión de ruido sobre NPUs de Tenstorrent mediante la pila TTNN.

El modelo original es una red convolucional recurrente de máscaras complejas (FRCRN) entrenada para speech enhancement a 16 kHz. Esta versión no incluye la lógica de enmarcado, normalización, aplicación de máscara ni síntesis: el consumidor debe aportar ese pipeline y alimentar al modelo con un espectro complejo normalizado de forma `[1, 2, 321, 51]` (FFT de 640 puntos, hop de 320 muestras), recibiendo como salida una máscara compleja `tanh(u1) + tanh(u2)` en el mismo layout real/imaginario.

Es relevante porque demuestra la portabilidad de modelos de audio a hardware alternativo a GPU, con una comparativa numérica publicada frente al modelo original en CPU (SNR de máscara/espectro mejorado de 27,87/39,12 dB en espectros normalizados reservados y 17,46/17,66 dB en espectros sintéticos). El repo ocupa 0,05 GB en la carpeta `bf16/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (red convolucional recurrente para estimación de máscara compleja); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, entrada espectral fija `[1, 2, 321, 51]`) |
| Tipos de cuantizacion | BF16 (único formato publicado) |
| Idiomas soportados | no disponible (procesamiento de señal de voz, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bf16/`) |

## Arquitectura y entrenamiento

El modelo base, alibabasglab/FRCRN_SE_16K, es un sistema de speech enhancement basado en FRCRN, una arquitectura que combina bloques convolucionales con recurrencia para estimar máscaras complejas sobre el espectro de la señal. La entrada esperada es un espectro complejo normalizado con 321 bins de frecuencia y 51 frames (FFT de 640 puntos, hop de 320 muestras a 16 kHz), y la salida es una máscara compleja calculada como `tanh(u1) + tanh(u2)` con el mismo layout real/imaginario.

La conversión de Xylolabs pliega los pesos y los almacena en BF16 para NPUs Tensix (Wormhole, Blackhole) usando TTNN. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o muestras de audio, ni sobre si hubo etapas de ajuste fino con preferencias. El script `convert_frcrn.py`, bajo Apache-2.0, documenta el proceso de conversión; el archivo `NOTICE` identifica el repositorio y la revisión originales junto con los cambios realizados.

## Capacidades

- Supresión de ruido y mejora de voz en audio de 16 kHz mediante estimación de máscara compleja en el dominio frecuencial.
- Procesamiento audio-a-audio: recibe espectro complejo normalizado y devuelve máscara compleja aplicable sobre el espectro de entrada.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Carga e inspección de tensores individuales con la librería `safetensors`.
- No incluye enmarcado, normalización, aplicación de máscara ni síntesis: esas etapas las aporta la implementación consumidora.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Limpieza de audio para llamadas VoIP: el modelo estima una máscara compleja sobre el espectro de la señal de 16 kHz que, aplicada por el pipeline consumidor, reduce ruido de fondo en tiempo real sobre NPUs Tenstorrent.
- Preprocesado para sistemas de reconocimiento de voz (ASR): mejorar la señal antes de alimentar un motor ASR reduce la tasa de error en entornos ruidosos, y el modelo es adecuado porque opera a 16 kHz, frecuencia estándar de telefonía y de muchos ASR.
- Transcripción de reuniones y grabaciones: aplicar la máscara estimada frame a frame (hop de 320 muestras) permite limpiar grabaciones antes de pasarlas a un transcriptor.
- Despliegue en hardware sin GPU: al estar empaquetado en BF16 para Tensix, permite integrar la mejora de voz en dispositivos con NPUs Wormhole o Blackhole sin depender de CUDA.
- Evaluación y benchmarking de portabilidad: sirve como caso de referencia para medir la fidelidad numérica de conversiones BF16 frente al modelo original en CPU, con métricas SNR publicadas.
- Integración en pipelines de audio-to-audio personalizados: el formato de entrada y salida fijo (`[1, 2, 321, 51]`) facilita construir un módulo de mejora de voz dentro de un pipeline mayor de procesamiento de audio.

## Benchmarks y rendimiento

La model card publica una comparativa numérica de la máscara y del espectro mejorado frente al modelo original ejecutado en CPU:

| Metrica | Valor |
|---|---|
| SNR de máscara / espectro mejorado en espectros normalizados reservados | 27,87 / 39,12 dB |
| SNR de máscara / espectro mejorado en espectros sintéticos | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estándar (tipo PESQ, STOI, MMLU o HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo de pesos ocupa 0,05 GB en BF16, por lo que el peso en memoria es muy reducido, pero no se publican cifras de VRAM para inferencia completa.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU consumer: no disponible; el formato publicado es específico para TTNN/Tensix, no para CUDA.
- Opciones de despliegue: carga de tensores con `safetensors` y ejecución mediante TTNN sobre hardware Tensix; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de audio de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| FRCRN_SE_16K-Tensix-BF16 (este) | Mejora de voz FRCRN, pesos BF16 para Tensix | Espectro `[1, 2, 321, 51]` a 16 kHz | Apache-2.0 | Hugging Face, carpeta `bf16/` |
| alibabasglab/FRCRN_SE_16K | Modelo original FRCRN | Espectro a 16 kHz, detalles no disponibles | Apache-2.0 (según la card de este repo) | Hugging Face |
| Otros modelos de speech enhancement | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no incluye el pipeline completo: sin enmarcado, normalización, aplicación de máscara y síntesis por parte del consumidor, los pesos no producen audio por sí solos.
- La entrada está fijada a espectros normalizados de `[1, 2, 321, 51]` para 16 kHz con FFT de 640 puntos y hop de 320 muestras; desviarse de esa configuración requiere adaptar el pipeline.
- Formato específico para NPUs Tenstorrent Tensix (Wormhole, Blackhole); no es directamente ejecutable en GPU CUDA sin reconversión.
- La fidelidad numérica frente al original se degrada en espectros sintéticos (17,46/17,66 dB de SNR) respecto a espectros reales reservados (27,87/39,12 dB).
- No se dispone de información sobre sesgos, idiomas o comportamiento fuera de dominio de voz.
- Licencia Apache-2.0: permite uso comercial, pero el archivo `NOTICE` debe conservarse para atribuir el repositorio y la revisión originales.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- El nombre del repositorio cambió el 2026-11-27 (antes FRCRN_SE_16K-Tenstorrent-Tensix-BF16) y los archivos se movieron a `bf16/`; verificar rutas en scripts existentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Repositorio de assets y scripts de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de conversión `convert_frcrn.py` (Apache-2.0, Xylolabs): incluido en el repositorio del modelo
