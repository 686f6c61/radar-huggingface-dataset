# nvidia/MiMo-V2.6-Flash-RL-NVFP4

## Resumen

MiMo-V2.6-Flash-RL-NVFP4 es la versión cuantizada en formato NVFP4 (punto flotante de 4 bits de NVIDIA) del modelo MiMo-V2.6-Flash-RL, desarrollado por Xiaomi MiMo y cuantizado por NVIDIA mediante su herramienta Model Optimizer. El modelo base es un lenguaje autorregresivo con arquitectura transformer optimizada de tipo Mixture-of-Experts (MoE) disperso, con 309 mil millones de parámetros totales de los cuales solo 15 mil millones se activan por token, lo que permite un coste de inferencia comparable al de un modelo denso de 15B manteniendo la capacidad de uno mucho mayor.

El problema que resuelve esta variante es el de la eficiencia de despliegue: al cuantizar pesos y activaciones a NVFP4, el tamaño en memoria se reduce drásticamente frente a la precisión original, haciendo viable ejecutar un modelo de 309B en sistemas con GPU NVIDIA Blackwell. Es relevante ahora porque combina tres capacidades muy demandadas: ventana de contexto de 1.048.576 tokens, entrada multimodal (texto, imagen, vídeo y audio) y un perfil de inferencia ligero gracias a la activación dispersa y la cuantización de 4 bits.

Está pensado para desarrolladores que necesitan modelos pre-cuantizados listos para producción en sistemas de agentes de IA, chatbots, sistemas RAG y otras aplicaciones impulsadas por IA, con despliegue mediante vLLM sobre hardware Blackwell y sistema operativo Linux. La licencia es MIT, apto para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer optimizado, MoE disperso (MiMoV2ForCausalLM) |
| Parametros totales | 309B (157.922.700.672 parámetros almacenados en safetensors tras la cuantización) |
| Parametros activos | 15B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (punto flotante de 4 bits de NVIDIA), cuantización mixta con Model Optimizer v0.48.0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repositorio: 186 GB) |

## Arquitectura y entrenamiento

El modelo base, MiMo-V2.6-Flash-RL de Xiaomi, es un modelo autorregresivo basado en una arquitectura transformer optimizada de tipo Mixture-of-Experts disperso. En un MoE, por cada token solo se activa un subconjunto de los expertos: en este caso, 15B de parámetros activos sobre un total de 309B, lo que ofrece la capacidad de un modelo de gran escala con el coste computacional por token de uno mucho menor. La variante de NVIDIA no reentrena el modelo: aplica cuantización post-entrenamiento (PTQ) de pesos y activaciones al tipo de dato NVFP4, con esquema de cuantización mixta (modelopt_mixed), de modo que algunas capas conservan mayor precisión para minimizar la pérdida de calidad.

El dataset de calibración utilizado para la cuantización es Nemotron-Post-Training-Dataset-v3 de NVIDIA, una colección de conversaciones multi-turno sobre temas diversos, generada y etiquetada de forma automatizada. Los datasets de entrenamiento y testing del modelo base no están detallados en la model card de NVIDIA (se indican como "undisclosed"); para información sobre el entrenamiento original, el RL posterior y la composición del corpus conviene consultar la model card de XiaomiMiMo/MiMo-V2.6-Flash-RL. El sufijo "RL" del modelo base sugiere un entrenamiento con aprendizaje por refuerzo posterior al preentrenamiento, aunque la model card no ofrece detalles.

## Capacidades

- Generación de texto conversacional y razonamiento en lenguaje natural, con pipeline de image-text-to-text.
- Entrada multimodal: acepta texto, imágenes (RGB), vídeo (MP4/WebM) y audio (WAV), y produce texto como salida.
- Ventana de contexto extremadamente larga: hasta 1.048.576 tokens, adecuada para recuperación y razonamiento sobre documentos extensos.
- Capacidades agénticas: la model card lo orienta explícitamente a sistemas de agentes de IA, y el benchmark de evaluación Terminal-Bench 2.1 mide la finalización de tareas agénticas en entornos de terminal.
- Seguimiento de instrucciones complejas, evaluado con IFBench (restricciones estructuradas y diversas).
- Razonamiento científico y de nivel posgrado (GPQA Diamond) y razonamiento multimodal de nivel universitario (MMMU Pro).
- Generación de código científico (SciCode) y uso general de código.
- Recuperación precisa de información en contextos largos (AA-LCR).
- Listo para inferencia optimizada con vLLM sobre GPU NVIDIA Blackwell.

## Casos de uso

- Chatbots y asistentes conversacionales multimodales: puede procesar en una misma conversación texto, imágenes, vídeo y audio, generando respuestas textuales, lo que permite construir agentes de atención que acepten capturas de pantalla, grabaciones o documentos visuales del usuario.
- Sistemas RAG sobre corpus masivos: la ventana de contexto de 1.048.576 tokens permite cargar en el prompt conjuntos de documentos muy extensos (informes técnicos, expedientes legales, bases de código) sin fragmentación agresiva, y el benchmark AA-LCR indica que se evaluó su capacidad de recuerdo fiel en contextos largos.
- Agentes de IA para tareas en terminal y automatización: Terminal-Bench 2.1 evalúa la finalización de tareas agénticas en entornos de terminal, por lo que el modelo es adecuado para asistentes de DevOps que ejecutan comandos, depuran entornos o completan flujos multi-paso.
- Asistente de programación científica y técnica: SciCode evalúa la generación de código científico, útil para pipelines de investigación que requieren traducir especificaciones científicas a código ejecutable.
- Análisis de documentos y razonamiento multimodal: MMMU Pro mide razonamiento multimodal de nivel universitario, aplicable a flujos que combinen diagramas, gráficas y texto, como análisis de documentación técnica ilustrada o revisión de material educativo.
- Despliegue eficiente de un modelo de 309B: la cuantización NVFP4 reduce el footprint de memoria, permitiendo servir el modelo en infraestructura Blackwell (por ejemplo GB300) con vLLM a un coste operativo inferior al de la precisión original, adecuado para servicios con tráfico real.
- Seguimiento de instrucciones con restricciones estrictas: IFBench evalúa el cumplimiento de restricciones estructuradas, relevante para generación de contenido con formatos y reglas fijas (plantillas, informes, salidas JSON).

## Benchmarks y rendimiento

La model card indica que el modelo se evaluó en GPQA Diamond, IFBench, MMMU Pro, SciCode, Terminal-Bench 2.1 y AA-LCR, pero no se han publicado las puntuaciones numéricas de estos benchmarks en la información disponible. Tampoco se incluyen comparativas con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 186 GB en safetensors cuantizados a NVFP4, por lo que se necesita al menos esa cantidad de memoria de GPU (o repartida entre varias GPU) más overhead de activaciones y KV cache para contexto largo.
- GPU recomendadas: exclusivamente arquitectura NVIDIA Blackwell (compatibilidad declarada); el hardware de prueba usado por NVIDIA fue Blackwell GB300.
- Consumer GPU: no cabe en GPUs de consumo habituales (una RTX 4090 con 24 GB queda muy lejos de los 186 GB requeridos); requiere servidores con múltiples GPU Blackwell (por ejemplo B200/GB300) o al menos ~192 GB de VRAM agregada.
- Sistema operativo: Linux.
- Motor de inferencia: vLLM (motor de aceleración declarado); no se menciona soporte para llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Multimodal | Cuantizacion | Licencia |
|---|---|---|---|---|---|---|
| MiMo-V2.6-Flash-RL-NVFP4 (este) | 309B | 15B | 1.048.576 | Texto, imagen, vídeo, audio | NVFP4 | MIT |
| MiMo-V2.6-Flash-RL (base, Xiaomi) | 309B | 15B | 1.048.576 | Texto, imagen, vídeo, audio | Precisión original | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: en la información disponible no se han identificado modelos comparables con datos suficientes para una comparativa más detallada de rendimiento.

## Limitaciones y advertencias

- El modelo no es propiedad ni desarrollo de NVIDIA: NVIDIA solo realiza la cuantización, y el modelo subyacente fue desarrollado por Xiaomi según sus propios requisitos; conviene revisar la model card original de Xiaomi para conocer limitaciones del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se publican mediciones específicas; como todo modelo de lenguaje generativo, puede producir respuestas incorrectas o inventadas, y la cuantización a 4 bits puede degradar marginalmente la calidad frente a la precisión original.
- Idiomas: los idiomas soportados no están documentados en esta model card; los benchmarks de evaluación son en inglés, lo que sugiere que el rendimiento está validado principalmente en esa lengua.
- El dataset de entrenamiento y testing del modelo base se declara como no divulgado, lo que dificulta auditar la composición y calidad de los datos.
- La model card advierte que la integración en sistemas de IA requiere pruebas adicionales con datos del caso de uso específico (validación a nivel de unidad y sistema, metodología V) antes de desplegar en producción.
- Requisitos de hardware restrictivos: solo compatible con GPU NVIDIA Blackwell y Linux, con despliegue mediante vLLM; no es ejecutable en hardware más antiguo (Ampere, Hopper) según la compatibilidad declarada.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el usuario debe verificar los términos del modelo base de Xiaomi.
- La cuantización NVFP4 está optimizada para el ecosistema NVIDIA (CUDA, Model Optimizer), lo que reduce la portabilidad a otros runtimes o fabricantes.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/nvidia/MiMo-V2.6-Flash-RL-NVFP4
- Modelo base (Xiaomi): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- NVIDIA Model Optimizer (herramienta de cuantización): https://github.com/NVIDIA/Model-Optimizer
- Dataset de calibración: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
