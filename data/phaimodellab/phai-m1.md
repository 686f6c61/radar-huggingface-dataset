# PhaiModelLab/Phai-M1

## Resumen

Phai-M1 es un modelo de generación de vídeo desarrollado por PhaiModelLab mediante un ajuste supervisado (SFT) sobre el modelo base Lightricks/LTX-2.5. El modelo parte de una arquitectura de difusión para text-to-video y se ha post-entrenado con más de 150 horas de clips de vídeo, con el objetivo de mejorar la adaptabilidad en tareas de razonamiento visual (VR), imagen-a-vídeo (I2V) y texto-a-vídeo (T2V). Su propuesta diferencial es ampliar la cobertura de estilos visuales en los que el modelo base era más débil, concretamente animación 3D china, animación 2D china y CG estilizado.

El modelo se distribuye a través de Hugging Face con la librería diffusers y un repositorio de 127,2 GB, lo que refleja un conjunto de pesos de gran tamaño (los nombres de fichero de la model card apuntan a una variante de 22B parámetros en bf16). Se publica como un reemplazo directo de los pesos del transformador de difusión de LTX-2.5, de modo que puede integrarse en cualquier pipeline existente que ya utilice el modelo base sin cambiar el resto del flujo.

Es relevante ahora porque demuestra un patrón habitual en el ecosistema open source: modelos de difusión de vídeo ajustados por terceros sobre bases potentes para especializarse en dominios estilísticos concretos. La información pública disponible es limitada en cuanto a licencia, benchmarks y especificaciones detalladas, por lo que esta ficha marca explícitamente los datos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo (post-entrenado desde Lightricks/LTX-2.5) |
| Parámetros totales | 22B (según nomenclatura de pesos "22b-dev-transformer-bf16.safetensors"; no confirmado en la model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos publicados se referencian en bf16) |
| Idiomas soportados | en, zh, ar (según metadatos de la model card) |
| Licencia | la misma que el modelo base LTX-2.5; consultar LICENSE del repositorio (no se especifica el identificador exacto) |
| Formato de pesos | safetensors (fichero "Phai-M1-22b-dev-transformer-bf16.safetensors") |

## Arquitectura y entrenamiento

Phai-M1 es un ajuste supervisado (SFT) del modelo de difusión de vídeo LTX-2.5. No se describe una arquitectura nueva: se hereda la del modelo base y se sustituyen los pesos del transformador de difusión. La model card no detalla el número de parámetros del transformador ni la arquitectura interna (atención, variantes de difusión, etc.); solo se infiere un tamaño de 22B a partir del nombre de los ficheros de pesos publicados.

El post-entrenamiento se realizó sobre clips de vídeo que suman más de 150 horas, con una distribución aproximada de tareas del 20 % de razonamiento visual, 30 % de imagen-a-vídeo y 50 % de texto-a-vídeo. Los conjuntos de I2V y T2V se enriquecieron selectivamente con ejemplos de animación 3D china, animación 2D china y CG estilizado para ampliar la cobertura estética. El autor indica que este enriquecimiento busca cubrir características visuales como el lenguaje de diseño, la textura de renderizado, las paletas de color y la expresión cinematográfica, y aclara que se trata de áreas de soporte previstas en el diseño de datos y no de mejoras de rendimiento medidas. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de vídeo a partir de texto (T2V), con descripciones textuales como condición de generación.
- Generación de vídeo a partir de imagen (I2V), usando imágenes de referencia y condiciones asociadas para extender contenido estático a secuencias dinámicas.
- Razonamiento visual (VR): supervisión orientada a comprensión y razonamiento visual dentro del pipeline de generación.
- Cobertura estilística ampliada hacia animación 2D y 3D china y CG estilizado.
- Soporte multilingüe de prompts en inglés, chino y árabe según los metadatos de idioma.
- Integración como reemplazo directo de los pesos del transformador de difusión en flujos que ya usan LTX-2.5.
- Mejora de prompts mediante instrucciones de "prompt enhancement" incluidas en el repositorio.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Producción de animación 2D y 3D china: el modelo se ha enriquecido específicamente con este tipo de contenido, por lo que es adecuado para generar secuencias con estéticas de animación asiática en pipelines de previsualización o storyboards.
- Creación de vídeo publicitario con CG estilizado: permite generar clips con lenguaje de diseño y paletas de color coherentes con una dirección de arte definida, partiendo de prompts de texto o imágenes de referencia.
- Extensión de imágenes a vídeo para marketing: a partir de una imagen de producto o un keyframe, el modelo genera movimiento y continuidad temporal, útil para anuncios y contenido para redes.
- Previsualización rápida en estudios de animación: sustituyendo los pesos de LTX-2.5 en un flujo existente, los equipos pueden comparar variantes estilísticas sin rehacer el pipeline.
- Generación de vídeo de paisajes y escenas naturales: los ejemplos de la model card (tomas aéreas de terrazas de té, escenas domésticas) muestran capacidad para planos continuos con cámara en movimiento y luz ambiental.
- Contenido multilingüe para mercados de habla china y árabe: los prompts pueden formularse en en, zh o ar, lo que facilita la localización de campañas.
- Investigación en ajuste de modelos de difusión de vídeo: sirve como caso de estudio de SFT sobre una base potente para especialización estilística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente comparativas cualitativas mediante vídeos de muestra (LTX-2.5 frente a Phai-M1) para cuatro prompts, sin métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con pesos en bf16 y un tamaño aproximado de 22B, el transformador de difusión requeriría del orden de decenas de GB de VRAM solo para los pesos, además de memoria para activaciones y el resto de componentes del pipeline de vídeo.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del repositorio (127,2 GB) y los pesos en bf16, se orienta a GPUs de centro de datos (A100, H100) o configuraciones multi-GPU; no se confirma compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de pesos y del repositorio hace improbable su ejecución en GPUs de consumo sin cuantización agresiva, que no se documenta.
- Opciones de despliegue: integración vía diffusers y reemplazo de pesos en pipelines de LTX-2.5; el autor no detalla soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phai-M1 | 22B (inferido) | no disponible | T2V/I2V/VR, especializado en animación china y CG | la de LTX-2.5 | Hugging Face, diffusers |
| Lightricks/LTX-2.5 | no disponible | no disponible | T2V/I2V base | no disponible | Hugging Face |
| Otros modelos de vídeo open source de la misma categoría | no disponible | no disponible | T2V/I2V | variable | variable |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La model card no publica benchmarks cuantitativos; las comparativas con LTX-2.5 son solo cualitativas y basadas en muestras seleccionadas.
- El enriquecimiento estilístico se declara como área de soporte previsto en el diseño de datos, no como mejora de rendimiento medida; el autor lo advierte explícitamente.
- Riesgo de sesgo derivado de la sobrerrepresentación de estilos de animación china y CG en los datos de ajuste, lo que puede reducir la diversidad estilística frente al modelo base en otros dominios.
- Riesgo de alucinación visual y de incoherencias temporales inherente a los modelos de difusión de vídeo; no se documentan métricas de consistencia.
- Idiomas soportados limitados a en, zh y ar según metadatos; no se detalla la calidad por idioma.
- Licencia sujeta a la del modelo base LTX-2.5; es imprescindible revisar el fichero LICENSE del repositorio antes de un uso comercial.
- El repositorio es de gran tamaño (127,2 GB), lo que implica requisitos de almacenamiento y ancho de banda considerables.
- No se documentan límites de longitud de vídeo, resolución ni número de frames soportados.
- La fecha de creación del repositorio (2026-11-25) y la información limitada sugieren un modelo reciente con documentación aún incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/PhaiModelLab/Phai-M1
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Demo online (compute limitado): https://phai.phanthy.com/console
- Instrucciones de mejora de prompts: https://huggingface.co/PhaiModelLab/Phai-M1/blob/main/prompt_enhancement/enhancement_instructions.md
- README en chino: https://huggingface.co/PhaiModelLab/Phai-M1/blob/main/README_zh.md
- Licencia: https://huggingface.co/PhaiModelLab/Phai-M1/blob/main/LICENSE
