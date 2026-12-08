# Xylolabs/FRCRN_SE_16K-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K, originalmente publicado por Alibaba (alibabasglab) bajo licencia Apache-2.0. Esta versión, mantenida por Xylolabs, reempaqueta los pesos en formato bfloat16 (BF16) y los adapta para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole), mediante el stack TTNN. El modelo base es una red convolucional recurrente (FRCRN, *Frequency-Recurrent Convolutional Recurrent Network*) pensada para supresión de ruido y mejora de habla en audio de 16 kHz.

A diferencia de un LLM, este modelo no genera texto: opera como un modelo audio-a-audio que recibe un espectro complejo normalizado y devuelve una máscara compleja que, aplicada al espectro de entrada, produce la señal mejorada. El checkpoint contiene 23.760.720 parámetros (aproximadamente 23,8 M) y ocupa unos 0,05 GB en BF16. Su relevancia actual radica en la disponibilidad de pesos listos para hardware alternativo a GPU (NPUs de Tenstorrent), lo que permite desplegar mejora de voz en infraestructura no-CUDA.

La propuesta es, por tanto, de nicho: no compite con modelos de lenguaje sino con pipelines clásicos de reducción de ruido (RNNoise, Demucs, DeepFilterNet) y está orientada a desarrolladores que trabajan con audio en tiempo real sobre Tensix. La información pública sobre entrenamiento, idiomas y benchmarks es escasa; la ficha refleja lo disponible y marca explícitamente lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency-Recurrent Convolutional Recurrent Network), convolucional + recurrente sobre espectrograma |
| Parametros totales | 23.760.720 (~23,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa tramas de audio; FFT de 640 puntos, hop de 320 muestras, entrada `[1, 2, 321, 51]`) |
| Tipos de cuantizacion | BF16 (único formato publicado en este repo) |
| Idiomas soportados | no disponible (el procesamiento es de señal, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), carpeta `bf16/` |
| Frecuencia de muestreo | 16 kHz |
| Pipeline | audio-to-audio |
| Modelo base | alibabasglab/FRCRN_SE_16K |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) vía TTNN |
| Tamano del repo | 0,0 GB (pesos ~0,05 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FRCRN, una red que combina capas convolucionales con módulos recurrentes y conexiones de recurrencia en el eje de frecuencias. La entrada es un espectro complejo normalizado con forma `[1, 2, 321, 51]` (parte real e imaginaria para audio de 16 kHz con FFT de 640 puntos y hop de 320 muestras). La salida es una máscara compleja calculada como `tanh(u1) + tanh(u2)` con el mismo layout real/imaginario, que se aplica al espectro de entrada para obtener la señal mejorada. La implementación consumidora debe encargarse del enmarcado, la normalización, la aplicación de la máscara y la síntesis (IFFT y solapamiento).

Esta release concreta no aporta detalles sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre el uso de técnicas de ajuste fino (RLHF/DPO no aplican a un modelo de audio de este tipo). La model card indica únicamente que los pesos proceden de alibabasglab/FRCRN_SE_16K, se han "plegado" (folded) y almacenado en BF16 para Tensix, y que el script de conversión `convert_frcrn.py` es de Xylolabs bajo Apache-2.0. No se documenta ninguna innovación de decodificación o atención; la innovación es puramente de empaquetado y compatibilidad de hardware.

## Capacidades

- Mejora de voz y supresión de ruido en audio de 16 kHz (pipeline audio-to-audio).
- Estimación de máscara compleja sobre espectrograma (parte real e imaginaria).
- Procesamiento de señal independiente del idioma hablado (no modela texto).
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Carga de pesos individuales con `safetensors` (`safe_open`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta generación de texto, código, matemáticas ni visión.
- No dispone de modo "thinking" ni etiquetas think (no es un modelo generativo de lenguaje).
- No se documentan capacidades multilingües explícitas; el procesamiento es acústico.

## Casos de uso

- Cancelación de ruido en llamadas VoIP o videoconferencia: el modelo recibe el espectro de la señal del micrófono y devuelve la máscara que atenúa ruido de fondo antes de la codificación, adecuado por su bajo coste computacional (~23,8 M de parámetros) y su latencia compatible con tramas de 320 muestras a 16 kHz.
- Preprocesado para sistemas de reconocimiento automático de voz (ASR): aplicar la mejora antes de un motor ASR mejora la relación señal-ruido y reduce errores en entornos ruidosos, sin modificar el modelo ASR.
- Limpieza de grabaciones de campo o entrevistas: procesar por lotes archivos de 16 kHz para eliminar ruido estacionario y no estacionario antes de transcripción o publicación.
- Despliegue en hardware no-CUDA: al estar empaquetado para Tensix (Wormhole/Blackhole), permite ejecutar mejora de voz en servidores con NPUs de Tenstorrent, útil cuando no hay GPUs disponibles o se busca eficiencia energética.
- Integración en pipelines de audio en tiempo real: el formato de entrada/salida fijo (`[1, 2, 321, 51]`) facilita el encadenamiento con etapas de enmarcado y síntesis propias.
- Investigación y evaluación de modelos de mejora de voz: sirve como referencia reproducible en BF16 para comparar máscaras y SNR frente al checkpoint original en CPU.
- Prototipado de auriculares o dispositivos IoT con procesamiento de audio: el tamaño reducido del modelo permite evaluar su viabilidad en entornos embebidos con aceleradores compatibles.

## Benchmarks y rendimiento

La model card reporta únicamente una comparación numérica de SNR de máscara/espectro mejorado frente al modelo original ejecutado en CPU:

| Metrica | Resultado |
|---|---|
| SNR de máscara / espectro mejorado, espectros normalizados reservados (held-out) | 27,87 / 39,12 dB |
| SNR de máscara / espectro mejorado, espectros sinteticos | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni métricas como PESQ, STOI o SI-SDR.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido convencional; los pesos BF16 ocupan ~0,05 GB, por lo que la huella de memoria es mínima (del orden de decenas de MB).
- GPU recomendadas: el modelo está empaquetado para Tenstorrent Tensix (Wormhole, Blackhole); no se documenta soporte oficial para GPU NVIDIA/AMD en esta release.
- ¿Cabe en GPU consumer? Por tamaño sí (cualquier GPU con >1 GB de memoria podría alojar los pesos), pero la implementación publicada está orientada a TTNN y no se garantiza su ejecución en CUDA sin trabajo de portabilidad.
- Opciones de despliegue: TTNN sobre Tenstorrent; carga de pesos con `safetensors`; el repositorio incluye `convert_frcrn.py` para la conversión. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tensix-BF16 (este) | ~23,8 M | Audio 16 kHz, BF16 | Tenstorrent Tensix | Apache-2.0 | Hugging Face |
| alibabasglab/FRCRN_SE_16K (base) | ~23,8 M | Audio 16 kHz, pesos originales | CPU/GPU (PyTorch) | Apache-2.0 | Hugging Face |
| DeepFilterNet | no disponible | Audio de banda completa | CPU/GPU | open source (verificar) | GitHub/HF |
| RNNoise | ~0,1 M aprox. | Audio 48 kHz | CPU | BSD (verificar) | GitHub |

Los datos de DeepFilterNet y RNNoise no se han verificado en la información proporcionada; se incluyen como referencia de categoría. No se dispone de comparativas de rendimiento publicadas entre estos modelos en la documentación disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni responde a prompts; cualquier uso en ese sentido es inadecuado.
- La model card no documenta sesgos, pero al ser un modelo de señal puede degradar ciertos tipos de voz o ruidos no vistos en entrenamiento.
- Riesgo de artefactos de audio (distorsión, sobre-suprresión) en condiciones alejadas del dominio de entrenamiento; no se han publicado evaluaciones subjetivas (MOS).
- El formato de entrada es fijo (`[1, 2, 321, 51]`, FFT 640, hop 320, 16 kHz); usar otras configuraciones requiere adaptar el pipeline.
- La implementación consumidora debe aportar enmarcado, normalización, aplicación de máscara y síntesis; el repo solo contiene pesos.
- Soporte limitado a hardware Tenstorrent Tensix en esta release; no se garantiza portabilidad a CUDA sin trabajo adicional.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el `NOTICE` con la atribución al repositorio original y los cambios realizados.
- No se documentan idiomas soportados ni evaluación multilingüe.
- Verificar la integridad y procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Repositorio de conversión (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de conversión: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/bf16/convert_frcrn.py
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/LICENSE
