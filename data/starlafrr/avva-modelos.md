# starlafrr/avva-modelos

## Resumen

AVVA es un paquete de modelos distribuido a través de Hugging Face por el usuario starlafrr, diseñado para alimentar una aplicación Android de asistente de voz sin conexión. No se trata de un modelo único entrenado desde cero, sino de una colección de componentes heterogéneos que cubren el pipeline completo de un asistente conversacional: detección de actividad de voz (VAD), reconocimiento automático del habla (ASR) en español, un modelo de lenguaje para la generación de respuestas y síntesis de voz (TTS) en español de México. El paquete está pensado para descargarse una sola vez y funcionar completamente offline, con verificación de integridad mediante SHA-256 contra un manifiesto incluido en la app.

El componente de lenguaje es Llama 3.2 1B Instruct de Meta, cuantizado a Q4_K_M en formato GGUF, lo que sitúa el total de parámetros declarados en el Hub en aproximadamente 1.235 millones. El resto de componentes son modelos compactos convertidos a formatos optimizados para dispositivos móviles: sherpa-onnx para ASR (NVIDIA NeMo Fast Conformer CTC y Whisper base, ambos en int8) y Piper para TTS. El repositorio ocupa 1,1 GB en total.

La relevancia de este paquete es fundamentalmente práctica: demuestra un patrón de integración on-device para asistentes de voz en Android con stack open source (llama.cpp, sherpa-onnx, Silero, Piper). No obstante, se trata de un proyecto de investigación de máster (UPMH) con cero descargas y una licencia marcada como "other" con varios componentes cuya licencia figura como "POR CONFIRMAR", lo que limita seriamente su uso en producción sin una auditoría previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-componente: LLM transformer denso (Llama 3.2 1B), ASR CTC/encoder-decoder, VAD y TTS neuronal |
| Parametros totales | 1.235.814.432 (pesos del LLM; el resto de componentes no declara recuento) |
| Parametros activos | No aplica (el LLM es denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) para el LLM; int8 para ASR y TTS |
| Idiomas soportados | Español (es); el LLM base soporta multilingüe pero el paquete está orientado a es |
| Licencia | Other (Llama 3.2 Community License para el LLM; MIT para Silero VAD y Whisper; ASR NeMo y voz Piper "por confirmar") |
| Formato de pesos | GGUF (LLM), ONNX (ASR, VAD, TTS), manifiesto SHA-256 |

## Arquitectura y entrenamiento

El paquete no define un entrenamiento propio: ensambla modelos preexistentes. El LLM es Llama 3.2 1B Instruct, un transformer denso de Meta con decodificación autorregresiva estándar, ajustado por instrucciones y cuantizado a Q4_K_M para reducir huella en disco y memoria. El ASR principal es NVIDIA NeMo Fast Conformer CTC convertido a sherpa-onnx en int8, con Whisper base como alternativa también en sherpa-onnx int8. El VAD es Silero VAD (MIT) y el TTS es una voz Piper es_MX "claude" high en int8 con datos de espeak-ng.

No se documentan en la información disponible datos de entrenamiento propios, número de tokens, composición del dataset ni procesos de RLHF/DPO adicionales más allá de los que ya incorporan los modelos originales de Meta, NVIDIA, OpenAI y Piper. La innovación técnica del paquete es de integración: pipeline offline verificado por hash, formatos optimizados para Android (ONNX int8, GGUF Q4_K_M) y compatibilidad con llama.cpp y sherpa-onnx.

## Capacidades

- Generación de texto conversacional en español mediante Llama 3.2 1B Instruct cuantizado.
- Reconocimiento de voz en español con NeMo Fast Conformer CTC y, como alternativa, Whisper base.
- Detección de actividad de voz para segmentar turnos de habla (Silero VAD).
- Síntesis de voz en español de México con voz Piper es_MX "claude" high.
- Funcionamiento completamente offline tras la descarga inicial.
- Verificación de integridad de cada archivo mediante SHA-256 contra manifiesto.
- Integración on-device en Android con llama.cpp y sherpa-onnx.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el LLM es de 1B parámetros y no se documenta modo thinking.
- Capacidades de visión o audio nativo en el LLM: no disponibles.

## Casos de uso

- Asistente de voz offline en Android: el paquete encadena VAD, ASR y LLM para mantener conversaciones por voz sin conexión, adecuado para entornos sin red o con requisitos de privacidad.
- Dictado por voz en español: el ASR NeMo Fast Conformer CTC en int8 permite transcribir audio a texto en el dispositivo, útil para notas y accesibilidad.
- Lectura de respuestas en voz alta: la voz Piper es_MX permite convertir las respuestas del LLM en audio sintetizado para interacción manos libres.
- Prototipado de asistentes conversacionales: sirve como base reproducible para proyectos de investigación que necesiten un pipeline de voz completo sin depender de APIs en la nube.
- Aplicaciones de campo o movilidad: al funcionar sin conexión, es apto para escenarios con conectividad intermitente (zonas rurales, transporte, inspección técnica).
- Educación y demostraciones: útil para enseñar integración on-device de LLM, ASR y TTS con llama.cpp y sherpa-onnx en Android.
- Verificación de integridad en despliegues: el manifiesto SHA-256 facilita pipelines de distribución que validan los artefactos antes de usarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para el LLM: el GGUF Q4_K_M de Llama 3.2 1B ronda los 0,8-1,0 GB en memoria; el paquete completo ocupa 1,1 GB en disco.
- GPU recomendadas: no se documentan; el diseño es on-device en Android, por lo que el objetivo son CPUs móviles y aceleradores integrados (NNAPI/GPU móvil) más que GPUs de servidor.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 2 GB de VRAM podría ejecutar el LLM, aunque el paquete está pensado para dispositivos móviles.
- Opciones de despliegue: llama.cpp (LLM), sherpa-onnx (ASR, VAD, TTS); Ollama, vLLM o TGI no se documentan para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AVVA (este paquete) | ~1,24 B (LLM) + componentes ASR/TTS/VAD | No disponible | Other (mixta, con componentes "por confirmar") | Asistente de voz offline en Android |
| Llama 3.2 1B Instruct (Meta) | 1,24 B | 128 K (modelo base, no confirmado en el paquete) | Llama 3.2 Community License | LLM de propósito general |
| Whisper base (OpenAI) | ~74 M | 30 s de audio por ventana | MIT | ASR multilingüe |
| Piper es_MX | No disponible | No aplica | Por confirmar | TTS neuronal ligero |

La comparativa directa con un único modelo no es posible porque AVVA es un paquete de componentes; frente al Llama 3.2 1B original, este aporta cuantización Q4_K_M y empaquetado para móvil, mientras que frente a soluciones de asistente en la nube carece de datos de rendimiento publicados.

## Limitaciones y advertencias

- Licencia "other" con varios componentes marcados como "POR CONFIRMAR" (ASR NeMo y voz Piper/espeak-ng): no es apto para uso comercial sin verificar previamente cada licencia original.
- Llama 3.2 exige conservar la licencia y el aviso "Built with Llama" donde se distribuya.
- Repositorio con cero descargas y creado recientemente: sin validación de la comunidad ni evidencia de uso en producción.
- El LLM de 1B parámetros tiene capacidad limitada de razonamiento y mayor riesgo de alucinación en tareas complejas.
- Longitud de contexto no documentada para el paquete.
- Soporte idiomático efectivo limitado al español; no se documentan capacidades multilingües del pipeline completo.
- El rendimiento real en dispositivos Android (latencia, consumo) no está publicado.
- La app depende de un manifiesto SHA-256 incluido en la propia app, lo que introduce un punto de confianza externo al repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/starlafrr/avva-modelos
- Llama 3.2 (Meta): no se proporciona enlace en la información disponible.
- Silero VAD: no se proporciona enlace en la información disponible.
- NVIDIA NeMo Fast Conformer: no se proporciona enlace en la información disponible.
- OpenAI Whisper: no se proporciona enlace en la información disponible.
- Piper TTS: no se proporciona enlace en la información disponible.
- sherpa-onnx: no se proporciona enlace en la información disponible.
- llama.cpp: no se proporciona enlace en la información disponible.
