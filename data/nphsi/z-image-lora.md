# nphSi/Z-Image-Lora

## Resumen

Z-Image-Lora es una colección de adaptadores LoRA (Low-Rank Adaptation) para los modelos de generación de imagen a texto Z-Image y Z-Image-Turbo, desarrollados por Tongyi-MAI (Alibaba). El repositorio, publicado por el usuario nphSi bajo licencia Apache 2.0, contiene cientos de LoRAs especializados en la generación de retratos fotorrealistas de celebridades y personajes públicos, activados mediante tokens disparadores con el prefijo "vrtl".

El modelo resuelve el problema de la personalización de identidades en modelos de difusión: en lugar de entrenar un modelo completo desde cero para cada persona, los LoRAs permiten inyectar conocimiento de identidades específicas sobre el modelo base Z-Image con un coste computacional mínimo en inferencia. El repositorio ocupa 131 GB y acumula más de 536.000 descargas, lo que indica una adopción significativa en la comunidad de generación de imágenes.

La relevancia actual radica en la combinación de una licencia permisiva (Apache 2.0), compatibilidad con la librería diffusers y un índice comunitario con descargas directas y previsualizaciones, lo que facilita su integración en pipelines de generación de imagen personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo de difusión Z-Image / Z-Image-Turbo |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base no se detalla en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no se especifica longitud de prompt máxima) |
| Tipos de cuantizacion | No disponible (las previsualizaciones usan ZI Turbo Q8, pero no se listan cuantizaciones oficiales del LoRA) |
| Idiomas soportados | No disponible (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los adaptadores LoRA se aplican sobre los modelos base Tongyi-MAI/Z-Image y Tongyi-MAI/Z-Image-Turbo, que son modelos de difusión para generación de imagen a partir de texto. La técnica LoRA congela los pesos del modelo base e introduce matrices de bajo rango entrenables en las capas de atención, lo que reduce drásticamente el número de parámetros a entrenar y el tamaño de los artefactos resultantes.

Según la model card, el autor emplea un esquema de captioning propio en el que cada identidad se asocia a un token disparador con prefijo "vrtl" (por ejemplo, "vrtlAlexandraChando"). Las previsualizaciones se generaron con el modelo Z-Image-Turbo cuantizado en Q8, sampler Euler, scheduler beta, 9 pasos, CFG 1 y AuraFlow 6. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de refuerzo o ajuste fino adicionales.

## Capacidades

- Generación de imagen a texto (text-to-image) de retratos fotorrealistas de identidades concretas mediante tokens disparadores.
- Personalización de identidad: cada LoRA inyecta el conocimiento visual de una persona o personaje específico.
- Soporte de múltiples disparadores por LoRA: combinaciones de tokens como "vrtlMain" agregan todos los disparadores de un adaptador.
- Compatibilidad con la librería diffusers y el formato safetensors.
- Control fino mediante prompts descriptivos (peinado, vestimenta, encuadre, fondo) combinados con el token de identidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o vídeo.

## Casos de uso

- Generación de retratos personalizados para proyectos creativos: usar el token "vrtlNombre" junto a un prompt descriptivo para producir retratos de una identidad concreta con control de vestuario, iluminación y encuadre.
- Creación de avatares y material de marketing: generar variaciones consistentes de una misma figura pública para campañas o prototipos visuales, aprovechando la consistencia de identidad que aporta el LoRA.
- Investigación en personalización de modelos de difusión: estudiar cómo los adaptadores de bajo rango modifican la representación de identidades en el espacio latente del modelo base.
- Integración en pipelines de diffusers: cargar el LoRA sobre Z-Image o Z-Image-Turbo en entornos Python para automatizar la generación por lotes con distintos disparadores.
- Prototipado de interfaces de generación de imagen: construir demos o espacios de Hugging Face que permitan al usuario seleccionar una identidad del índice y generar previsualizaciones.
- Evaluación comparativa de técnicas LoRA: comparar el efecto de distintos adaptadores sobre el mismo modelo base con parámetros de muestreo fijos (Euler, beta, 9 pasos, CFG 1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Z-Image/Z-Image-Turbo y de su cuantización. Las previsualizaciones se generaron con Z-Image-Turbo en cuantización Q8.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el uso de cuantización Q8 sugiere que puede ejecutarse en GPU con memoria suficiente para el modelo base cuantizado, pero no se especifican modelos concretos.
- Opciones de despliegue: diffusers (librería declarada en los tags); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión).
- Latencia y throughput: no disponibles; las previsualizaciones usan 9 pasos de muestreo con CFG 1, lo que indica una configuración de inferencia rápida.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, los LoRA de identidad para modelos de difusión (por ejemplo, adaptadores sobre SDXL o Flux) comparten la misma filosofía de adaptación de bajo rango, pero no se aportan datos de rendimiento ni especificaciones que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Lora | No disponible (LoRA sobre Z-Image) | No aplica | No disponible | Apache 2.0 | Hugging Face |
| Alternativas LoRA sobre SDXL/Flux | No disponible | No aplica | No disponible | Variable | Hugging Face |

## Limitaciones y advertencias

- Los prompts deben incluir el nombre completo del LoRA con el token "vrtl" (por ejemplo, "Alba Baptista (vrtlalbabaptista)"); términos genéricos como "woman" o "1girl" no funcionan según el autor.
- Para nombres ambiguos conviene añadir el género en el prompt (por ejemplo, "Alex Jones").
- Si el conocimiento interno del modelo base sobre una identidad es deficiente, censurado o confuso, el autor recomienda eliminar el nombre real y usar solo el disparador.
- En LoRAs con múltiples disparadores, debe usarse el token o la combinación de tokens en lugar del nombre real del personaje; "vrtlMain" combina todos los disparadores.
- El repositorio contiene retratos de personas reales y celebridades, lo que plantea riesgos de suplantación, deepfakes y uso no consentido de la imagen; la licencia Apache 2.0 no exime de las obligaciones legales sobre derechos de imagen y protección de datos.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión, especialmente en manos, texto y detalles finos.
- No se documentan sesgos específicos ni limitaciones de idioma, pero los prompts de ejemplo están en inglés.
- El tamaño del repositorio (131 GB) implica requisitos de almacenamiento considerables para descargar la colección completa.
- No se especifican restricciones adicionales de uso comercial más allá de la licencia Apache 2.0, pero el uso de imágenes de personas reales puede estar sujeto a normativa de derechos de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nphSi/Z-Image-Lora
- Índice de LoRAs con descarga directa y previsualizaciones: https://huggingface.co/spaces/nphSi/Lookalike-LoRA-Index
- Discusiones y feedback de la comunidad: https://huggingface.co/nphSi/Z-Image-Lora/discussions
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
