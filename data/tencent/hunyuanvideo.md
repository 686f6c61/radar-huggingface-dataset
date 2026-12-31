# tencent/HunyuanVideo

## Resumen

HunyuanVideo es un modelo fundacional de generación de vídeo texto-a-vídeo desarrollado por Tencent, presentado en el paper "HunyuanVideo: A Systematic Framework For Large Video Generation Model Training" (arXiv:2412.03603). Con mas de 13.000 millones de parametros, se posiciona como el mayor modelo de generación de vídeo de código abierto en el momento de su publicación, con el objetivo de reducir la brecha frente a modelos propietarios como Runway Gen-3 o Luma 1.6.

Su arquitectura combina un VAE 3D causal que comprime el espacio latente espacio-temporal, un codificador de texto basado en un modelo de lenguaje grande (MLLM) y un transformer de difusión con diseño híbrido "dual-stream a single-stream". Soporta generación unificada de imagen y vídeo, con inferencia paralela multi-GPU mediante xDiT y pesos cuantizados en FP8.

La relevancia actual radica en que permite a desarrolladores e investigadores ejecutar localmente un modelo de generación de vídeo de calidad competitiva con modelos cerrados, con ecosistema de despliegue maduro (Diffusers, ComfyUI, Gradio) y una licencia comunitaria propia de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con diseño híbrido dual-stream/single-stream sobre latente comprimido por VAE 3D causal; codificador de texto MLLM |
| Parametros totales | Más de 13.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en FP8 disponibles; precisión completa en FP16/BF16 |
| Idiomas soportados | No disponible (prompts admiten inglés; el modelo card no detalla idiomas) |
| Licencia | tencent-hunyuan-community (licencia comunitaria con cláusulas específicas) |
| Formato de pesos | PyTorch (.pt); integración en Diffusers; formato GGUF no disponible |

## Arquitectura y entrenamiento

HunyuanVideo se entrena en un espacio latente comprimido espacio-temporalmente mediante un Causal 3D VAE. Los prompts de texto se codifican con un MLLM grande y se usan como condición; el modelo generativo recibe ruido gaussiano y la condición y produce un latente que el decodificador del VAE 3D convierte en imagen o vídeo.

El bloque generativo emplea un transformer con Full Attention y un diseño híbrido "dual-stream to single-stream": en la fase dual-stream, los tokens de vídeo y de texto se procesan de forma independiente en varios bloques transformer para que cada modalidad aprenda su propia modulación sin interferencias; en la fase single-stream, los tokens de vídeo y texto se concatenan y se alimentan a los bloques siguientes para el modelado multimodal conjunto. El proceso de entrenamiento incluyó curaduría de datos, entrenamiento conjunto imagen-vídeo y una infraestructura eficiente para entrenamiento e inferencia a gran escala. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con alta calidad visual, diversidad de movimiento, alineación texto-vídeo y estabilidad.
- Generación unificada de imagen y vídeo con una sola arquitectura.
- Reescritura de prompts (prompt rewrite) para mejorar la adherencia al texto.
- Decodificación mediante VAE 3D causal a distintos formatos de salida de vídeo.
- Inferencia paralela multi-GPU mediante xDiT (sequence parallelism) para acelerar la generación.
- Soporte de tool calling y agentes: no disponible (modelo de generación de vídeo, no de conversación o razonamiento).
- Capacidades multilingües: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Producción publicitaria y marketing: generación de clips de vídeo a partir de descripciones textuales para prototipar campañas antes de la producción final, aprovechando la alineación texto-vídeo para iterar guiones rápidamente.
- Prototipado de vídeo para cine y animación: creación de storyboards animados y previos a partir de prompts para validar escenas con directores antes de rodar.
- Generación de contenido para redes sociales: clips cortos temáticos generados por lotes, con posibilidad de ajustar el estilo mediante el prompt rewrite y la condición del MLLM.
- Investigación en modelos generativos: banco de pruebas open source con más de 13.000 millones de parámetros para estudiar difusión en latente espacio-temporal, escalado de arquitecturas y entrenamiento conjunto imagen-vídeo; incluye el Penguin Video Benchmark para evaluación.
- Enriquecimiento de entornos de simulación: generación de secuencias de vídeo sintéticas para datos de entrenamiento en robótica o visión por computador, donde se requiere diversidad de movimiento.
- Creación de contenido en ComfyUI: integración en flujos de trabajo nodales para artistas técnicos que combinen HunyuanVideo con otros modelos de imagen y audio en pipelines locales.
- Evaluación comparativa de modelos de vídeo: uso como referencia open source frente a modelos cerrados en estudios de calidad mediante evaluación humana profesional.

## Benchmarks y rendimiento

Según la evaluación humana profesional reportada en el paper, HunyuanVideo supera a Runway Gen-3, Luma 1.6 y tres de los mejores modelos chinos de generación de vídeo. No se han publicado en la información disponible tablas numéricas detalladas de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros no aplicables a este tipo de modelo).

| Aspecto | HunyuanVideo | Runway Gen-3 | Luma 1.6 | Mejores modelos chinos |
|---|---|---|---|---|
| Evaluación humana profesional | Superior | Inferior | Inferior | Inferior |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 128,7 GB, correspondiente a los pesos del transformer, VAE, MLLM codificador y demás componentes. El modelo de más de 13.000 millones de parámetros requiere, en FP16/BF16, un entorno de varias GPU de gama alta; los pesos FP8 publicados el 18 de diciembre de 2024 reducen el consumo de memoria.
- GPU recomendadas: el modelo card no detalla GPUs concretas; por el tamaño y el soporte de xDiT, se orienta a configuraciones multi-GPU (A100, H100 u similares). La información disponible no confirma requisitos mínimos en tarjetas consumer.
- Cabe en GPU consumer: no confirmado en la información disponible; con pesos FP8 y cuantización podría ser posible en tarjetas de 24 GB o superiores, pero el dato no está documentado.
- Opciones de despliegue: script de inferencia en línea de comandos del repositorio oficial, servidor Gradio, Diffusers, ComfyUI, inferencia paralela multi-GPU con xDiT y variante FP8.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo card indica que la inferencia con xDiT escala en velocidad al añadir GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo | Más de 13.000 M | No disponible | Superior a Runway Gen-3 y Luma 1.6 en evaluación humana | tencent-hunyuan-community | Pesos y código abiertos en HF y GitHub |
| Runway Gen-3 | No disponible | No disponible | Inferior en evaluación humana del paper | Propietaria | API/servicio cerrado |
| Luma 1.6 | No disponible | No disponible | Inferior en evaluación humana del paper | Propietaria | API/servicio cerrado |
| Mejores modelos chinos de vídeo (3) | No disponible | No disponible | Inferiores en evaluación humana del paper | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como modelo entrenado con datos a gran escala, puede reflejar sesgos de los datos de entrenamiento.
- Riesgo de alucinación: presente en el sentido de que la generación puede no ajustarse fielmente a prompts complejos o produzca artefactos visuales; el prompt rewrite mitiga parcialmente la alineación texto-vídeo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; los ejemplos y la documentación usan prompts en inglés.
- Restricciones de licencia: la licencia tencent-hunyuan-community no es una licencia permisiva estándar (tipo Apache o MIT); incluye cláusulas específicas que deben revisarse antes de uso comercial en producción.
- Caveats para producción: los requisitos de memoria son elevados (repositorio de 128,7 GB), lo que exige infraestructura multi-GPU; no hay GGUF ni cuantizaciones de bajo bit documentadas; la latencia de generación de vídeo de 720p es costosa y no se han publicado cifras de throughput realizadas de forma independiente.
- El modelo es text-to-video puro en esta versión; la variante image-to-video se publica en un repositorio separado (HunyuanVideo-I2V).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/HunyuanVideo
- Paper principal: https://arxiv.org/abs/2412.03603
- Paper citado en tags: https://arxiv.org/abs/2405.07719
- Repositorio en GitHub: https://github.com/Tencent/HunyuanVideo
- Página del proyecto: https://aivideo.hunyuan.tencent.com
- Penguin Video Benchmark: https://github.com/Tencent/HunyuanVideo/blob/main/assets/PenguinVideoBenchmark.csv
- Pesos FP8: https://huggingface.co/tencent/HunyuanVideo/blob/main/hunyuan-video-t2v-720p/transformers/mp_rank_00_model_states_fp8.pt
- Documentación de Diffusers: https://huggingface.co/docs/diffusers/main/api/pipelines/hunyuan_video
- xDiT (inferencia paralela): https://github.com/xdit-project/xDiT
- HunyuanVideo-I2V: https://github.com/Tencent/HunyuanVideo-I2V
