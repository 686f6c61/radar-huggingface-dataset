# niconates/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje nativamente multimodal de tipo agente, publicado como pesos abiertos por Moonshot AI. Se trata del primer modelo de la serie K3.1 y, segun la model card, el modelo mas capaz de la clase 3T de la compania. Parte de Kimi K3 mediante un post-entrenamiento basado en aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios de aplicacion, con mejoras declaradas en programacion, creacion 3D, investigacion financiera y precision factica.

La arquitectura es un transformer Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104.000 millones de parametros activados por token, distribuidos en 93 capas (una de ellas densa). Emplea una composicion de atencion hibrida de 69 capas KDA (Kimi Delta Attention) y 24 capas Gated DSA (DeepSeek Sparse Attention), con 896 expertos, 16 expertos seleccionados por token y 2 expertos compartidos. La ventana de contexto alcanza 1.000.000 de tokens.

El modelo es relevante porque combina una ventana de contexto de un millon de tokens con capacidades multimodales (entrada de imagen y texto) y orientacion agentica, en un momento en el que los modelos de pesos abiertos de escala frontier compiten directamente con las API propietarias. El repositorio de Hugging Face ocupa 1,56 TB y los pesos se distribuyen en formato safetensors con cuantizacion de 8 bits mediante compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida KDA + Gated DSA |
| Parametros totales | 2.780.110.363.392 (2,8T) |
| Parametros activos | 104B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits (compressed-tensors); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (license: other) |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |
| Capas | 93 (1 densa) |
| Composicion de atencion | 69 KDA + 24 Gated DSA |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza de indice DSA | 128 |
| Cabezas de indice DSA | 32 |
| Top-K de indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Modalidades | Texto e imagen (image-text-to-text) |
| Tamano del repositorio | 1561,4 GB |

## Arquitectura y entrenamiento

Kimi K3.1 Pro es un transformer MoE con 93 capas, de las cuales solo una es densa. La innovacion arquitectonica principal reside en la composicion de atencion: 69 capas usan KDA (Kimi Delta Attention) y 24 capas usan Gated DSA (DeepSeek Sparse Attention). La atencion dispersa DSA opera con 32 cabezas de indice de dimension 128 y un Top-K de 2048, lo que permite procesar contextos de hasta un millon de tokens sin el coste cuadratico completo de la atencion densa. La dimension oculta de atencion es de 7168 con 96 cabezas.

La capa MoE utiliza una dimension latente de 3584, con 896 expertos de dimension oculta 3072 cada uno. Por cada token se activan 16 expertos enrutados mas 2 expertos compartidos, lo que da lugar a los 104.000 millones de parametros activos sobre un total de 2,8 billones. El vocabulario es de 160.000 tokens. El post-entrenamiento se realizo desde Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, segun la model card. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas adicionales como DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso en contextos de hasta un millon de tokens.
- Capacidades multimodales nativas: procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Programacion y generacion de codigo, con mejoras declaradas respecto a Kimi K3.
- Creacion 3D, segun la model card.
- Investigacion financiera y analisis documental de gran volumen.
- Precision factica mejorada respecto al modelo base.
- Capacidades agenticas: el modelo se describe como agentic model, orientado a tareas con uso de herramientas y razonamiento multi-paso.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque la orientacion agentica lo sugiere.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Analisis de repositorios completos: con un millon de tokens de contexto, el modelo puede ingerir bases de codigo extensas y responder preguntas de arquitectura, dependencias o refactorizaciones sin trocear el codigo.
- Agentes de automatizacion de tareas de desarrollo: su orientacion agentica y su capacidad de razonamiento multi-paso permiten encadenar lecturas de ficheros, ejecucion de comandos y verificacion de resultados en pipelines de CI/CD.
- Investigacion financiera asistida: analisis de informes anuales, transcripciones de resultados y documentacion regulatoria de forma conjunta, aprovechando la ventana de contexto y las mejoras declaradas en precision factica.
- Procesamiento de documentacion multimodal: al aceptar entrada de imagen y texto, puede extraer informacion de graficos, tablas escaneadas y capturas junto con el texto que las acompana.
- Creacion y edicion de contenido 3D: generacion de descripciones, scripts y estructuras para herramientas de modelado 3D, area en la que la model card declara mejoras especificas.
- Asistentes conversacionales de contexto largo: gestion de conversaciones multi-turno con historial extenso y documentos adjuntos sin perdida de contexto.
- Extraccion de conocimiento de corpus normativos o legales: consulta sobre conjuntos de normativa y jurisprudencia de gran volumen en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 8 bits ocupan aproximadamente 2,78 TB, por lo que la inferencia requiere agregar memoria de varias GPU. No es posible ejecutar el modelo completo en una sola GPU comercial.
- GPU recomendadas: despliegue multi-nodo con GPU de centro de datos (H100, H200, B200 o A100 de 80 GB). El numero exacto de GPU depende de la estrategia de paralelismo y de la cuantizacion empleada; no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no. Los 2,8T de parametros, incluso en 8 bits, exceden con mucho la memoria de cualquier GPU de consumo.
- Opciones de despliegue: al estar en formato safetensors con custom_code y compressed-tensors, el despliegue requiere transformers con el codigo personalizado del modelo; para servir en produccion seria necesario un motor con soporte de paralelismo tensorial y de expertos (vLLM, TGI u otros). El soporte concreto de cada motor no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1.000.000 | kimi-k3.1-pro (other) | Pesos abiertos en Hugging Face |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva K3.1 Pro |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos competidores de la misma clase, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos presentes en los datos de preentrenamiento, no detallados.
- Riesgo de alucinacion: aunque la model card declara mejoras en precision factica, no se aportan metricas que cuantifiquen la tasa de alucinacion.
- Idiomas soportados: no disponibles; no se puede confirmar el grado de competencia en castellano ni en otras lenguas.
- Licencia: la licencia es propia (kimi-k3.1-pro, license: other). Es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Requisitos de infraestructura: el modelo no es desplegable en hardware de consumo; requiere un cluster multi-GPU y un motor de inferencia con soporte de paralelismo de expertos.
- Codigo personalizado: el tag custom_code implica que la carga requiere confiar en el codigo remoto del repositorio, lo que anade un riesgo de seguridad en entornos de produccion.
- Madurez del repositorio: el repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- Contexto largo: aunque la ventana es de un millon de tokens, el rendimiento efectivo en contextos extremos no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/niconates/Kimi-K3.1-Pro
- Repositorio oficial de Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Pagina de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
