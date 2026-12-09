# nphSi/Z-Image-Lora

## Resumen

Z-Image-Lora es una colección de adaptadores LoRA para modelos de difusión de texto a imagen, publicada por el usuario nphSi bajo licencia Apache 2.0. Los adaptadores se aplican sobre los modelos base Tongyi-MAI/Z-Image y Tongyi-MAI/Z-Image-Turbo, desarrollados por el equipo Tongyi de Alibaba. Su función es incorporar al modelo base la representación visual de personas concretas (principalmente actores, actrices y celebridades) mediante un disparador textual con prefijo `vrtl` seguido del nombre en minúsculas, de modo que el modelo genere retratos fotorrealistas de esos sujetos a partir de una descripción en lenguaje natural.

El repositorio tiene un tamaño de 130,5 GB, lo que refleja que contiene cientos de adaptadores individuales empaquetados en formato safetensors, cada uno entrenado para un sujeto distinto. Se distribuye con la librería diffusers y el pipeline `text-to-image`. En el momento de la consulta acumula 447.188 descargas y 179 likes, lo que lo sitúa entre los repositorios de LoRA de retratos más utilizados de la plataforma.

La relevancia actual del proyecto radica en que demuestra un flujo de trabajo reproducible de entrenamiento de LoRA sobre un modelo base reciente (Z-Image, de finales de 2025) y en que ofrece una indexación con descarga directa, previsualizaciones y metadatos a través de un Space asociado. No obstante, su naturaleza es la de un artefacto de adaptación, no la de un modelo fundacional: no aporta capacidades nuevas de generación más allá de las del modelo base sobre el que se aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo de difusión texto a imagen Z-Image |
| Parametros totales | no disponible (depende del rango y del número de adaptadores incluidos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusión) |
| Tipos de cuantizacion | los pesos se distribuyen en safetensors; las previsualizaciones se generaron con Z-Image-Turbo en Q8 |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

Cada adaptador es una LoRA estándar, es decir, un par de matrices de bajo rango que se inyectan en las capas de atención y de proyección del modelo de difusión base. El modelo base es Z-Image, un generador texto a imagen de la familia Tongyi, y su variante Turbo, optimizada para pocos pasos de muestreo. La model card no detalla el rango de las matrices, la tasa de aprendizaje, el número de pasos de entrenamiento ni la composición del dataset de imágenes utilizado para cada sujeto; esa información no está disponible.

El aspecto técnico más relevante documentado por el autor es la convención de disparadores: cada adaptador se activa escribiendo el nombre completo del sujeto seguido del identificador entre paréntesis, por ejemplo `Alba Baptista (vrtlalbabaptista)`. El autor advierte explícitamente que términos genéricos como "woman" o "1girl" no activan el LoRA debido al esquema de etiquetado empleado. Para sujetos con nombres ambiguos recomienda añadir el género al prompt, y para personajes con conocimiento interno deficiente o censurado en el modelo base sugiere eliminar el nombre real y usar solo el disparador. Cuando un adaptador agrupa varios disparadores, el token `vrtlMain` los combina todos.

## Capacidades

- Generación de retratos fotorrealistas de personas concretas mediante texto a imagen, condicionada por el disparador `vrtl` correspondiente.
- Control fino de composición, vestuario, encuadre, iluminación y fondo a través del prompt, como demuestra el prompt de previsualización incluido en la model card (plano de busto, frontal, contacto visual, fondo degradado gris oscuro).
- Compatibilidad con los modelos base Z-Image y Z-Image-Turbo, lo que permite inferencia rápida en la variante Turbo.
- Indexación con descarga directa, previsualización e información de cada adaptador a través de un Space de Hugging Face.
- No soporta tool calling, razonamiento multi-paso, agentes, visión de entrada, audio ni modo de pensamiento: es exclusivamente un adaptador de generación de imágenes.
- Capacidad multilingüe de prompts no documentada; los ejemplos publicados están en inglés.

## Casos de uso

- Producción de retratos de personajes para guiones gráficos y previsualización de reparto: el adaptador permite generar variaciones de vestuario y encuadre de un mismo rostro de forma consistente, útil en fases de preproducción audiovisual.
- Creación de avatares y material promocional para ficción: estudios pequeños pueden generar imágenes de referencia de un personaje concreto sin sesiones fotográficas, aplicando el disparador y ajustando el prompt.
- Ilustración editorial y de prensa con figuras públicas: generación de imágenes estilizadas de celebridades para acompañar piezas de opinión, con la advertencia legal correspondiente sobre derechos de imagen.
- Prototipado rápido de personajes en videojuegos y cómics: el LoRA sirve para explorar variantes de un personaje antes de encargar el arte final a un ilustrador.
- Investigación sobre sesgos y memorización en modelos de difusión: el conjunto de cientos de adaptadores permite estudiar cómo el modelo base representa rostros conocidos y qué sesgos de género, edad o etnia aparecen.
- Pruebas de pipelines de inferencia con diffusers: sirve como banco de pruebas para medir el impacto de un LoRA en latencia y calidad sobre Z-Image-Turbo en Q8, con 9 pasos, sampler Euler, scheduler beta y CFG 1.
- Demostraciones y talleres sobre entrenamiento de LoRA: el repositorio y su índice constituyen un ejemplo práctico de organización y publicación de adaptadores a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta los ajustes de inferencia usados para las previsualizaciones (Z-Image-Turbo en Q8, sampler Euler, scheduler beta, 9 pasos, CFG 1, auraflow 6) y no incluye métricas cuantitativas como FID, CLIP score o similitud facial.

## Requisitos de hardware

- El repositorio completo ocupa 130,5 GB, pero en inferencia solo se carga el adaptador concreto que se vaya a usar, cuyo tamaño individual no está documentado.
- VRAM estimada: depende del modelo base Z-Image o Z-Image-Turbo, no del LoRA; no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el autor solo indica que las previsualizaciones se generaron con la variante Turbo cuantizada en Q8.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: diffusers (librería declarada en las etiquetas del repositorio); otras opciones como ComfyUI, vLLM o TGI no están documentadas en la model card.
- Latencia y throughput: no disponibles; el uso de 9 pasos con CFG 1 en la variante Turbo sugiere un régimen de inferencia rápida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nphSi/Z-Image-Lora | Colección de LoRA sobre Z-Image | no disponible | no aplica | Apache 2.0 | Hugging Face, diffusers |
| Tongyi-MAI/Z-Image | Modelo base texto a imagen | no disponible | no aplica | no disponible en esta ficha | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Variante rápida del modelo base | no disponible | no aplica | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso de la imagen de personas reales: el repositorio reproduce rostros de celebridades y figuras públicas; su uso comercial puede infringir derechos de imagen y de publicidad según la jurisdicción, independientemente de la licencia Apache 2.0 del artefacto.
- La licencia Apache 2.0 se aplica a los pesos del adaptador, pero no exime del cumplimiento de la licencia del modelo base ni de las obligaciones legales sobre el retrato de personas.
- Dependencia estricta del disparador: sin el token `vrtl` correcto el adaptador no se activa, y el autor advierte que términos genéricos no funcionan; esto puede provocar resultados inesperados en pipelines automatizados.
- Riesgo de alucinación visual: el modelo puede generar rasgos faciales inexactos o mezclar identidades, especialmente con nombres ambiguos o personajes poco representados en el modelo base.
- Cobertura limitada y sesgada: la lista de sujetos está dominada por actrices y celebridades occidentales, con menor presencia de otras regiones y profesiones, lo que introduce un sesgo de representación.
- La model card está redactada en un registro informal y no documenta hiperparámetros de entrenamiento, composición del dataset ni evaluación cuantitativa, lo que dificulta la reproducibilidad.
- El tamaño del repositorio (130,5 GB) complica su descarga completa; conviene acceder a adaptadores individuales mediante el índice del Space asociado.
- No se documentan limitaciones de idioma en los prompts; los ejemplos están en inglés y el comportamiento con prompts en castellano no está verificado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/nphSi/Z-Image-Lora
- Índice con descarga directa y previsualizaciones: https://huggingface.co/spaces/nphSi/Lookalike-LoRA-Index
- Discusiones y soporte de la comunidad: https://huggingface.co/nphSi/Z-Image-Lora/discussions
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
