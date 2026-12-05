# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K, originalmente publicado por alibabasglab, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo de lenguaje, sino de una red convolucional recurrente (FRCRN, *Frequency-Recurrent Convolutional Recurrent Network*) orientada a la supresión de ruido y la mejora de audio a 16 kHz, empaquetada en formato bf16 para su despliegue en NPUs.

El modelo opera sobre espectrogramas complejos normalizados: recibe una entrada de forma `[1, 2, 321, 51]` (partes real e imaginaria para audio de 16 kHz con FFT de 640 puntos y salto de 320 muestras) y devuelve una máscara compleja calculada como `tanh(u1) + tanh(u2)` en el mismo formato. Con 23,76 millones de parámetros, es un modelo compacto pensado para procesamiento de audio en tiempo real o casi real.

Su relevancia actual radica en que demuestra el flujo de conversión de modelos de audio hacia el ecosistema Tenstorrent (TTNN), una alternativa de hardware abierta a las GPUs convencionales. La model card reporta métricas de fidelidad numérica frente al modelo original en CPU, lo que permite evaluar la degradación introducida por la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency-Recurrent Convolutional Recurrent Network), red convolucional recurrente para enmascaramiento espectral |
| Parametros totales | 23.760.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de espectrograma de 321x51 bins) |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponible (procesamiento de audio independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FRCRN es una arquitectura de enmascaramiento espectral que combina capas convolucionales con módulos recurrentes que operan a lo largo del eje de frecuencias, lo que permite modelar dependencias entre bandas espectrales. La red procesa el espectro complejo normalizado de una señal de 16 kHz y produce una máscara compleja que, aplicada al espectro de entrada, atenúa el ruido y preserva la voz. La implementación consumidora debe encargarse del enmarcado, la normalización, la aplicación de la máscara y la síntesis (IFFT y solapamiento).

Esta versión concreta no incluye entrenamiento nuevo: es una conversión de los pesos originales de alibabasglab/FRCRN_SE_16K, plegados y almacenados en bf16 para las NPUs Tensix. El script de conversión (`bf16/convert_frcrn.py`) es de Xylolabs bajo Apache-2.0. La model card no detalla el dataset de entrenamiento original, el número de tokens ni si hubo ajuste fino con RLHF u otras técnicas, por lo que esos datos deben consultarse en el repositorio del modelo base.

La innovación técnica destacable es la propia conversión a TTNN para Tenstorrent, junto con la validación numérica reportada: SNR de máscara y de espectro mejorado frente al modelo original en CPU de 27,87/39,12 dB sobre espectros normalizados reservados y de 17,46/17,66 dB sobre espectros sintéticos.

## Capacidades

- Supresión de ruido y mejora de voz en audio de 16 kHz mediante enmascaramiento espectral complejo.
- Procesamiento de espectrogramas complejos normalizados con FFT de 640 puntos y salto de 320 muestras.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Compatibilidad con lectura de tensores vía safetensors en CPU para inspección o portabilidad.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta visión, audio generativo ni otras modalidades más allá del audio-a-audio.
- Capacidades multilingües: no aplica (el procesamiento espectral es independiente del idioma).

## Casos de uso

- Preprocesado de voz para asistentes de voz: el modelo limpia la señal captada por micrófono antes de pasarla a un sistema ASR, mejorando la tasa de reconocimiento en entornos ruidosos gracias a su enmascaramiento espectral por bandas.
- Cancelación de ruido en llamadas VoIP y videoconferencia: al operar sobre ventanas de 320 muestras (20 ms a 16 kHz), puede integrarse en pipelines de tiempo real con latencia baja.
- Limpieza de grabaciones de campo o entrevistas: se aplica sobre el espectro completo de un fichero de audio para reducir ruido de fondo estacionario antes de su transcripción o publicación.
- Despliegue en hardware Tenstorrent: adecuado para escenarios de borde o centros de datos que ya utilizan NPUs Wormhole o Blackhole y quieren evitar GPUs convencionales para tareas de audio.
- Preprocesado en pipelines de datasets de voz: mejora de corpus de audio antes de entrenar modelos ASR o TTS, reduciendo la variabilidad por ruido ambiental.
- Investigación en procesamiento de audio: sirve como referencia reproducible para comparar implementaciones de FRCRN y evaluar el impacto de la conversión bf16 frente a la versión original en CPU.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad numérica de la conversión (SNR de máscara y de espectro mejorado) frente al modelo original en CPU, no benchmarks estándar de mejora de voz:

| Conjunto de evaluacion | SNR mascara / espectro mejorado (dB) |
|---|---|
| Espectros normalizados reservados | 27,87 / 39,12 |
| Espectros sinteticos | 17,46 / 17,66 |

No se han publicado resultados de benchmarks estándar (PESQ, STOI, SI-SNR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,05 GB en BF16 (tamaño del repositorio de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte bf16; para el modelo original en CPU también es viable. Para la versión Tensix se requiere NPU Tenstorrent Wormhole o Blackhole.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (RTX 3060 o superior) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: TTNN sobre Tenstorrent Tensix; safetensors para carga en PyTorch/CPU; el modelo base puede ejecutarse con implementaciones estándar de PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix-BF16 | 23,76 M | FRCRN, bf16 para Tensix | Espectro 321x51, 16 kHz | Apache-2.0 | Hugging Face |
| alibabasglab/FRCRN_SE_16K (base) | 23,76 M | FRCRN original | Espectro 321x51, 16 kHz | Apache-2.0 | Hugging Face |
| Demucs / Denoiser (Facebook) | variable (decenas de M) | Red convolucional/U-Net para separación y denoising | Formas de onda | MIT / CC-BY | Repositorios oficiales |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado en audio: no sirve para tareas de texto, código, visión ni razonamiento general.
- La conversión a bf16 introduce una degradación numérica medible frente al original en CPU; las métricas SNR reportadas cuantifican esa diferencia, pero no sustituyen a una evaluación perceptual (PESQ/STOI).
- El consumidor debe implementar el enmarcado, la normalización, la aplicación de la máscara y la síntesis; el repositorio solo contiene pesos.
- Requiere hardware Tenstorrent para aprovechar la conversión; en otras plataformas debe usarse el modelo base.
- No se documentan sesgos específicos, pero al ser un modelo de mejora de voz puede atenuar o distorsionar señales no vocales o voces atípicas.
- Riesgo de artefactos musicales (*musical noise*) inherente al enmascaramiento espectral en condiciones de ruido no estacionario.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el `NOTICE` con la atribución al repositorio original y a los cambios realizados.
- No se especifican idiomas soportados; el procesamiento es independiente del idioma, pero no se han validado métricas por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio de código de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de conversión: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/bf16/convert_frcrn.py
