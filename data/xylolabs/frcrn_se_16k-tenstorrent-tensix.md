# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix es una conversión de pesos del modelo original alibabasglab/FRCRN_SE_16K, publicada por Xylolabs, destinada a ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila TTNN. El modelo original es un sistema de mejora de voz (speech enhancement) y supresión de ruido para audio de 16 kHz basado en la arquitectura FRCRN (Frequency Recurrent Convolutional Recurrent Network), que opera sobre espectrogramas complejos.

Esta versión no reentrena ni modifica la semántica del modelo: los pesos se han plegado y almacenado en bfloat16, con una implementación de consumo que aporta el enmarcado, la normalización, la aplicación de la máscara y la síntesis. El repositorio ocupa 0,05 GB en la carpeta `bf16/`, lo que refleja el tamaño reducido típico de un modelo de mejora de audio, muy alejado de los LLM.

Su relevancia es acotada pero específica: permite ejecutar un modelo de supresión de ruido en hardware Tenstorrent, un nicho emergente de NPU de código abierto, con una licencia permisiva (Apache-2.0) y una interfaz de entrada bien definida (espectro complejo normalizado de forma `[1, 2, 321, 51]` para audio a 16 kHz, FFT de 640 puntos y salto de 320 muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency Recurrent Convolutional Recurrent Network) para mejora de voz |
| Parametros totales | no disponible (el repo pesa 0,05 GB en bf16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto). Entrada: espectro complejo `[1, 2, 321, 51]` |
| Tipos de cuantizacion | bfloat16 (pesos plegados para Tensix) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bf16/`) |

## Arquitectura y entrenamiento

FRCRN combina bloques convolucionales con módulos recurrentes que modelan la evolución temporal a lo largo de las bandas de frecuencia, operando directamente sobre el espectrograma complejo. La entrada esperada es un espectro complejo normalizado con forma `[1, 2, 321, 51]` (canal real/imaginario, 321 bins de frecuencia y 51 tramas) para audio a 16 kHz, con FFT de 640 puntos y salto de 320 muestras. La salida es una máscara compleja calculada como `tanh(u1) + tanh(u2)` en el mismo formato real/imaginario.

Esta versión de Xylolabs no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO). El proceso de conversión se limita a plegar los pesos y almacenarlos en bf16 para su ejecución en NPU Tensix; la implementación consumidora se encarga del enmarcado, la normalización, la aplicación de la máscara y la síntesis de la señal. El script de conversión (`convert_frcrn.py`) es de Xylolabs bajo Apache-2.0.

## Capacidades

- Mejora de voz y supresión de ruido sobre audio de 16 kHz mediante máscara compleja sobre espectrograma.
- Procesamiento de audio a audio (pipeline `audio-to-audio`).
- Inferencia en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Carga de tensores individuales con `safetensors` (por ejemplo, `u1.enc.0.weight`).
- No es un modelo de lenguaje: no tiene generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agentes.
- No dispone de modo thinking ni de capacidades multilingües en el sentido de LLM.

## Casos de uso

- Limpieza de audio de reuniones y llamadas: el modelo recibe el espectro complejo normalizado de una señal de 16 kHz y devuelve una máscara compleja que, aplicada sobre el espectro, reduce el ruido de fondo antes de la síntesis.
- Preprocesado para ASR: situado antes de un sistema de reconocimiento de voz, mejora la relación señal-ruido de la entrada y reduce las tasas de error en entornos ruidosos.
- Telefonía y VoIP: supresión de ruido en tiempo real en flujos de 16 kHz, aprovechando el tamaño reducido del modelo (0,05 GB en bf16) para despliegue en el borde.
- Despliegue en hardware Tenstorrent: caso de uso principal de esta conversión, orientado a equipos con NPU Wormhole o Blackhole que necesiten ejecutar mejora de voz sin GPU.
- Investigación en procesamiento de señal: banco de pruebas para comparar la máscara del modelo original en CPU frente a la ejecución en Tensix, con métricas de SNR publicadas.
- Aplicaciones de accesibilidad y grabación: limpieza de grabaciones de voz para transcripción posterior o para consumo humano en entornos con ruido estacionario.

## Benchmarks y rendimiento

La model card proporciona una comparación numérica de la máscara y del espectro mejorado en términos de SNR frente al modelo original en CPU:

| Metrica | Resultado |
|---|---|
| Espectros normalizados held-out (máscara / espectro mejorado) | 27,87 / 39,12 dB |
| Espectros sintéticos (máscara / espectro mejorado) | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estándar (por ejemplo, PESQ, STOI o DNS Challenge) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU; el repo pesa 0,05 GB en bf16, por lo que el modelo cabe holgadamente en cualquier acelerador.
- GPU recomendadas: no disponibles; el destino es NPU Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU consumer: sí, por tamaño, aunque esta conversión está pensada para Tensix y no se documenta su ejecución en GPU.
- Opciones de despliegue: pila TTNN y `tenstorrent/tt-metal`; carga de pesos con `safetensors`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix (este) | no disponible (0,05 GB en bf16) | no aplica (audio 16 kHz) | SNR 27,87/39,12 dB held-out; 17,46/17,66 dB sintético | Apache-2.0 | Hugging Face, 16 descargas |
| alibabasglab/FRCRN_SE_16K | no disponible | no aplica (audio 16 kHz) | Modelo de referencia en CPU | Apache-2.0 (según la card original) | Hugging Face |
| Otros modelos de mejora de voz (p. ej. Demucs, DeepFilterNet) | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparación se limita al modelo base, ya que no se han proporcionado datos de alternativas concretas en la información disponible.

## Limitaciones y advertencias

- Modelo de audio, no de lenguaje: no sirve para tareas de texto, razonamiento ni generación.
- La implementación consumidora debe aportar el enmarcado, la normalización, la aplicación de la máscara y la síntesis; el repo solo contiene pesos.
- La entrada debe respetar exactamente el formato `[1, 2, 321, 51]` para 16 kHz, FFT de 640 puntos y salto de 320 muestras; entradas fuera de ese formato no son válidas.
- Solo se distribuye en bfloat16; no hay versiones cuantizadas a menor precisión en la información disponible.
- El rendimiento en Tensix no está cuantificado con benchmarks estándar de calidad de audio (PESQ, STOI, DNS).
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Wormhole y Blackhole son marcas de Tenstorrent Inc.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` para conocer los cambios respecto al checkpoint original.
- Sesgos y riesgo de alucinación: no aplican en el sentido de LLM; el riesgo se traslada a artefactos de audio o supresión excesiva de voz en condiciones no vistas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/frcrn_se_16k-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
