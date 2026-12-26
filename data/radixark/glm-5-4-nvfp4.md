# RadixArk/GLM-5.4-NVFP4

## Resumen
GLM-5.4-NVFP4 es la versión cuantizada en NVFP4 del modelo multimodal GLM-5.4 de Z.ai, producida por RadixArk mediante NVIDIA Model Optimizer (v0.48.0). Se trata de un transformer con arquitectura Looped Sparse Mixture-of-Experts, atención dispersa DSA con indexador IndexShare y codificador de visión nativo, con aproximadamente 754B parámetros totales y unos 42B parámetros activos físicos (56B equivalentes de cómputo en la pasada expandida del bucle). El checkpoint reduce el peso de 1.404,44 GiB en BF16 a 434,18 GiB, un 69,1% menos, manteniendo en BF16 todas las capas fuera del ámbito de expertos enrutados.

La cuantización aplica NVFP4 W4A4 con `group_size=16`, escalas de bloque FP8-E4M3 y escalas de activación estáticas calibradas por tensor a las 57.600 proyecciones lineales de expertos enrutados de las capas MoE 3 a 77. El modelo está pensado para despliegue en SGLang sobre hardware NVIDIA Blackwell (validado en B300 y GB300) y cubre cargas de trabajo de ingeniería agéntica, programación, razonamiento de contexto largo, uso de herramientas y visión-lenguaje con una ventana nativa de hasta 1.048.576 tokens.

Su relevancia actual radica en que ofrece un checkpoint listo para producción que evita cuantizar en el momento del despliegue: SGLang resuelve automáticamente el formato `modelopt_mixed`, la caché KV `fp8_e4m3` y el contexto completo de 1M tokens directamente desde el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Looped Sparse Mixture-of-Experts con atención dispersa DSA, multimodal nativo |
| Parametros totales | ~754B (~744B objetivo + ~10B MTP) |
| Parametros activos | ~42B físicos (~56B equivalentes de cómputo en la pasada del bucle) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 W4A4 (`group_size=16`, escalas de bloque FP8-E4M3), `modelopt_mixed`; resto en BF16 |
| Idiomas soportados | en, zh |
| Licencia | GLM-5.4 License (heredada de zai-org/GLM-5.4, categoría `other`) |
| Formato de pesos | safetensors (282 shards, 466,2 GB de repositorio) |

## Arquitectura y entrenamiento
El modelo base GLM-5.4 (`GlmLoopForConditionalGeneration`) consta de 78 capas decodificadoras físicas: 3 capas MLP densas y 75 capas MoE, con un núcleo MoE de 28 capas ejecutado dos veces para un total de 106 ejecuciones efectivas de capa. Cada capa MoE dispone de 256 expertos enrutados con top-8 más 1 experto compartido, atención dispersa DSA con indexador IndexShare, codificador de visión multimodal nativo y una capa borrador NextN/MTP integrada. La cuantización de RadixArk se limita a los expertos enrutados: las 2.336 tensores restantes (torre visual, atención MLA, indexador DSA, expertos compartidos, capas densas 0-2, routers, normas, puertas del bucle, embeddings, `lm_head` y los 791 tensores de la capa MTP 78) conservan la precisión BF16 original byte a byte, junto con tokenizer, processor y plantilla de chat idénticos.

La calibración se realizó con activaciones reales en BF16 sobre 512 secuencias empaquetadas con relleno cero de longitud 2.048 (1.048.576 tokens en total, `pack=True`, `pad_tokens=0`), abarcando seis dominios no de test (chat, matemáticas con cadena de pensamiento, multilingüe, GSM8K-train, código y Wikipedia) y observando los 19.200 expertos enrutados en ambas pasadas del bucle con 0 fallbacks. RadixArk no entrenó ni afinó el checkpoint; los datos de entrenamiento son los heredados del modelo upstream. El checkpoint no incluye escalas KV (0 tensores `.k_scale` o `.v_scale`) y es compatible directamente con la caché KV `fp8_e4m3` de SGLang.

## Capacidades
- Generación de texto y razonamiento de contexto largo, con ventana nativa de hasta 1.048.576 tokens.
- Programación y matemáticas, con evaluación declarada en GSM8K, AIME 2025 y Terminal-Bench 2.1.
- Entrada multimodal de imagen y vídeo (pipeline `image-text-to-text`), con torre visual en BF16.
- Soporte de tool calling y function calling, con parser automático en SGLang (`--tool-call-parser auto`).
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento automático (`--reasoning-parser auto`).
- Multilingüe limitado a inglés y chino según los metadatos del modelo.
- Decodificación especulativa mediante la capa MTP integrada y algoritmo EAGLE.
- Compatibilidad con caché jerárquica HiCache para ampliar el contexto efectivo en memoria.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de una sesión sin truncar; el parser de razonamiento y de tool calling de SGLang facilita integrar consultas a sistemas internos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD como asistente de revisión o generación de parches, aprovechando su evaluación en Terminal-Bench 2.1 y el despliegue con EAGLE para reducir latencia.
- Agentes de ingeniería autónomos: con razonamiento multi-paso y ventana de 1M tokens, el modelo puede planificar tareas largas, mantener estado entre pasos y ejecutar herramientas de forma encadenada.
- Análisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar contratos, informes o bases de código completas en una sola pasada, con HiCache para reutilizar prefijos entre peticiones.
- Procesamiento de imagen y vídeo: el pipeline `image-text-to-text` con torre visual en BF16 cubre tareas de descripción, extracción de información y preguntas sobre medios visuales.
- Razonamiento matemático asistido: su evaluación en GSM8K y AIME 2025 lo hace adecuado para tutores o verificadores de problemas, con modo de razonamiento activado mediante el parser correspondiente.
- Despliegue de alto rendimiento en clúster: las recetas de SGLang con TP8, DEP8, MegaMoE y EAGLE permiten servir hasta 256 peticiones concurrentes con prefill fragmentado de 32.768 tokens.

## Benchmarks y rendimiento
La model card declara evaluación en GSM8K (1.319), AIME 2025, Terminal-Bench 2.1 y 1M Long-Context NIAH, pero no publica los valores numéricos de esos resultados en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el payload del checkpoint es de 434,18 GiB en NVFP4; se recomienda despliegue en 8 GPU NVIDIA B300 o GB300 según las recetas oficiales de SGLang.
- GPU recomendadas: NVIDIA Blackwell (B300 y GB300), únicas microarquitecturas declaradas como compatibles; el checkpoint se produjo y validó en ellas.
- Cabe en consumer GPU: no disponible; el tamaño del payload y la compatibilidad limitada a Blackwell hacen inviable el despliegue en GPU de consumo.
- Opciones de despliegue: SGLang dentro de la imagen Docker `lmsysorg/sglang:glm-5.4`, con `--tp-size 8` y backend `flashinfer_trtllm` para MoE; no se declaran otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible; las recetas incluyen configuración de baja latencia (TP8 + EAGLE 5/1/6 + HiCache, 256 peticiones concurrentes, prefill fragmentado de 32.768) y de alto throughput (DEP8 + MegaMoE + EAGLE + HiCache), pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RadixArk/GLM-5.4-NVFP4 | ~754B totales, ~42B activos | 1.048.576 | NVFP4 W4A4 + BF16 mixto | GLM-5.4 License | Hugging Face, 1.280 descargas |
| zai-org/GLM-5.4 (BF16) | ~754B totales, ~42B activos | 1.048.576 | BF16 | GLM-5.4 License | Hugging Face (modelo base) |
| Versión MXFP8 de GLM-5.4 | no disponible | no disponible | MXFP8 | GLM-5.4 License | no disponible |

El checkpoint NVFP4 es un 69,1% más pequeño que el BF16 upstream y un 40,3% más pequeño que una hipotética versión MXFP8 citada en la model card, a cambio de requerir hardware Blackwell y SGLang.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; la model card no documenta sesgos específicos y remite a la del modelo upstream.
- Riesgo de alucinación: no disponible; no se publican tasas de alucinación ni evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: el contexto máximo es de 1.048.576 tokens; los idiomas declarados son solo inglés y chino.
- Restricciones de licencia: la licencia GLM-5.4 (categoría `other`) se hereda del modelo upstream; deben revisarse sus términos antes de uso comercial.
- Compatibilidad restringida: solo SGLang y NVIDIA Blackwell (B300/GB300); el checkpoint no está validado en otras microarquitecturas ni runtimes.
- La cuantización NVFP4 afecta únicamente a los expertos enrutados; el resto de componentes permanece en BF16, por lo que el ahorro de memoria no es uniforme.
- El checkpoint no incluye escalas KV y depende de la caché KV `fp8_e4m3` de SGLang.
- RadixArk no entrenó ni afinó el modelo; cualquier caveat de entrenamiento debe consultarse en la model card de zai-org/GLM-5.4.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.

## Enlaces
- Hugging Face: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de GLM-5.4 en SGLang: https://docs.sglang.io/cookbook/autoregressive/GLM/GLM-5.4
- Licencia: LICENSE (en el repositorio de Hugging Face)
