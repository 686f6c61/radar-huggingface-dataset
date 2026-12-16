# theoracleguy/Chatterbox-Multilingual-pt-br-MLX

## Resumen

Chatterbox Multilingual V3 Brazilian Portuguese MLX es una conversión a MLX del modelo de síntesis de voz ResembleAI/Chatterbox-Multilingual-pt-br, publicada por el usuario theoracleguy. Se trata de un modelo text-to-speech (TTS) especializado en portugués de Brasil (PT-BR) con capacidad de clonación de voz zero-shot a partir de grabaciones de referencia, pensado para inferencia local en Macs con Apple Silicon.

El repositorio contiene los pesos sin cuantizar (unquantized) convertidos con mlx-audio 0.6.1, preservando la precisión original del checkpoint de Resemble AI. El modelo base es un fine-tune de Chatterbox Multilingual orientado específicamente a pronunciación, características regionales del habla brasileña y narración expresiva, en lugar de cubrir múltiples idiomas de forma genérica.

Su relevancia radica en que permite generar voz en portugués de Brasil de forma completamente offline y privada en hardware de consumo Apple, integrándose con aplicaciones como OpenVox AI y exponiéndose mediante API REST local y MCP para agentes. La licencia MIT facilita su uso comercial. No obstante, el propio autor advierte de que el checkpoint requiere una corrección de runtime del vocoder en la implementación afectada de MLX Audio antes de generar audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de Resemble AI, familia Chatterbox; detalles de arquitectura no especificados en la información disponible) |
| Parametros totales | 677.696.431 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no cuantizado (unquantized); pesos en precisión original |
| Idiomas soportados | portugués de Brasil (pt-BR); modelo de idioma único |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx-audio) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, componentes del encoder/decoder o del vocoder), más allá de que pertenece a la familia Chatterbox de Resemble AI y de que se trata de un modelo de síntesis de voz con clonación zero-shot. El checkpoint es un fine-tune de ResembleAI/Chatterbox-Multilingual-pt-br, es decir, una especialización de un solo idioma derivada del modelo multilingüe de Chatterbox.

La conversión a MLX se realizó con mlx-audio 0.6.1 sin aplicar cuantización adicional, de modo que los pesos mantienen la precisión del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. El autor señala explícitamente que este checkpoint requiere una corrección de runtime del vocoder en la implementación de MLX Audio afectada, lo que constituye un caveat técnico importante para su despliegue.

## Capacidades

- Síntesis de voz (text-to-speech) en portugués de Brasil con salida de audio.
- Clonación de voz zero-shot a partir de grabaciones de referencia autorizadas.
- Narración expresiva y con carga emocional (expressive-tts, emotional-tts) según las etiquetas del repositorio.
- Generación de voz para doblaje, audiolibros, pódcasts y locuciones.
- Ejecución completamente offline y local en Apple Silicon (macOS).
- Integración mediante API REST local para automatización y scripts.
- Soporte de Model Context Protocol (MCP) para conectar agentes de IA a herramientas locales de generación de voz.
- Compatibilidad con la aplicación OpenVox AI (soporte dedicado a Chatterbox PT-BR desde la versión 2.9.0).
- No se indica soporte de tool calling, razonamiento multi-paso, visión ni audio de entrada (ASR) en la información disponible.

## Casos de uso

- Locución para vídeos de YouTube dirigidos a audiencia brasileña: el modelo genera narración en PT-BR de forma local, lo que permite producir vozovers sin subir guiones ni grabaciones a servicios en la nube.
- Audiolibros y documentos narrados: conversión de libros y guiones extensos en portugués a audio mediante procesamiento por lotes con la API local, manteniendo la privacidad del contenido.
- Pódcasts con múltiples voces: combinación de voces clonadas de referencia para generar conversaciones entre varios hablantes en portugués de Brasil.
- Doblaje automático basado en subtítulos: integración en flujos de doblaje que generan pistas de voz en PT-BR sincronizadas con subtítulos, aprovechando la clonación zero-shot para mantener la identidad vocal.
- Atención al cliente y avisos automatizados en portugués: generación de mensajes de voz para sistemas de telefonía o notificaciones, con la ventaja de ejecutarse offline y sin coste por llamada a API externa.
- Agentes de IA con salida de voz: exposición del modelo mediante MCP y API REST local para que agentes puedan sintetizar respuestas habladas en portugués dentro de flujos automatizados.
- Accesibilidad y lectura de contenido: conversión de artículos, correos o documentación a audio para usuarios con discapacidad visual, ejecutándose íntegramente en el equipo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2,7 GB; los pesos suman 677.696.431 parámetros en precisión completa (sin cuantizar).
- VRAM/unified memory estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos en precisión original, se requiere memoria unificada suficiente para cargar el checkpoint completo más el overhead del runtime MLX.
- Hardware objetivo: Apple Silicon (macOS), ya que la conversión es específica para MLX; no se indica compatibilidad con GPU NVIDIA ni CUDA.
- Opciones de despliegue: mlx-audio 0.6.1, aplicación OpenVox AI (Mac y Windows) y API REST local; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisito crítico: aplicar la corrección de runtime del vocoder incluida en las versiones de OpenVox o en la implementación de MLX Audio afectada antes de generar audio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chatterbox-Multilingual-pt-br-MLX (este) | 677.696.431 | no disponible | pt-BR | MIT | Hugging Face (MLX, Apple Silicon) |
| ResembleAI/Chatterbox-Multilingual-pt-br | no disponible | no disponible | pt-BR | no disponible en la información | Hugging Face (modelo base) |
| Chatterbox Multilingual (general) | no disponible | no disponible | multilingüe | no disponible en la información | Hugging Face (modelo base de la familia) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a idioma, licencia y formato de despliegue.

## Limitaciones y advertencias

- El modelo está especializado únicamente en portugués de Brasil; no se indica soporte para otros idiomas pese a derivar de un modelo multilingüe.
- Requiere una corrección de runtime del vocoder en la implementación afectada de MLX Audio; sin ella, la generación de audio puede fallar o producir resultados incorrectos.
- La clonación de voz zero-shot plantea riesgos de uso indebido (suplantación de identidad, deepfakes de audio); es responsabilidad del usuario contar con consentimiento para las grabaciones de referencia.
- No se han publicado benchmarks en la información disponible, por lo que no hay métricas objetivas de calidad (MOS, inteligibilidad, similitud de voz) que respalden el rendimiento.
- La inferencia está orientada a Apple Silicon mediante MLX; no se documenta soporte para GPU NVIDIA, CUDA ni otros backends.
- El repositorio tiene un número reducido de descargas (278) y cero likes en el momento de la consulta, lo que indica una validación comunitaria limitada.
- Aunque la licencia es MIT, el modelo base pertenece a Resemble AI; conviene revisar las condiciones del modelo original antes de un uso comercial a gran escala.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de artefactos de audio, pronunciación incorrecta o inestabilidad en textos largos, no cuantificado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/theoracleguy/Chatterbox-Multilingual-pt-br-MLX
- Modelo base: https://huggingface.co/ResembleAI/Chatterbox-Multilingual-pt-br
- OpenVox AI: https://openvoxai.com/
- OpenVox AI para Mac: https://openvoxai.com/text-to-speech-for-mac
- OpenVox AI para Windows: https://openvoxai.com/offline-tts-for-windows
- Página de modelos Chatterbox Multilingual en OpenVox: https://openvoxai.com/models/chatterbox-multilingual
- API REST local de OpenVox: https://openvoxai.com/local-tts-api
- Repositorio MLX de Apple: https://github.com/ml-explore/mlx
- Licencia MIT: https://opensource.org/licenses/MIT
