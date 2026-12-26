# SoraionAI/Sora-Polaris-Mini

## Resumen

Sora-Polaris-Mini es un ajuste fino (fine-tune) de la familia Qwen3 desarrollado por SoraionAI, orientado específicamente a asistencia vocacional y elaboración de hojas de ruta profesionales para personas hispanohablantes o, en este caso, hablantes de hinglish (hindi en alfabeto latino mezclado con inglés) e inglés. El modelo se presenta como un asistente conversacional para elegir una carrera, planificar el aprendizaje, desarrollar habilidades, prepararse entrevistas y definir siguientes pasos, con respuestas prácticas estructuradas en pasos.

El modelo se distribuye en formato GGUF preparado para su ejecución local con llama.cpp, Ollama y LM Studio, sin límites de API. Según los metadatos del repositorio de Hugging Face, el checkpoint contiene 4.022.468.096 parámetros (aproximadamente 4 mil millones) y el repositorio ocupa 2,5 GB. La card indica que está ajustado sobre Qwen3 (licencia Apache 2.0) con un conjunto de 850 ejemplos de identidad y 2.000 ejemplos de temática profesional.

Su relevancia actual radica en dos factores: por un lado, la licencia Apache 2.0 permite uso comercial sin restricciones adicionales; por otro, el formato GGUF y el reducido tamaño (4B) permiten ejecutarlo en hardware de consumo, lo que resulta adecuado para aplicaciones de orientación vocacional desplegadas en dispositivos locales o entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3) |
| Parámetros totales | 4.022.468.096 (≈4B, según metadatos Hub) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (variantes específicas no disponibles) |
| Idiomas soportados | inglés (en) e hindi (hi); la card menciona hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3, una familia de modelos transformer decoder-only de código abierto. No se proporciona información detallada sobre la arquitectura interna específica más allá de la indicación de que la base es Qwen3 (Apache 2.0). Tampoco se documenta si se emplearon técnicas como RLHF, DPO o ajuste supervisado únicamente, ni si hubo una fase de destilación o decodificación especulativa.

Según la model card, el entrenamiento consistió en un fine-tuning sobre Qwen3 con 850 ejemplos de identidad y 2.000 ejemplos de temática vocacional ("career examples"). La procedencia de los datasets, el número total de tokens de entrenamiento, la composición lingüística exacta y los parámetros de entrenamiento (learning rate, épocas, técnica de alineamiento) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés e hinglish.
- Asistencia vocacional: recomendación de carreras, elaboración de hojas de ruta de aprendizaje por pasos, definición de habilidades y preparación de entrevistas.
- Respuestas estructuradas en pasos ("step-by-step roadmap"), enfoque principal del ajuste.
- Capacidad de identidad conversacional ajustada (850 ejemplos de identidad).
- Ejecutable en local sin API externa mediante llama.cpp, Ollama o LM Studio.
- Soporte de plantilla de chat (la card usa la opción `--jinja` en llama-cli).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidades de función/tool calling: no disponibles en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Orientación vocacional para estudiantes: el modelo puede mantener conversaciones multi-turno en hinglish o inglés para ayudar a elegir una carrera y responder dudas sobre requisitos, salidas profesionales y alternativas. Su ajuste específico en temática vocacional lo hace adecuado frente a un modelo base sin ajuste.
- Generación de hojas de ruta de aprendizaje: dado un objetivo (por ejemplo, "convertirse en analista de datos"), el modelo puede descomponerlo en pasos, listar habilidades y sugerir un orden de estudio, gracias a su entrenamiento en 2.000 ejemplos de temática "career".
- Preparación de entrevistas técnicas y conductuales: el modelo puede formular preguntas frecuentes, simular entrevistas y ofrecer retroalimentación paso a paso, utilizable en chat local sin coste de API.
- Asistente embebido en aplicaciones de orientación universitaria: al ejecutarse con Ollama o llama.cpp, puede integrarse en un backend de bajo coste para responder consultas de estudiantes en inglés o hinglish sin depender de servicios en la nube.
- Chatbot de recursos humanos interno: para responder preguntas de empleados sobre trayectorias profesionales, formación continua y habilidades necesarias, con despliegue on-premise por la licencia Apache 2.0.
- Asistente de desarrollo profesional para plataformas de e-learning: puede sugerir itinerarios formativos personalizados a partir del perfil conversacional del usuario y los pasos descritos en su hoja de ruta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de parámetros: ≈4B (4.022.468.096), lo que sitúa al modelo en la categoría de modelos ligeros.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 4B en GGUF, las cuantizaciones de 4 a 8 bits suelen requerir aproximadamente entre 2,5 y 5 GB de memoria, pero no se confirma en la información disponible.
- GPU recomendadas: no disponible. Cualquier GPU consumer con suficiente VRAM para el tamaño de la cuantización (por ejemplo, RTX 3060 12 GB, RTX 4090, etc.) debería ser suficiente, aunque no está documentado por el autor.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 4B y el repositorio de 2,5 GB, aunque no se detalla la cuantización concreta.
- Opciones de despliegue: llama.cpp (`llama-cli -hf SoraionAI/Sora-Polaris-Mini --jinja`), Ollama y LM Studio, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Sora-Polaris-Mini | ≈4B | no disponible | Apache 2.0 | GGUF | Ajuste de Qwen3 orientado a orientación vocacional, inglés/hindi |
| Qwen3 base (≈4B) | ≈4B | no disponible | Apache 2.0 | safetensors / GGUF | Modelo base generalista sobre el que se ajusta |
| Otros fine-tunes de Qwen3 en GGUF | no disponible | no disponible | variable | GGUF | No se dispone de datos concretos de comparación |

No se han proporcionado datos comparativos de rendimiento frente a modelos alternativos. Los modelos comparables de la misma categoría y tamaño son otros derivados de Qwen3 de ≈4B, pero no se dispone de benchmarks que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el ajuste en temática vocacional y en hinglish/inglés puede introducir sesgos propios de los datasets de entrenamiento, cuya procedencia no se detalla.
- Riesgo de alucinación: como cualquier modelo conversacional, puede generar información incorrecta sobre salarios, requisitos académicos o instituciones; el autor no aporta garantías al respecto.
- Limitaciones de contexto e idioma: la información solo declara soporte para inglés e hindi (hinglish); no se confirma soporte de castellano ni de otros idiomas. La longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución, sin cláusulas adicionales restrictivas.
- Caveats para producción: el número de ejemplos de entrenamiento (850 de identidad + 2.000 de career) es reducido, lo que puede limitar la robustez fuera del dominio de orientación vocacional; no hay benchmarks publicados que respalden el rendimiento; el pipeline en el Hub figura como "no disponible" y no se detalla la cuantización GGUF concreta.
- El modelo está marcado con el tag `career`, lo que sugiere un uso esperado acotado a ese dominio; su rendimiento fuera de él no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/SoraionAI/Sora-Polaris-Mini
- Sitio web del autor: https://www.soraionai.in
