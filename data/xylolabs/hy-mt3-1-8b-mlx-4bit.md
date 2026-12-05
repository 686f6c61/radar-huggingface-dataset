# Xylolabs/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una cuantización a 4 bits del modelo de traducción Tencent Hy-MT3-1.8B, publicada por Xylolabs y empaquetada en formato MLX para su ejecución con `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer denso de 1.800 millones de parámetros (1.791.080.448 exactos según los safetensors) especializado en traducción automática y entrenado para cubrir 102 idiomas, desde los principales (chino, inglés, español, francés, alemán) hasta lenguas de bajos recursos como el cebuano, el waray, el yiddish o el tibetano.

La relevancia de esta ficha concreta es práctica: convierte un modelo de traducción de 1.8B en un artefacto de 1,04 GB que cabe holgadamente en la memoria unificada de cualquier Mac moderno y que, según la model card, mantiene una calidad cercana al BF16 original (KL de 0,0706 frente a BF16 en WikiText-2, con un top-1 del 85,3 %). El contexto declarado en la tabla de hardware es de 256K tokens, lo que permite traducir documentos completos en una sola pasada.

El modelo es de noviembre de 2026 (última actualización de pesos el 2 de diciembre de 2026), está licenciado bajo Apache 2.0 y su público objetivo son desarrolladores que quieran integrar traducción multilingüe local, sin dependencia de API, en aplicaciones de escritorio o pipelines en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia `hunyuan_v1_dense`) |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (este repo); el autor publica también una variante de 8 bits |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, entre otros, incluyendo lenguas de bajos recursos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (cuantizado, librería `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia `hunyuan_v1_dense`, con 1.8B parámetros, diseñado específicamente para traducción automática multilingüe. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a la model card del modelo base `tencent/Hy-MT3-1.8B`, que no se incluye en la información proporcionada. Lo que sí se documenta es el objetivo de cobertura: 102 idiomas, con énfasis en pares que incluyen chino e inglés y en lenguas de bajos recursos que rara vez aparecen en modelos de traducción abiertos.

La innovación técnica de este artefacto no está en la arquitectura, sino en el proceso de cuantización. Xylolabs aplica un pipeline propio (referenciado como `tensix-bfp-gptq`) para producir pesos MLX de 4 bits con una degradación medida y documentada: KL de 0,070610 en WikiText-2, 0,070797 en chat y 0,080821 en texto reservado, con top-1 de 85,3 %, 87,0 % y 85,3 % respectivamente. La versión de pesos actual (2 de diciembre de 2026) mejoró el KL de 0,1730 a 0,0706 respecto a la publicación inicial, lo que indica un trabajo de calibración iterativo.

## Capacidades

- Traducción automática entre 102 idiomas, con prompt en lenguaje natural que indica el idioma destino y la instrucción de devolver solo la traducción.
- Traducción bidireccional verificada en los seis pares evaluados: en-zh, zh-en, en-ko, ko-en, en-ja y ja-en.
- Manejo de contextos largos de hasta 256K tokens, adecuado para documentos completos o memorias de traducción extensas.
- Cobertura de lenguas de bajos recursos: cebuano, waray, yiddish, tibetano, gaélico escocés, criollo haitiano, kurdo sorani, entre otras.
- Ejecución local en Apple Silicon mediante `mlx-lm` (versión 0.32.2 en el ejemplo oficial).
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Traducción de documentación técnica en local: un equipo con Mac puede traducir manuales completos de inglés a español o chino sin enviar el contenido a un servicio externo, aprovechando el contexto de 256K tokens para mantener coherencia terminológica en documentos largos.
- Localización de aplicaciones de escritorio: integración del modelo vía `mlx-lm` en una app macOS para traducir cadenas de interfaz y textos de ayuda al vuelo, con un artefacto de solo 1,04 GB que se distribuye junto a la aplicación.
- Subtitulado y traducción de contenido audiovisual: el modelo traduce guiones y subtítulos entre pares como en-ja o en-ko, con chrF++ de 30,36 y 33,09 respectivamente en WMT24++, suficiente para una primera pasada que luego revisa un humano.
- Atención al cliente multilingüe en modo offline: traducción de mensajes entrantes en decenas de idiomas a un idioma pivote para que un agente humano los procese, sin coste por token ni dependencia de red.
- Investigación en lenguas de bajos recursos: evaluación y ajuste fino sobre idiomas como cebuano, waray o tibetano, para los que existen pocos modelos abiertos con licencia permisiva.
- Procesamiento por lotes en CI/CD: traducción automática de recursos de internacionalización (ficheros `.po`, `.json`, `.strings`) en cada release, ejecutada en un runner macOS con memoria unificada suficiente.
- Prototipado de sistemas de traducción con contexto largo: uso del modelo como baseline para experimentos de traducción de documentos con ventanas de 256K tokens.

## Benchmarks y rendimiento

Datos publicados en la model card de esta cuantización (KL frente a BF16 y chrF++ sobre 1.200 segmentos de WMT24++, media de seis direcciones):

| Metrica | Valor |
|---|---|
| Tamano del artefacto | 1,04 GB |
| WikiText-2 KL | 0,070610 |
| WikiText-2 top-1 | 85,275 % |
| Chat KL | 0,070797 |
| Chat top-1 | 87,020 % |
| Held-out KL | 0,080821 |
| Held-out top-1 | 85,294 % |
| chrF++ (media 6 direcciones) | 40,91 |

chrF++ por dirección:

| Direccion | chrF++ |
|---|---|
| en-zh | 33,54 |
| zh-en | 50,47 |
| en-ko | 33,09 |
| ko-en | 51,20 |
| en-ja | 30,36 |
| ja-en | 46,83 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos de traducción; la model card remite a un `BENCHMARKS.md` del repositorio para la comparación completa con rivales, que no se incluye en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,04 GB para los pesos en 4 bits; el consumo real en inferencia añade la caché KV, que crece con el contexto (relevante si se usan ventanas cercanas a 256K tokens).
- Hardware objetivo: Apple Silicon con memoria unificada. La model card lista Mac Studio M5 Max (36, 48, 64 y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB) como configuraciones de referencia.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada para contextos cortos; para contextos largos conviene 32 GB o más.
- No es ejecutable en GPU NVIDIA ni AMD con este formato: los pesos son MLX y requieren `mlx-lm`; para CUDA habría que usar el modelo base en safetensors estándar o una cuantización GGUF, no disponible en la información proporcionada.
- Opciones de despliegue: `mlx-lm` 0.32.2 (CLI `mlx_lm.generate` o API Python). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1,8B | 256K | Apache 2.0 | MLX 4-bit (1,04 GB) | Este artefacto; chrF++ 40,91 en WMT24++ (6 direcciones) |
| tencent/Hy-MT3-1.8B | 1,8B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base; referencia de calidad frente al que se mide el KL |
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1,8B | 256K | Apache 2.0 | MLX 8-bit (1,9 GB) | Variante de mayor precisión del mismo autor, recomendada en la tabla de hardware |

No se dispone en la información proporcionada de comparaciones numéricas con otros modelos de traducción de tamaño similar (por ejemplo, NLLB, M2M-100 o SeamlessM4T); la model card remite a `BENCHMARKS.md` para esa comparación.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado sobre corpus web multilingües, es razonable esperar sesgos culturales y de género, pero no hay evaluación publicada en la información disponible.
- Riesgo de alucinación en traducción: el modelo puede generar contenido no presente en el texto fuente, especialmente en pares de bajos recursos o con entradas ambiguas; conviene validar con métricas automáticas y revisión humana en producción.
- La calidad es desigual por dirección: chrF++ de 30,36 en en-ja frente a 51,20 en ko-en; los pares con japonés y coreano como destino son los más débiles de los seis evaluados.
- El contexto de 256K tokens se declara en la tabla de hardware, pero no se documenta una evaluación de calidad en ventanas largas; el uso de contextos muy extensos puede degradar la fidelidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el fichero `NOTICE` del repositorio.
- Dependencia de plataforma: los pesos MLX solo se ejecutan en Apple Silicon con `mlx-lm`; no hay ruta oficial a CUDA, ROCm ni CPU genérica en este repo.
- El modelo está especializado en traducción; no debe esperarse un rendimiento competitivo en tareas generales de razonamiento, código o matemáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante 8 bits: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Librería MLX: https://github.com/ml-explore/mlx
- Pipeline de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit/blob/main/BENCHMARKS.md
