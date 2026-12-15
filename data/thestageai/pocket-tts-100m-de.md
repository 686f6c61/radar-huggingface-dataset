# TheStageAI/pocket-tts-100m-de

## Resumen

pocket-tts-100m-de es un paquete de motores Core ML/ANE del modelo alemán de 100 millones de parámetros de la familia `kyutai/pocket-tts`, preparado por TheStageAI para su uso dentro del SDK de Apple de TheStage (tipo de modelo `pocket-tts`, idioma del bundle `de`). No es un modelo entrenado desde cero por TheStageAI: es una conversión y empaquetado del checkpoint alemán publicado por Kyutai bajo licencia CC-BY-4.0.

El modelo resuelve la síntesis de voz (text-to-speech) en alemán en dispositivos Apple, aprovechando el Neural Engine (ANE) mediante Core ML, lo que permite inferencia local sin GPU dedicada. Su relevancia radica en que ofrece una ruta de despliegue optimizada para hardware Apple con un modelo compacto de 100M parámetros y licencia permisiva para uso comercial con atribución.

El repositorio ocupa 0,7 GB y está etiquetado con los idiomas `de`, pipeline `text-to-speech` y librería `pocket-tts`. No se ha publicado información detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de la familia kyutai/pocket-tts; empaquetado como motores Core ML para ANE) |
| Parámetros totales | 100M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato Core ML/ANE; no se detallan precisiones) |
| Idiomas soportados | alemán (`de`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (motores para Apple Neural Engine); el modelo base kyutai/pocket-tts no especificado en la información disponible |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `kyutai/pocket-tts` (tipo de red, mecanismo de atención, códec de audio o vocoder). Lo único confirmado es que se trata de un modelo de síntesis de voz de 100M parámetros, originalmente publicado por Kyutai en su rama `languages/german`, y que TheStageAI distribuye como motores Core ML optimizados para el Neural Engine de Apple dentro de su SDK (`model_type: pocket-tts`, bundle de idioma `de`).

No se han publicado en la información disponible datos sobre el corpus de entrenamiento, número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se especifica si el modelo emplea un enfoque de streaming o de síntesis por lotes.

## Capacidades

- Síntesis de voz (text-to-speech) en alemán a partir de texto de entrada.
- Ejecución local en hardware Apple mediante Core ML y el Neural Engine (ANE).
- Integración con el SDK de Apple de TheStage bajo el tipo de modelo `pocket-tts`.
- Modelo compacto (100M parámetros) apto para despliegue en dispositivos con recursos limitados.
- Soporte multilingüe: no disponible (el bundle está limitado a alemán, `de`).
- Tool calling / function calling: no disponible (no aplica a un modelo TTS).
- Capacidades de agente o razonamiento multi-paso: no disponible (no aplica).
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Lectura de contenido en apps iOS/macOS: integrar el motor Core ML en una aplicación Apple para convertir texto en voz alemana sin conexión a red, aprovechando el ANE para minimizar el consumo energético.
- Accesibilidad en dispositivos Apple: generar respuestas habladas para usuarios con discapacidad visual en alemán, con latencia baja al ejecutarse localmente en el Neural Engine.
- Asistentes de voz embebidos: usar el modelo como capa TTS de un asistente local en alemán, combinado con un motor de reconocimiento de voz y un LLM pequeño, todo en el dispositivo.
- Narración de notificaciones y avisos del sistema: sintetizar mensajes dinámicos en alemán dentro de apps de productividad o salud, con el bundle `de` del SDK de TheStage.
- Prototipado de interfaces conversacionales: evaluar la calidad de voz alemana del modelo en un entorno Apple antes de decidir un despliegue en producción con el SDK de TheStage.
- Generación de audio para contenido educativo: producir locuciones en alemán para materiales de aprendizaje o e-learning en apps nativas de Apple, con licencia CC-BY-4.0 que permite uso comercial con atribución.
- Pruebas de integración en pipelines CI de apps Apple: validar el empaquetado Core ML/ANE del bundle `de` en compilaciones automatizadas antes de publicar la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está empaquetado como motores Core ML/ANE, por lo que la inferencia se ejecuta en el Neural Engine de Apple y no en GPU dedicada; el tamaño del repositorio es de 0,7 GB.
- GPU recomendadas: no aplica GPU de escritorio; el destino es el Neural Engine (ANE) de chips Apple (series A y M). No se especifican modelos concretos de chip en la información disponible.
- Cabe en consumer GPU: no aplica; el despliegue previsto es en hardware Apple con ANE.
- Opciones de despliegue: Core ML / ANE a través del SDK de Apple de TheStage (`model_type: pocket-tts`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS en Core ML).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheStageAI/pocket-tts-100m-de | 100M | Alemán (`de`) | Core ML / ANE (SDK TheStage) | CC-BY-4.0 | Hugging Face (0 descargas, 0 likes en la información disponible) |
| kyutai/pocket-tts (`languages/german`) | 100M | Alemán | Checkpoint original de Kyutai | CC-BY-4.0 | Hugging Face |
| Otros modelos TTS alemanes | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base `kyutai/pocket-tts` en su rama `languages/german`, del que este repositorio es una conversión a Core ML/ANE para el SDK de TheStage. No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- El bundle está limitado al idioma alemán (`de`); no se ha documentado soporte para otros idiomas.
- No se han publicado benchmarks de calidad de voz (MOS, inteligibilidad, naturalidad) ni de latencia, por lo que el rendimiento real no está verificado en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución a los autores originales (Kyutai) y a TheStageAI según corresponda; es necesario revisar los términos de atribución del SDK de TheStage.
- El modelo está empaquetado específicamente para Core ML/ANE y el SDK de Apple de TheStage; no es directamente desplegable en entornos Linux o con frameworks como vLLM, llama.cpp u Ollama.
- Al ser una conversión del checkpoint de Kyutai, cualquier sesgo o limitación del modelo base alemán se hereda; no se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación en TTS: no aplica en el sentido de generación de texto, pero no se documenta el comportamiento ante entradas fuera de dominio, texto mal formado o caracteres especiales.
- El repositorio registra 0 descargas y 0 likes en la información disponible, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- No se especifican requisitos mínimos de versión de iOS/macOS ni de chip Apple compatibles con el ANE para este bundle.

## Enlaces

- Hugging Face: https://huggingface.co/TheStageAI/pocket-tts-100m-de
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio de Kyutai (referencia de la familia pocket-tts): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
