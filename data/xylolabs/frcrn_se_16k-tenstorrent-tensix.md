# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K, originalmente publicado por alibabasglab, adaptada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila de software ttnn. No se trata de un modelo de lenguaje, sino de un modelo de audio-audio especializado en supresión de ruido y mejora de habla sobre señales muestreadas a 16 kHz.

El modelo base FRCRN (Frequency Recurrent Convolutional Recurrent Network) es una arquitectura de red convolucional recurrente que opera en el dominio de la frecuencia, diseñada para estimar una máscara compleja que se aplica al espectro de la señal ruidosa. Esta conversión no modifica la arquitectura ni reentrena los pesos: únicamente los pliega y los almacena en precisión bfloat16 para que puedan ser consumidos por el hardware de Tenstorrent. El tamaño del repositorio es de aproximadamente 0,05 GB en pesos BF16.

La relevancia de esta ficha es acotada pero concreta: permite desplegar un modelo de mejora de voz en NPUs de Tenstorrent sin depender de CUDA ni de GPUs de consumo, lo que resulta útil en escenarios de procesamiento de audio en el borde o en infraestructuras con aceleradores Tensix. El modelo se distribuye bajo licencia Apache-2.0 y cuenta con 194 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency Recurrent Convolutional Recurrent Network), dominio frecuencial |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa ventanas de espectro de 321 x 51 bins) |
| Tipos de cuantizacion | BF16 (bfloat16) |
| Idiomas soportados | no disponible (procesamiento de senal, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), carpeta `bf16/` |

## Arquitectura y entrenamiento

La arquitectura FRCRN combina capas convolucionales con módulos recurrentes que operan a lo largo del eje de frecuencias, lo que permite modelar dependencias espectrales y temporales de forma conjunta. La entrada es un espectro complejo normalizado con forma `[1, 2, 321, 51]`, correspondiente a audio de 16 kHz, una FFT de 640 puntos y un salto (hop) de 320 muestras. La salida es una máscara compleja calculada como `tanh(u1) + tanh(u2)` en el mismo formato de parte real e imaginaria, que la implementación consumidora aplica sobre el espectro para sintetizar la señal mejorada.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO; se trata de un modelo de mejora de voz, no de un modelo generativo de lenguaje. La innovación de esta release concreta es la conversión a BF16 y el plegado de pesos para Tensix, junto con el script `convert_frcrn.py` publicado por Xylolabs. La model card indica que la implementación consumidora debe aportar el enmarcado, la normalización, la aplicación de la máscara y la síntesis, es decir, el modelo solo aporta los pesos.

## Capacidades

- Supresión de ruido y mejora de habla sobre audio de 16 kHz en el dominio espectral.
- Estimación de máscara compleja (parte real e imaginaria) para reconstrucción de señal.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn.
- Almacenamiento de pesos en BF16 para reducir huella de memoria.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de comprensión semántica del habla.
- No incluye modo thinking, visión ni audio generativo.

## Casos de uso

- Preprocesado de voz para pipelines de ASR: el modelo limpia la señal antes de pasarla a un reconocedor, mejorando la relación señal-ruido en entornos con ruido de fondo estacionario.
- Videoconferencia y VoIP en el borde: al ejecutarse en NPUs Tensix de bajo consumo, puede integrarse en dispositivos o servidores de borde para suprimir ruido en tiempo real con ventanas de 640 puntos y hop de 320.
- Limpieza de grabaciones de campo: útil en investigación acústica o periodismo para recuperar habla grabada en condiciones adversas antes del análisis manual.
- Transcripción de reuniones: como etapa previa a la diarización y transcripción, reduce la carga de los modelos posteriores al eliminar ruido de fondo.
- Atención al cliente con grabaciones telefónicas: mejora la inteligibilidad de llamadas de baja calidad antes de su almacenamiento o análisis.
- Despliegue en infraestructura sin CUDA: permite ejecutar mejora de voz en servidores con aceleradores Tenstorrent, evitando dependencias de GPUs NVIDIA.

## Benchmarks y rendimiento

La model card proporciona comparaciones numéricas de la máscara y el espectro mejorado frente al modelo original en CPU:

| Metrica | Resultado |
|---|---|
| SNR de mascara/espectro mejorado, espectros normalizados reservados | 27,87 / 39,12 dB |
| SNR de mascara/espectro mejorado, espectros sinteticos | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en NPUs Tensix, no en GPU con VRAM convencional.
- Huella de pesos: aproximadamente 0,05 GB en BF16.
- GPU recomendadas: no aplica; el destino es Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: no está pensada; la release está orientada a Tensix.
- Opciones de despliegue: pila ttnn de Tenstorrent; descarga mediante `hf download` con el patrón `bf16/*`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tenstorrent-Tensix | Mejora de voz FRCRN, BF16 | no disponible | ventana 321 x 51 | Apache-2.0 | Hugging Face |
| alibabasglab/FRCRN_SE_16K | Mejora de voz FRCRN original | no disponible | ventana 321 x 51 | Apache-2.0 (segun card original) | Hugging Face |
| Otras conversiones Tensix de Xylolabs | Segun modelo base | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes más allá de las cifras de SNR frente al modelo original en CPU incluidas en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones.
- Solo procesa audio a 16 kHz con FFT de 640 puntos y hop de 320; otras configuraciones requieren adaptación.
- La implementación consumidora debe aportar enmarcado, normalización, aplicación de máscara y síntesis; el repositorio solo contiene pesos.
- No se han publicado datos sobre sesgos, robustez frente a tipos concretos de ruido ni comportamiento en idiomas específicos.
- Riesgo de artefactos o distorsión en señales muy degradadas o con ruido no estacionario; no hay métricas publicadas al respecto.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` con la identificación del repositorio original, revisión y cambios.
- El modelo base es de alibabasglab; cualquier cita debe referirse a ese repositorio original.
- La fecha de creación indicada (2026-11-12) y la actualización (2026-12-04) figuran en los metadatos; verificar su coherencia antes de citarlas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Script de conversión: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/bf16/convert_frcrn.py
- Licencia: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/LICENSE
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio de utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
