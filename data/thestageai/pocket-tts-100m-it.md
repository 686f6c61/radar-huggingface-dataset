# TheStageAI/pocket-tts-100m-it

## Resumen

pocket-tts-100m-it es un motor de síntesis de voz (text-to-speech) derivado de kyutai/pocket-tts, el modelo TTS de Kyutai, empaquetado por TheStageAI para su uso con el SDK de Apple de TheStage. No se trata de un modelo entrenado desde cero por TheStageAI, sino de una conversión del submodelo italiano de 100 millones de parámetros de pocket-tts a formatos Core ML y ANE (Apple Neural Engine), con el objetivo de ejecutar síntesis de voz en dispositivos Apple con aceleración por hardware.

El modelo resuelve el problema de desplegar TTS de calidad en el ecosistema Apple (macOS, iOS) sin depender de infraestructura de servidor: al estar compilado para Core ML y el Neural Engine, permite inferencia local de baja latencia en hardware consumer de Apple. El bundle está etiquetado con el idioma italiano (`it`) y se distribuye bajo licencia CC-BY-4.0, heredada del modelo original de Kyutai.

Es relevante para desarrolladores que construyen aplicaciones de voz en plataformas Apple y necesitan un motor TTS ligero (100M de parámetros, repo de 0,7 GB) con licencia permisiva para uso comercial con atribución. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card solo identifica el origen y el formato de empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: kyutai/pocket-tts, submodelo italiano; empaquetado Core ML / ANE) |
| Parametros totales | 100M (según nombre del modelo y model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato compilado Core ML; no se detallan precisiones) |
| Idiomas soportados | italiano (it) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML / ANE engines (bundle para TheStage Apple SDK); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se sabe que es una conversión del submodelo italiano de kyutai/pocket-tts, un modelo TTS de Kyutai, y que TheStageAI lo ha compilado como motores Core ML y ANE para el SDK de Apple de TheStage, con `model_type: pocket-tts` y bundle de idioma `it`. El tamaño declarado es de 100 millones de parámetros y el repositorio ocupa 0,7 GB.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se detalla el proceso de conversión a Core ML ni si hubo cuantización o poda durante el empaquetado.

## Capacidades

- Síntesis de voz (text-to-speech) en italiano a partir de texto de entrada.
- Ejecución local en hardware Apple mediante Core ML y el Neural Engine (ANE).
- Integración con el SDK de Apple de TheStage bajo el tipo de modelo `pocket-tts`.
- Modelo ligero (100M de parámetros) orientado a despliegue en dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada al italiano en este bundle.

## Casos de uso

- Lectura por voz en aplicaciones iOS y macOS: el motor Core ML/ANE permite sintetizar texto en italiano en el propio dispositivo, sin enviar datos a un servidor y con baja latencia en hardware Apple.
- Accesibilidad: integración de lectura de pantalla y narración de contenido para usuarios con discapacidad visual en apps italianas, aprovechando la ejecución local del Neural Engine.
- Asistentes de voz embebidos: un asistente conversacional en una app Apple puede generar respuestas habladas en italiano sin depender de una API TTS en la nube, reduciendo coste y latencia.
- Audiolibros y contenido narrado: generación de narración en italiano para textos largos procesados por lotes en un Mac con aceleración ANE.
- Aprendizaje de idiomas: una app de estudio del italiano puede pronunciar vocabulario y frases de ejemplo con un motor TTS local y de licencia permisiva.
- Prototipado rápido en el ecosistema Apple: al ser un bundle Core ML para el SDK de TheStage, permite validar flujos de voz en italiano en dispositivos Apple antes de escalar a un modelo TTS mayor.
- Sistemas de navegación o avisos por voz: indicaciones habladas en italiano dentro de apps de mapas o conducción, donde la inferencia local evita dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo está empaquetado para Core ML y el Apple Neural Engine, por lo que se ejecuta en memoria unificada de hardware Apple.
- GPU recomendadas: no disponible; el destino es el Neural Engine de chips Apple (series M y A), no GPUs NVIDIA.
- Cabe en hardware consumer Apple: sí, por su tamaño de 100M de parámetros y repo de 0,7 GB, aunque no se especifican los chips mínimos soportados.
- Opciones de despliegue: SDK de Apple de TheStage con motores Core ML/ANE; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a este bundle TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pocket-tts-100m-it (TheStageAI) | 100M | no disponible | italiano | CC-BY-4.0 | Core ML / ANE |
| kyutai/pocket-tts (modelo base) | no disponible | no disponible | multilingüe (submodelos) | CC-BY-4.0 | no disponible |
| Otros TTS ligeros para dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta italiano en este bundle; no es un modelo multilingüe.
- La información pública es mínima: no hay datos de arquitectura, entrenamiento ni evaluación, lo que dificulta valorar su calidad frente a alternativas.
- Riesgo de alucinación y errores de pronunciación inherente a los sistemas TTS, especialmente en nombres propios, siglas y texto no estándar; no cuantificado por el autor.
- Posibles sesgos en la voz y el estilo de habla generados, derivados del dataset de entrenamiento del modelo base, no documentados.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución a Kyutai y a TheStageAI según corresponda; conviene revisar los términos exactos antes de producción.
- Dependencia del SDK de Apple de TheStage y del ecosistema Core ML/ANE: no es portable a GPUs NVIDIA ni a servidores Linux convencionales.
- No se documentan limitaciones de longitud de texto de entrada ni de contexto; habrá que validarlas empíricamente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TheStageAI/pocket-tts-100m-it
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- TheStageAI (organización): https://huggingface.co/TheStageAI
- Kyutai (organización): https://huggingface.co/kyutai
