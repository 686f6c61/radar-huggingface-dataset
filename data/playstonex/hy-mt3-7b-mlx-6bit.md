# playstonex/Hy-MT3-7B-MLX-6bit

## Resumen

Hy-MT3-7B-MLX-6bit es una conversión a formato MLX del modelo de traducción multilingüe Hy-MT3-7B desarrollado por Tencent, publicada por el usuario playstonex (NetProjects) para su ejecución en Apple Silicon. El modelo base pertenece a la familia Hy-MT3, presentada el 24 de noviembre de 2026 en tres tamaños (1.8B, 7B y 30B-A3B), y está especializado en traducción entre aproximadamente 100 idiomas y dialectos, incluyendo las 33 lenguas de Hy-MT2, cinco lenguas minoritarias chinas y 64 idiomas añadidos como griego, rumano, húngaro y las lenguas nórdicas y bálticas.

La versión aquí descrita es una cuantización afín de 6 bits (grupo 64) del modelo denso de 7B parámetros, generada con mlx-lm y con un tamaño de repositorio de 6,1 GB. Según las comprobaciones del autor, esta cuantización reproduce el 100,0% de los tokens más probables del modelo bf16 en 217 posiciones evaluadas, lo que la convierte en la opción recomendada para Macs con 16 GB de memoria unificada o más.

El interés de esta ficha radica en que permite ejecutar localmente un modelo de traducción de calidad cercana a la de referencia en hardware de consumo de Apple, sin necesidad de GPU dedicada, manteniendo la licencia Apache-2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense), 32 capas |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | entradas de hasta ~8K tokens; hasta 4.096 tokens nuevos de salida (recomendación de Tencent) |
| Tipos de cuantizacion | 6 bits afín, grupo 64 (esta build); existen builds de 4 y 8 bits del mismo autor |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevos como griego, rumano, húngaro, nórdicas y bálticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-7B es un transformer denso de 32 capas con 7.504.568.320 parámetros, etiquetado en Hugging Face con la arquitectura `hunyuan_v1_dense`. La familia Hy-MT3 se publicó en tres variantes: 1.8B orientada a dispositivo, 7B (esta) y 30B-A3B como modelo insignia con arquitectura MoE. Tencent reporta frente a Hy-MT2 una reducción del 43% en errores de traducción, del 74% en omisiones o adiciones y del 40% en errores de seguimiento de instrucciones sobre datos reales.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El informe técnico citado (arXiv 2611.27673) es la referencia para esos datos. La conversión a MLX se realizó con mlx-lm 0.32.2 sobre la revisión `f83bea8` del modelo original, verificando que todos los ficheros fuente coinciden con los hashes SHA-256 del Hub.

## Capacidades

- Traducción multilingüe entre aproximadamente 100 idiomas y dialectos, incluyendo lenguas minoritarias chinas y europeas de reciente incorporación.
- Seguimiento de instrucciones de traducción: conservación de terminología mediante plantillas del tipo "`term` translates to `translation`", estilo requerido y preferencias personales.
- Traducción preservando delimitadores y datos estructurados (JSON, XML).
- Traducción con salida limpia (solo el resultado, sin explicaciones adicionales) cuando se indica en el prompt.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio; el pipeline declarado es exclusivamente `translation`.
- No se especifica un modo de razonamiento ni etiquetas think en la documentación consultada.

## Casos de uso

- Traducción de documentación técnica en local: el modelo traduce entre idiomas europeos y asiáticos con contexto de hasta ~8K tokens, adecuado para ficheros de documentación de tamaño medio en un Mac de 16 GB.
- Localización de aplicaciones con datos estructurados: gracias a las plantillas para JSON y XML, puede traducir ficheros de recursos i18n preservando claves y delimitadores, integrándose en un pipeline de build.
- Traducción de correspondencia y textos administrativos: con instrucciones de estilo y terminología, resulta útil para traducir comunicaciones con vocabulario controlado (por ejemplo, términos legales o médicos).
- Servidor de traducción compatible con OpenAI: mediante `mlx_lm.server` se expone una API local que puede consumir cualquier cliente compatible, útil para prototipos y herramientas internas.
- Traducción de subtítulos o textos cortos en lote: el tamaño de 6,1 GB y la velocidad en Apple Silicon permiten procesar lotes de frases con baja latencia en un portátil.
- Evaluación y comparación de cuantizaciones: al existir builds de 4, 6 y 8 bits con métricas de acuerdo con bf16 publicadas, sirve para estudiar el impacto de la cuantización en tareas de traducción.
- Traducción de lenguas minoritarias: cubre idiomas poco representados en otros modelos (griego, rumano, húngaro, báltico, lenguas minoritarias chinas), lo que lo hace útil para proyectos de preservación lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización respecto al modelo bf16:

| Build | Tamano | Mismo siguiente token que bf16 | Prueba de traduccion | Memoria Mac sugerida |
|---|---|---|---|---|
| 6-bit (esta) | 6,1 GB | 100,0% | 10/10 | 16 GB+ |
| 8-bit | 8,0 GB | 99,5% | 10/10 | 16 GB+ |
| 4-bit | 4,2 GB | 97,7% | 10/10 | 16 GB+ |

Las métricas de acuerdo se calcularon sobre 217 posiciones generadas con decodificación greedy y hasta 128 tokens, en un MacBook Pro M5 Max de 128 GB con mlx-lm 0.32.2. La prueba de traducción consistió en 10 prompts hacia griego, chino, japonés, alemán, francés, español, árabe y ruso, y desde griego y chino hacia inglés.

## Requisitos de hardware

- VRAM/memoria unificada: 6,1 GB de pesos; el autor sugiere un Mac con 16 GB o más para dejar margen a macOS y a prompts largos.
- GPU recomendadas: Apple Silicon (probado en M5 Max de 128 GB); no se documenta soporte para GPU NVIDIA o AMD en esta build MLX.
- Cabe en GPU de consumo: sí, en Macs de 16 GB en adelante; para 8 GB existe la build de 7B en 4 bits (4,2 GB) o la de 1.8B.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python), servidor compatible con OpenAI mediante `mlx_lm.server`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-MLX-6bit (esta) | 7,5B | ~8K entrada / 4K salida | MLX safetensors 6-bit | Apache-2.0 | Optimizado para Apple Silicon |
| Hy-MT3-7B-MLX-8bit | 7,5B | ~8K entrada / 4K salida | MLX safetensors 8-bit | Apache-2.0 | Mayor fidelidad (99,5%), 8,0 GB |
| Hy-MT3-7B-MLX-4bit | 7,5B | ~8K entrada / 4K salida | MLX safetensors 4-bit | Apache-2.0 | Menor huella (4,2 GB), 97,7% de acuerdo |
| Hy-MT3-30B-A3B-MLX-6bit | 30B (MoE) | no disponible | MLX safetensors 6-bit | Apache-2.0 | Modelo insignia, requiere 48 GB+ |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de traducción con modelos de otras familias (por ejemplo, NLLB o SeamlessM4T); esa comparación no está disponible en la información consultada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traducción; no está diseñado para generación abierta, código o razonamiento general.
- Riesgo de alucinación y de omisiones o adiciones en textos largos; Tencent reporta mejoras frente a Hy-MT2, pero persisten errores.
- Contexto de entrada limitado a ~8K tokens según la recomendación del autor; documentos más largos requieren troceado.
- No se documentan sesgos específicos ni evaluación de idiomas de bajos recursos más allá de la cobertura declarada.
- La licencia Apache-2.0 permite uso comercial, pero el fichero LICENSE.txt es el de Tencent sin modificar y se pide citar su trabajo.
- Esta build está pensada para Apple Silicon con mlx-lm; no es portable directamente a otros runtimes sin reconversión.
- El repositorio tiene muy pocas descargas (21) y ningún like en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No se especifica un system prompt por defecto; el comportamiento depende del prompt de usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/playstonex/Hy-MT3-7B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Build recomendada por el autor: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build del modelo insignia 30B-A3B: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Informe técnico: arXiv 2611.27673 (citado en la model card)
- Perfil del publicador: https://huggingface.co/netprojects
- Sitio del publicador: https://netprojects.com
