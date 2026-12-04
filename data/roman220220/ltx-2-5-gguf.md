# roman220220/LTX-2.5-GGUF

## Resumen

LTX-2.5 es un modelo de generación de vídeo a partir de texto e imagen desarrollado por Lightricks, sucesor de la familia LTX-Video. Esta ficha concreta, roman220220/LTX-2.5-GGUF, no es el modelo original sino una conversión a formato GGUF realizada por un tercero (el usuario roman220220) para su uso con stable-diffusion.cpp, lo que permite ejecutar el modelo en hardware más modesto mediante cuantización.

El modelo base cuenta con aproximadamente 13.100 millones de parámetros (13,1 B) en sus pesos safetensors originales, una cifra considerable para un modelo de difusión de vídeo. El repositorio GGUF ocupa 112,1 GB, lo que refleja la inclusión de múltiples niveles de cuantización. La licencia es la LTX-2.x Community License Agreement, y el acceso está restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en que democratiza el acceso a un modelo de vídeo de gran tamaño al ofrecer pesos cuantizados compatibles con stable-diffusion.cpp, una alternativa ligera a los entornos de inferencia más pesados. No obstante, al tratarse de una conversión no oficial con cero descargas y cero likes en el momento de redactar esta ficha, debe evaluarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (detalles de la arquitectura interna no disponibles) |
| Parámetros totales | 13.115.791.408 (13,1 B) según safetensors del modelo base |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Múltiples niveles GGUF (el repo ocupa 112,1 GB; niveles concretos no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | LTX-2.x Community License Agreement |
| Formato de pesos | GGUF (conversión de los safetensors originales) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Lightricks/LTX-2.5. Por la naturaleza del pipeline (text-to-video) y la familia a la que pertenece, se trata de un modelo de difusión orientado a la generación de vídeo, pero no se especifican en la información proporcionada detalles sobre el tipo de transformer, el mecanismo de atención, el número de tokens de entrenamiento ni la composición del dataset.

Tampoco se dispone de datos sobre si hubo RLHF, DPO u otras etapas de alineación, ni sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal. Esta ficha GGUF es una conversión de terceros: el autor roman220220 ha transformado los pesos originales a formato GGUF para stable-diffusion.cpp, sin que se documenten en la información disponible los detalles del proceso de conversión ni posibles pérdidas de calidad asociadas.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), según el pipeline declarado.
- Generación de vídeo a partir de imagen (image-to-video), según las etiquetas del repositorio.
- Ejecución mediante stable-diffusion.cpp, lo que facilita el despliegue en entornos ligeros.
- Cuantización en formato GGUF para reducir requisitos de memoria.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales (thinking, audio, etc.), dado que es un modelo generativo de vídeo y no un modelo de lenguaje.

## Casos de uso

- Prototipado rápido de vídeo generativo: usar stable-diffusion.cpp con los pesos GGUF para generar clips de prueba en estaciones de trabajo sin GPU de gama alta, aprovechando la cuantización para reducir la huella de memoria.
- Creación de contenido para redes sociales: generar clips cortos a partir de descripciones textuales o imágenes de referencia, integrando el modelo en un flujo de postproducción ligero.
- Previsualización de storyboards: convertir guiones o bocetos en vídeo preliminar para validar ideas antes de producir con herramientas de mayor calidad.
- Animación de imágenes fijas: emplear la modalidad image-to-video para dar movimiento a ilustraciones o fotografías en proyectos creativos.
- Investigación en modelos de difusión de vídeo: servir como punto de partida cuantizado para experimentar con inferencia en hardware limitado y comparar la calidad frente a los pesos originales.
- Despliegue en entornos con recursos restringidos: al ser GGUF y compatible con stable-diffusion.cpp, permite ejecutar el modelo en máquinas sin los entornos de inferencia habituales para modelos de vídeo de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El modelo base tiene 13,1 B de parámetros; en cuantizaciones de 8 bits cabría esperar del orden de 13-15 GB solo para pesos, y en 4 bits del orden de 7-9 GB, pero estos cálculos son orientativos y no proceden de la información proporcionada.
- GPU recomendadas: no disponible en la información. Por tamaño, una GPU consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) podría ser candidata en cuantizaciones bajas, pero no se confirma.
- ¿Cabe en GPU consumer? No confirmado; depende del nivel de cuantización elegido, que no se detalla.
- Opciones de despliegue: stable-diffusion.cpp (según las etiquetas del repositorio). Otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-GGUF (esta ficha) | 13,1 B (base) | No disponible | GGUF | LTX-2.x Community License | Gated en Hugging Face |
| Lightricks/LTX-2.5 (original) | 13,1 B | No disponible | Safetensors | LTX-2.x Community License | Hugging Face (base) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con otras alternativas concretas de generación de vídeo en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: se trata de un repositorio de terceros (roman220220), no del modelo original de Lightricks; no hay garantía de fidelidad respecto a los pesos oficiales.
- Cero descargas y cero likes en el momento de la ficha: sin validación comunitaria que respalde su calidad o funcionamiento.
- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face, lo que puede limitar la automatización de descargas.
- Licencia LTX-2.x Community License Agreement: es necesario revisar sus términos para uso comercial, ya que no es una licencia de código abierto estándar y puede imponer restricciones.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe en las indicaciones de texto.
- Riesgo de artefactos y alucinaciones visuales: inherente a los modelos de difusión de vídeo, aunque no se documentan sesgos concretos en la información disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de la degradación que pueda introducir la cuantización.
- Tamaño del repositorio elevado (112,1 GB): requiere espacio de almacenamiento considerable y una descarga larga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/roman220220/LTX-2.5-GGUF
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- stable-diffusion.cpp (herramienta de inferencia indicada en las etiquetas): no se proporciona URL en la información disponible.
- Paper, blog o demo oficiales: no disponibles en la información proporcionada.
