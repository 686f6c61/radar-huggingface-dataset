# pfnet/plamo-3-translate-2b

## Resumen

PLaMo 3 Translate 2B es un modelo de lenguaje especializado en traducción desarrollado por Preferred Networks (PFN), construido sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón. Sobre esa base, PFN realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos centrados en traducción, lo que da lugar a un modelo dedicado exclusivamente a esta tarea.

El modelo cubre traducción entre 53 idiomas, con un máximo de 32.768 tokens combinados de entrada y salida durante el entrenamiento, lo que permite traducir pasajes largos en una sola pasada. Además, acepta contexto circundante y glosarios como entrada, y permite elegir entre estilo llano y estilo cortés para la salida en japonés.

Con 2.878.595.584 parámetros reales (según safetensors), se posiciona como la variante intermedia de una familia de cuatro tamaños (0.8B, 2B, 8B y 31B). Es relevante porque demuestra que un modelo de menos de 3.000 millones de parámetros puede superar a LLMs especializados en traducción de mayor tamaño en las métricas publicadas, y porque se distribuye en múltiples formatos cuantizados (FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX) que facilitan su despliegue en hardware muy diverso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia PLaMo 3, código personalizado `plamo3`) |
| Parametros totales | 2.878.595.584 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens combinados de entrada y salida (máximo durante entrenamiento) |
| Tipos de cuantizacion | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License |
| Formato de pesos | safetensors (BF16); variantes GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura PLaMo 3, un transformer con código personalizado (etiqueta `custom_code` y `plamo3` en el repositorio), preentrenado en el marco de la colaboración entre PFN y NICT (PLaMo 3 NICT). Sobre ese modelo base, PFN aplicó un entrenamiento adicional con decenas de miles de millones de tokens de datos orientados específicamente a traducción. La model card no detalla la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco especifica innovaciones como decodificación especulativa o atención lineal.

Un aspecto técnico destacable es la ventana de 32.768 tokens que cubre entrada y salida conjuntamente, lo que obliga a segmentar documentos más largos para que la suma de ambos lados no exceda ese límite. El modelo acepta contexto circundante y glosarios como parte de la entrada, lo que permite desambiguar términos y respetar terminología específica de dominio. Para japonés, admite la selección entre estilo llano y estilo cortés en la salida.

## Capacidades

- Traducción entre 53 idiomas, incluyendo pares que no involucran al inglés ni al japonés.
- Traducción de pasajes largos en una sola pasada, hasta 32.768 tokens combinados de entrada y salida.
- Uso de contexto circundante para mejorar la coherencia en documentos extensos.
- Uso de glosarios para forzar terminología concreta.
- Selección de estilo de salida en japonés: llano o cortés.
- Procesamiento de texto multilingüe con cobertura amplia de lenguas de Asia, Europa del Este, Oriente Medio y África.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No está ajustado para diálogo conversacional ni para seguir instrucciones: cualquier instrucción presente en la entrada se trata como texto a traducir.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Localización de documentación técnica: el modelo puede traducir manuales y guías completas por segmentos, manteniendo coherencia terminológica gracias al soporte de glosarios y contexto circundante, y respetando el límite de 32.768 tokens por operación.
- Traducción de artículos y contenido editorial: para textos periodísticos o de blog entre japonés, inglés y el resto de los 53 idiomas, con la ventaja de que el modelo maneja pares directos sin pivotar por inglés.
- Atención al cliente multilingüe: integrado como capa de traducción en sistemas de ticketing o chat, permite traducir mensajes entrantes y salientes en tiempo real; su tamaño de 2B facilita el despliegue en infraestructura modesta y su licencia permite uso no comercial sin registro.
- Subtitulado y transcripción multilingüe: traducción de transcripciones y subtítulos entre idiomas asiáticos y europeos, aprovechando el soporte de tailandés, vietnamita, indonesio, coreano, chino simplificado y tradicional, entre otros.
- Traducción jurídica o administrativa asistida: con glosarios específicos por dominio, el modelo puede aplicar terminología legal o institucional consistente en documentos largos, aunque requiere revisión humana por el riesgo de alucinación.
- E-commerce internacional: traducción de fichas de producto, descripciones y reseñas entre decenas de idiomas, con la posibilidad de desplegar la variante GGUF o MLX-4bit en servidores sin GPU dedicada o en equipos Apple.
- Investigación en traducción automática: al ser un modelo abierto con pesos publicados y múltiples cuantizaciones, sirve como base para experimentos académicos y comparativas de calidad entre formatos (BF16 frente a FP8, W4A16, etc.).

## Benchmarks y rendimiento

La model card presenta resultados en forma de figura, no de tabla numérica, por lo que no se dispone de cifras concretas en la información proporcionada. Los datos cualitativos indicados son:

| Evaluación | Métrica | Resultado |
|---|---|---|
| Japonés–inglés | Media de PFTB, SaaS y WMT24++ COMET-22 | Superior a TranslateGemma y HY-MT2 en todos los casos (sin cifras) |
| Japonés ↔ 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | Superior a los modelos comparados (sin cifras) |
| Inglés ↔ 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | Superior a los modelos comparados (sin cifras) |

Los 14 idiomas evaluados en FLORES+ junto con japonés e inglés son: árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino simplificado, chino tradicional, alemán, francés, vietnamita y ruso. La model card afirma que incluso la variante de 2B supera a los LLMs especializados en traducción comparados en todas las métricas, pero no se publican los valores numéricos en el texto disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 5,8 GB solo para pesos (el repositorio ocupa 5,8 GB), más overhead de activaciones y caché KV; en la práctica, entre 7 y 9 GB para contextos moderados.
- VRAM estimada en FP8: alrededor de 3 GB para pesos.
- VRAM estimada en W4A16 / W4AFP8 / NVFP4: en torno a 1,5–2 GB para pesos, lo que permite ejecución en GPUs de gama media y baja.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput en BF16 o FP8; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para inferencia local en BF16 o cuantizado.
- Cabe en GPU de consumo: sí, en todas las variantes cuantizadas (W4A16, GGUF, MLX-4bit) y en BF16 en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el código personalizado `plamo3`); llama.cpp y Ollama a través de la variante GGUF; MLX en Apple Silicon mediante la variante MLX-4bit; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 2B | 2,88B | 32.768 (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 0.8B | ~0,8B | 32.768 (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 8B | ~8B | 32.768 (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 31B | ~31B | 32.768 (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de comparación en sus evaluaciones, pero no proporciona sus especificaciones técnicas ni cifras numéricas de rendimiento. No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción y no ha sido ajustado por instrucciones para diálogo ni para otras tareas; cualquier instrucción incluida en la entrada se traduce como texto, no se ejecuta.
- Riesgo de alucinación inherente a los modelos generativos: puede producir traducciones plausibles pero incorrectas, especialmente en terminología especializada o idiomas de bajos recursos.
- El límite de 32.768 tokens cubre entrada y salida conjuntamente; los documentos más largos deben segmentarse, lo que puede afectar a la coherencia entre segmentos.
- La licencia PLaMo Community License permite uso personal, educativo y académico sin registro, pero el uso comercial está sujeto a condiciones adicionales que deben consultarse en el enlace oficial.
- No se detallan en la información disponible los sesgos conocidos del modelo ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo lingüístico o cultural.
- La cobertura de 53 idiomas no implica calidad uniforme: la evaluación publicada se limita a 15 idiomas (japonés, inglés y 13 adicionales), por lo que el rendimiento en el resto es desconocido.
- Requiere `trust_remote_code=True` en transformers debido al código personalizado `plamo3`, lo que implica ejecutar código del repositorio y debe evaluarse en entornos de producción.
- No soporta tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado como componente de pipelines agénticos.

## Enlaces

- Repositorio Hugging Face (BF16): https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-2b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-2b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-2b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-2b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-2b-MLX-4bit
- Modelo 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Modelo 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Modelo 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-2b/blob/main/README_ja.md
