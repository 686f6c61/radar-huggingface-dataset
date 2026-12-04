# yasutoshi-lab/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, desarrollada por el usuario yasutoshi-lab mediante llama.cpp (commit `59b7165`) a partir de la revisión `c06f0c1` del modelo original publicado por el equipo Qwen. El modelo base es un transformer causal multimodal (texto e imagen) con arquitectura híbrida de atención lineal y atención dispersa, diseno MoE con 256 expertos (8 enrutados + 1 compartido activos) y 35B parámetros totales de los que solo 3B se activan por token, a los que se suman 20B de embeddings n-gram y 2B de capas MTP.

La relevancia de esta ficha reside en que el repositorio ofrece el modelo en 15 niveles de cuantización (desde BF16 de 111 GB hasta IQ1_M de 19,93 GB), con variantes MTP que permiten decodificación especulativa en llama.cpp, además del proyector multimodal mmproj para entrada de imagen. Esto hace accesible un modelo de contexto nativo de 1.000.000 de tokens en hardware de consumo, algo impensable en su formato original.

El modelo está pensado para cargas de trabajo agénticas de largo horizonte, generación de código (incluido frontend, modelado 3D y desarrollo de videojuegos) y tareas que requieren contexto masivo. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte que la cuantización IQ1_M produce salidas degradadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con vision encoder; capas Gated DeltaNet (atención lineal) intercaladas con Qwen Sparse Attention y MoE |
| Parametros totales | 35B (modelo base) + 20B embeddings n-gram + 2B MTP; 55.518.065.792 parámetros reportados en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.000.000 tokens nativo |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XS, IQ1_M (con y sin MTP en varios niveles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj en F16 y BF16 para entrada de imagen |

## Arquitectura y entrenamiento

El modelo base emplea una disposición híbrida de 40 capas organizada como 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128, mientras que la Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 compartida de clave, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el vocabulario alcanza 248.320 tokens (con padding). Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador.

El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido por token. El modelo se ha sometido a preentrenamiento y postentrenamiento (el modelo original menciona fases de post-training, aunque el número exacto de tokens de entrenamiento no se detalla en la información disponible). Incluye capas MTP (multi-token prediction) que en esta cuantización se aprovechan para decodificación especulativa mediante `--spec-type draft-mtp` en llama.cpp, con un máximo de 2 tokens de borrador. La arquitectura híbrida de atención lineal y dispersa reduce drásticamente la huella de caché KV, lo que habilita el contexto de 1M tokens.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con modo thinking configurable (temperaturas recomendadas distintas con y sin thinking).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`) gracias al proyector mmproj incluido.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, con mención explícita a herramientas oficiales integradas en Qwen Cloud.
- Capacidades agénticas multi-paso y ejecución sostenida de tareas de conocimiento.
- Decodificación especulativa mediante capas MTP en las variantes MTP del GGUF.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información proporcionada).

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener una tarea de conocimiento durante muchas interacciones gracias al contexto nativo de 1M tokens y a su entrenamiento orientado a productividad sostenida, reduciendo la pérdida de estado entre pasos.
- Análisis de repositorios completos: con 1M tokens de ventana se puede cargar un proyecto entero (código, documentación y tests) y pedir refactorizaciones o auditorías sin trocear el contexto, algo viable en Q4_K_M (35,52 GB) en una GPU de 48 GB.
- Generación de código en producción: el soporte de tool calling y el modo thinking permiten integrarlo en pipelines de CI/CD para revisión automática, generación de tests y corrección de errores con trazabilidad de razonamiento.
- Desarrollo frontend y de videojuegos: el modelo base declara mejoras específicas en entregables visuales y creativos con herramientas profesionales, por lo que encaja en flujos de generación de UI, assets 3D y lógica de juego.
- Despliegue local con privacidad: las cuantizaciones Q4_K_S (34,21 GB) e IQ4_XS (30,51 GB) permiten ejecutar el modelo en una RTX 4090 (24 GB) solo parcialmente o en configuraciones multi-GPU, manteniendo los datos en infraestructura propia.
- Procesamiento de documentos largos con imagen: gracias al mmproj, se pueden pasar capturas, diagramas o páginas escaneadas junto a texto extenso para extracción de información y resumen en una sola pasada.
- Servicio de atención al cliente multi-turno: la ventana de 1M tokens permite conservar historial completo y base de conocimiento en contexto, con menor coste por tarea gracias a la eficiencia de tokens del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de pesos, sin caché KV): desde 19,93 GB (IQ1_M, no recomendado) hasta 111,09 GB (BF16/F16). Niveles prácticos: Q4_K_M 35,52 GB; Q5_K_M 40,39 GB; Q6_K 50,60 GB; Q8_0 59,08 GB.
- Las variantes MTP añaden entre 0,49 y 1,72 GB según el nivel de cuantización (por ejemplo, MTP-Q4_K_M = 36,08 GB).
- El proyector mmproj ocupa 0,90 GB adicionales en F16 o BF16.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para Q6_K/Q8_0 con contexto largo; A100 40 GB o dos RTX 4090 para Q4_K_M; una única RTX 4090 (24 GB) no basta para los pesos completos en ningún nivel salvo IQ1_M, por lo que en consumer se requiere multi-GPU o descarga parcial a RAM/CPU.
- Cabe en consumer GPU solo en configuraciones multi-GPU (2× RTX 4090 para Q4_K_M) o mediante offloading a memoria del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server, con `-ngl 99 -fa on --jinja`), y para el modelo base original vLLM, SGLang, TokenSpeed y Hugging Face Transformers. Ollama no está confirmado en la información disponible.
- Latencia y throughput: no disponibles. La arquitectura híbrida y el MoE de 3B activos sugieren mayor velocidad que un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (esta ficha) | 35B totales / 3B activos + 20B n-gram + 2B MTP | 1.000.000 | Apache 2.0 | GGUF | Cuantizaciones de 1 a 16 bits, mmproj y MTP incluidos |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | safetensors | Pesos completos, compatible con vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia ultra-disperso de la serie Qwen4 para aplicaciones agénticas |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la información disponible |

## Limitaciones y advertencias

- La cuantización IQ1_M produce salidas degradadas según el propio autor; no debe usarse en producción.
- El chat template incluido proviene de `tokenizer-compat/` del modelo original y, aun con el mismo texto formateado, puede generar IDs de token distintos a los de la implementación oficial, lo que puede afectar a la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del proceso de cuantización.
- El tamaño del repo (1092,2 GB) implica que clonar todo el repositorio es inviable en la mayoría de entornos; conviene descargar solo el archivo GGUF necesario.
- No se detallan los idiomas soportados ni sesgos conocidos en la información disponible; el riesgo de alucinación no está cuantificado.
- El contexto de 1M tokens es nativo del modelo base, pero en llama.cpp el ejemplo usa `-c 32768`; alcanzar el millón requiere configuración y memoria KV suficientes, no garantizadas en consumer.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y de Qwen Cloud si se usa la API oficial.
- Las capas MTP solo funcionan con la opción `--spec-type draft-mtp` de llama.cpp y con un máximo de 2 tokens de borrador; su beneficio real de latencia no está cuantificado.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen Cloud (API oficial): https://www.qwencloud.com
