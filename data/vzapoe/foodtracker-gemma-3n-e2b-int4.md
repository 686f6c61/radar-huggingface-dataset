# Vzapoe/foodtracker-gemma-3n-e2b-int4

## Resumen

Este repositorio contiene una redistribución no modificada del modelo Gemma 3n E2B-it en cuantización INT4, publicado por Google DeepMind y empaquetado en formato LiteRT-LM (`.litertlm`) por el usuario Vzapoe. El objetivo declarado es el uso local y offline dentro de la aplicación Android FoodTracker, un caso de uso de inferencia en dispositivo (on-device) sin conexión a servicios en la nube.

Gemma 3n es la familia de modelos multimodales eficientes de Google DeepMind diseñada para ejecutarse en hardware de consumo, incluyendo teléfonos y portátiles. La variante E2B emplea una arquitectura con parámetros efectivos reducidos mediante técnicas de eficiencia (matrices de embeddings por capas y caché de atención selectiva), lo que permite su despliegue en dispositivos con recursos limitados. El sufijo "it" indica que está ajustado para seguir instrucciones (instruction-tuned).

La relevancia de este repositorio es limitada: no aporta pesos nuevos ni ajustes, sino una copia verificada por checksum SHA-256 del modelo original de Google en un formato específico para LiteRT-LM. Su interés práctico reside en disponer de un artefacto listo para integrar en una app Android concreta, no en capacidades adicionales sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 3n (variante E2B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (variante E2B de Gemma 3n; cifra exacta no indicada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 (unica variante en este repositorio) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | LiteRT-LM (`.litertlm`), fichero `gemma-3n-E2B-it-int4.litertlm` |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna ni el proceso de entrenamiento. Se sabe que el modelo base es Gemma 3n E2B-it de Google DeepMind, una variante multimodal e instruction-tuned de la familia Gemma 3n, orientada a inferencia eficiente en dispositivo. El repositorio no incluye datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron fases de RLHF o DPO.

La única innovación técnica documentada en este repositorio es el empaquetado en formato LiteRT-LM con cuantización INT4, pensado para ejecución local en dispositivos compatibles mediante el runtime LiteRT-LM. No se documentan técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto e instrucciones: al ser la variante "it" (instruction-tuned), está preparada para seguir instrucciones en lenguaje natural.
- Capacidades multimodales: la familia Gemma 3n es multimodal, aunque la informacion proporcionada no detalla qué modalidades concretas cubre esta variante empaquetada.
- Inferencia local y offline: el formato LiteRT-LM permite ejecución en dispositivo sin conexión.
- Integración en aplicación Android: diseñado para su uso dentro de la app FoodTracker.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Modo thinking, visión o audio: no disponible en la informacion proporcionada para esta variante concreta.

## Casos de uso

- Registro de alimentos offline en Android: la app FoodTracker puede invocar el modelo localmente para interpretar descripciones de comidas en texto libre y estructurarlas, sin enviar datos a servidores externos.
- Privacidad por diseño: al ejecutarse en dispositivo, los datos dietéticos del usuario no salen del teléfono, lo que resulta adecuado para información de salud personal.
- Funcionamiento sin conectividad: útil en entornos sin red (viajes, zonas rurales) donde un servicio en la nube no estaría disponible.
- Prototipado de asistentes nutricionales: desarrolladores que quieran validar un asistente conversacional sobre hábitos alimenticios pueden usar este artefacto como base sin montar infraestructura de servidor.
- Distribución reproducible: el checksum SHA-256 publicado permite verificar la integridad del fichero en pipelines de build de la app, garantizando que el binario desplegado es el esperado.
- Evaluación de LiteRT-LM como runtime: sirve como caso práctico para medir latencia y consumo en dispositivos Android reales antes de adoptar el formato en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al ser un modelo INT4 para LiteRT-LM, está pensado para ejecución en dispositivo más que en GPU de servidor.
- GPU recomendadas: no aplica de forma directa; el formato LiteRT-LM está orientado a aceleradores móviles (CPU, GPU o NPU del dispositivo) compatibles con el runtime.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: runtime LiteRT-LM; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3n E2B-it INT4 (este repositorio) | No disponible (variante E2B) | No disponible | LiteRT-LM INT4 | Gemma Terms of Use | Hugging Face (redistribucion) |
| Gemma 3n E2B-it (original de Google) | No disponible (variante E2B) | No disponible | Formatos originales de Google | Gemma Terms of Use | Hugging Face (repositorio oficial) |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Este repositorio es una redistribución independiente y no está afiliado, patrocinado ni respaldado por Google.
- El uso está sujeto a los Gemma Terms of Use, incluida la sección 3.2 y la Prohibited Use Policy; es obligatorio entregar una copia de los términos a los destinatarios.
- No se documentan sesgos conocidos, pero al tratarse de un modelo de lenguaje cabe esperar riesgo de alucinación en respuestas generadas.
- No hay información sobre cobertura idiomática ni longitud de contexto, lo que limita la evaluación de su idoneidad para conversaciones largas o multilingües.
- El formato LiteRT-LM restringe el despliegue a dispositivos y runtimes compatibles; no es directamente utilizable en servidores con vLLM, TGI u otros motores habituales.
- No se han publicado benchmarks ni métricas de calidad en la información disponible, por lo que no puede validarse su rendimiento frente a alternativas.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vzapoe/foodtracker-gemma-3n-e2b-int4
- Repositorio original del modelo: https://huggingface.co/google/gemma-3n-E2B-it-litert-lm
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
- Gemma Terms of Use: incluido en el repositorio como `GEMMA_TERMS_OF_USE.md`
- NOTICE: incluido en el repositorio como `NOTICE.txt`
