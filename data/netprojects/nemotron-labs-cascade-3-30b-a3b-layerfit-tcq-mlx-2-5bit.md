# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit es una compilacion cuantizada en formato MLX de 2,5 bits del modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, distribuida por NetProjects para equipos Mac con Apple Silicon. El modelo original es un transformer de mezcla de expertos (MoE) de 30.000 millones de parametros totales con unos 3.000 millones activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de 1 millon de tokens.

La aportacion de esta build es la tecnica LayerFit TCQ (quantizacion codificada en trellis): codifica los pesos de cada experto de forma conjunta a lo largo de un trellis a aproximadamente 2,4 bits por peso, usando texto que realmente se enruta a ese experto. El resultado ocupa 11,4 GB de descarga, frente a los 13,4 GB de la build LayerFit de 2,5 bits y los 15,2 GB de la de 3 bits, manteniendo una fidelidad cercana a la de mayor tamano (94,1% de coincidencia en el siguiente token sobre respuestas propias frente al 93,7% de la build de 2,5 bits estandar).

Es relevante porque demuestra que un MoE de 30B con contexto de 1M puede ejecutarse en un Mac con memoria unificada de gama alta manteniendo tool calling funcional y una calidad de razonamiento y matematicas practicamente identica a la de cuantizaciones mas grandes, algo especialmente interesante para desarrolladores que trabajan en local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H hibrida: transformer con capas de mezcla de expertos y capas Mamba (23 capas de expertos, 128 expertos por capa) |
| Parametros totales | 30B (modelo base) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2,5 bits LayerFit TCQ (~2,4 bits por peso en expertos); capas de atencion, Mamba y expertos compartidos, embeddings y capa de salida en 8 bits; routers y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | MLX safetensors con codigo personalizado (`cascade_trellis.py`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de arquitectura hibrida Nemotron H que combina capas de atencion, capas Mamba (state space models) y 23 capas de mezcla de expertos con 128 expertos cada una. De los 30.000 millones de parametros totales, aproximadamente 3.000 millones se activan por token. NVIDIA lo entreno para tareas agenticas de programacion, uso de herramientas y razonamiento, con una ventana de contexto de 1 millon de tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La build de NetProjects se genera a partir de la revision `69f8b672` de los pesos de NVIDIA y aplica LayerFit TCQ: los pesos de cada experto se codifican conjuntamente a lo largo de un trellis a unos 2,4 bits por peso, calibrados sobre el texto que efectivamente se enruta a ese experto. El decodificador desempaqueta los expertos necesarios en la GPU dentro de la propia multiplicacion; en Macs M5 aprovecha las unidades matriciales de la GPU y en el resto de Macs usa una ruta alternativa. Las capas de atencion, Mamba y expertos compartidos, los embeddings y la capa de salida se mantienen en 8 bits, mientras que routers y normas permanecen en BF16. El formato trellis y su herramienta de redondeo provienen del proyecto Sushi (licencia MIT); el decodificador MLX y el texto de muestra son de NetProjects. Los detalles del recipe estan en `layerfit-recipe.json`.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto (etiquetas think) y posibilidad de desactivarlo con `enable_thinking=False`.
- Razonamiento multi-paso y resolucion de problemas matematicos (la build acierta 187 de 200 preguntas de GSM8K).
- Generacion de codigo y programacion agentica, objetivo principal declarado del modelo base.
- Soporte de tool calling y function calling, verificado en la build y disponible tambien a traves del servidor compatible con OpenAI de `mlx_lm.server`.
- Capacidades de agente con contexto de hasta 1 millon de tokens.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Ejecucion local en Apple Silicon mediante MLX, con `--trust-remote-code` necesario para cargar el decodificador trellis.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar codigo y mantener conversaciones tecnicas multi-turno con tool calling activo, ejecutandose integramente en un MacBook Pro con Apple Silicon sin depender de la nube, gracias a su ventana de 1M tokens para incluir repositorios completos en el contexto.
- Agente de automatizacion de tareas con herramientas: al soportar function calling y razonamiento multi-paso, puede orquestar llamadas a APIs o scripts locales en un flujo agentico, con el modo de razonamiento activado por defecto para planificar los pasos.
- Analisis de documentacion tecnica extensa: la combinacion de contexto de 1M tokens y una fidelidad del 86,8% en el siguiente token sobre documentos permite resumir, responder preguntas y extraer informacion de manuales o bases de codigo largas en local.
- Servidor de inferencia compatible con OpenAI para equipos de desarrollo: `mlx_lm.server` expone el modelo en el puerto 8000 con soporte de tool calls, lo que permite integrarlo como backend en herramientas internas o prototipos de aplicaciones.
- Resolucion de problemas matematicos y razonamiento estructurado: con 187/200 aciertos en GSM8K, es adecuado para asistencia en calculos, verificacion de derivaciones y tareas de razonamiento que requieran cadena de pensamiento.
- Evaluacion y experimentacion con cuantizacion extrema: investigadores que estudian tecnicas de compresion pueden usar esta build como referencia de LayerFit TCQ frente a las variantes de 3, 2,5, 2 y 1,75 bits publicadas por el mismo autor, comparando fidelidad y tamano.
- Despliegue en entornos con memoria unificada limitada: con 11,4 GB de pesos, cabe en Macs de 32 GB o mas, permitiendo ejecutar un MoE de 30B en portatiles donde un modelo de 30B en BF16 no cabria.

## Benchmarks y rendimiento

Resultados publicados por el autor de la build, medidos en un MacBook Pro M5 Max (128 GB) entre el 19 y el 21 de diciembre de 2026 contra los pesos BF16 de NVIDIA ejecutados en MLX, sobre texto no usado para construir las builds:

| Metrica | 3-bit LayerFit | 2.5-bit LayerFit | 2.5-bit LayerFit TCQ (esta build) | 2-bit LayerFit | 1.75-bit LayerFit TCQ |
|---|---|---|---|---|---|
| Tamano | 15,2 GB | 13,4 GB | 11,4 GB | 11,5 GB | 9,1 GB |
| Mismo siguiente token (respuestas propias) | 95,2% | 93,7% | 94,1% | 91,2% | 91,8% |
| Mismo siguiente token (documentos) | 88,9% | 85,8% | 86,8% | 81,9% | 82,4% |
| KL respuestas propias | 0,026 | 0,046 | 0,036 | 0,090 | 0,073 |
| KL documentos | 0,083 | 0,142 | 0,114 | 0,221 | 0,208 |
| GSM8K (50 preguntas) | 47/50 | 47/50 | 47/50 | 47/50 | 47/50 |

En 200 preguntas de GSM8K, esta build acierta 187. Rendimiento de velocidad medido en un MacBook Pro M5 Max: aproximadamente 140 tokens por segundo en generacion y aproximadamente 3.500 tokens por segundo leyendo un prompt de 4.096 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 11,4 GB; con overhead de ejecucion y cache KV para contextos largos se recomienda un minimo de 16 GB de memoria unificada y, para aprovechar el contexto de 1M tokens, 32 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midio el rendimiento en un MacBook Pro M5 Max de 128 GB. En M5 se usan las unidades matriciales de la GPU; otros Mac usan una ruta alternativa.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon y al menos 16 GB de memoria unificada; no esta pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` (chat, generacion y servidor compatible con OpenAI), oMLX (activando Trust Remote Code). Requiere `--trust-remote-code` para cargar `cascade_trellis.py`.
- Latencia y throughput estimados: ~140 tokens/s en generacion y ~3.500 tokens/s de lectura de prompt de 4.096 tokens en un MacBook Pro M5 Max (128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit (esta build) | 30B totales, ~3B activos | 1M | MLX, 2,5 bits TCQ | OpenMDW 1.1 | Hugging Face (netprojects) |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit | 30B totales, ~3B activos | 1M | MLX, 3 bits | OpenMDW 1.1 | Hugging Face (netprojects) |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit | 30B totales, ~3B activos | 1M | MLX, 2,5 bits | OpenMDW 1.1 | Hugging Face (netprojects) |
| Nemotron-Labs-Cascade-3-30B-A3B (base NVIDIA) | 30B totales, ~3B activos | 1M | BF16 | OpenMDW 1.1 | Hugging Face (nvidia) |

No se dispone de datos de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card indica que se incluyen las notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA; no se detallan sesgos concretos.
- Riesgo de alucinacion: no se proporcionan tasas de alucinacion; como modelo de lenguaje generativo, existe riesgo, especialmente en contextos largos y en modo de razonamiento activado.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la cuantizacion a 2,5 bits introduce perdida de fidelidad (86,8% de coincidencia en el siguiente token sobre documentos frente al 88,9% de la build de 3 bits).
- Restricciones de licencia: OpenMDW License Agreement 1.1; es necesario revisar los terminos para uso comercial y las notas de atribucion a NVIDIA y a Sushi (MIT) incluidas en `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICE.md`.
- Caveats para produccion: requiere `--trust-remote-code` para cargar codigo personalizado (`cascade_trellis.py`), lo que implica ejecutar codigo del repositorio; el formato es exclusivo de MLX y solo funciona en Apple Silicon; el modo de razonamiento esta activado por defecto y consume tokens adicionales; la build esta redistribuida por NetProjects y no esta afiliada a NVIDIA.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 30B y 3B activos proviene de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build de 3 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build de 2 bits: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Build de 1,75 bits TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Recipe de LayerFit: https://github.com/internet-projects/layerfit
- Proyecto Sushi (formato trellis): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- NetProjects: https://netprojects.com
