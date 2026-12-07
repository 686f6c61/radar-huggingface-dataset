# ralsalman/medagent-medgemma

## Resumen

MedAgent MedGemma es una distribución del modelo MedGemma 1.5 4B IT de Google, publicada por el usuario ralsalman como copia sin modificaciones del artefacto `medgemma-1.5-4b-it_q4_block32_vision_ekv2048.litertlm` del repositorio litert-community/MedGemma-1.5-4B-IT. No se trata de un fine-tuning propio ni de un modelo entrenado por el autor: es el mismo binario cuantizado que consume la aplicación Android MedAgent, empaquetado en formato LiteRT-LM para inferencia en dispositivo.

El modelo base, MedGemma 1.5 4B IT, es un modelo multimodal de dominio médico desarrollado por Google dentro del programa Health AI Developer Foundations (HAI-DEF). Combina procesamiento de texto e imagen con 4.000 millones de parámetros, lo que lo sitúa en el rango de modelos que pueden ejecutarse en hardware móvil o de gama consumer cuando se cuantizan a 4 bits. La variante aquí publicada incorpora visión y una ventana de contexto efectiva declarada de 2048 tokens en el nombre del artefacto.

La relevancia de esta ficha es doble: por un lado documenta un caso real de despliegue on-device de un modelo médico multimodal mediante LiteRT-LM; por otro, deja claro que el repositorio no aporta pesos nuevos ni mejoras sobre el modelo original, y que su uso está restringido por los términos HAI-DEF a investigación y educación, con prohibición explícita de uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), derivado de Gemma; empaquetado en LiteRT-LM |
| Parametros totales | 4.000 millones (heredados de MedGemma 1.5 4B IT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según el nombre del artefacto `ekv2048`) |
| Tipos de cuantizacion | Q4 con bloque de 32 (`q4_block32`) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), marcada como `other` |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamano del repositorio | 3,0 GB |
| Modalidad | Texto e imagen (vision) |
| Modelo base | google/medgemma-1.5-4b-it |
| Libreria | litert-lm |

## Arquitectura y entrenamiento

El repositorio no incluye información sobre el entrenamiento: no se detallan tokens, composición del dataset, ni si hubo RLHF o DPO. Lo único verificable es que el artefacto es una copia literal del binario publicado por litert-community, por lo que la arquitectura y el entrenamiento corresponden íntegramente a MedGemma 1.5 4B IT de Google, un transformer multimodal con torre de visión y decodificador de lenguaje.

La innovación técnica relevante aquí no está en el modelo sino en el formato: LiteRT-LM es el runtime de Google para ejecutar modelos de lenguaje en dispositivo (Android, principalmente) con cuantización de 4 bits por bloques de 32 y una ventana de clave-valor de 2048 tokens. Esa combinación es la que permite que un modelo de 4B con visión quepa en un repositorio de 3 GB y se ejecute en un teléfono. No hay decodificación especulativa ni atención lineal documentadas en la información disponible.

## Capacidades

- Generación de texto en dominio médico y general, heredada del modelo base.
- Procesamiento de imágenes médicas o clínicas junto con texto (entrada multimodal).
- Conversación multi-turno con instrucciones (variante IT, instruction-tuned).
- Razonamiento clínico básico orientado a investigación y educación.
- Ejecución en dispositivo mediante LiteRT-LM, sin dependencia de servidor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Prototipado de asistentes médicos en Android: el artefacto `.litertlm` está pensado para cargarse directamente en la app MedAgent, de modo que un desarrollador puede reproducir el entorno de inferencia on-device sin infraestructura de servidor.
- Investigación sobre modelos médicos multimodales en móvil: permite medir latencia, consumo de memoria y calidad de respuesta de un 4B cuantizado a Q4 en hardware real, algo difícil de evaluar solo con benchmarks de servidor.
- Educación médica interactiva: el modelo puede describir y comentar imágenes clínicas en un contexto de formación, siempre con supervisión humana y sin uso diagnóstico.
- Evaluación de privacidad por diseño: al ejecutarse localmente, los datos del paciente no salen del dispositivo, lo que lo hace útil para estudiar arquitecturas que cumplan requisitos de minimización de datos.
- Comparación de runtimes on-device: sirve como referencia para contrastar LiteRT-LM con llama.cpp u Ollama en tareas médicas multimodales con el mismo modelo base.
- Base para experimentos de fine-tuning posterior: aunque este repositorio no modifica los pesos, un investigador puede partir de MedGemma 1.5 4B IT y validar después el resultado empaquetándolo en LiteRT-LM con la misma receta de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa 3,0 GB en disco; en ejecución necesita al menos ese espacio en memoria más el overhead del runtime LiteRT-LM y de la ventana KV de 2048 tokens, por lo que conviene reservar del orden de 4 GB de RAM.
- GPU recomendadas: no aplica en el caso principal, ya que LiteRT-LM está orientado a aceleradores móviles (GPU/NPU de Android); para escritorio no hay GPU recomendada en la información disponible.
- Cabe en hardware consumer: sí, está diseñado para dispositivos móviles de gama alta y para equipos de escritorio con 4-8 GB de RAM.
- Opciones de despliegue: LiteRT-LM es la vía nativa; el uso con vLLM, llama.cpp, Ollama o TGI requeriría convertir los pesos a otro formato, algo no documentado en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| MedAgent MedGemma (este repo) | 4B | 2048 | Texto + visión | HAI-DEF | LiteRT-LM |
| google/medgemma-1.5-4b-it | 4B | no disponible | Texto + visión | HAI-DEF | safetensors |
| litert-community/MedGemma-1.5-4B-IT | 4B | 2048 | Texto + visión | HAI-DEF | LiteRT-LM |

La comparativa se limita al ecosistema MedGemma porque no se dispone de datos de rendimiento de alternativas en la información proporcionada. La diferencia entre este repositorio y litert-community es únicamente de empaquetado: los pesos son idénticos.

## Limitaciones y advertencias

- No es un modelo nuevo: es una copia sin modificaciones del artefacto de litert-community, por lo que no aporta mejoras ni ajustes propios.
- Uso restringido a investigación y educación; la model card indica explícitamente que no es para uso clínico.
- La licencia HAI-DEF impone restricciones de uso adicionales recogidas en NOTICE.txt y en los términos de Google; es obligatorio revisarlas antes de cualquier uso comercial.
- Ventana de contexto corta (2048 tokens), insuficiente para historiales clínicos largos o documentos extensos.
- Riesgo de alucinación inherente a un modelo de 4B en dominio médico; cualquier salida debe validarse por profesionales.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento en castellano.
- Sin datos de benchmarks ni de sesgos conocidos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ralsalman/medagent-medgemma
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Origen del artefacto: https://huggingface.co/litert-community/MedGemma-1.5-4B-IT
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
