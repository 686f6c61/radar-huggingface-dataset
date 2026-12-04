# polaper/sana-0.6b-maximalist-teacher

## Resumen

SANA 0.6B Maximalist Style (Teacher) es un modelo de generación de imágenes texto-a-imagen obtenido mediante la fusión permanente de un LoRA de estilo maximalista (checkpoint `step_1600`, escala 1.55) sobre el modelo base `Efficient-Large-Model/Sana_Sprint_0.6B_1024px_teacher_diffusers`. Lo publica el usuario polaper bajo licencia Apache 2.0 y se distribuye en formato diffusers/safetensors con 591.876.896 parámetros.

El modelo resuelve un problema muy concreto: aplicar de forma consistente un estilo visual recargado y saturado sin necesidad de cargar adaptadores adicionales ni de usar palabras de activación (trigger words). Cualquier prompt genera la salida en ese estilo, lo que simplifica el despliegue en pipelines de producción donde no se quiere gestionar LoRA por separado.

Es relevante dentro del ecosistema SANA por su eficiencia: el modelo base SANA está diseñado para inferencia rápida en resoluciones de 1024 px con un autoencoder DC-AE de compresión 32×. Esta variante "teacher" está pensada para 20 pasos de inferencia con `guidance_scale` de 4.5, y convive con una versión "sprint" de 2 a 4 pasos y con el LoRA independiente del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (SANA) con autoencoder DC-AE de compresion 32x |
| Parametros totales | 591.876.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; resolucion nativa 1024 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible (los prompts se procesan via text encoder del pipeline SanaPipeline) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers, `SanaPipeline`) |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos: se parte del checkpoint teacher de SANA Sprint 0.6B a 1024 px y se le incorpora de forma permanente un LoRA de estilo maximalista entrenado hasta el paso 1600, aplicado con `lora_scale=1.55`. El resultado es un único conjunto de pesos que reproduce el efecto del adaptador sin cargarlo en tiempo de inferencia. La arquitectura subyacente es la de SANA: un transformer de difusión con atención eficiente y un autoencoder DC-AE con factor de compresión 32×, que reduce el coste computacional frente a autoencoders convencionales.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de estilo ni si hubo etapas de RLHF o DPO (no aplicables habitualmente en modelos de difusión, pero no confirmado). La model card remite a los ADR del repositorio del autor (en concreto el ADR-0005) para los detalles del proceso de fusión y del ajuste de escala.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 píxeles a partir de prompts en lenguaje natural.
- Aplicación automática y consistente de un estilo maximalista (textura saturada, composición recargada) sin trigger word ni adaptadores externos.
- Inferencia en 20 pasos con `guidance_scale=4.5` según el ejemplo oficial de uso.
- Integración directa con la librería `diffusers` mediante `SanaPipeline`.
- Compatibilidad con el ecosistema del modelo base SANA Sprint (misma familia de pipelines y utilidades).
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento (no aplicables a un modelo texto-a-imagen).

## Casos de uso

- Generación de ilustraciones de estilo maximalista para portadas, carteles y material editorial: el estilo queda fijado en los pesos, de modo que basta con describir el contenido y el modelo aplica la estética de forma uniforme en toda la tirada.
- Creación de assets para videojuegos o aplicaciones con identidad visual saturada: al no requerir LoRA adicional, el pipeline de generación por lotes es más simple y consume menos VRAM en carga de adaptadores.
- Prototipado rápido de conceptos visuales en estudios de diseño: con 20 pasos y 0.6B de parámetros, la iteración es más barata que con modelos de difusión de mayor tamaño.
- Generación de fondos y texturas decorativas para webs o presentaciones: el sesgo hacia textura densa y color saturado encaja con este tipo de material.
- Pruebas A/B de estilos en investigación: sirve como referencia "teacher" frente a la variante sprint de 2 a 4 pasos del mismo autor para comparar calidad y latencia.
- Fine-tuning posterior sobre un estilo propio: al ser una fusión completa en safetensors y con licencia Apache 2.0, se puede usar como punto de partida para nuevos ajustes sin arrastrar la gestión de un LoRA separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 591.876.896 parámetros en bfloat16, los pesos ocupan aproximadamente 1,2 GB, a lo que hay que sumar el text encoder y el autoencoder del pipeline SanaPipeline.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo debería caber en GPUs de consumo con suficiente VRAM para el pipeline completo; no se confirma una cifra concreta.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo (0.6B), aunque no hay cifra oficial de VRAM total del pipeline.
- Opciones de despliegue: `diffusers` con `SanaPipeline` (método documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / contexto | Estilo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| polaper/sana-0.6b-maximalist-teacher | 591.876.896 | 1024 px, 20 pasos | Maximalista fusionado | Apache 2.0 | Hugging Face (14 descargas) |
| polaper/sana-0.6b-maximalist-sprint | no disponible | 1024 px, 2-4 pasos | Maximalista fusionado | no disponible | Hugging Face |
| polaper/sana-0.6b-maximalist-lora | no disponible (adaptador LoRA) | 1024 px | Maximalista como LoRA | no disponible | Hugging Face |
| Efficient-Large-Model/Sana_Sprint_0.6B_1024px_teacher_diffusers | ~0.6B | 1024 px | Sin estilo especifico | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar calidad de imagen frente a estas alternativas.

## Limitaciones y advertencias

- El modelo base SANA 0.6B con DC-AE 32× no renderiza texto complejo legible; los prompts con cartelería o tipografía densa producirán resultados defectuosos.
- La fusión a escala 1.55 orientada a estilo permanente puede introducir textura muy saturada y deformaciones en prompts de cartelería densa, según advierte el propio autor (ADR-0005).
- El estilo maximalista se aplica siempre, incluso cuando el prompt pide una estética sobria o minimalista; no es posible desactivarlo sin cambiar de modelo.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías, objetos o composiciones incoherentes, especialmente con prompts ambiguos.
- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base entrenado con datos no especificados, puede heredar sesgos de representación de ese dataset.
- Idiomas soportados: no disponibles; no se confirma el comportamiento con prompts en castellano.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene verificar la licencia del modelo base y del text encoder asociado al pipeline.
- El repositorio tiene muy poca tracción (14 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validación externa de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/polaper/sana-0.6b-maximalist-teacher
- Repositorio del proyecto (código, pipeline y ADRs): https://github.com/AlPeFe/sana-style-project
- Versión rápida (2-4 pasos): https://huggingface.co/polaper/sana-0.6b-maximalist-sprint
- LoRA independiente: https://huggingface.co/polaper/sana-0.6b-maximalist-lora
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_teacher_diffusers
