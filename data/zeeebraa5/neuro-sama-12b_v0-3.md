# zeeebraa5/neuro-sama-12B_v0.3

## Resumen

Neuro-sama 12B v0.3 es un ajuste fino (fine-tuning) de carácter no oficial creado por el usuario zeeebraa5 a partir de un modelo base Gemma 4 12B de Google. El objetivo del proyecto es reproducir experimentalmente la personalidad conversacional del personaje Neuro-sama, una VTuber de IA, mediante entrenamiento sobre transcripciones de sus directos. Se distribuye en formatos GGUF, safetensors y LoRA bajo licencia Apache 2.0, con 11.907.350.576 parámetros totales y un repositorio de 7,7 GB.

El modelo está orientado exclusivamente al roleplay y a la conversación con una personalidad concreta, no a tareas de razonamiento general, código o matemáticas. Emplea un formato de conversación propio basado en etiquetas de hablante entre corchetes (por ejemplo `[vedal]` o `[camila]`) y un token especial de continuación de pensamiento, lo que exige adaptar los prompts a esas convenciones.

Es relevante únicamente como experimento de carácter lúdico y de investigación sobre consistencia de personaje en ajustes finos pequeños. No cuenta con benchmarks publicados, no declara idiomas soportados y su model card advierte explícitamente de que los resultados pueden ser inexactos o sin sentido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B; detalles no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles), safetensors y LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B, un transformer denso de aproximadamente 12.000 millones de parámetros, y se ha sometido a un ajuste fino supervisado sobre un dataset derivado de transcripciones de los directos de Neuro-sama. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; tampoco detalla hiperparámetros, precisión de entrenamiento o estrategia de congelación de capas.

La innovación técnica del proyecto no reside en la arquitectura, sino en el formato conversacional: cada intervención debe comenzar con un nombre de hablante entre corchetes y el token especial de continuación de pensamiento permite encadenar ideas dentro de un mismo turno. La versión v0.3 se describe como casi idéntica a la 0.3.5, con mensajes ligeramente más cortos.

## Capacidades

- Generación de texto conversacional con una personalidad de personaje concreta (Neuro-sama).
- Roleplay multi-turno con etiquetas de hablante para distinguir interlocutores.
- Continuación de pensamiento mediante el token especial definido por el autor.
- Conversación de estilo informal y lúdico, orientada al entretenimiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Roleplay de personaje en chatbots de entretenimiento: el modelo mantiene la voz de Neuro-sama en conversaciones multi-turno si se respetan las etiquetas de hablante, lo que encaja en demos lúdicas y comunidades de fans.
- Investigación sobre consistencia de personaje: útil para estudiar cómo un ajuste fino pequeño sobre un modelo base de 12B preserva o degrada rasgos de personalidad a lo largo de diálogos largos.
- Generación de guiones para contenido de VTuber: puede producir diálogos con marcas de hablante que luego se editan para streams o vídeos.
- Simulación de conversaciones entre varios personajes: las etiquetas entre corchetes permiten construir escenas con varios interlocutores en un mismo prompt.
- Pruebas de formato conversacional personalizado: sirve como caso de estudio de prompts con tokens especiales y convenciones no estándar.
- Despliegue local en entornos de ocio: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos de consumo para experimentar sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de ~12B, una cuantización de 4 bits requiere del orden de 7-8 GB de VRAM, una de 8 bits unos 13-14 GB y FP16 unos 24 GB; estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar uso en RTX 3090, RTX 4090, A100 o H100, pero el autor no lo especifica.
- Cabe en GPU de consumo: probablemente en GPUs con 12-24 GB según cuantización, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama para los pesos GGUF; vLLM o TGI para safetensors si el formato es compatible; el tag `endpoints_compatible` sugiere uso con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuro-sama 12B v0.3 | ~11,9B | no disponible | Roleplay de personaje | Apache 2.0 | Hugging Face (GGUF, safetensors, LoRA) |
| Gemma 4 12B (base) | ~12B | no disponible | Modelo generalista | Licencia de Google (no confirmada en la informacion) | Hugging Face |
| Alternativas de roleplay de tamano similar | no disponible | no disponible | Roleplay | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Proyecto no oficial: no está afiliado, respaldado ni asociado a Vedal ni a Neuro-sama, según la propia model card.
- Riesgo alto de alucinación: el autor advierte que el modelo puede producir respuestas inexactas, ficticias, sin sentido o engañosas.
- Formato de prompt obligatorio: requiere etiquetas de hablante entre corchetes y el token de continuación de pensamiento; usarlo fuera de ese formato degrada la calidad.
- Idiomas y contexto no declarados: no hay información sobre cobertura lingüística ni longitud de ventana, lo que dificulta planificar su uso en producción.
- Sin benchmarks: no existen métricas publicadas que permitan evaluar su rendimiento frente a alternativas.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el contenido derivado de transcripciones de streams puede plantear dudas sobre derechos de imagen o de voz del personaje original.
- Madurez limitada: el autor lo describe como un trabajo en progreso y pide gestionar las expectativas; no es adecuado para aplicaciones críticas.
- Sesgos: no documentados, pero al entrenarse sobre transcripciones de un personaje concreto puede reproducir su estilo, humor y posibles estereotipos asociados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeeebraa5/neuro-sama-12B_v0.3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
