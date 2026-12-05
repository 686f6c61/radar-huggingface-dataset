# netprojects/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una conversión cuantizada a 4 bits del modelo de traducción multilingüe tencent/Hy-MT3-1.8B, publicada por NetProjects (Internet Projects Ltd) para su ejecución en Apple Silicon mediante la librería MLX. El modelo base lo desarrolla Tencent y forma parte de la familia Hy-MT3, presentada el 24 de noviembre de 2026 en tres tamaños (1.8B, 7B y 30B-A3B). Esta variante concreta es la más pequeña de la familia y está pensada para portátiles y trabajos rápidos: es un transformer denso de 32 capas con 1.791.080.448 parámetros.

El modelo resuelve traducción automática entre aproximadamente 100 idiomas y dialectos, incluyendo los 33 idiomas de Hy-MT2, cinco lenguas y dialectos minoritarios chinos y 64 idiomas añadidos como griego, rumano, húngaro y las lenguas nórdicas y bálticas. Según Tencent, frente a Hy-MT2 reduce un 43% los errores de traducción, un 74% las omisiones o adiciones y un 40% los fallos de seguimiento de instrucciones. La relevancia de esta build reside en que permite ejecutar localmente en un Mac con 8 GB de memoria un modelo que, según el autor original, supera a servicios comerciales como Microsoft Translator y Qwen-MT-Flash en traducción general.

El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache-2.0, la misma del modelo base. La conversión se realizó con mlx-lm y cuantización afín de 4 bits con grupo de tamaño 64, fijada a la revisión `57bf8ed` del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense), 32 capas |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | entradas de hasta ~8K tokens; hasta 4.096 tokens nuevos de salida (recomendación de Tencent) |
| Tipos de cuantizacion | 4 bits afín, grupo de 64 (build MLX); existe build de 8 bits del mismo autor |
| Idiomas soportados | ~100 idiomas y dialectos (incluye 33 de Hy-MT2, 5 lenguas minoritarias chinas y 64 nuevos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32 capas con arquitectura identificada como `hunyuan_v1_dense`, orientado específicamente a traducción multilingüe. Esta build no reentrena ni modifica el modelo: aplica cuantización afín de 4 bits con grupo de 64 sobre los pesos originales en bf16 mediante mlx-lm, lo que reduce el tamaño de 3,6 GB aproximados (bf16) a 1,0 GB. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde a la model card original de Tencent y al informe técnico arXiv 2611.27673.

La innovación destacable de esta build es la verificación de fidelidad frente al modelo en bf16: el autor comparó el token más probable en cada posición generada sobre 10 prompts (greedy, hasta 128 tokens) y obtuvo una coincidencia del 93,4% en 211 posiciones para la versión de 4 bits, frente al 100,0% de la de 8 bits. Además, la prueba de humo de traducción (10 prompts hacia griego, chino, japonés, alemán, francés, español, árabe y ruso, y desde griego y chino hacia inglés) pasó 10/10. El modelo soporta plantillas de prompt para listas de terminología, estilo requerido, preferencias personales, preservación de delimitadores y traducción de datos estructurados (JSON, XML).

## Capacidades

- Traducción automática multilingüe entre aproximadamente 100 idiomas y dialectos, incluyendo lenguas minoritarias chinas y lenguas europeas de reciente incorporación.
- Traducción bidireccional verificado en pruebas hacia griego, chino, japonés, alemán, francés, español, árabe y ruso, y desde griego y chino hacia inglés.
- Seguimiento de instrucciones de formato: salida solo del texto traducido, sin explicaciones adicionales.
- Soporte de listas de terminología mediante plantillas del tipo "`term` translates to `translation`".
- Traducción con estilo requerido y preferencias personales del usuario.
- Preservación de delimitadores y traducción de datos estructurados (JSON, XML).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica en local: un desarrollador puede traducir READMEs y guías entre idiomas europeos y asiáticos en su Mac sin enviar contenido a servicios en la nube, gracias al tamaño de 1,0 GB y a la ventana de entrada de ~8K tokens.
- Localización de aplicaciones con preservación de formato: el soporte de plantillas para JSON y XML permite traducir ficheros de recursos i18n manteniendo claves y estructura, lo que encaja en pipelines de build automatizados.
- Traducción de correspondencia y textos de atención al cliente: el modelo puede procesar conversaciones y correos con terminología específica mediante listas de términos, reduciendo errores en nombres de producto y marcas.
- Subtitulado y traducción de contenido audiovisual: con hasta 4.096 tokens de salida por petición, es adecuado para traducir guiones y subtítulos de duración media en una sola pasada.
- Traducción de documentación legal o administrativa con estilo controlado: las plantillas de estilo requerido y preferencias permiten fijar registro formal y consistencia terminológica.
- Prototipado y evaluación de sistemas de traducción: al ser una build MLX de 4 bits con servidor compatible con OpenAI (`mlx_lm.server`), sirve para comparar calidad frente a bf16 o 8 bits en entornos de investigación con Apple Silicon.
- Traducción de lenguas minoritarias: cubre cinco lenguas y dialectos minoritarios chinos y lenguas nórdicas y bálticas que muchos servicios comerciales no atienden con calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de fidelidad de la cuantización y de la prueba de humo de traducción, no resultados de MMLU, HumanEval, GSM8K ni BLEU/COMET.

| Metrica | 4 bits | 8 bits | bf16 |
|---|---|---|---|
| Coincidencia de siguiente token con bf16 | 93,4% (211 posiciones) | 100,0% | referencia |
| Prueba de humo de traducción | 10/10 | 10/10 | 10/10 |
| Tamano del repo | 1,0 GB | 1,9 GB | no disponible |

## Requisitos de hardware

- Memoria recomendada: 8 GB o más de memoria unificada en Mac; el autor sugiere 8 GB como mínimo para esta build de 4 bits.
- GPU recomendadas: Apple Silicon (probado en MacBook Pro M5 Max de 128 GB); no está pensado para GPU NVIDIA ni AMD.
- Cabe en cualquier Mac con 8 GB de memoria unificada; es la opción más ligera de la familia según el selector del autor.
- Despliegue: mlx-lm (versión >= 0.32.2) mediante `mlx_lm.generate`, API de Python o servidor compatible con OpenAI (`mlx_lm.server`). No es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-MLX-4bit (este) | 1,79B | ~8K entrada | Apache-2.0 | Hugging Face, MLX | 1,0 GB, 93,4% de coincidencia con bf16 |
| Hy-MT3-1.8B-MLX-8bit | 1,79B | ~8K entrada | Apache-2.0 | Hugging Face, MLX | 1,9 GB, 100% de coincidencia con bf16, recomendado por el autor |
| Hy-MT3-7B-MLX-4bit | ~7B | no disponible | Apache-2.0 | Hugging Face, MLX | 4,2 GB, mayor calidad a costa de más memoria |
| Hy-MT3-30B-A3B-MLX-6bit | 30B (MoE, A3B) | no disponible | Apache-2.0 | Hugging Face, MLX | 24,4 GB, recomendado para Mac de 48 GB |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce divergencia frente a bf16: solo el 93,4% de los tokens más probables coinciden, por lo que puede haber diferencias en traducciones largas o ambiguas; el propio autor recomienda la build de 8 bits cuando la fidelidad es prioritaria.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas; esa información debe consultarse en la card original de Tencent.
- El contexto de entrada está limitado a unos 8K tokens según la recomendación de Tencent; documentos más largos requieren fragmentación.
- El modelo está diseñado para traducción; no se documentan capacidades de razonamiento general, código o tool calling, por lo que no debe emplearse como modelo de propósito general.
- Solo funciona en Apple Silicon con mlx-lm >= 0.32.2; no hay soporte para CUDA, ROCm ni CPU x86 en este formato.
- Aunque la licencia es Apache-2.0 y permite uso comercial, se debe conservar el fichero LICENSE.txt de Tencent y citar su trabajo según indica el aviso NOTICE.
- NetProjects no está afiliado a Tencent; la responsabilidad sobre la calidad del modelo base recae en el autor original.
- El repositorio tiene pocas descargas (249) y ningún "like", lo que limita la validación comunitaria de esta build concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Build de 8 bits del mismo autor: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build de 7B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build de 7B en 6 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build de 7B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build de 30B-A3B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build de 30B-A3B en 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 30B-A3B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio web del autor: https://netprojects.com
- Informe técnico: arXiv 2611.27673 (referenciado en la model card)
