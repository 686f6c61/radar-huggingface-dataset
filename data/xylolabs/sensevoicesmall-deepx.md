# Xylolabs/SenseVoiceSmall-DEEPX

## Resumen

SenseVoiceSmall-DEEPX es una conversión a formato DXNN con cuantización INT8 del modelo de reconocimiento automático de voz FunAudioLLM/SenseVoiceSmall, publicada por Xylolabs. El objetivo es ejecutar la inferencia del encoder y la cabeza CTC sobre la NPU DEEPX DX-M1, una tarjeta de aceleración de bajo consumo pensada para dispositivos edge, en lugar de sobre CPU o GPU convencionales.

El paquete contiene 211 grafos DXNN (0,3 GB en total) que cubren las operaciones de atención, proyección y feed-forward de las 70 capas del encoder, además de la cabeza CTC. El host se encarga de calcular las características fbank, las LayerNorm, los taps FSMN y la decodificación CTC. Se ejecuta mediante el runtime dx-open-runtime, con un runner en C++20 que se compila en Linux.

Es relevante porque demuestra la viabilidad de llevar un modelo ASR de calidad (WER del 5,30 % en LibriSpeech test-clean, prácticamente idéntico al FP32 original del 5,39 %) a una NPU edge con un factor de tiempo real de 0,0144, es decir, unas 70 veces más rápido que tiempo real en clips de 11 segundos. La licencia heredada de FunASR (v1.1) condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer con FSMN (70 capas) y cabeza CTC; grafos DXNN para NPU DX-M1 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada limitado a 11,065 s / 177.040 muestras a 16 kHz en el runner de referencia) |
| Tipos de cuantización | INT8 (grafos DXNN) |
| Idiomas soportados | inglés (según metadatos; el modelo base SenseVoiceSmall soporta más idiomas, pero esta ficha solo declara en) |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1) |
| Formato de pesos | DXNN (grafos compilados para NPU DEEPX DX-M1); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, FunAudioLLM/SenseVoiceSmall, es un encoder transformer de 70 capas con mecanismo FSMN (Feedforward Sequential Memory Network) y cabeza CTC para reconocimiento de voz. Esta versión DEEPX es una cuantización INT8 del modelo base en formato DXNN: la NPU DX-M1 ejecuta los grafos de atención, proyección y feed-forward de todas las capas del encoder y la cabeza CTC, mientras que el host (CPU) calcula las características fbank, las LayerNorm, los taps FSMN y la decodificación CTC.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, técnicas de ajuste como RLHF o DPO). La conversión a DXNN se realizó a partir del commit `3847d57b6bdf` de FunAudioLLM/SenseVoiceSmall. El paquete incluye 211 grafos DXNN con un consumo de memoria de dispositivo de 286,3 MB.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, con decodificación CTC.
- Procesamiento de audio a 16 kHz mono, con clips de hasta 11,065 s (177.040 muestras) en el runner de referencia.
- Ejecución acelerada en NPU edge DEEPX DX-M1 mediante el runtime dx-open-runtime.
- El modelo base SenseVoiceSmall incluye capacidades adicionales (detección de eventos de audio, emoción, ITN), pero en esta conversión el runner de referencia desactiva la ITN y no se documenta el soporte de esas funciones.
- No se documenta soporte de tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- Transcripción en dispositivos edge: el modelo puede ejecutarse en una NPU DX-M1 de bajo consumo para transcribir audio en tiempo real (RTF de 0,0144 en clips de 11 s), adecuado para dispositivos sin GPU.
- Subtitulado y actas de reuniones en local: con un tiempo de transcripción de 0,159 s para un clip de 11 s, permite procesar grabaciones en lotes en hardware embebido sin enviar audio a la nube.
- Asistentes de voz embebidos: la latencia baja del encoder (0,143 s) facilita la integración en pipelines de voz con detección de palabra clave y transcripción posterior.
- Evaluación de calidad ASR en entornos industriales: el WER del 5,30 % en LibriSpeech test-clean (frente al 5,39 % del FP32) lo hace apto para validar pipelines de voz en campo.
- Sistemas de accesibilidad: transcripción de audio en tiempo real en dispositivos de asistencia con NPU dedicada.
- Procesamiento de audio en kioscos o terminales: ejecución local sin dependencia de servicios externos, con el modelo empaquetado en 0,3 GB.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver dxm1-open 3.2.2:

| Métrica | Valor |
|---|---|
| Tiempo de transcripción, clip de 11,065 s | 0,159 s (RTF 0,0144) |
| Tiempo del encoder | 0,143 s |
| Memoria de dispositivo | 286,3 MB (211 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER, 76 clips test-clean | 5,30 % (PyTorch FP32: 5,39 %) |

El clip de referencia es `6930-75918-0004` de LibriSpeech test-clean (mediana de 10 ejecuciones); el WER se calcula sobre 76 clips de hasta 11,065 s de un conjunto de 100 clips (1.150 palabras). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver dxm1-open 3.2.2.
- Memoria de dispositivo: 286,3 MB para los 211 grafos DXNN.
- Host: CPU x86-64 con Linux; el runner de referencia se compiló con `g++ -O3 -std=c++20 -march=native -fopenmp` y se ejecutó con `OMP_NUM_THREADS=6` en un Ryzen 5 9600X.
- El modo `WHISPER_MODE=fast` fija aproximadamente 19 MiB de DMA; es necesario comprobar `ulimit -l`.
- No cabe en GPU consumer convencional porque el formato DXNN está compilado específicamente para la NPU DX-M1; no se distribuyen pesos en safetensors ni GGUF para ejecución en GPU.
- Despliegue: runtime dx-open-runtime (repositorio XylolabsInc/dx-open-runtime) y driver dxm1-open (repositorio XylolabsInc/dx-open-driver). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,159 s por clip de 11,065 s (RTF 0,0144) en la configuración de benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall-DEEPX | no disponible | audio hasta 11,065 s (runner de referencia) | WER 5,30 % en LibriSpeech test-clean; RTF 0,0144 en DX-M1 | funasr-model-license-1.1 | Hugging Face (Xylolabs/SenseVoiceSmall-DEEPX) |
| FunAudioLLM/SenseVoiceSmall | no disponible | no disponible | WER 5,39 % (PyTorch FP32) en el mismo conjunto | funasr-model-license-1.1 | Hugging Face (FunAudioLLM/SenseVoiceSmall) |
| Versión 4-bit GGUF en transcribe.cpp | no disponible | no disponible | comparativa referenciada en BENCHMARKS.md, sin cifras en la información disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos ASR de la misma categoría (por ejemplo, Whisper small) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia funasr-model-license-1.1: es necesario revisar sus términos antes de cualquier uso comercial; no es una licencia permisiva estándar.
- El modelo está compilado exclusivamente para la NPU DEEPX DX-M1; no es portable a otras plataformas sin reconversión.
- La model card declara únicamente inglés como idioma soportado, aunque el modelo base SenseVoiceSmall cubre más idiomas; el runner de referencia ejecuta en inglés con ITN desactivada.
- El runner de referencia limita la entrada a clips de hasta 11,065 s (177.040 muestras a 16 kHz); no se documenta el manejo de audio más largo.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, con un WER del 5,30 % en test-clean; no se han publicado métricas en condiciones ruidosas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Dependencia de versiones concretas de firmware (2.7.6) y driver (dxm1-open 3.2.2); cambios de versión pueden afectar la compatibilidad.
- El paquete no incluye pesos en formatos estándar (safetensors, GGUF), lo que dificulta la inspección o el reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-DEEPX
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Commit del modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/tree/3847d57b6bdf2dd8875cb1508d2af43d80a16bf7
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en la model card, sin URL directa disponible en la información proporcionada.
