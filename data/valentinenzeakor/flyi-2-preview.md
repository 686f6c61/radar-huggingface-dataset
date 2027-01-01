# valentinenzeakor/flyI-2-preview

## Resumen
MAGI-2 Preview es un modelo de generación unificada de audio y vídeo de 114B parámetros con arquitectura de mezcla de expertos (MoE) que activa solo 6B parámetros por token. Desarrollado por Sand.ai, el modelo genera clips de 10 segundos de duración a partir de texto (T2V) o de texto más una imagen fija (I2V), produciendo simultáneamente la pista de audio sincronizada que se multiplexa en el archivo de salida.

El modelo resuelve el problema de la generación conjunta y sincronizada de vídeo y audio de alta fidelidad, una tarea que tradicionalmente requería pipelines separados. Su relevancia actual radica en su enfoque de eficiencia computacional: pese a sus 114B parámetros totales, el diseño MoE permite activar únicamente 6B por token, reduciendo el coste de inferencia. La generación se realiza en dos etapas: `magi2_preview` desruidiza el clip a baja resolución y `magi2_refiner` lo eleva hasta 1080p.

La ficha corresponde al repositorio `valentinenzeakor/flyI-2-preview`, que replica la model card de MAGI-2 Preview de Sand.ai. El tamaño del repositorio es de 306,7 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), MagiMoE |
| Parametros totales | 114B |
| Parametros activos | 6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
MAGI-2 Preview se basa en una arquitectura de mezcla de expertos denominada MagiMoE, co-diseñada junto con el sistema de entrenamiento y el pipeline de datos. El diseño activa 6B parámetros por token de un total de 114B, lo que permite escalar la generación de vídeo manteniendo un coste de inferencia contenido. El modelo se presenta como un sistema unificado de generación de audio y vídeo, con sincronización entre ambas modalidades.

El proceso de generación es en dos etapas: una primera etapa de desruido a baja resolución (`magi2_preview`) y una segunda de refinado hasta 1080p (`magi2_refiner`). La model card no proporciona detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La información técnica ampliada se remite al blog de Sand.ai.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación conjunta de vídeo y audio sincronizado (audio-video generation), con la pista de audio multiplexada en el archivo de salida.
- Generación en dos etapas con refinado hasta 1080p.
- Clips de 10 segundos de duración (única duración soportada actualmente).
- Soporte de las modalidades text-to-audio-video, image-to-audio-video e image-text-to-audio-video según las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Producción de clips publicitarios cortos: el modelo puede generar un vídeo de 10 segundos a 1080p con audio sincronizado a partir de una descripción textual, adecuado para anuncios en redes sociales donde el audio integrado es un requisito.
- Animación de imágenes fijas (I2V): a partir de una fotografía o ilustración, el modelo genera movimiento y audio ambiente, útil para crear contenido animado rápidamente sin grabación.
- Prototipado de escenas para cine o animación: la generación de clips de 10 segundos permite previsualizar escenas con sonido antes de la producción final.
- Generación de contenido educativo: creación de vídeos breves con narración o sonido sincronizado para materiales formativos, reduciendo el tiempo de postproducción.
- Publicación en redes sociales con requisitos de audio: el modelo entrega el archivo final con audio multiplexado, lo que simplifica el flujo de publicación al evitar el montaje separado.
- Exploración de prompts visuales: investigadores y creadores pueden iterar rápidamente sobre descripciones para evaluar la coherencia audio-vídeo del modelo en un entorno de 10 segundos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: NVIDIA Hopper, 8 GPU por inferencia.
- No cabe en GPU de consumo: requiere un entorno de 8 GPU Hopper.
- Opciones de despliegue: imagen Docker `sandai/magi-2-preview` (con etiqueta por commit), instalación desde código fuente con Python 3.12 y CUDA reciente, y dependencias MagiAttention y MagiCompiler.
- Requiere `ffmpeg` en el `PATH` para multiplexar el audio; sin él, el vídeo se escribe sin sonido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Generacion audio-video |
|---|---|---|---|---|---|
| MAGI-2 Preview | 114B | 6B | no disponible | Apache 2.0 | Si |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La duración del clip está fija en 10 segundos; no se soportan otras duraciones actualmente.
- Requiere un entorno de 8 GPU Hopper, lo que limita su despliegue a infraestructura de alto coste.
- No hay información publicada sobre sesgos conocidos, idiomas soportados ni riesgo de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio original de Sand.ai.
- El repositorio `valentinenzeakor/flyI-2-preview` tiene 0 descargas y 0 likes, por lo que se recomienda verificar su correspondencia con el modelo oficial `sand-ai/MAGI-2-preview` antes de usarlo en producción.
- La model card no detalla la composición de datos ni el número de tokens de entrenamiento, lo que impide evaluar la cobertura léxica o los sesgos del modelo.
- Sin `ffmpeg` instalado, la salida pierde el audio; es una dependencia operativa crítica.

## Enlaces
- Repositorio en Hugging Face (copia): https://huggingface.co/valentinenzeakor/flyI-2-preview
- Repositorio oficial: https://huggingface.co/sand-ai/MAGI-2-preview
- Blog técnico: https://sand.ai/blog/magi-2-preview
- Web de Sand.ai: https://sand.ai
- Twitter de Sand.ai: https://x.com/SandAI_HQ
- Imagen Docker: https://hub.docker.com/r/sandai/magi-2-preview
- MagiAttention: https://github.com/SandAI-org/MagiAttention
- MagiCompiler: https://github.com/SandAI-org/MagiCom
