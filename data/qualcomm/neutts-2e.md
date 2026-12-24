# qualcomm/NeuTTS-2E

## Resumen

NeuTTS-2E es un modelo compacto de texto a voz (TTS) emocional diseñado para ejecutarse en dispositivo, desarrollado por Neuphonic y empaquetado por Qualcomm para sus chipsets. Combina un backbone de modelo de lenguaje causal Qwen3 de 236 millones de parámetros con el códec de audio neuronal NeuCodec a 50 Hz, y genera voz en inglés a 24 kHz con calidad natural para cuatro hablantes fijos y siete emociones.

El modelo no soporta clonación de voz: los cuatro hablantes se distribuyen como códigos de referencia pre-codificados, de modo que nunca se lee audio de referencia ni se invoca el codificador del códec. El backbone se exporta como dos grafos (prefill de 128 tokens y decode de un solo token) enlazados en un único binario de contexto con pesos compartidos, mientras que el ensamblado del prompt, el condicionamiento emocional, el muestreo y la decodificación NeuCodec se ejecutan en CPU dentro de la aplicación.

Su relevancia actual radica en que ofrece síntesis de voz emocional en tiempo real en hardware móvil y de borde (Snapdragon y Dragonwing), con licencia Apache 2.0, sin depender de la nube. La versión publicada en Hugging Face corresponde a artefactos pre-exportados para el runtime QNN de Qualcomm, no a pesos genéricos en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de LM causal Qwen3 + codec de audio neuronal NeuCodec a 50 Hz |
| Parametros totales | 236 millones (backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (configuracion prompt_ar128_cl2048); prefill de 128 tokens |
| Tipos de cuantizacion | Float (artefactos QNN_CONTEXT_BINARY en precision float); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN_CONTEXT_BINARY (runtime QNN de Qualcomm); checkpoint base neuphonic/neutts-2e |

## Arquitectura y entrenamiento

NeuTTS-2E acopla un backbone de modelo de lenguaje causal Qwen3 de 236 millones de parámetros con el códec neuronal NeuCodec, que opera a 50 Hz y produce audio a 24 kHz. El backbone se exporta en dos grafos diferenciados: uno de prefill con ventana de 128 tokens y otro de decode de un solo token, ambos enlazados en un binario de contexto con pesos compartidos. El resto del pipeline (ensamblado del prompt, condicionamiento por emoción, muestreo y decodificación NeuCodec) se ejecuta en CPU en la aplicación anfitriona.

La generación está restringida a cuatro hablantes fijos y siete emociones, codificadas como códigos de referencia pre-codificados; el codificador del códec nunca se invoca y no existe clonación de voz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El checkpoint base es neuphonic/neutts-2e y la implementación de referencia está en el repositorio neuphonic/neutts.

## Capacidades

- Síntesis de voz (text-to-audio) en inglés a 24 kHz con salida natural.
- Condicionamiento emocional con siete emociones seleccionables.
- Cuatro hablantes fijos pre-codificados; sin clonación de voz.
- Ejecución en tiempo real en dispositivo (tag real_time) y soporte para Android.
- Exportación a binarios de contexto QNN para chipsets Snapdragon y Dragonwing.
- Razonamiento y tool calling: no disponible (el modelo está especializado únicamente en TTS).
- Capacidades multilingües: no disponibles (solo inglés).
- Modo thinking, visión o audio de entrada: no disponibles.

## Casos de uso

- Asistentes de voz en movil: integrar NeuTTS-2E en una app Android para leer respuestas de un asistente con entonación emocional, ejecutando el backbone en la NPU del Snapdragon y el decodificador en CPU, sin conexión a la nube.
- Notificaciones y accesibilidad: convertir avisos del sistema, mensajes o texto de pantalla en voz sintetizada para usuarios con discapacidad visual, aprovechando la baja huella de memoria (671 MB en float) y la ejecución en dispositivo.
- Automocion: usar los artefactos para SA8295P dentro del vehículo para avisos de navegación o alertas del cuadro de instrumentos con distintos tonos emocionales (urgente, informativo).
- Sistemas empotrados y IoT: desplegar en plataformas Dragonwing (IQ-8275, QCS8550, IQ-9075) para terminales de atención, kioscos o dispositivos industriales que requieran prompts de voz locales sin latencia de red.
- Prototipado de experiencias conversacionales: emplear las siete emociones y los cuatro hablantes para probar guiones de voz en demos de producto antes de invertir en un modelo TTS a medida.
- Generación de audio offline en PC con Snapdragon X Elite o X Plus: producir narraciones o avisos en aplicaciones de escritorio ARM con ventana de contexto de 2048 tokens para textos de longitud moderada.
- Evaluación comparativa de TTS en borde: usar Qualcomm AI Hub Workbench para compilar, perfilar y medir tiempos de inferencia y memoria pico en distintos chipsets antes de fijar el hardware objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una tabla de rendimiento por chipset (runtime QNN_CONTEXT_BINARY, precisión float, tiempo de inferencia en ms y rango de memoria pico en MB), pero los valores numéricos están truncados en la información proporcionada y no pueden reproducirse con fiabilidad. Para métricas detalladas por dispositivo, consultar NeuTTS-2E en Qualcomm AI Hub.

## Requisitos de hardware

- Huella del modelo: 671 MB en float (checkpoint de 236 millones de parámetros); la memoria pico real depende del chipset y del runtime QNN.
- Plataformas objetivo: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 6, Dragonwing IQ-8275, Dragonwing QCS8550 (proxy), Dragonwing IQ-9075 y SA8295P.
- No requiere GPU de escritorio: la inferencia se ejecuta en la NPU/Hexagon de los chipsets Qualcomm mediante el runtime QNN.
- Compatibilidad con GPU de consumo (A100, H100, RTX 4090): no disponible; los artefactos publicados son específicos de QNN.
- Opciones de despliegue: binarios QNN_CONTEXT_BINARY con QAIRT 2.51, o exportación personalizada mediante la librería Qualcomm AI Hub Models (v0.70.0). vLLM, llama.cpp, Ollama y TGI no están soportados en estos artefactos.
- Latencia y throughput: la model card reporta tiempos de inferencia por chipset en Qualcomm AI Hub, pero los valores concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuTTS-2E (Qualcomm) | 236 M | 2048 tokens | TTS emocional en dispositivo, 4 hablantes, 7 emociones | Apache 2.0 | Artefactos QNN para chipsets Qualcomm |
| NeuTTS-2E (Neuphonic, base) | 236 M | No disponible | Implementación de referencia del modelo | Apache 2.0 | Repositorio neuphonic/neutts |
| Alternativas TTS de codigo abierto comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe documentado.
- Solo cuatro hablantes fijos y siete emociones; no hay clonación de voz ni voces personalizadas.
- Ventana de contexto de 2048 tokens: los textos largos deben dividirse en fragmentos.
- Los artefactos publicados están atados a chipsets Qualcomm concretos y al runtime QNN (QAIRT 2.51); no son portables a GPU estándar sin reexportar.
- El condicionamiento emocional y el muestreo se ejecutan en CPU en la aplicación, por lo que parte del rendimiento depende de la implementación anfitriona.
- Riesgo de alucinación y sesgos: no disponible en la model card; al ser un modelo TTS, los errores se manifiestan como prosodia o pronunciación incorrectas más que como contenido inventado.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse el cumplimiento de los términos de Qualcomm AI Hub y del SDK QNN para la distribución de los binarios.
- Verificar en producción la calidad del audio por chipset, ya que la cuantización o el runtime pueden afectar al resultado final.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/NeuTTS-2E
- Modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/neutts_2e
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (NeuTTS-2E, v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/neutts_2e
- Implementación de referencia de Neuphonic: https://github.com/neuphonic/neutts
- Paper asociado (arXiv:2509.09550): https://arxiv.org/abs/2509.09550
- Artefactos pre-exportados: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/neutts_2e/
