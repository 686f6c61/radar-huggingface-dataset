# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz y supresión de ruido FRCRN_SE_16K, originalmente publicado por el equipo de Alibaba (alibabasglab), adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila de software TTNN. No se trata de un modelo nuevo ni de un reentrenamiento: es un artefacto de despliegue que empaqueta los pesos del checkpoint original en bfloat16 con el objetivo de que una implementación consumidora pueda ejecutarlos sobre NPUs de Tenstorrent.

El modelo resuelve una tarea clásica de procesamiento de audio: dado un espectro complejo normalizado de una señal de voz a 16 kHz, estima una máscara compleja que, aplicada al espectro de entrada, atenúa el ruido de fondo y realza la voz. Con 23,76 millones de parámetros, es un modelo compacto orientado a inferencia de baja latencia y no a generación de texto ni a razonamiento.

Su relevancia actual es acotada pero específica: sirve como pieza de referencia para quien quiera desplegar supresión de ruido en hardware Tenstorrent sin partir del checkpoint en PyTorch, y como ejemplo de conversión de pesos a BF16 con verificación numérica frente al modelo original en CPU. La licencia Apache-2.0 facilita su uso comercial, aunque la responsabilidad de implementar el framing, la normalización, la aplicación de la máscara y la síntesis recae en el código consumidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (red convolucional recurrente con atención de frecuencia, segun el modelo base); pesos plegados para Tensix |
| Parametros totales | 23.760.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada es un espectro complejo normalizado de forma [1, 2, 321, 51] para audio a 16 kHz (FFT de 640 puntos, hop de 320 muestras) |
| Tipos de cuantizacion | BF16 (unica carpeta publicada: `bf16/`) |
| Idiomas soportados | no disponible (procesamiento de senal de voz, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), empaquetado para Tenstorrent Tensix / TTNN |

## Arquitectura y entrenamiento

El checkpoint base FRCRN_SE_16K corresponde a una red de mejora de voz basada en FRCRN, una familia que combina capas convolucionales con componentes recurrentes y mecanismos de atención sobre el eje de frecuencias. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens o muestras de audio, ni si se aplicaron etapas de ajuste fino supervisado o preferencias; esos datos corresponden al modelo original y no se reproducen aquí.

La contribución de esta release es puramente de despliegue: los pesos se pliegan y almacenan en bfloat16 para NPUs Tensix (Wormhole, Blackhole) mediante TTNN. La entrada es un espectro complejo normalizado con forma `[1, 2, 321, 51]`, y la salida es una máscara compleja calculada como `tanh(u1) + tanh(u2)` en el mismo formato real/imaginario. El modelo no incluye el pipeline completo de audio: la implementación consumidora debe aportar el framing, la normalización, la aplicación de la máscara y la síntesis. El script de conversión `convert_frcrn.py` está incluido y publicado bajo Apache-2.0 por Xylolabs.

## Capacidades

- Supresión de ruido y mejora de voz sobre señales de audio a 16 kHz.
- Estimación de máscara compleja a partir de espectros normalizados (FFT de 640 puntos, hop de 320 muestras).
- Inferencia en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Ejecución en BF16 con verificación numérica frente al modelo original en CPU.
- Lectura directa de tensores individuales con `safetensors`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un modelo de audio-to-audio especializado.

## Casos de uso

- Preprocesado de voz para asistentes y transcripción: aplicar el modelo como etapa previa a un sistema ASR para reducir ruido de fondo y mejorar la inteligibilidad antes de la decodificación.
- Llamadas y videoconferencia: integrar la supresión de ruido en el pipeline de captura para limpiar la señal del micrófono en tiempo real, aprovechando el tamaño compacto (23,76 M de parámetros) y la orientación a baja latencia.
- Despliegue en edge con aceleradores Tenstorrent: ejecutar la inferencia sobre NPUs Wormhole o Blackhole en entornos donde no se dispone de GPU convencional, usando los pesos BF16 ya plegados para TTNN.
- Investigación en procesamiento de audio: usar el checkpoint como referencia para comparar implementaciones de máscaras complejas y validar conversiones de pesos contra el original en CPU.
- Limpieza de datasets de audio: procesar por lotes grabaciones ruidosas para entrenar o evaluar otros modelos de voz con datos de mayor calidad.
- Telefonía y VoIP: reducir ruido en flujos de audio de 16 kHz antes de la codificación o el enrutamiento, dado que la frecuencia de muestreo del modelo coincide con la de estos sistemas.
- Pruebas de portabilidad de hardware: servir como caso de estudio para validar la pila TTNN y el flujo de conversión de pesos en proyectos que migran cargas de audio a Tenstorrent.

## Benchmarks y rendimiento

La model card reporta una comparación numérica de la máscara y el espectro mejorado (SNR) frente al modelo original ejecutado en CPU:

| Metrica | Valor |
|---|---|
| SNR de mascara / espectro mejorado, espectros normalizados reservados (held-out) | 27,87 / 39,12 dB |
| SNR de mascara / espectro mejorado, espectros sinteticos | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de mejora de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el artefacto está pensado para NPUs Tenstorrent Tensix (Wormhole, Blackhole). El tamaño de los pesos BF16 es de aproximadamente 0,05 GB.
- GPU recomendadas: no disponible; el destino declarado es hardware Tenstorrent, no GPU.
- Cabe en GPU consumer: no se documenta soporte para GPU en esta release; el formato está plegado para TTNN.
- Opciones de despliegue: pila TTNN sobre Tenstorrent; descarga mediante `hf download` y lectura de tensores con `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / formato de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix-BF16 (este) | 23,76 M | Supresion de ruido / mejora de voz | Espectro complejo [1, 2, 321, 51], 16 kHz | Apache-2.0 | Hugging Face, pesos BF16 para Tensix |
| alibabasglab/FRCRN_SE_16K (base) | 23,76 M | Supresion de ruido / mejora de voz | Espectro complejo, 16 kHz | Apache-2.0 (segun la model card) | Hugging Face, checkpoint original |
| Otros modelos de mejora de voz | no disponible | Supresion de ruido | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de alternativas comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier expectativa en ese sentido es un error de categoría.
- El artefacto contiene solo pesos: la implementación consumidora debe aportar framing, normalización, aplicación de la máscara y síntesis. Sin ese código, los pesos no producen audio por sí solos.
- La entrada está fijada a espectros normalizados de 16 kHz con FFT de 640 puntos y hop de 320 muestras; otras configuraciones de audio requieren adaptación externa.
- Solo se publica BF16; no hay variantes cuantizadas a menor precisión en esta release.
- El rendimiento se ha verificado numéricamente frente al original en CPU, pero no se documentan métricas perceptuales (PESQ, STOI) ni evaluaciones en dominios de ruido reales.
- Riesgo de artefactos o sobre-suprisión en señales con ruido no estacionario o con voz solapada; no se detallan sesgos ni limitaciones por tipo de ruido.
- La licencia Apache-2.0 permite uso comercial, pero el aviso `NOTICE` identifica el repositorio original, la revisión y los cambios; conviene conservarlo al redistribuir.
- La fecha de creación del repositorio (2026-11-12) y la actualización (2026-12-07) figuran en los metadatos; verificar la vigencia de los enlaces antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Script de conversión: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/bf16/convert_frcrn.py
- Licencia: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/LICENSE
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
