# Yuppie1204/WorldVerse-AR

## Resumen

WorldVerse-AR es un modelo generativo de vídeo basado en difusión desarrollado por Yuppie1204 (con el respaldo del grupo de investigación del paper arXiv 2612.39578). Se trata de un "world model" especializado en síntesis de vistas novedosas (novel-view synthesis), control preciso de cámara y generación multi-vista consistente, que parte del modelo base Wan-AI/Wan2.1-I2V-14B-720P mediante fine-tuning. Su pipeline es image-to-video: a partir de una imagen de entrada genera secuencias de vídeo coherentes con trayectorias de cámara controlables.

La variante "AR" se distingue de la versión base WorldVerse (generación bidireccional multi-paso) por ofrecer generación en streaming mediante 4 pasos de difusión, lo que la hace adecuada para aplicaciones interactivas donde la latencia importa. El modelo cuenta con aproximadamente 17,28 mil millones de parámetros y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e integración en pipelines de investigación y producción.

Su relevancia actual radica en la combinación de control de cámara explícito con coherencia entre vistas, una capacidad poco común en modelos de vídeo open source, que tradicionalmente se centran en texto-a-vídeo sin control geométrico fino. El repositorio ocupa 83,6 GB en el Hub de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (video-diffusion), fine-tuning de Wan2.1-I2V-14B-720P |
| Parametros totales | 17.283.876.416 (~17,28 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión nativa) |
| Idiomas soportados | no disponible (modelo de vídeo; sin soporte de texto multilingüe documentado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |
| Pipeline | image-to-video |
| Tamaño del repositorio | 83,6 GB |
| Modelo base | Wan-AI/Wan2.1-I2V-14B-720P |
| Generación | 4-step streaming generation |

## Arquitectura y entrenamiento

WorldVerse-AR es un modelo de difusión de vídeo obtenido mediante fine-tuning del modelo Wan2.1-I2V-14B-720P (un modelo image-to-video de 14B parámetros de Wan-AI). La arquitectura subyacente es un transformer de difusión para vídeo, con aproximadamente 17,28 B de parámetros totales, lo que sugiere que el fine-tuning añadió módulos o parámetros adicionales sobre el backbone original (posiblemente adaptadores para control de cámara y organización de vistas).

La innovación principal es la unificación de tres capacidades: control preciso de cámara, organización flexible de vistas y síntesis consistente entre vistas. La variante AR implementa generación en streaming en 4 pasos, un esquema de difusión reducida que permite generar fotogramas de forma incremental, útil para aplicaciones interactivas. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que la model card no los documenta. El paper (arXiv 2612.39578) es la referencia para detalles de entrenamiento.

## Capacidades

- Generación de vídeo image-to-video a partir de una imagen de entrada.
- Control preciso de cámara (camera control): trayectorias de cámara configurables en la generación.
- Síntesis de vistas novedosas (novel-view synthesis) y generación multi-vista consistente.
- Modelo de mundo (world model): mantiene coherencia espacial entre vistas generadas.
- Generación en streaming en 4 pasos (variante AR), orientada a baja latencia.
- Soporte de organización flexible de vistas ("Any Views To Compose, One World To Traverse").
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de vídeo, no de texto).
- No se documentan capacidades multilingües de texto; el modelo no procesa instrucciones textuales complejas como un LLM.

## Casos de uso

- Síntesis de vistas novedosas para robótica y conducción autónoma: a partir de una imagen de una escena, WorldVerse-AR puede generar vistas desde cámaras virtuales con trayectorias controladas, útil para aumentar datos de entrenamiento de sistemas de percepción o para simular sensores.
- Navegación virtual interactiva en streaming: gracias a su generación en 4 pasos, el modelo puede alimentar aplicaciones donde el usuario mueve la cámara y el vídeo se genera de forma incremental con baja latencia.
- Previsualización arquitectónica y de interiores: a partir de una foto de una estancia, generar recorridos de cámara consistentes para mostrar el espacio desde múltiples ángulos sin necesidad de modelado 3D manual.
- Generación de datos sintéticos para entrenamiento de modelos de visión: producir vídeos multi-vista etiquetados con trayectorias de cámara conocidas para tareas de profundidad, flujo óptico o reconstrucción 3D.
- Efectos visuales y postproducción: crear tomas de cámara virtuales sobre una imagen fija (parallax, órbitas, dolly) con coherencia temporal y geométrica.
- Investigación en world models: servir como base para experimentos de comprensión y predicción de dinámicas espaciales, al ser un modelo abierto con control de cámara explícito.
- Creación de contenido para realidad aumentada/virtual: generar vistas consistentes de un objeto o escena para insertarlo en entornos AR/VR con ángulos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (PSNR, LPIPS, FVD, CLIP-score u otras) ni comparaciones cuantitativas con modelos similares. Se recomienda consultar el paper arXiv 2612.39578 para resultados experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 17,28 B de parámetros en precisión nativa (fp16/bf16), se estima un mínimo de ~35 GB de VRAM solo para pesos, más memoria para activaciones y el pipeline de difusión de vídeo (que suele requerir bastante más, típicamente 40-80 GB según resolución y número de fotogramas).
- GPU recomendadas: A100 80 GB, H100 80 GB para inferencia en precisión nativa; múltiples GPUs o técnicas de offloading para GPUs de menor memoria.
- Cabe en consumer GPU: no de forma directa en GPUs de 24 GB (RTX 4090) sin cuantización u offloading agresivo; no se documentan cuantizaciones oficiales.
- Opciones de despliegue: librería diffusers (formato safetensors); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplicables a este modelo de difusión). El repositorio de GitHub del proyecto contiene instrucciones de uso.
- Latencia y throughput estimados: no disponible; la variante AR promete generación en 4 pasos, lo que reduce el coste frente a la generación bidireccional multi-paso de WorldVerse base, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| WorldVerse-AR | ~17,28 B | Image-to-video con control de cámara, 4-step streaming | Apache 2.0 | Hugging Face, ModelScope |
| WorldVerse (base) | no disponible | Image-to-video, generación bidireccional multi-paso | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1-I2V-14B-720P | ~14 B | Image-to-video 720p, modelo base | Apache 2.0 (según el Hub) | Hugging Face (Wan-AI) |
| Otros world models de vídeo open source | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con su modelo base Wan2.1-I2V-14B-720P: WorldVerse-AR añade control de cámara, síntesis multi-vista y generación en streaming a 4 pasos, a costa de un mayor número de parámetros (~17,28 B frente a ~14 B). Frente a WorldVerse base, la variante AR prioriza latencia (streaming) sobre la generación bidireccional multi-paso. No se dispone de datos de benchmarks para comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo de vídeo entrenado con datos posiblemente sesgados, puede reproducir sesgos de representación de escenas y objetos.
- Riesgo de alucinación visual: como todo modelo generativo de difusión, puede inventar geometría o detalles inconsistentes en vistas no observadas, especialmente con trayectorias de cámara amplias.
- Limitaciones de contexto o idioma: no es un modelo de texto; no procesa instrucciones en lenguaje natural complejas ni tiene soporte multilingüe documentado. El control se realiza mediante parámetros de cámara, no mediante prompts textuales ricos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de mantener avisos de licencia y atribución. Verificar las condiciones del modelo base Wan2.1 (Apache 2.0 según el Hub).
- Caveats para producción: el repositorio es de 83,6 GB, lo que implica costes de almacenamiento y descarga elevados; los requisitos de VRAM son altos (~35 GB mínimos estimados para pesos); no hay cuantizaciones oficiales publicadas; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su madurez y soporte comunitario son limitados; la fecha de creación (2026-12-24) y el arXiv 2612.39578 indican un trabajo muy reciente, con posible falta de validación independiente.
- No se documentan garantías de coherencia temporal en secuencias largas ni límites máximos de fotogramas.

## Enlaces

- Hugging Face: https://huggingface.co/Yuppie1204/WorldVerse-AR
- Hugging Face (WorldVerse base): https://huggingface.co/Yuppie1204/WorldVerse
- ModelScope: https://www.modelscope.cn/models/Yuppie1204/WorldVerse
- arXiv: https://arxiv.org/abs/2612.39578
- Project page: https://world-verse.github.io/
- GitHub: https://github.com/YuxueYang1204/WorldVerse
- Vídeo Bilibili: https://www.bilibili.com/video/BV1puUXzoEcJ
- Vídeo YouTube: https://youtu.be/TS6JEPuj6jw
- Modelo base Wan2.1-I2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P
- Dataset de demo: https://huggingface.co/datasets/Yuppie1204/WorldVerse-Demo
