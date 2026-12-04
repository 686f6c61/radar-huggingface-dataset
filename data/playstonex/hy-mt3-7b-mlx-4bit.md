# playstonex/Hy-MT3-7B-MLX-4bit

## Resumen

Hy-MT3-7B-MLX-4bit es una conversión al framework MLX de Apple Silicon del modelo de traducción multilingüe tencent/Hy-MT3-7B, publicada por el usuario playstonex. El modelo base es la variante intermedia de la familia Hy-MT3 de Tencent, lanzada el 24 de noviembre de 2026 junto con las versiones 1.8B (orientada a dispositivos) y 30B-A3B (insignia, con arquitectura MoE). Se trata de un transformer denso de 32 capas y 7.504.568.320 parámetros, especializado en traducción automática entre aproximadamente 100 idiomas y dialectos.

La relevancia de esta ficha concreta reside en su formato: los pesos originales en bf16 se han convertido a MLX y cuantizado a 4 bits (cuantización afín con grupo de 64), reduciendo el repositorio a 4,2 GB y permitiendo ejecutar el modelo en Macs con 8 GB de memoria unificada. Según la model card, esta cuantización mantiene el 97,7% de coincidencia en el siguiente token respecto al modelo bf16 sobre 217 posiciones evaluadas, y supera una prueba de humo de traducción en 10 de 10 prompts.

El modelo cubre los 33 idiomas de Hy-MT2, cinco lenguas y dialectos minoritarios chinos y 64 idiomas nuevos (griego, rumano, húngaro, lenguas nórdicas y bálticas, entre otros). Frente a Hy-MT2, Tencent reporta un 43% menos de errores de traducción, un 74% menos de omisiones o adiciones y un 40% menos de errores de seguimiento de instrucciones sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas (familia hunyuan_v1_dense) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | entradas de hasta ~8K tokens; hasta 4096 tokens nuevos de salida (configuracion recomendada por Tencent) |
| Tipos de cuantizacion | 4 bits (afín, grupo 64) en este repo; existen builds MLX de 6 y 8 bits de NetProjects |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 4,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32 capas identificado en los tags como `hunyuan_v1_dense`, la arquitectura de la familia Hunyuan de Tencent. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; sí indica que Hy-MT3 se entrenó para traducción multilingüe con soporte de instrucciones, plantillas de terminología, estilos requeridos y preservación de delimitadores en datos estructurados (JSON, XML). No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineación.

La innovación principal de esta publicación no está en el modelo sino en el proceso de conversión: los pesos bf16 de la revisión `f83bea8` de tencent/Hy-MT3-7B se convirtieron con mlx-lm (>=0.32.2) y se cuantizaron a 4 bits. El autor verificó la integridad de los ficheros fuente contra los hashes SHA-256 del Hub y midió la fidelidad de la cuantización comparando el token más probable en cada posición generada frente al modelo bf16, obteniendo un 97,7% de coincidencia. La decodificación recomendada es temperatura 0,7, top_p 0,6, top_k 20 y penalización de repetición 1,05.

## Capacidades

- Traducción automática multilingüe entre aproximadamente 100 idiomas y dialectos, incluyendo griego, rumano, húngaro, lenguas nórdicas y bálticas y cinco lenguas minoritarias chinas.
- Traducción bidireccional hacia y desde inglés, chino, japonés, alemán, francés, español, árabe y ruso, entre otros (verificado en la prueba de humo).
- Seguimiento de instrucciones de traducción: idioma destino explícito, formato de salida restringido ("solo el resultado traducido").
- Soporte de listas de terminología mediante plantillas del tipo "`term` translates to `translation`".
- Traducción con estilo requerido y preferencias personales indicadas en el prompt.
- Traducción de datos estructurados (JSON, XML) preservando delimitadores.
- Plantilla de chat aplicable mediante `apply_chat_template`; no hay system prompt por defecto.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción local en Mac sin conexión: el modelo cabe en 4,2 GB y se ejecuta con mlx-lm en un Mac con 8 GB de memoria unificada, lo que permite traducir documentos confidenciales sin enviar datos a servicios en la nube.
- Localización de software: la preservación de delimitadores en JSON y XML y las plantillas de terminología permiten traducir ficheros de recursos y cadenas de interfaz manteniendo claves y marcado intactos.
- Traducción de documentación técnica con glosario: las listas de terminología garantizan coherencia de términos especializados a lo largo de un corpus.
- Atención al cliente multilingüe en el borde: un servidor compatible con OpenAI (`mlx_lm.server`) permite integrar el modelo en un backend local que traduzca conversaciones multi-turno con entradas de hasta ~8K tokens.
- Traducción de correspondencia y textos administrativos: el modo de estilo requerido y las preferencias personales en el prompt permiten ajustar el registro (formal, informal) por encargo.
- Prototipado e investigación en traducción automática: el tamaño de 7B y la licencia Apache-2.0 facilitan experimentos reproducibles y comparaciones con el modelo bf16 de referencia.
- Traducción de contenido editorial en lotes: la ventana de salida de hasta 4096 tokens admite párrafos y secciones largas en una sola pasada.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) para este modelo. La model card sí aporta métricas comparativas frente a Hy-MT2 reportadas por Tencent y métricas de fidelidad de la cuantización:

| Metrica | Resultado |
|---|---|
| Reduccion de errores de traduccion vs Hy-MT2 | 43% menos |
| Reduccion de omisiones o adiciones vs Hy-MT2 | 74% menos |
| Reduccion de errores de seguimiento de instrucciones vs Hy-MT2 | 40% menos |
| Coincidencia de siguiente token vs bf16 (4 bits) | 97,7% sobre 217 posiciones |
| Coincidencia de siguiente token vs bf16 (6 bits) | 100,0% |
| Coincidencia de siguiente token vs bf16 (8 bits) | 99,5% |
| Prueba de humo de traduccion (4 bits) | 10/10 prompts |

## Requisitos de hardware

- VRAM/memoria unificada: 4,2 GB de pesos en 4 bits; el autor sugiere un Mac con 8 GB como mínimo para este build, reservando espacio para macOS y un prompt largo.
- GPU: orientado a Apple Silicon (probado en un MacBook Pro M5 Max de 128 GB); no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; para mayor fidelidad se recomiendan los builds de 6 bits (6,1 GB) o 8 bits (8,0 GB) en máquinas de 16 GB.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate`, API de Python y `mlx_lm.server` compatible con OpenAI). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-MLX-4bit (este) | 7,5B denso | ~8K entrada | MLX 4 bits, 4,2 GB | Apache-2.0 | 97,7% coincidencia con bf16 |
| netprojects/Hy-MT3-7B-MLX-6bit | 7,5B denso | ~8K entrada | MLX 6 bits, 6,1 GB | Apache-2.0 | 100% coincidencia con bf16; recomendado por NetProjects |
| netprojects/Hy-MT3-7B-MLX-8bit | 7,5B denso | ~8K entrada | MLX 8 bits, 8,0 GB | Apache-2.0 | 99,5% coincidencia con bf16 |
| tencent/Hy-MT3-30B-A3B | 30B (MoE, A3B) | no disponible | bf16 y builds MLX | Apache-2.0 | Variante insignia; build 4 bits de 16,9 GB para 32 GB de memoria |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de traducción con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce desviaciones respecto al bf16: un 2,3% de posiciones generadas difieren en el token más probable, lo que puede afectar a matices en textos sensibles.
- El modelo está especializado en traducción; no se documentan capacidades generales de razonamiento, código o matemáticas, y no debe asumirse que las tenga.
- La ventana de entrada es de aproximadamente 8K tokens; documentos más largos requieren troceado, y los documentos largos necesitan más memoria que la estimada para prompts cortos.
- No hay system prompt por defecto; el comportamiento depende de las instrucciones del usuario, lo que puede generar salidas no deseadas si el prompt es ambiguo.
- Riesgo de alucinación y de omisiones o adiciones en textos muy especializados o con terminología fuera del glosario proporcionado.
- No se dispone de información sobre sesgos lingüísticos o culturales específicos; al cubrir ~100 idiomas, la calidad puede variar entre pares de lenguas.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el fichero LICENSE.txt de Tencent y citar su trabajo según la model card original.
- Esta publicación no está afiliada a Tencent y es una conversión de terceros; para producción conviene validar contra el modelo bf16 original.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/playstonex/Hy-MT3-7B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Build de 6 bits (recomendado por NetProjects): https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build de 4 bits de NetProjects: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build 30B-A3B 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 30B-A3B 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 30B-A3B 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Build 1.8B 8 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build 1.8B 4 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
- Informe técnico (arXiv): 2611.27673
