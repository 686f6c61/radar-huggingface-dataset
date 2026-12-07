# Yigit-Karaman/Oguz-MoE-354M-Base-V2

## Resumen

Oğuz-MoE-354M-Base-V2 es un modelo de lenguaje de tipo base (solo preentrenado) desarrollado por Yigit-Karaman, especializado en turco y construido sobre una arquitectura LLaMA con capa de mezcla de expertos (MoE). Con 354,2 millones de parámetros totales y aproximadamente 205,5 millones activos por token (enrutamiento top-2 sobre 4 expertos), el modelo emplea una arquitectura personalizada `MoeLlamaForCausalLM` que requiere `trust_remote_code=True` para su carga. Es la segunda iteración de la familia Oğuz-MoE, con un presupuesto de entrenamiento ampliado a 300 millones de tokens acumulados de "healing" MoE y una fase nueva de contexto de 2048 tokens.

El modelo se construye mediante una cadena de transformaciones poco habitual: parte de un LLaMA denso de 12 capas y 80M de parámetros preentrenado desde cero, se escala en profundidad dos veces (12→17→21 capas) mediante duplicación intercalada con ruido de ruptura de simetría, y finalmente se convierte en MoE mediante "upcycling" de la FFN densa (1536→4 expertos de 2048) con inicialización casi preservadora de función. La exposición total de tokens a lo largo de todas las etapas ronda los 2,35 mil millones.

Su relevancia radica en ser un experimento abierto y documentado sobre upcycling denso→MoE y escalado en profundidad a pequeña escala, con análisis de divergencia de expertos publicado. No es un modelo orientado a producción: es un checkpoint base sin ajuste de instrucciones, con 57 descargas y 1 like en el momento de la ficha, y etiquetado explícitamente como `inference: false` en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo LLaMA con FFN de mezcla de expertos SwiGLU (`MoeLlamaForCausalLM`) |
| Parametros totales | 354.161.748 (354,2M) |
| Parametros activos | ~205,5M por token (top-2 de 4 expertos) |
| Longitud de contexto | 2048 tokens (entrenado hasta 2048 en v2) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Turco (escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

Datos adicionales de arquitectura: 21 capas de decoder, tamaño oculto 576, 8 cabezas de atención (dimensión por cabeza 72), FFN MoE con 4 expertos por capa y dimensión intermedia de experto 2048, vocabulario de 50.257 tokens (BPE estilo GPT-2 turco), embeddings atados (entrada = cabeza LM), precisión bfloat16.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de estilo LLaMA con atención estándar y una FFN sustituida por una capa MoE SwiGLU con 4 expertos y enrutamiento top-2. El modelo se construye por etapas documentadas en la model card: (0) preentrenamiento de un LLaMA denso de 12 capas y 80M con 1,60B tokens; (1) escalado en profundidad de 12 a 17 capas mediante duplicación intercalada más ruido de ruptura de simetría, con 250M tokens de healing; (2) escalado de 17 a 21 capas con la misma técnica, 200M tokens; (3) upcycling de la FFN densa (1536) a 4 expertos (2048) con inicialización casi preservadora de función y 150M tokens de healing, dando lugar a la v1; y (4) healing continuado de 150M tokens adicionales con LR 1e-4 coseno, gradient checkpointing no reentrante y una fase nueva de contexto 2048 (20% de los tokens de v2), resultando en esta v2.

El corpus es una mezcla intercalada con semilla 4242361: 30% del dataset Cosmos-Turkish-Corpus-v1.0 y 70% de FineWeb-2 en la variante `tur_Latn`. El tokenizador es `ytu-ce-cosmos/turkish-gpt2` (50.257 tokens). Los datos se tokenizaron offline en un binario plano `uint16` de 1,6B tokens, mapeado en memoria durante todas las etapas. No se documenta RLHF ni DPO: es un checkpoint exclusivamente preentrenado. La innovación técnica destacable es el análisis de divergencia de expertos publicado en el repo (`divergence_baseline.json` y `divergence_final.json`), que muestra que los expertos upcycled permanecen como "casi-ensembles parcialmente especializados" en lugar de vías domain-específicas plenamente distintas: la cosine media por pares de expertos bajó de 0,8941 (v1) a 0,8882 (v2), con un plateau en los últimos ~10k pasos.

## Capacidades

- Generación de texto en turco: completado de texto coherente a partir de un prompt, propio de un modelo base.
- Modelado de lenguaje causal: útil como base para fine-tuning posterior (SFT, instrucciones, clasificación).
- Mezcla de expertos con enrutamiento top-2: 4 expertos por capa, con equilibrio de carga EMA del 23-26% por experto y sin colapso documentado.
- Contexto de hasta 2048 tokens, con fase de entrenamiento específica para esa longitud.
- No dispone de ajuste de instrucciones ni de modo de razonamiento o "thinking".
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso entrenado.
- Sin capacidades de visión, audio ni multimodalidad.
- Multilingüismo: únicamente turco; no se documenta soporte de otros idiomas.
- No se documenta decodificación especulativa ni atención lineal.

## Casos de uso

- Fine-tuning para clasificación de texto en turco: al ser un checkpoint base de 354M con vocabulario turco específico, sirve como inicialización para tareas supervisadas (análisis de sentimiento, detección de temas) con un coste de cómputo bajo.
- Completado de texto y autocompletado en turco: el modelo completa frases y párrafos; adecuado para prototipos de escritura asistida en turco con prompts cortos dentro de la ventana de 2048 tokens.
- Investigación sobre upcycling denso→MoE: el repo incluye informes de divergencia por capa y scripts de linaje, lo que lo convierte en un banco de pruebas reproducible para estudiar especialización de expertos a pequeña escala.
- Estudio de escalado en profundidad: la cadena 12→17→21 capas con duplicación intercalada y ruido permite analizar el efecto del depth upscaling en modelos pequeños con presupuesto de 2,35B tokens.
- Generación de datos sintéticos en turco para destilación: un modelo base de este tamaño puede generar corpus de texto turco a bajo coste para entrenar modelos más pequeños o aumentar datasets.
- Despliegue en hardware de consumo para demos: con 354M parámetros en bfloat16 (≈0,7 GB de pesos) cabe en GPUs de gama baja; útil para demostraciones educativas de arquitecturas MoE en transformers.
- Base para experimentos de tokenización turca: al usar el tokenizador `turkish-gpt2`, permite comparar estrategias de tokenización en turco frente a tokenizadores multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta métricas internas de entrenamiento y divergencia de expertos:

| Metrica | v1 (150M tokens) | v2 (300M tokens) | Delta |
|---|---|---|---|
| Cosine media por pares de expertos | 0,8941 | 0,8882 | −0,0059 |
| Cosine mínima por pares de expertos | 0,8046 | 0,7993 | −0,0053 |
| Deriva media vs FFN densa | 0,2613 | 0,2730 | +0,0117 |
| Deriva máxima vs FFN densa | 0,4855 | 0,4909 | +0,0054 |
| Ratio de actividad de nuevas dimensiones | 0,2312 | 0,2361 | +0,0049 |
| Equilibrio de carga EMA por experto | 23-28% | 23-26% | — |
| Throughput (RTX 4060) | 7.200-9.400 tok/s | 6.000-8.300 tok/s | — |

No hay datos de MMLU, HumanEval, GSM8K ni de tareas estándar de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 0,7 GB; con overhead de activaciones y caché KV para contexto 2048, se estima un uso de VRAM de 1-2 GB en inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 4060 (8 GB) es la referencia usada por el autor para entrenamiento (VRAM preflight de 3,56 GB con 8×512, 4,30 GB con 4×1024 y 2×2048).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs de 4 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura personalizada (`MoeLlamaForCausalLM`), la compatibilidad con esos motores no está garantizada y requeriría portar el código.
- Throughput estimado: 6.000-8.300 tok/s en RTX 4060 durante entrenamiento con gradient checkpointing activado (dato de throughput de entrenamiento, no de inferencia).
- Latencia de inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|---|
| Oğuz-MoE-354M-Base-V2 | 354,2M | ~205,5M (top-2 de 4) | 2048 | Apache 2.0 | Turco | Base, arquitectura custom, sin benchmarks |
| Oğuz-MoE-354M-Base (v1) | 354,2M | ~205,5M (top-2 de 4) | 1024 | Apache 2.0 | Turco | Base, predecesor directo |
| LLaMA denso de 80M (etapa 0 del linaje) | ~80M | ~80M | no disponible | no disponible | Turco | Punto de partida del propio linaje |
| Alternativas MoE pequeñas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificados en la información proporcionada |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones ni mantiene diálogos; su uso directo produce completados, no respuestas.
- Solo turco: no se documenta competencia en otros idiomas; el vocabulario es BPE turco de 50.257 tokens.
- Riesgo de alucinación: como todo modelo de lenguaje preentrenado, puede generar contenido factualmente incorrecto; no se ha evaluado su tasa de alucinación.
- Sesgos: no se documenta ningún análisis de sesgos; el corpus (FineWeb-2 `tur_Latn` y Cosmos-Turkish-Corpus) puede arrastrar sesgos de la web.
- Contexto limitado a 2048 tokens: insuficiente para tareas de documento largo o conversaciones prolongadas.
- Especialización de expertos limitada: el propio autor documenta que los expertos upcycled permanecen como "casi-ensembles parcialmente especializados" (cosine media 0,8882), no como vías plenamente distintas; esto limita la ganancia esperada del enrutamiento.
- Arquitectura personalizada: requiere `trust_remote_code=True`; no es compatible de serie con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue en producción.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin evaluación, el usuario asume la responsabilidad de validar su calidad y seguridad antes de cualquier despliegue.
- Madurez y adopción muy bajas: 57 descargas y 1 like; sin comunidad ni soporte documentado.
- Sin datos de benchmarks estándar: no hay evidencia publicada de calidad en tareas como MMLU, HumanEval o GSM8K.
- La model card está marcada con `inference: false`, lo que sugiere que el autor no la considera lista para inferencia de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yigit-Karaman/Oguz-MoE-354M-Base-V2
- Modelo base (v1): https://huggingface.co/Yigit-Karaman/Oguz-MoE-354M-Base
- Tokenizador: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
- Dataset Cosmos-Turkish-Corpus-v1.0: https://huggingface.co/datasets/ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Informes de divergencia: `divergence_baseline.json` y `divergence_final.json` en el repositorio del modelo
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada
