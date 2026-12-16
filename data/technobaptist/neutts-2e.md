# TechnoBaptist/NeuTTS-2E

## Resumen

NeuTTS-2E es un modelo compacto de síntesis de voz (text-to-speech) con condicionamiento emocional, desarrollado originalmente por Neuphonic y distribuido en este repositorio por TechnoBaptist como artefactos pre-exportados y optimizados para dispositivos Qualcomm. Combina un backbone de lenguaje causal Qwen3 de 236 millones de parámetros con el códec neuronal de audio NeuCodec a 50 Hz, y genera voz en inglés a 24 kHz para cuatro hablantes fijos y siete emociones predefinidas.

El modelo está diseñado para inferencia en dispositivo (on-device) en móviles, portátiles y plataformas embebidas con Snapdragon, mediante el runtime QNN_CONTEXT_BINARY de Qualcomm AI Hub. No soporta clonación de voz: los cuatro hablantes se distribuyen como códigos de referencia pre-codificados, de modo que el codificador del códec nunca se invoca en inferencia.

Su relevancia actual radica en que demuestra que un TTS emocional de calidad razonable puede ejecutarse en hardware de consumo sin GPU dedicada, con un peso en precisión float de 671 MB y un grafo exportado que separa prefill de 128 tokens y decodificación de un token en un único binario con pesos compartidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone causal LM Qwen3 (236M) + códec neuronal NeuCodec a 50 Hz |
| Parametros totales | 236M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 tokens de prefill y decodificación token a token (no se especifica ventana máxima) |
| Tipos de cuantizacion | Float (QNN_CONTEXT_BINARY en precisión float); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN_CONTEXT_BINARY (runtime Qualcomm); checkpoint original en PyTorch (neuphonic/neutts-2e) |

## Arquitectura y entrenamiento

NeuTTS-2E acopla un modelo de lenguaje causal Qwen3 de 236M de parámetros con el códec de audio neuronal NeuCodec, que opera a una tasa de 50 Hz y reconstruye audio a 24 kHz. El backbone se exporta como dos grafos separados: uno de prefill de 128 tokens y otro de decodificación de un solo token, enlazados en un único binario de contexto con pesos compartidos. La construcción del prompt, el condicionamiento por emoción, el muestreo y la decodificación con NeuCodec se ejecutan en CPU dentro de la aplicación anfitriona.

El modelo no realiza clonación de voz: los cuatro hablantes están pre-codificados como códigos de referencia fijos, por lo que no se lee audio de referencia ni se llama al codificador del códec. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-audio) en inglés a 24 kHz con salida natural.
- Condicionamiento emocional con siete emociones predefinidas.
- Cuatro hablantes fijos incluidos como códigos de referencia pre-codificados.
- Ejecución en dispositivo (on-device) en hardware Qualcomm Snapdragon y Dragonwing.
- Inferencia en tiempo real mediante grafo exportado a QNN_CONTEXT_BINARY.
- No soporta clonación de voz ni selección de hablantes arbitrarios.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Asistentes de voz en aplicaciones Android: el modelo puede generar respuestas habladas en inglés con entonación emocional directamente en el dispositivo, sin enviar texto a la nube, aprovechando el binario QNN para Snapdragon 8 Elite y 8 Gen 1.
- Lectura de notificaciones y mensajes en movilidad: al ser un TTS compacto de 236M y 671 MB en float, cabe en el almacenamiento y la memoria de un teléfono de gama alta y permite locución en tiempo real de texto corto.
- Automoción y sistemas embebidos: los binarios para Snapdragon SA8295P y Dragonwing IQ-8275 habilitan avisos de navegación o alertas del vehículo con matiz emocional (urgente, neutro, amable) sin conexión.
- Interfaces de voz para dispositivos IoT y portátiles con Snapdragon X Elite o X Plus: permite diálogos locales en aplicaciones de accesibilidad, lectura de correo o control por voz.
- Prototipado de experiencias conversacionales con emoción: los siete estados emocionales permiten evaluar respuestas afectivas en asistentes educativos o de acompañamiento antes de integrar un TTS mayor.
- Evaluación y benchmarking en Qualcomm AI Hub: el repositorio incluye binarios por chipset y la librería ai-hub-models permite perfilar latencia y memoria en hardware real para decidir el despliegue.
- Integración en pipelines de exportación personalizada: mediante la librería ai-hub-models se pueden recompilar pesos ajustados o formas de entrada propias para un chipset concreto.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento por chipset, pero el contenido proporcionado está truncado y solo muestra la cabecera y la primera fila incompleta (NeuTTS-2E, QNN_CONTEXT_BINARY, float, Snapdragon 8 Elite Gen 5 For Galaxy Mobile), sin valores de tiempo de inferencia ni memoria pico. No se han publicado resultados de benchmarks de calidad (MOS, WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint en float: 671 MB, según la model card.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el modelo está pensado para ejecutarse en memoria unificada de SoC Qualcomm, no en GPU dedicada.
- GPU recomendadas: no aplica; el despliegue objetivo son SoC Qualcomm con NPU/Hexagon (Snapdragon 8 Elite Gen 5, 8 Elite, 8 Gen 1, X Elite, X Plus 8-Core, Dragonwing IQ-8275, QCS8550, IQ-9075, SA8295P, 8 Elite Gen 6 y Extreme Gen 6).
- Cabe en GPU de consumo: no está documentado; los artefactos publicados son binarios QNN para dispositivos Qualcomm, no pesos para CUDA.
- Opciones de despliegue: runtime QNN_CONTEXT_BINARY con QAIRT 2.51; exportación personalizada con la librería Qualcomm AI Hub Models (v0.69.0). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada (la tabla de rendimiento está truncada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuTTS-2E | 236M | Prefill 128 tokens | TTS emocional on-device (Qualcomm) | Apache 2.0 | Binarios QNN por chipset en este repo |
| NeuTTS-2E original (neuphonic/neutts-2e) | 236M | No disponible | TTS emocional en PyTorch | Apache 2.0 | Checkpoint en Hugging Face |
| Alternativas TTS on-device | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (TTS compacto on-device). La comparación más directa es con el checkpoint original de Neuphonic, del que este repositorio es una exportación optimizada.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte multilingüe.
- Solo cuatro hablantes fijos y siete emociones; no hay clonación de voz ni control fino de prosodia más allá de esas opciones.
- El contexto del backbone está acotado a 128 tokens de prefill; textos largos requieren troceado por parte de la aplicación.
- Los artefactos publicados son específicos de Qualcomm (QNN_CONTEXT_BINARY con QAIRT 2.51); no son directamente utilizables en GPU NVIDIA/AMD ni en CPU genérica sin reexportar.
- Riesgo de alucinación o pronunciación incorrecta en texto fuera de dominio (nombres propios, siglas, idiomas distintos del inglés) no cuantificado en la información disponible.
- Sesgos de voz y emoción: al estar limitado a cuatro hablantes y siete emociones, la diversidad de acentos y estilos es reducida.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los binarios QNN y del runtime de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TechnoBaptist/NeuTTS-2E
- Implementación original de NeuTTS-2E: https://github.com/neuphonic/neutts
- Librería Qualcomm AI Hub Models (NeuTTS-2E): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/neutts_2e
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/neutts_2e
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Checkpoint original: neuphonic/neutts-2e (referenciado en la model card)
- Paper referenciado en los tags: arXiv:2509.09550
