# ToRealU/MultiLive

## Resumen

MultiLive es un modelo de generación de vídeo multi-vista desarrollado por el equipo VAST-AI-Research (publicado bajo el identificador ToRealU/MultiLive en Hugging Face). Su propuesta principal es generar vídeos sincronizados desde múltiples cámaras a partir de texto y condiciones de cámara (y opcionalmente condiciones de acción), todo ello en solo 4 pasos de eliminación de ruido. La técnica clave es la destilación on-policy de dos priors aprendidos por separado —un prior de vídeo y otro de multi-vista— en un único generador, sin necesidad de disponer de datos de entrenamiento de vídeo multi-vista.

El modelo se construye sobre los backbones de la familia Wan de Alibaba: Wan2.1-T2V-1.3B y Wan2.2-TI2V-5B, dos modelos de difusión para texto-a-vídeo. MultiLive añade la capacidad multi-vista (2, 4 u 8 vistas) manteniendo resoluciones de 832×480 y secuencias de 81 o 33 fotogramas. Es relevante porque aborda uno de los cuellos de botella clásicos de la generación multi-vista: la escasez de datos multi-cámara etiquetados, resolviéndolo mediante destilación en lugar de recolección masiva de datos.

La ficha se publica con licencia Apache-2.0 y el repositorio ocupa 16,8 GB, repartidos entre dos checkpoints en formato BF16 safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (backbone Wan: Wan2.1-T2V-1.3B y Wan2.2-TI2V-5B) con destilación on-policy |
| Parametros totales | 1.3B (variante t2mv) y 5B (variante ta2mv) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | BF16 safetensors (no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

MultiLive emplea una arquitectura de difusión para generación de vídeo construida sobre los backbones Wan2.1-T2V-1.3B-Diffusers y Wan2.2-TI2V-5B-Diffusers. El componente diferencial es el esquema de destilación on-policy: en lugar de entrenar directamente con pares de vídeo multi-vista (datos escasos), se aprenden por separado un prior de vídeo (texto-a-vídeo) y un prior de multi-vista, y luego se destilan ambos en un único generador. El resultado es un modelo que produce vídeos sincronizados desde 2, 4 u 8 vistas en 4 pasos de denoising, lo que reduce drásticamente el coste de inferencia frente a los métodos de difusión estándar con decenas de pasos.

Los codificadores VAE y T5 se cargan automáticamente desde los repositorios Diffusers de Wan-AI en tiempo de inferencia, por lo que no forman parte de los checkpoints publicados. El entrenamiento admite FSDP multi-GPU según el repositorio de GitHub. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (en un modelo de difusión estos conceptos no aplican del mismo modo).

## Capacidades

- Generación de texto a vídeo multi-vista sincronizado (2, 4 u 8 vistas) a 832×480 y 81 o 33 fotogramas.
- Generación condicionada por cámara: admite cámaras procedurales en órbita y configuraciones de rig personalizadas.
- Generación texto + acción a vídeo multi-vista (variante ta2mv sobre Wan2.2-TI2V-5B), con secuencias de acción personalizables.
- Inferencia en 4 pasos de denoising, lo que permite tiempos de generación reducidos.
- Destilación de priors de vídeo y multi-vista en un único generador sin datos multi-vista de entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento textual ni multilingüismo (es un modelo de vídeo, no de lenguaje).

## Casos de uso

- Generación de contenido inmersivo para VR/AR: el modelo produce 2, 4 u 8 vistas sincronizadas de una misma escena, lo que permite alimentar visores estereoscópicos o de campo amplio sin post-procesado de alineación entre cámaras.
- Previsualización de escenas para cine y animación: a partir de un guion textual y una trayectoria de cámara, se obtienen 81 fotogramas multi-vista a 832×480 útiles como previsualización o animatic antes del render final.
- Simulación de datos para entrenamiento de percepción robótica: la variante ta2mv permite generar secuencias condicionadas por acciones, útil para aumentar datasets de manipulación con múltiples puntos de vista.
- Prototipado rápido de anuncios y vídeo social: la inferencia en 4 pasos y las resoluciones moderadas permiten iterar sobre variantes de cámara y texto con coste computacional bajo.
- Investigación en destilación de modelos de difusión: el código y los checkpoints permiten reproducir el esquema on-policy de destilación de priors y extenderlo a otras tareas multi-vista.
- Evaluación de modelos de percepción multi-cámara: los vídeos generados con vistas sincronizadas sirven como banco de pruebas sintético para algoritmos de reconstrucción 3D, SLAM o seguimiento multi-cámara.
- Generación de fondos y planos para motores de juego: vistas sincronizadas de una escena pueden emplearse como texturas de fondo o vídeos de referencia para shaders y skyboxes animados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint t2mv (1.3B, 3,2 GB en BF16) requiere aproximadamente 6-10 GB de VRAM en BF16 con overhead de VAE y T5; el checkpoint ta2mv (5B, 12,8 GB en BF16) requiere aproximadamente 20-24 GB en BF16.
- GPU recomendadas: A100 40/80 GB o H100 para la variante 5B en BF16; RTX 4090 (24 GB) puede ejecutar la variante 5B en BF16 ajustada y la 1.3B con holgura.
- Cabe en GPU de consumo: la variante 1.3B cabe en RTX 4090, RTX 4080 y GPUs de 12 GB o más; la variante 5B requiere 24 GB o cuantización adicional no documentada.
- Opciones de despliegue: el repositorio oficial de GitHub (VAST-AI-Research/MultiLive) con scripts de ejemplo (`examples/t2mv/run_example.sh`, `examples/ta2mv/run_example.sh`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no de difusión de vídeo).
- Latencia y throughput estimados: no disponibles; la inferencia en 4 pasos de denoising reduce el coste frente a difusión estándar, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultiLive (t2mv) | 1.3B | 81f, 832×480, 2/4/8 vistas | Difusión destilada multi-vista | Apache-2.0 | Hugging Face + GitHub |
| MultiLive (ta2mv) | 5B | 81f, 832×480, 4 vistas | Difusión destilada texto+acción | Apache-2.0 | Hugging Face + GitHub |
| Wan2.1-T2V-1.3B | 1.3B | Texto a vídeo de una vista | Difusión texto-a-vídeo | Apache-2.0 | Hugging Face |
| Wan2.2-TI2V-5B | 5B | Texto/imagen a vídeo de una vista | Difusión texto/imagen-a-vídeo | Apache-2.0 | Hugging Face |

MultiLive se diferencia de los Wan base en que añade generación multi-vista sincronizada y reduce la inferencia a 4 pasos, a costa de no ser un modelo generalista de una sola vista. No se dispone de comparativas con otros modelos multi-vista (como CAT3D, SV3D o similares) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Wan, hereda los sesgos de los datos de entrenamiento de esos backbones.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar contenido incoherente o físicamente implausible en escenas complejas, especialmente con muchas vistas.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; las condiciones de texto están limitadas por el codificador T5 de Wan.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los backbones Wan y los codificadores cargados en inferencia tienen sus propias licencias que deben respetarse.
- Caveat de producción: el modelo se publica con 0 descargas y 0 likes en el momento de la ficha, lo que sugiere que es un lanzamiento reciente y poco validado por la comunidad; conviene verificar la calidad de los vídeos generados antes de integrarlo en pipelines de producción.
- El repositorio ocupa 16,8 GB y requiere descargar además los VAE y T5 de Wan-AI, lo que incrementa el espacio en disco y el tiempo de configuración.
- No se documentan cuantizaciones alternativas (GGUF, INT8, FP8) que permitan ejecutar la variante 5B en GPUs de consumo con menos de 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToRealU/MultiLive
- Página del proyecto: https://vast-eden.ai/?p=multilive
- Repositorio de código: https://github.com/VAST-AI-Research/MultiLive
- Backbone Wan2.1-T2V-1.3B-Diffusers: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Backbone Wan2.2-TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Cita (BibTeX): Niu, Yifan; Sun, Yang-Tian; Feng, Haoran; Sheng, Lu; Cao, Yan-Pei; Huang, Zehuan (2026). MultiLive: On-Policy Distillation of Video and Multi-View Priors for Multi-View Video Generation.
