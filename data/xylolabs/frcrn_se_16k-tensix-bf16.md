# Xylolabs/FRCRN_SE_16K-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K (originalmente publicado por alibabasglab) realizada por Xylolabs para su ejecución en NPUs Tenstorrent Tensix (Wormhole y Blackhole). El modelo resuelve el problema de supresión de ruido y mejora de voz en audio a 16 kHz: recibe un espectro complejo normalizado y devuelve una máscara compleja que, aplicada sobre la señal, produce el espectro mejorado. No es un modelo generativo de texto, sino un modelo de audio-a-audio especializado en speech enhancement.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue para hardware específico (Tenstorrent), no de una nueva arquitectura. Los pesos están plegados y almacenados en bfloat16 para su carga mediante la pila TTNN/tt-metal. El repositorio ocupa 0,05 GB en la carpeta `bf16/`, lo que confirma que es un modelo compacto de tamaño pequeño, aunque el recuento de parámetros no está verificado y no se debe inferir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (red convolucional recurrente con atención, según el modelo base); pesos plegados para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa tramas de audio; FFT de 640 puntos, hop de 320 muestras) |
| Tipos de cuantizacion | bfloat16 (BF16) |
| Idiomas soportados | no disponible (procesamiento de voz independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bf16/`) |

## Arquitectura y entrenamiento

El modelo se basa en FRCRN_SE_16K de alibabasglab, una arquitectura de mejora de voz del tipo FRCRN (convolucional recurrente con atención) orientada a supresión de ruido a 16 kHz. Esta versión de Xylolabs no reentrena el modelo: pliega los pesos y los almacena en bfloat16 para ejecutarse en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN y tt-metal. La implementación consumidora debe encargarse del framing, la normalización, la aplicación de la máscara y la síntesis.

La entrada es un espectro complejo normalizado con forma `[1, 2, 321, 51]` para audio a 16 kHz, con FFT de 640 puntos y hop de 320 muestras. La salida es la máscara compleja `tanh(u1) + tanh(u2)` en el mismo formato real/imaginario. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, porque el modelo base es un modelo de audio y no un LLM.

## Capacidades

- Supresión de ruido y mejora de voz en audio a 16 kHz (pipeline `audio-to-audio`).
- Predicción de máscara compleja sobre espectro STFT normalizado.
- Ejecución en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN/tt-metal.
- Carga de pesos individuales mediante `safetensors.safe_open`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No es un modelo multilingüe en el sentido de LLM; procesa voz sin depender del idioma.

## Casos de uso

- **Preprocesado de voz para ASR**: aplicar el modelo como etapa previa a un sistema de reconocimiento automático de voz para reducir ruido de fondo y mejorar la tasa de acierto en entornos ruidosos, aprovechando su salida de máscara compleja sobre espectro normalizado.
- **Llamadas y videoconferencia**: integrar la mejora de voz en pipelines de audio en tiempo real o casi real, con tramas de 320 muestras a 16 kHz (20 ms por trama), para limpiar la señal captada por micrófonos.
- **Grabación y transcripción de reuniones**: limpiar audio de salas con ruido ambiental antes de transcribir o archivar, usando la máscara estimada sobre el espectro STFT.
- **Despliegue en edge con NPUs Tenstorrent**: ejecutar la inferencia en Wormhole o Blackhole cuando el objetivo es descargar la CPU y usar aceleradores Tensix, con pesos en BF16 y la pila tt-metal.
- **Pipelines de audio-to-audio**: usar el modelo como bloque de un pipeline más amplio (VAD, diarización, separación de fuentes) donde se necesita una etapa de denoising reproducible y de licencia permisiva.
- **Investigación en mejora de voz**: comparar resultados de máscara y espectro mejorado frente al checkpoint original, usando las métricas SNR publicadas (27,87/39,12 dB en espectros normalizados de validación y 17,46/17,66 dB en espectros sintéticos).

## Benchmarks y rendimiento

La model card solo aporta comparaciones numéricas de SNR frente al modelo original en CPU, no benchmarks estándar de speech enhancement:

| Metrica | Resultado |
|---|---|
| SNR de máscara / espectro mejorado, espectros normalizados de validación | 27,87 / 39,12 dB |
| SNR de máscara / espectro mejorado, espectros sintéticos | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estándar (PESQ, STOI, SI-SNR, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma fiable; el repo ocupa 0,05 GB en `bf16/`, lo que indica un modelo muy pequeño, pero el recuento de parámetros no está verificado.
- **GPU recomendadas**: no aplica como objetivo principal; el artefacto está pensado para NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- **Consumer GPU**: el tamaño reducido sugiere que cabría en GPUs de consumo, pero no hay datos oficiales de compatibilidad ni de VRAM requerida.
- **Opciones de despliegue**: TTNN y tt-metal (tenstorrent/tt-metal); carga de pesos con `safetensors`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| FRCRN_SE_16K-Tensix-BF16 (este) | Mejora de voz, pesos BF16 para Tensix | Espectro `[1, 2, 321, 51]`, 16 kHz | Apache-2.0 | Hugging Face, 16 descargas |
| alibabasglab/FRCRN_SE_16K | Mejora de voz original | Misma entrada de espectro, 16 kHz | Apache-2.0 (según el modelo base) | Hugging Face |
| Otros modelos de speech enhancement | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, rendimiento o contexto con alternativas concretas más allá del checkpoint original.

## Limitaciones y advertencias

- Es un artefacto de conversión para hardware Tenstorrent; no funciona como modelo de propósito general ni como LLM.
- La implementación consumidora debe aportar framing, normalización, aplicación de máscara y síntesis; el repo solo contiene pesos.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No hay datos publicados sobre sesgos, alucinación (no aplica en sentido generativo) ni cobertura de idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el archivo NOTICE identifica el repositorio original y los cambios; hay que conservar atribuciones.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El prompt de quickstart de la model card apunta a una URL distinta (`FRCRN_SE_16K-Tenstorrent-Tensix`) de la del repo actual (`FRCRN_SE_16K-Tensix-BF16`); conviene verificar la ruta antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/frcrn_se_16k-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
