# omegalausanne/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje nativamente multimodal y orientado a agentes, desarrollado por Moonshot AI. Se presenta como el primer miembro de la serie K3.1 y como el modelo de clase 3T mas capaz de la compania hasta la fecha, post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. El checkpoint publicado en Hugging Face bajo el identificador `omegalausanne/Kimi-K3.1-Pro` es una redistribucion comunitaria del modelo original de Moonshot AI.

Tecnicamente es un transformer de tipo Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104.000 millones de parametros activos por token. Incorpora una composicion de atencion hibrida poco habitual: 69 capas con KDA (Kimi Delta Attention) y 24 capas con Gated DSA (DeepSeek Sparse Attention con compuerta), lo que le permite operar con una ventana de contexto de 1 millon de tokens. El modelo esta pensado para tareas agenticas de largo horizonte: generacion de codigo, creacion 3D, investigacion financiera y precision factica.

Su relevancia actual radica en que combina pesos abiertos (bajo licencia propia), contexto de un millon de tokens y capacidades multimodales de entrada (texto e imagen) en un unico checkpoint de escala frontera, lo que lo situa en la misma categoria que otros modelos abiertos de gran tamano orientados a agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida: 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8 billones (2.780.110.363.392 segun safetensors) |
| Parametros activos | 104.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Pesos publicados en 8-bit (tag `8-bit`, `compressed-tensors`); no se detallan otros formatos en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia propia, tag `license:other`) |
| Formato de pesos | safetensors (libreria transformers, con `custom_code`) |

Datos arquitectonicos adicionales: 93 capas totales (1 capa densa), dimension de atencion 7168, 96 cabezas de atencion, dimension latente MoE 3584, 896 expertos con 16 seleccionados por token y 2 expertos compartidos, dimension oculta por experto 3072, vocabulario de 160.000 tokens, DSA con 32 cabezas de indice de dimension 128 y top-K de 2048.

## Arquitectura y entrenamiento

Kimi K3.1 Pro es un transformer MoE de gran escala. La innovacion principal esta en la capa de atencion: combina 69 capas de Kimi Delta Attention (KDA) con 24 capas de Gated DSA (una variante de atencion dispersa con compuerta). Esta mezcla busca reducir el coste computacional y de memoria del contexto largo manteniendo la calidad de recuperacion de informacion, lo que hace viable la ventana de 1 millon de tokens. El enrutamiento MoE selecciona 16 de 896 expertos por token, mas 2 expertos compartidos, con una dimension latente de 3584 que actua como cuello de botella para contener el coste de los expertos.

El modelo parte de Kimi K3 y se post-entrena mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream, segun la model card. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni los detalles del pipeline de RLHF/DPO. La model card tampoco detalla innovaciones de decodificacion especulativa ni tecnicas de inferencia adicionales.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con soporte de contexto de hasta 1 millon de tokens.
- Capacidades multimodales de entrada: el pipeline es `image-text-to-text`, por lo que acepta imagenes ademas de texto.
- Generacion de codigo y tareas de ingenieria de software, con mejoras declaradas en coding segun la model card.
- Creacion 3D y tareas de investigacion financiera, segun los dominios destacados por el autor.
- Precision factica mejorada respecto a Kimi K3, segun la model card.
- Capacidades agenticas: el modelo se describe como "agentic model" y esta post-entrenado con RL en dominios downstream, lo que sugiere soporte de razonamiento multi-paso y uso de herramientas, aunque la model card no detalla explicitamente el formato de tool calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: con 104.000 millones de parametros activos y contexto de 1 millon de tokens, puede mantener repositorios completos en contexto y generar parches coherentes con el resto del codigo; su orientacion agentica permite integrarlo en pipelines de CI/CD como revisor o generador de tests.
- Agentes de automatizacion de tareas largas: el contexto de 1 millon de tokens y el post-entrenamiento con RL en dominios downstream lo hacen adecuado para agentes que ejecutan planes de decenas de pasos manteniendo el estado completo de la tarea.
- Analisis de documentos extensos: informes financieros, expedientes legales o manuales tecnicos de cientos de miles de tokens pueden procesarse en una sola pasada sin necesidad de chunking ni recuperacion externa.
- Investigacion financiera asistida: la model card destaca mejoras en financial research; se puede usar para sintetizar informes, extraer metricas de estados financieros y comparar ejercicios.
- Creacion 3D y pipelines de diseno: al aceptar entrada de imagen y texto, puede generar descripciones estructuradas o codigo de escenas 3D a partir de bocetos o referencias visuales.
- Atencion al cliente multimodal: al ser `image-text-to-text`, puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas o fotos, manteniendo el historial completo gracias al contexto de 1 millon de tokens.
- Extraccion de informacion y verificacion factica: la mejora declarada en precision factica lo hace util para tareas de validacion de datos y control de calidad documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,8 billones de parametros en 8-bit, el checkpoint requiere aproximadamente 2,8 TB de memoria solo para los pesos; el tamano del repo (1561,4 GB) sugiere pesos empaquetados en un formato comprimido de 8-bit. En BF16 serian necesarios unos 5,6 TB.
- GPU recomendadas: despliegue multi-nodo con GPUs de centro de datos (H100 80 GB, H200, B200 o A100 80 GB). Un solo nodo de 8x H100 no es suficiente para los pesos completos en 8-bit.
- Cabe en GPU consumer: no. Ninguna GPU consumer (RTX 4090, 5090, etc.) puede alojar el modelo completo; solo seria viable con tecnicas de offload a disco y RAM, con latencia muy elevada.
- Opciones de despliegue: transformers con `custom_code` (requerido por la arquitectura KDA/DSA), y previsiblemente vLLM o TGI si anaden soporte para la arquitectura; llama.cpp y Ollama no son viables por el tamano y la atencion personalizada.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 104.000 millones de parametros activos, el coste por token es comparable al de un modelo denso de ese tamano, pero el ancho de banda de memoria para cargar expertos entre nodos domina la latencia en despliegues multi-nodo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8 T | 104 B | 1.000.000 | `kimi-k3.1-pro` (propia) | safetensors 8-bit |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas abiertas de clase frontera | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos competidores que permitan una comparativa cuantitativa rigurosa. La unica comparacion documentada es con Kimi K3, del que deriva mediante post-entrenamiento con RL, pero la model card no incluye sus especificaciones.

## Limitaciones y advertencias

- La licencia `kimi-k3.1-pro` es una licencia propia (tag `license:other`); es imprescindible revisar el fichero LICENSE del repositorio original de Moonshot AI antes de cualquier uso comercial, ya que puede incluir restricciones de uso, atribucion o redistribucion.
- El checkpoint esta redistribuido por un usuario comunitario (`omegalausanne`), no por Moonshot AI; conviene verificar la integridad de los pesos frente al repositorio oficial.
- Riesgo de alucinacion: no se han publicado evaluaciones independientes de factualidad en la informacion disponible; la mejora declarada en precision factica proviene de la propia model card.
- Sesgos conocidos: no disponibles. Al no detallarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de dominio ni de idioma.
- Idiomas soportados: no disponibles. No se debe asumir un rendimiento uniforme en castellano sin evaluacion previa.
- Limitaciones de contexto: aunque la ventana es de 1 millon de tokens, el rendimiento efectivo en el extremo superior de la ventana no esta documentado con benchmarks publicos.
- Requisitos de infraestructura extremos: 2,8 TB de pesos en 8-bit implican despliegue multi-nodo; el coste operativo es muy alto y no apto para prototipado en hardware convencional.
- Dependencia de `custom_code`: la arquitectura KDA/DSA requiere cargar codigo personalizado con `trust_remote_code=True`, lo que implica riesgos de seguridad y compatibilidad con versiones de transformers.
- No se detallan en la informacion disponible los formatos de tool calling ni las etiquetas think, por lo que la integracion con frameworks de agentes requiere validacion empirica.

## Enlaces

- Hugging Face (redistribucion): https://huggingface.co/omegalausanne/Kimi-K3.1-Pro
- Hugging Face (organizacion oficial Moonshot AI): https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Web de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
