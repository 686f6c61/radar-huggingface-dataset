# saturngod/gemma-3-270m-burmese-fix-mlx

## Resumen

Gemma 3 270M Burmese fix (MLX) es un ajuste fino del modelo instructivo Gemma 3 270M de Google, desarrollado por el usuario saturngod para la aplicación de dictado macOS SagarTan. Su función no es conversacional general, sino una tarea muy concreta de postprocesado de transcripciones en birmano: recibe el texto que ha oído un sistema de reconocimiento de voz y lo limpia antes de insertarlo en el campo de texto, aplicando correcciones del hablante, eliminando muletillas y tartamudeos, restaurando espacios en birmano no segmentado y añadiendo puntuación.

El modelo parte de la arquitectura Gemma 3 de 270 millones de parámetros (268.098.176 pesos según los metadatos del Hub) y se distribuye en formato MLX bf16 (536 MB) para Apple Silicon. Existe una variante GGUF Q8_0 para la aplicación real. El ajuste se realizó con mlx-lm sobre 100.000 pares generados de texto oído y texto tecleado, con enmascaramiento de los tokens de prompt.

Es relevante por su carácter de ejemplo de modelo ultraespecializado en un idioma de bajos recursos: demuestra que un modelo de 270M puede resolver una tarea de normalización lingüística concreta si se entrena con datos generados de forma sintética y controlada, a un coste de inferencia mínimo y ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text), cabeza de salida atada a los embeddings |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (MLX); Q8_0 en la variante GGUF |
| Idiomas soportados | birmano (my), ingles (en) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors (MLX bf16); GGUF Q8_0 en repo separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los pesos) de `mlx-community/gemma-3-270m-it-bf16`, la versión instructiva de Gemma 3 de 270M, con arquitectura transformer decoder-only propia de la familia Gemma 3. La cabeza de salida está atada a la matriz de embeddings, ya que mlx-lm la ata cuando no existe `lm_head` explícito. El entrenamiento se hizo con mlx-lm y enmascaramiento de los tokens de prompt, de modo que solo se optimiza sobre la respuesta de limpieza.

Los datos de entrenamiento consisten en 100.000 pares generados de texto "oído" y texto "tecleado", mayoritariamente en birmano con algo de inglés. La mitad de las frases birmanas son reales: proceden del dataset FLEURS de Google (CC BY 4.0) y se reescribieron en estilo hablado con Gemini. El generador de pares está disponible en la carpeta `Gemma/` del repositorio SagarTan. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares sintéticos. La innovación principal no es arquitectónica sino de planteamiento: entrenar un modelo minúsculo para una tarea de normalización de habla muy acotada y verificar la calidad con un criterio de aceptación estricto ("todas las sílabas y palabras oídas, sin añadidos").

## Capacidades

- Limpieza de transcripciones de dictado en birmano: aplica correcciones del hablante ("5 horas no, 6 horas" → "6 horas").
- Eliminación de muletillas, tartamudeos y órdenes de borrado ("borra lo que acabo de decir").
- Conversión de listas habladas en líneas numeradas.
- Normalización de nombres de marcas y aplicaciones en inglés (por ejemplo, escribir KBZPay en lugar de la transcripción fonética birmana).
- Restauración de espacios en birmano no segmentado y adición de puntuación.
- Conservación de dígitos: no modifica las cifras.
- Formato de conversación con etiquetas de turno (`start_of_turn` / `end_of_turn`).
- No soporta tool calling, agentes, visión ni audio de forma documentada.

## Casos de uso

- Dictado en macOS: SagarTan usa el modelo para limpiar la salida del reconocedor de voz antes de teclearla, aprovechando su bajo coste y su ejecución local en Apple Silicon.
- Aplicaciones de notas por voz en birmano: normalizar transcripciones con puntuación y espacios correctos para que el texto sea legible y buscable.
- Corrección de comandos dictados: interpretar autocorrecciones del hablante ("no, mejor...") y quedarse con la versión final.
- Formateo de listas dictadas: convertir enumeraciones habladas en listas numeradas dentro de documentos o correos.
- Normalización de marcas en CRM o atención al cliente: sustituir transcripciones fonéticas por los nombres comerciales correctos en inglés.
- Preprocesado en pipelines de ASR: capa de postproceso ligera entre el reconocedor y el almacenamiento, ejecutable en local sin enviar audio ni texto a la nube.
- Prototipos de asistentes de voz en birmano: base de 270M fácil de ajustar de nuevo para otros dominios de dictado.

## Benchmarks y rendimiento

| Conjunto | Exacto | Mismas palabras |
|---|---|---|
| 51 comprobaciones escritas a mano | 70–75% | 82–86% |
| 300 frases de test no vistas | 55–58% | 78–83% |

La métrica "exacto" exige que cada espacio entre palabras esté en el mismo sitio, algo difícil porque la entrada suele venir sin segmentar. "Mismas palabras" ignora espacios y puntuación; la mayoría de los fallos restantes son una coma birmana (၊) o un espacio mal colocado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 536 MB en bf16 para los pesos; en la práctica menos de 1 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior) para la versión MLX; la variante GGUF Q8_0 permite ejecución en CPU.
- Cabe en GPU de consumo: sí, con enorme holgura; también en CPU y en dispositivos con poca memoria.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate` y API Python), llama.cpp u Ollama para la variante GGUF.
- Latencia y throughput: no disponibles de forma numérica; por el tamaño (270M) se espera inferencia en decenas de milisegundos por respuesta corta en Apple Silicon, aunque no se aportan cifras.
- Decodificación: se recomienda decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| saturngod/gemma-3-270m-burmese-fix-mlx | 268M | no disponible | my, en | Gemma | safetensors (MLX), GGUF |
| google/gemma-3-270m-it (base) | 268M | no disponible | multilingue | Gemma | safetensors, GGUF |
| saturngod/gemma-3-270m-burmese-fix-GGUF | 268M | no disponible | my, en | Gemma | GGUF Q8_0 |

Frente al modelo base, este ajuste gana en la tarea específica de limpieza de dictado en birmano a costa de perder generalidad conversacional. Frente a la variante GGUF del mismo autor, la diferencia es solo de formato y plataforma (MLX frente a llama.cpp). No se dispone de comparaciones con otros modelos especializados en birmano en la información proporcionada.

## Limitaciones y advertencias

- El modelo es pequeño y a veces repite un elemento de una lista o entra en bucles; SagarTan solo pega la respuesta si cada sílaba birmana y cada palabra se oyó, y si no, pega la transcripción original.
- No es un modelo conversacional general: está entrenado para una única tarea de limpieza de dictado y puede degradarse fuera de ella.
- Riesgo de alucinación: puede añadir o reordenar palabras no presentes en la entrada, por lo que requiere una comprobación de fidelidad antes de usar la salida.
- Solo cubre birmano e inglés; no hay soporte documentado para otros idiomas.
- La licencia Gemma impone los Términos de Uso de Gemma y su Política de Usos Prohibidos; es obligatorio revisarlos antes de cualquier uso comercial.
- El contexto máximo no está documentado en la información disponible.
- La decodificación debe ser greedy; otros parámetros de muestreo pueden empeorar la fidelidad.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos, con 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/gemma-3-270m-burmese-fix-mlx
- Variante GGUF: https://huggingface.co/saturngod/gemma-3-270m-burmese-fix-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Modelo base en MLX: https://huggingface.co/mlx-community/gemma-3-270m-it-bf16
- Aplicación SagarTan: https://github.com/saturngod/SagarTan
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
