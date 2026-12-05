# netprojects/Hy-MT3-7B-MLX-4bit

## Resumen

Hy-MT3-7B-MLX-4bit es una conversión al framework MLX de Apple Silicon del modelo de traducción multilingüe tencent/Hy-MT3-7B, publicada por NetProjects (Internet Projects Ltd). El modelo original pertenece a la familia Hy-MT3 de Tencent, presentada el 24 de noviembre de 2026 en tres tamaños (1.8B, 7B y 30B-A3B), y está especializado en traducción entre aproximadamente 100 idiomas y dialectos, incluyendo las 33 lenguas de Hy-MT2, cinco lenguas minoritarias chinas y 64 lenguas añadidas como griego, rumano, húngaro y las lenguas nórdicas y bálticas.

El modelo base es un transformer denso de 32 capas con 7.504.568.320 parámetros totales. Esta versión concreta aplica cuantización afín de 4 bits con grupo de 64 sobre los pesos en safetensors, reduciendo el repositorio a 4,2 GB y permitiendo su ejecución en Macs con 8 GB de memoria unificada. Según el autor de la conversión, mantiene el 97,7% de coincidencia en el siguiente token respecto al modelo bf16 sobre 217 posiciones evaluadas, y supera la prueba de humo de traducción en 10 de 10 prompts.

Su relevancia actual radica en que permite ejecutar localmente en hardware de consumo Apple un modelo de traducción de 7B con cobertura de unas 100 lenguas, sin depender de APIs externas ni de GPUs dedicadas. Frente a Hy-MT2, Tencent reporta un 43% menos de errores de traducción, un 74% menos de omisiones o adiciones y un 40% menos de errores de seguimiento de instrucciones sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense), 32 capas |
| Parametros totales | 7.504.568.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entradas de hasta ~8K tokens; hasta 4.096 tokens nuevos de salida (recomendación de Tencent) |
| Tipos de cuantizacion | 4 bits afín, grupo de 64 (esta build); existen builds de 6 y 8 bits del mismo conversor |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-7B es un transformer denso de 32 capas, identificado en los tags del repositorio con la arquitectura `hunyuan_v1_dense`. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esa información corresponde al informe técnico de Tencent (arXiv 2611.27673) y a la model card original, no reproducidos aquí.

La innovación técnica de esta publicación no está en el modelo, sino en el proceso de conversión: se tomó la revisión fijada `f83bea8` del repositorio upstream, se verificó que cada archivo coincidía con los hashes SHA-256 del Hub, se convirtió con mlx-lm y se cuantizó a 4 bits con escala afín y grupo de 64. El autor documenta una validación de fidelidad comparando, posición a posición, el token más probable frente al modelo bf16, con un 97,7% de coincidencia sobre 217 posiciones generadas.

## Capacidades

- Traducción multilingüe entre aproximadamente 100 idiomas y dialectos, incluyendo griego, rumano, húngaro, lenguas nórdicas y bálticas, y cinco lenguas minoritarias chinas.
- Traducción con preservación de delimitadores y de datos estructurados (JSON, XML).
- Seguimiento de instrucciones de estilo y de listas de terminología mediante plantillas de prompt ("`term` translates to `translation`").
- Personalización mediante preferencias del usuario incluidas en el prompt.
- Generación de texto condicionada a la tarea de traducción; no se documentan capacidades generales de razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento extendido ni capacidades de visión o audio.
- No hay system prompt por defecto.

## Casos de uso

- Traducción de documentación técnica en local: con 4,2 GB de pesos y entradas de hasta ~8K tokens, un Mac de 16 GB puede traducir manuales y READMEs completos sin conexión, manteniendo la terminología mediante listas de términos en el prompt.
- Localización de aplicaciones con cadenas JSON o XML: las plantillas de Tencent para datos estructurados permiten traducir ficheros de recursos preservando claves y delimitadores, lo que encaja en pipelines de CI que generan builds localizadas.
- Traducción de correspondencia y textos administrativos: el modelo traduce entre lenguas europeas poco cubiertas por otros modelos abiertos (griego, rumano, húngaro, báltico) con ajustes recomendados de temperatura 0,7, top_p 0,6 y top_k 20.
- Asistencia a la traducción en editores: el servidor compatible con OpenAI (`mlx_lm.server`) permite conectar el modelo a herramientas que consumen la API de chat, útil para traductores que revisan segmentos en un editor.
- Procesamiento por lotes en estaciones de trabajo Mac: el script de generación de mlx-lm permite recorrer corpus de subtítulos o artículos y traducirlos por lotes sin coste por token.
- Prototipado de productos de traducción: al ser Apache-2.0 y ejecutable en hardware de consumo, sirve para validar flujos multilingües antes de escalar a la variante 30B-A3B o a infraestructura GPU.
- Investigación en evaluación de traducción: la disponibilidad de builds de 4, 6 y 8 bits con métricas de fidelidad documentadas permite estudiar el impacto de la cuantización en calidad de traducción.

## Benchmarks y rendimiento

La model card de esta conversión no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET). Sí documenta métricas internas de la conversión, medidas en un MacBook Pro M5 Max de 128 GB con mlx-lm 0.32.2 el 24 de noviembre de 2026:

| Metrica | 4-bit | 6-bit | 8-bit | bf16 |
|---|---|---|---|---|
| Tamano | 4,2 GB | 6,1 GB | 8,0 GB | no disponible |
| Coincidencia de siguiente token con bf16 | 97,7% | 100,0% | 99,5% | referencia |
| Prueba de humo de traduccion | 10/10 | 10/10 | 10/10 | 10/10 |
| Memoria Mac sugerida | 16 GB+ | 16 GB+ | 16 GB+ | no disponible |

Las métricas de coincidencia se calcularon sobre 217 posiciones generadas con decodificación greedy y hasta 128 tokens, en 10 prompts hacia griego, chino, japonés, alemán, francés, español, árabe y ruso, y desde griego y chino hacia inglés. La prueba de humo exige salida no vacía en el idioma o escritura de destino. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 4,2 GB de pesos; el autor sugiere 16 GB o más de memoria en el Mac para dejar margen a macOS y a un prompt largo (la descarga es como máximo el 60% de la memoria).
- Cabe en Macs de 8 GB según el selector del autor, aunque con menos margen para documentos largos.
- GPU recomendadas: exclusivamente Apple Silicon (M-series); el formato MLX no está pensado para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx_lm.generate` desde línea de comandos, API Python de `mlx_lm`, y `mlx_lm.server` como servidor compatible con OpenAI en el puerto configurado. Requiere mlx-lm 0.32.2 o superior.
- Alternativas del mismo autor para más memoria: 6 bits (6,1 GB) y 8 bits (8,0 GB) para Macs de 16 GB; 30B-A3B en 4, 6 y 8 bits para 32, 48 y 64 GB respectivamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-MLX-4bit (esta ficha) | 7,5B denso | ~8K entrada / 4K salida | MLX safetensors 4-bit | Apache-2.0 | Hugging Face, 4,2 GB |
| Hy-MT3-7B-MLX-6bit (mismo autor) | 7,5B denso | ~8K entrada / 4K salida | MLX safetensors 6-bit | Apache-2.0 | Hugging Face, 6,1 GB |
| Hy-MT3-7B-MLX-8bit (mismo autor) | 7,5B denso | ~8K entrada / 4K salida | MLX safetensors 8-bit | Apache-2.0 | Hugging Face, 8,0 GB |
| tencent/Hy-MT3-7B (original) | 7,5B denso | ~8K entrada / 4K salida | safetensors bf16 | Apache-2.0 | Hugging Face |
| Hy-MT3-30B-A3B (flagship, vía builds MLX del mismo autor) | 30B MoE (A3B) | no disponible | MLX 4/6/8-bit | Apache-2.0 | Hugging Face, 16,9-32,0 GB |

No se dispone en la información proporcionada de comparaciones con modelos de traducción de otros fabricantes ni de métricas de calidad (BLEU, COMET) frente a alternativas.

## Limitaciones y advertencias

- Modelo especializado en traducción: no se documentan capacidades generales de razonamiento, código o matemáticas, por lo que no debe emplearse como modelo de propósito general.
- La cuantización a 4 bits reduce la fidelidad: 97,7% de coincidencia con bf16 frente al 100% de la build de 6 bits; para producción con requisitos estrictos de calidad conviene evaluar la build de 6 bits.
- La ventana de contexto es limitada (~8K tokens de entrada y 4.096 de salida según recomendación del autor); documentos largos requieren troceado.
- No hay system prompt por defecto; el comportamiento depende de la plantilla de prompt utilizada.
- La model card no detalla sesgos conocidos, riesgo de alucinación ni comportamiento en idiomas de bajos recursos más allá de la cobertura declarada.
- Licencia Apache-2.0, que permite uso comercial; el archivo LICENSE.txt es el original de Tencent sin modificar y el NOTICE describe la conversión. Se debe citar el trabajo de Tencent.
- NetProjects no está afiliado a Tencent; la garantía de calidad de la conversión recae en el publicador de la build.
- Requiere Apple Silicon y mlx-lm 0.32.2 o superior; no es desplegable en GPU NVIDIA con las herramientas habituales (vLLM, TGI) sin reconvertir los pesos.
- Las métricas de fidelidad se midieron en un único equipo (MacBook Pro M5 Max) y con un conjunto reducido de 10 prompts; no constituyen una evaluación exhaustiva.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Modelo base original: https://huggingface.co/tencent/Hy-MT3-7B
- Build de 6 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build 30B-A3B 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 30B-A3B 6-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 30B-A3B 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Build 1.8B 8-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build 1.8B 4-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Perfil del publicador en Hugging Face: https://huggingface.co/netprojects
- Sitio del publicador: https://netprojects.com
- Informe técnico de Tencent: arXiv 2611.27673
