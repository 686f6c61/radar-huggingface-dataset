# nphSi/Z-Image-Lora

## Resumen

Z-Image-Lora es una colección de adaptadores LoRA (Low-Rank Adaptation) para el modelo de difusión texto-a-imagen Z-Image, desarrollado por el usuario nphSi. No se trata de un modelo base, sino de un conjunto de pesos auxiliares que se cargan sobre Z-Image y Z-Image-Turbo (ambos de Tongyi-MAI) para inyectar conocimiento sobre identidades concretas, principalmente celebridades y personajes públicos, mediante disparadores de texto del tipo "vrtlxxxx". El repositorio tiene un tamaño de 130,8 GB, lo que refleja que contiene cientos de LoRAs individuales empaquetadas en un único repo.

El problema que resuelve es el de la generación fiel de rostros e identidades específicas en modelos de difusión: en lugar de depender del conocimiento interno del modelo base (a menudo deficiente, censurado o impreciso para personas concretas), cada LoRA codifica los rasgos de un individuo y se activa mediante una palabra clave. Es relevante para desarrolladores que construyen pipelines de generación de retratos, avatares o contenido editorial con personajes reconocibles, y para quienes estudian técnicas de personalización en difusión.

La ficha se centra en lo que la información disponible permite afirmar: es un adaptador LoRA para diffusers, con licencia Apache 2.0, orientado a texto-a-imagen, con un volumen de descargas elevado (485.924) que indica adopción amplia en la comunidad. No se dispone de datos sobre arquitectura interna del LoRA, número de parámetros ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo de difusión Z-Image; librería diffusers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; depende del encoder de texto del modelo base) |
| Tipos de cuantizacion | no disponible para el LoRA; los previews usan Z-Image-Turbo Q8 |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA que se aplican sobre el modelo de difusión Z-Image y su variante Z-Image-Turbo, ambos de Tongyi-MAI. La técnica LoRA congela los pesos del modelo base e introduce matrices de bajo rango entrenadas para una identidad concreta; en este caso, cada adaptador se asocia a un disparador textual único con prefijo "vrtl" (por ejemplo, "vrtlAlexandraChando"). El autor indica que el método de captioning empleado hace que términos genéricos como "woman" o "1girl" no activen la identidad, por lo que es obligatorio usar el nombre completo con el disparador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable a difusión en este contexto) ni innovaciones técnicas más allá del esquema de disparadores. Los previews documentados se generaron con Z-Image-Turbo Q8, sampler Euler, scheduler beta, 9 pasos, CFG 1 y auraflow 6, lo que da una referencia concreta de configuración de inferencia reproducible.

## Capacidades

- Generación texto-a-imagen de retratos e identidades concretas mediante LoRA sobre Z-Image y Z-Image-Turbo.
- Activación por disparador textual obligatorio: nombre completo más "vrtlxxxx" (por ejemplo, "Alba Baptista (vrtlalbabaptista) in a swimming pool").
- Soporte de múltiples disparadores en una misma LoRA (vrtlxx, vrtlyy) y un disparador combinado "vrtlMain" que agrega todos los triggers.
- Control de género en el prompt para nombres ambiguos (por ejemplo, "Alex Jones").
- Posibilidad de omitir el nombre real cuando el conocimiento interno del modelo es deficiente o está censurado (casos como "Sandy Cheeks" o "Kate Middleton").
- Composición de escenas complejas mediante prompt detallado: vestuario, accesorios, encuadre, iluminación y fondo (los ejemplos incluyen descripciones de ropa, badges y fondo degradado).
- Compatibilidad con la librería diffusers y con el ecosistema de Z-Image.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; es un adaptador puramente generativo de imagen.

## Casos de uso

- Generación de retratos editoriales con personajes reconocibles: cargar la LoRA correspondiente y usar el disparador "vrtlxxxx" junto con una descripción de encuadre y vestuario, como en los previews del autor (primer plano, fondo degradado, ropa concreta), para producir material de ilustración o mockups.
- Creación de avatares y personajes consistentes en series: al fijar el disparador de una identidad, se mantiene la coherencia facial entre múltiples imágenes de una misma campaña o narrativa visual.
- Prototipado rápido de contenido para redes o publicaciones: con Z-Image-Turbo Q8 y 9 pasos a CFG 1, el coste de inferencia es bajo y permite iterar sobre variaciones de pose, vestuario y fondo sin reentrenar.
- Pruebas de personalización en investigación sobre difusión: el repositorio sirve como banco de LoRAs de identidades para evaluar cómo distintos disparadores y métodos de captioning afectan a la fidelidad y al sesgo del modelo base.
- Integración en pipelines de diffusers: al ser safetensors y compatible con diffusers, puede cargarse programáticamente en servicios de generación de imágenes bajo licencia Apache 2.0 para uso comercial.
- Generación de material de referencia para diseño de personajes: combinar varios disparadores ("vrtlMain") para explorar mezclas de rasgos y validar cómo responde el modelo base ante identidades compuestas.
- Evaluación de robustez ante nombres ambiguos o censurados: usar las recomendaciones del autor (añadir género, eliminar el nombre real) para medir el comportamiento del pipeline en casos límite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el LoRA en sí; depende del modelo base Z-Image/Z-Image-Turbo y de su cuantización. Los previews usan Z-Image-Turbo Q8, lo que sugiere que la variante cuantizada a 8 bits es viable en GPUs de consumo alto.
- GPU recomendadas: no disponible de forma explícita; por el uso de Q8 y 9 pasos, cabe esperar viabilidad en GPUs consumer de gama alta (RTX 4090 y similares) y en A100/H100 para lotes mayores, aunque no se confirma en la información.
- ¿Cabe en GPU consumer?: probablemente sí con Z-Image-Turbo Q8, según la configuración de previews; no confirmado para el modelo base en precisión completa.
- Opciones de despliegue: diffusers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a difusión de imagen en este formato.
- Latencia y throughput: no disponibles; la configuración de 9 pasos con CFG 1 sugiere inferencia rápida en Turbo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nphSi/Z-Image-Lora | LoRA sobre Z-Image / Z-Image-Turbo | no disponible | no disponible | apache-2.0 | Hugging Face (485.924 descargas) |
| Tongyi-MAI/Z-Image | Modelo base texto-a-imagen | no disponible | no disponible | no disponible en la información | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Variante turbo del modelo base | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para una comparación cuantitativa; la comparativa se limita a la relación adaptador-modelo base y a la licencia.

## Limitaciones y advertencias

- Dependencia estricta del disparador: usar "woman" o "1girl" no activa la identidad; es obligatorio el nombre completo con "vrtlxxxx", lo que limita la naturalidad de los prompts.
- Riesgo de resultados deficientes o censurados cuando el conocimiento interno del modelo base sobre la persona es malo o está filtrado; el autor recomienda eliminar el nombre real en esos casos.
- Nombres ambiguos requieren especificar género en el prompt para evitar confusiones.
- El repositorio es muy grande (130,8 GB) por acumular cientos de LoRAs; la descarga completa es costosa en almacenamiento y ancho de banda.
- Uso de identidades de personas reales: aunque la licencia es Apache 2.0, la generación de imágenes de celebridades plantea riesgos legales y éticos (derecho de imagen, suplantación, contenido no consentido) que la licencia no resuelve.
- No hay información sobre sesgos demográficos del conjunto de identidades, que parece muy sesgado hacia figuras femeninas del espectáculo.
- No se documentan límites de resolución, pasos máximos ni compatibilidad con otros samplers más allá de la configuración de previews (Euler, beta, 9 pasos, CFG 1, auraflow 6).
- Para producción, conviene validar la fidelidad de cada LoRA individual y la estabilidad del pipeline con la versión concreta de diffusers y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nphSi/Z-Image-Lora
- Discusiones y feedback: https://huggingface.co/nphSi/Z-Image-Lora/discussions
- Índice de LoRAs con descarga y previews: https://huggingface.co/spaces/nphSi/Lookalike-LoRA-Index
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
