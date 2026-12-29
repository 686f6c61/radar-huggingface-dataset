# PI137648/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos, tipo agéntico, desarrollado por Moonshot AI. Es el primer miembro de la serie K3.1 y el modelo de clase 3T más capaz de la compania hasta la fecha, con una arquitectura Mixture-of-Experts (MoE) de 2,8 billones de parámetros totales y 104.000 millones de parámetros activos por token. El modelo parte de Kimi K3 y ha sido post-entrenado con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios, lo que se traduce en mejoras en programación, creación 3D, investigación financiera y precisión fáctica.

Su relevancia en el ecosistema actual radica en dos factores: una ventana de contexto de 1 millón de tokens y un diseño de atención híbrido con 69 capas KDA y 24 capas Gated DSA (atención dispersa con índice de top-2048 sobre 32 cabezas). Esto permite procesar documentos extensos, bases de código completas o conversaciones multi-turno muy largas sin degradación severa del rendimiento teórico. El pipeline declarado es `image-text-to-text`, lo que confirma su naturaleza multimodal nativa (entrada de imagen y texto), aunque la model card disponible no detalla el componente de visión.

El repositorio en Hugging Face ocupa 1561,4 GB y se distribuye en formato safetensors con compresión `compressed-tensors` en 8 bits. La licencia es propietaria personalizada (`kimi-k3.1-pro`), no permisiva estándar, lo que exige revisión jurídica antes de cualquier uso comercial.

## Especificaciones técnicos

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida: 69 capas KDA + 24 capas Gated DSA |
| Parámetros totales | 2,8T (2.800.000 millones) |
| Parámetros activos | 104B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | 8 bits (`compressed-tensors`) en el repo; otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | `other` — `kimi-k3.1-pro` (licencia personalizada de Moonshot AI) |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: 93 capas totales (1 capa densa), dimensión oculta de atención 7168, 96 cabezas de atención, dimensión de cabeza de índice DSA 128, 32 cabezas de índice DSA, top-k de índice DSA 2048, dimensión latente MoE 3584, dimensión oculta MoE por experto 3072, 896 expertos, 16 expertos seleccionados por token y 2 expertos compartidos. Vocabulario de 160K tokens.

## Arquitectura y entrenamiento

El modelo emplea un transformer MoE de 93 capas con una única capa densa y dos mecanismos de atención combinados: 69 capas KDA (atención lineal/de kernel decay, orientada a eficiencia en secuencias largas) y 24 capas Gated DSA (atención dispersa con selección de índices top-2048 declarada para eficiencia computacional). El bloque MoE cuenta con 896 expertos, de los que se seleccionan 16 más 2 expertos compartidos por token, operando sobre una dimensión latente de 3584 y dimensión oculta de 3072 por experto. Esta configuración multiplica la capacidad paramétrica total (2,8T) manteniendo el coste por token en aproximadamente 104B de parámetros activos.

El post-entrenamiento se realizó partiendo de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream, según declara la model card. No se especifican en la información disponible el número de tokens de preentrenamiento, la composición del dataset, ni si se aplicaron fases separadas de RLHF o DPO. Tampoco se detalla la arquitectura del codificador visual pese a que el pipeline sea `image-text-to-text`. No hay información sobre innovaciones como decodificación especulativa o cuantización nativa más allá de la compatibilidad declarada con `compressed-tensors`.

## Capacidades

- Generación de texto y razonamiento de largo alcance con ventana de 1M de tokens.
- Capacidades multimodales nativas de entrada imagen-texto (pipeline `image-text-to-text`).
- Programación y tareas de ingeniería de software, potenciadas por el post-entrenamiento en RL conjunto.
- Creación 3D y tareas de diseño asistido, según las mejoras declaradas por el autor.
- Investigación financiera y análisis documental extenso, aprovechando el contexto de 1M tokens.
- Capacidades agénticas de múltiples pasos (multi-step reasoning) y uso de herramientas, propio de un modelo de tipo agéntico.
- Precisión fáctica mejorada según la model card, sin métricas concretas publicadas en la información disponible.
- Idiomas soportados: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos de código: con 1M de tokens de contexto se puede cargar un proyecto grande y razonar sobre cambios, refactorizaciones o búsqueda de vulnerabilidades sin troceado agresivo.
- Agente de investigación financiera: el modelo puede resumir informes anuales extensos, cruzar datos entre documentos y extraer cifras clave, un escenario que el autor destaca explícitamente entre las mejoras del post-entrenamiento.
- Atención al cliente de alta complejidad: conversaciones multi-turno con historial muy largo y contexto documental (contratos, manuales) del cliente, soportado por la ventana de 1M tokens.
- Generación asistida de activos 3D y scripts de escena: la model card declara mejoras específicas en creación 3D y el pipeline multimodal permite trabajar a partir de referencias de imagen.
- Automatización de pipelines de CI/CD con razonamiento agéntico: el modelo actúa como agente que lee logs, propone parches y ejecuta pasos encadenados mediante uso de herramientas.
- Procesamiento de expedientes legales o administrativos extensos: resúmenes y preguntas sobre documentos muy largos, con la advertencia de revisión humana por la licencia y el riesgo de alucinación.
- Chat multimodal de producto: cumplimentación de fichas con imagen de referencia más texto, integrándose mediante la API compatible con endpoints que el repo declara.
- Evaluación comparativa interna de modelos: al ser pesos abiertos, permite auditorías offline frente a API propietaria, si la licencia lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe mejoras cualitativas en programación, creación 3D, investigación financiera y precisión fáctica, pero no incluye tablas con MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- Tamaño del repositorio: 1561,4 GB (formato safetensors con compresión 8 bits). Descargar el modelo completo exige del orden de 1,6 TB de almacenamiento.
- VRAM estimada de inferencia: no disponible como cifra publicada. Por tamaño de pesos en 8 bits, el modelo no cabe en GPUs de consumo para inferencia completa; queda fuera del rango de una RTX 4090 (24 GB) y de configuraciones multi-GPU de consumo habituales.
- GPUs recomendadas: no disponibles en la información. Con 2,8T de parámetros totales, el despliegue esperable es en clústeres con GPUs de centro de datos (H100/H200 o superiores) y estrategias de paralelismo tensorial y de expertos; esto es una inferencia razonada, no un dato publicado.
- Cabe en GPU de consumo: no, por tamaño de pesos y arquitectura MoE de gran escala.
- Opciones de despliegue: el repo declara `transformers` con código personalizado (`kimi_k31`, `custom_code`) y `compressed-tensors`; también declara compatibilidad con endpoints. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T / 104B | 1.000.000 tokens | `kimi-k3.1-pro` (personalizada) | Pesos abiertos en Hugging Face | Sin datos publicados |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Base del post-entrenamiento de K3.1 Pro |

No se dispone en la información proporcionada de datos sobre otros modelos de la misma clase (3T) para una comparativa cuantitativa. Cualquier comparación numérica adicional sería especulativa y no se incluye.

## Limitaciones y advertencias

- Sesgos: la model card no documenta evaluación de sesgos ni auditorías de seguridad; en un modelo entrenado con RL en cientos de dominios, los sesgos pueden variar de forma no transparente.
- Riesgo de alucinación: como cualquier LLM de gran escala, existe riesgo de fabricación de datos, especialmente en tareas financieras y fácticas; se recomienda verificación externa en producción.
- Idiomas soportados sin especificar: no se puede asumir cobertura multilingüe de calidad; hay que validar por idioma antes de desplegar en aplicaciones en castellano.
- Licencia personalizada `kimi-k3.1-pro`: no es una licencia open source estándar; es obligatorio revisar los términos de uso comercial, redistribución y límites de despliegue antes de integrarlo en producto.
- Cuantización 8 bits por defecto: implica pérdida de precisión frente a BF16/FP16 y posible degradación en tareas sensibles; no se han publicado métricas de degradación.
- Tamaño extremo (1,56 TB en disco): la infraestructura de despliegue debe planificarse con almacenamiento, red y paralelismo adecuados; no es viable en estaciones de trabajo de consumo.
- Código personalizado (`custom_code`, `kimi_k31`): requiere versiones específicas de `transformers` con confianza en código remoto, lo que añade superficie de riesgo en entornos de producción.
- Ventana de 1M tokens: aunque esté soportada, el coste computacional y la degradación de atención en los extremos del contexto no están medidos en la información disponible.
- Repositorio con 0 descargas y 0 likes y fecha de creación igual a la de actualización: puede tratarse de un espejo o de un push reciente; conviene verificar la procedencia frente al repositorio oficial de Moonshot AI.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/PI137648/Kimi-K3.1-Pro
- Repositorio oficial de Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Licencia referenciada en la model card: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Chat: https://www.kimi.ai
- Homepage de Moonshot AI: https://www.moonshot.ai
- API Quickstart: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- X/Twitter: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
