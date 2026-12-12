# TheStageAI/pocket-tts-100m-fr

## Resumen

pocket-tts-100m-fr es un paquete de motores Core ML y ANE (Apple Neural Engine) del modelo francés de 100 millones de parámetros de kyutai/pocket-tts, publicado por TheStageAI para su SDK de Apple. No se trata de un modelo entrenado por TheStageAI, sino de una conversión y empaquetado del modelo original de Kyutai (licencia CC-BY-4.0) para su ejecución optimizada en hardware Apple, con identificador de tipo de modelo `pocket-tts` y bundle de idioma `fr`.

El modelo subyacente es un sistema de síntesis de voz (text-to-speech) ligero, orientado a inferencia en dispositivo, de ahí su tamaño de 100M de parámetros y su empaquetado en Core ML para aprovechar la NPU/ANE de los chips Apple. El repositorio ocupa 1.0 GB, coherente con los múltiples artefactos de compilación que suele incluir un bundle Core ML (pesos en distintos formatos y configuraciones de cómputo).

Su relevancia es práctica: permite a desarrolladores que usan el SDK de TheStageAI desplegar TTS en francés sobre dispositivos Apple sin necesidad de gestionar la conversión desde el modelo original de Kyutai. La model card es extremadamente escueta y no documenta arquitectura interna, datos de entrenamiento ni métricas, por lo que buena parte de las especificaciones técnicas de esta ficha figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de 100M de parámetros; empaquetado Core ML/ANE) |
| Parametros totales | 100M (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (bundle Core ML; se desconoce si incluye variantes cuantizadas) |
| Idiomas soportados | francés (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Core ML (motores para Apple Neural Engine); tamaño de repo 1.0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que el modelo base es kyutai/pocket-tts en su variante `languages/french`, con 100M de parámetros y licencia CC-BY-4.0, y que TheStageAI distribuye los motores Core ML/ANE compilados para su SDK de Apple bajo el tipo de modelo `pocket-tts`. El nombre "pocket" y el tamaño reducido sugieren un diseño orientado a inferencia en dispositivo (on-device), pero no se especifican detalles de capas, mecanismos de atención ni tipo de decodificador acústico.

Tampoco se documentan datos de entrenamiento (número de tokens, horas de audio, composición del dataset), ni si hubo etapas de ajuste fino, RLHF o preferencias. Cualquier afirmación sobre innovaciones técnicas (decodificación especulativa, atención lineal, vocoder concreto) excedería la información proporcionada y no se incluye.

## Capacidades

- Síntesis de voz (text-to-speech) en francés a partir de texto.
- Ejecución optimizada en hardware Apple mediante Core ML y Apple Neural Engine (ANE).
- Integración con el SDK de TheStageAI bajo el tipo de modelo `pocket-tts` y bundle de idioma `fr`.
- Modelo ligero (100M de parámetros) apto para inferencia en dispositivo.
- No se documentan capacidades de clonación de voz, control de estilo, emoción, velocidad o prosodia.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (no aplica a un modelo TTS).
- Capacidad multilingüe: limitada al francés según la etiqueta de idioma del repositorio.

## Casos de uso

- Lectura por voz en aplicaciones iOS/macOS: el bundle Core ML permite generar voz en francés directamente en el dispositivo, sin enviar texto a servidores externos, lo que reduce latencia y preserva la privacidad.
- Accesibilidad: integración en apps de lectura de pantalla o asistentes para personas con discapacidad visual que operen en francés sobre hardware Apple.
- Asistentes de voz offline: al ejecutarse sobre ANE, puede alimentar interfaces conversacionales locales en francés sin depender de conectividad.
- Audiolibros y contenido narrado: generación de narración en francés por lotes o en tiempo real en Mac, aprovechando la NPU para reducir consumo energético.
- Aprendizaje de idiomas: reproducción de frases y vocabulario en francés dentro de apps educativas que requieran TTS local y de bajo coste computacional.
- Prototipado rápido con el SDK de TheStageAI: desarrolladores que ya usan el SDK pueden añadir una voz francesa sin gestionar la conversión desde kyutai/pocket-tts.
- Sistemas de navegación o avisos hablados en francés dentro de apps Apple, donde la inferencia en dispositivo evita cuellos de botella de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo está empaquetado para Core ML y Apple Neural Engine, por lo que se ejecuta sobre memoria unificada de los chips Apple.
- Hardware objetivo: dispositivos Apple con Neural Engine (familias de chips Apple Silicon y equivalentes en iPhone/iPad). No se especifican generaciones mínimas compatibles.
- GPU dedicadas (A100, H100, RTX 4090): no son el objetivo del paquete; no se documenta soporte para CUDA.
- Cabe en hardware de consumo Apple: sí, por el diseño de 100M de parámetros y el empaquetado Core ML, aunque no se detallan requisitos mínimos de memoria.
- Opciones de despliegue: SDK de TheStageAI con motores Core ML/ANE; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no aplicables directamente a este TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pocket-tts-100m-fr (TheStageAI) | 100M | fr | Core ML / ANE | CC-BY-4.0 | Empaquetado para SDK Apple; sin benchmarks publicados |
| kyutai/pocket-tts (original) | 100M (variante francesa) | multilingüe por variantes | no disponible | CC-BY-4.0 | Modelo base del que deriva este paquete |
| Alternativas TTS ligeras (p. ej. Piper, Kokoro) | variable | multilingüe | ONNX/otros | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información disponible.

## Limitaciones y advertencias

- La model card es mínima: no documenta arquitectura, datos de entrenamiento, métricas de calidad ni limitaciones conocidas.
- Solo soporta francés; no es un modelo multilingüe.
- No se documentan sesgos de voz (género, acento, dialecto) ni su comportamiento ante texto con ruido, abreviaturas o nombres propios.
- Riesgo de pronunciación incorrecta o alucinación acústica en textos ambiguos, propio de los sistemas TTS, aunque no se cuantifica.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar a Kyutai y a TheStageAI según corresponda. Verificar los términos del SDK de TheStageAI, que pueden imponer condiciones adicionales.
- El paquete está atado al ecosistema Apple (Core ML/ANE); no es portable a otros entornos sin reconversión.
- Sin benchmarks publicados, la calidad de síntesis no puede evaluarse a priori; se recomienda validación propia antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheStageAI/pocket-tts-100m-fr
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- TheStageAI (organización): https://huggingface.co/TheStageAI
