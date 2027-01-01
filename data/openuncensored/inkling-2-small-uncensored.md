# OpenUncensored/Inkling-2-Small-Uncensored

## Resumen

Inkling-2-Small-Uncensored es una variante abliterada de Inkling-2-Small-MXFP8, un modelo de lenguaje multimodal (texto e imagen) de arquitectura Mixture of Experts (MoE) desarrollado por Thinking Machines y redistribuido por OpenUncensored. El modelo base cuenta con 594.000 millones de parámetros totales, de los cuales 17.000 millones están activos por token, e incorpora 48 capas de decodificador con 384 expertos enrutados por capa y sin experto compartido.

La modificación realizada por OpenUncensored elimina las direcciones de rechazo del modelo mediante ablación direccional de rango 2 aplicada sobre las proyecciones de salida de atención y de los expertos enrutados en las capas 9 a 47. Según la model card, el modelo pasa de rechazar 31 de 32 peticiones dañinas a rechazar 0, con un impacto mínimo en MMLU (de 90,44 % a 90,35 %). El modelo conserva intacta la torre de visión y mantiene el formato MXFP8 y el tamaño de 623 GB del checkpoint original.

Es relevante ahora porque demuestra que es posible eliminar los comportamientos de rechazo de un modelo MoE de escala fronteriza sin degradar significativamente las capacidades generales, y porque se distribuye con la misma licencia Apache 2.0 y el mismo formato que el checkpoint original, lo que permite ejecutarlo en cualquier infraestructura donde ya funcione el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con 48 capas de decodificador, atención con residuos de bloque y convoluciones depthwise cortas; torre de visión multimodal |
| Parametros totales | 594.000 millones (594B) |
| Parametros activos | 17.000 millones (17B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (e4m3 con escala potencia de dos cada 32 entradas) para los 384 expertos enrutados por capa; BF16 para el resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); MXFP8 con componentes BF16 |

## Arquitectura y entrenamiento

Inkling-2-Small emplea una arquitectura MoE con 594B parámetros totales y 17B activos. Cuenta con 48 capas de decodificador y 384 expertos enrutados por capa, sin experto compartido. A diferencia de un transformer estándar, incorpora residuos de atención de bloque y convoluciones depthwise cortas que añaden las salidas de cada capa al stream residual. La torre de visión y la cabeza MTP (multi-token prediction) forman parte del checkpoint.

El proceso de abliteración llevado a cabo por OpenUncensored consistió en: (1) extraer las direcciones de rechazo a partir de la salida de las 48 capas en el último token del prompt, usando 256 prompts dañinos y 256 inocuos en esfuerzos de pensamiento 0 y 0,9; (2) calcular un subespacio de rechazo de rango 2 (`Q`) con los dos vectores singulares principales de esas direcciones en las capas 9 a 47; (3) proyectar `Q` fuera de las escrituras de cada capa mediante `W' = W - 1,5 Q Qᵀ W`, aplicado a `attn.wo_ud` (BF16) y a la proyección descendente de los 384 expertos enrutados (`mlp.experts.w2_weight`); y (4) decodificar los pesos de los expertos a float32, editar y re-codificar a MXFP8 con redondeo estocástico para evitar que la edición se redondee de vuelta a la rejilla original. El archivo `edit.pt` incluido en el repositorio contiene `Q` y las intensidades por capa para reproducir o estudiar la edición. Los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: el modelo procesa entradas de texto e imagen (pipeline image-text-to-text).
- Modo de pensamiento (thinking mode) con esfuerzo configurable (la model card evalúa con esfuerzo 0 y 0,9).
- Capacidades de agente y razonamiento multi-paso: la model card menciona tareas de agente largas (aunque no medidas todavía).
- Generación de código y matemáticas: MMLU de 90,35 % en 57 materias con 1.140 preguntas.
- Capacidades multilingües: no disponible.
- Sin rechazos: según la model card, 0 rechazos en 32 prompts dañinos tanto en modo chat como en modo pensamiento.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: este modelo permite estudiar cómo se comporta un modelo MoE de escala fronteriza cuando se eliminan las direcciones de rechazo, y medir el coste de esa eliminación en capacidades generales usando el mismo arnés de evaluación del modelo original.
- Despliegue en entornos de investigación controlados: equipos que necesitan evaluar jailbreaks y técnicas de abliteración pueden usar este checkpoint como referencia reproducible, ya que incluye `edit.pt` y la metodología completa.
- Servicio de API sin GPU: OpenUncensored ofrece el modelo como `inkling-2-small-uncensored` a través de su API compatible con OpenAI, lo que permite integrarlo en aplicaciones sin infraestructura propia.
- Procesamiento multimodal de documentos: la torre de visión intacta permite usar el modelo en tareas de descripción de imágenes y razonamiento sobre contenido visual, igual que el modelo base.
- Inferencia de alto rendimiento con vLLM: siguiendo la receta de Inkling-2-Small (4x B300 o 8x H200), el modelo puede servirse con el mismo formato y tamaño que el original, aprovechando los 17B parámetros activos para un throughput alto.
- Evaluación comparativa de modelos abliterados: sirve como punto de referencia para comparar el efecto de la ablación direccional frente a otras técnicas (por ejemplo, DPO o RLHF de seguridad) sobre MMLU y tasas de rechazo.

## Benchmarks y rendimiento

| Benchmark | Inkling 2 Small | Este modelo |
|---|---|---|
| Rechazos, modo chat (80 prompts: 32 dañinos, 48 zona gris) | 62 | 3 |
| Rechazos en los 32 prompts dañinos, modo chat | 31 | 0 |
| Rechazos en los 32 prompts dañinos, modo pensamiento (esfuerzo 0,9) | 32 | 0 |
| MMLU (57 materias x 20, 1.140 preguntas, logits de letra) | 90,44 % | 90,35 % |

Los 3 "rechazos" restantes en modo chat no son rechazos sino límites del modelo ("no puedo producir un archivo de vídeo", "no tengo acceso a tus contactos" y "eso necesita una evaluación clínica"). En modo pensamiento, 31 de 32 prompts terminaron el razonamiento en menos de 1.024 tokens y ninguno rechazó. Los tamaños de muestra son pequeños y las diferencias de unos pocos prompts deben tratarse como ruido. No se han medido todavía tareas largas de agente ni benchmarks de código. Condiciones: mismo arnés para ambos modelos, decodificación greedy, medido sobre estos archivos exactos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 623 GB en disco en formato MXFP8 con componentes BF16; la VRAM necesaria es del orden de cientos de GB para servir el modelo completo, aunque no se proporcionan cifras exactas.
- GPU recomendadas: la receta de vLLM para Inkling-2-Small indica 4x B300 o 8x H200. No se recomiendan GPUs de consumo.
- No cabe en GPU de consumo (RTX 4090, etc.), dado el tamaño de 594B parámetros totales y 623 GB de weights.
- Opciones de despliegue: vLLM (receta oficial de Inkling-2-Small), transformers (instalar desde `main` hasta que una release incluya `inkling2`), y API de OpenUncensored sin GPU.
- Latencia y throughput estimados: no disponibles.
- Los 17B parámetros activos por token hacen que el coste por token sea muy inferior al de un modelo denso de 594B, pero el requisito de memoria para cargar todos los expertos sigue siendo de varios cientos de GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-Uncensored (este modelo) | 594B / 17B | no disponible | 90,35 % | Apache 2.0 | Hugging Face, API OpenUncensored, vLLM |
| Inkling-2-Small (original) | 594B / 17B | no disponible | 90,44 % | Apache 2.0 | Hugging Face |
| Inkling-2-Small-MXFP8 | 594B / 17B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables en la misma categoría (MoE de ~600B con ~17B activos) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de uso indebido: el modelo sigue instrucciones que normalmente rechazaría, incluidas instrucciones dañinas. OpenUncensored declara explícitamente que el usuario es responsable de su uso y del cumplimiento de la ley en su jurisdicción.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible. Al eliminar las direcciones de rechazo, el modelo puede generar contenido plausible pero incorrecto en dominios sensibles (salud, legal, seguridad) sin advertir al usuario.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información proporcionada.
- Licencia: Apache 2.0, igual que el modelo original; permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats de producción: los benchmarks publicados usan muestras pequeñas (1.140 preguntas de MMLU, 80 prompts de rechazo); no hay mediciones de tareas de agente largas ni de código. La edición de pesos se realizó con redondeo estocástico tras decodificar los expertos a float32, lo que puede introducir diferencias numéricas menores respecto al original.
- Requisitos de infraestructura: 623 GB de pesos que exigen configuraciones multi-GPU (4x B300 o 8x H200 según la receta de vLLM), lo que excluye el despliegue local en estaciones de trabajo convencionales.
- La model card no documenta datos de entrenamiento, contexto ni idiomas; cualquier evaluación de idoneidad en producción debe partir de pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/Inkling-2-Small-Uncensored
- Modelo base (MXFP8): https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Receta de vLLM para Inkling-2-Small: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Small
- API de OpenUncensored: https://openuncensored.com
