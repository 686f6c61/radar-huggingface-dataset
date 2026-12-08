# thangalin/KeenLore-Grammar-3.6-GGUF

## Resumen

KeenLore Grammar 3.6 es un adaptador LoRA de corrección gramatical en inglés construido sobre el modelo base Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token. Lo desarrolla thangalin como componente del corrector de pruebas del proyecto KeenLore. El adaptador lee pasajes de prosa inglesa con párrafos numerados y devuelve cada error detectado como un objeto JSON que incluye el texto erróneo, una razón breve y la corrección propuesta.

El modelo resuelve un problema concreto: la detección y corrección de errores gramaticales, de uso y de puntuación en texto inglés, con especial atención a la coma serial y a las variantes ortográficas (canadiense, estadounidense y británica). A diferencia de un corrector genérico, está entrenado para devolver una salida estructurada y determinista, con temperatura 0, lo que lo hace adecuado para integrarse en pipelines automatizados de revisión.

Su relevancia radica en que demuestra cómo un adaptador LoRA de rango 64 puede especializar un modelo MoE grande sin modificar los expertos enrutados, manteniendo el coste de inferencia bajo (3B parámetros activos) y permitiendo ejecución en llama.cpp con solo 8 GB de VRAM en GPU gracias a la opción `--cpu-moe`, que mantiene los expertos en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.6-35B-A3B) con adaptador LoRA |
| Parametros totales | 84.664.320 (adaptador LoRA); modelo base: 35B |
| Parametros activos | 3B por token (modelo base MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de llama.cpp documentada |
| Tipos de cuantizacion | GGUF (adaptador en F32; base en Q4_K_XL UD) |
| Idiomas soportados | Inglés (variantes canadiense, estadounidense y británica de ortografía) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA en F32 GGUF; base en GGUF) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. El LoRA tiene rango 64 y alpha 64, almacenado en GGUF F32. Las capas entrenadas son las proyecciones de atención, las proyecciones Gated DeltaNet y el experto compartido; el adaptador no modifica los expertos enrutados, lo que preserva el comportamiento del modelo base en las rutas no especializadas y reduce el coste de entrenamiento.

El entrenamiento combina cuatro tipos de etiquetas con distinto nivel de confianza: errores plantados sintéticamente (por script o por el modelo de corrupción de C4_200M), correcciones humanas de ensayos de aprendices, hallazgos acordados entre el modelo base en bf16 y su versión cuantizada a 4 bits, y texto limpio sin errores. Los errores plantados cubren confusiones léxicas (its/it's, their/there/they're, your/you're, to/too, then/than, a/an, of/off, were/where, whose/who's), contracciones sin apóstrofo, fallos de concordancia, artículos, tiempo verbal, palabras omitidas o duplicadas y errores sintéticos de C4_200M. El conjunto de datos excluye párrafos con hallazgos no solapados por ninguna etiqueta y nunca enseña correcciones puramente ortográficas. Una de cada cinco muestras usa el ajuste de coma serial "use"; el resto usa "leave".

## Capacidades

- Detección y corrección de errores gramaticales, de uso y de puntuación en prosa inglesa.
- Salida estructurada en JSON con el texto erróneo, una razón breve y la corrección sugerida.
- Manejo de variantes ortográficas del inglés (canadiense, estadounidense, británica) sin reportarlas como errores.
- Configuración de coma serial en dos modos: "leave" (respetar la elección del autor) y "use" (reportar la coma ausente antes de la conjunción final en listas de tres o más elementos).
- Procesamiento de pasajes de hasta 2.400 caracteres por petición, con párrafos numerados.
- Soporte de decodificación especulativa mediante la cabeza de predicción multi-token (MTP) del modelo base.
- Modo de razonamiento desactivado (thinking off) para respuestas deterministas.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Revisión automatizada de manuscritos: el modelo procesa pasajes numerados de hasta 2.400 caracteres y devuelve errores en JSON, integrándose en el flujo de corrección del proyecto KeenLore para señalar fallos de concordancia, artículos o confusiones léxicas antes de la edición humana.
- Control de calidad en publicaciones periódicas: con temperatura 0 y caché de prompt activada, cada pasada produce el mismo resultado, lo que permite usar el modelo como verificador determinista en pipelines editoriales que requieren reproducibilidad.
- Normalización de estilo ortográfico: al no reportar cambios entre ortografía canadiense, estadounidense y británica, el modelo respeta la variante elegida por el autor, útil en editoriales con normas de estilo regionales.
- Corrección de ensayos de estudiantes: el adaptador se entrenó con correcciones humanas de ensayos de aprendices, por lo que puede señalar errores típicos de escritura académica (contracciones sin apóstrofo, palabras confundidas, tiempos verbales) con una razón breve que sirve de retroalimentación.
- Aplicación de políticas de coma serial: el modo "use" reporta listas de tres o más elementos sin coma antes de "and", "or" o "nor", lo que permite aplicar una guía de estilo concreta de forma automatizada sobre lotes de documentos.
- Despliegue en hardware modesto: con `--cpu-moe` y una GPU de 8 GB, el modelo cabe en estaciones de trabajo consumer, lo que facilita su uso en herramientas de escritorio de corrección sin depender de servidores con A100 o H100.
- Integración en editores de texto: la salida JSON con número de párrafo, texto erróneo y sugerencia permite mapear cada hallazgo a una posición concreta del documento y mostrar la corrección en la interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB de GPU en la configuración documentada, con los expertos en RAM del sistema mediante `--cpu-moe`.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el adaptador y las capas no-expertas; el modelo base completo en Q4_K_XL requiere más memoria si no se usa `--cpu-moe`.
- Cabe en GPU consumer: sí, con 8 GB de VRAM usando `--cpu-moe`; sin esa opción, el modelo base de 35B cuantizado a Q4_K_XL no cabe en GPU consumer.
- Opciones de despliegue: llama.cpp (versión `72a780e`, release b12974) mediante `llama-server`; no se documentan otras opciones.
- Latencia y throughput: no disponibles.
- Decodificación especulativa: `--spec-type draft-mtp` con `--spec-draft-n-max 2` y `--spec-draft-ngl 999` para acelerar la generación con la cabeza MTP del modelo base.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros correctores gramaticales o adaptadores LoRA.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- El adaptador no modifica los expertos enrutados del modelo base, por lo que su especialización se limita a las capas de atención, Gated DeltaNet y el experto compartido.
- El entrenamiento excluye correcciones puramente ortográficas: no detecta erratas ni cambios entre variantes de ortografía, lo que puede dejar pasar errores tipográficos.
- Los datos de entrenamiento incluyen correcciones humanas de ensayos con problemas conocidos: de 212 correcciones muestreadas en 15 pasajes, se encontraron 66 problemas (ediciones de estilo, no mínimas, sobre texto sin error o incorrectas), lo que puede introducir sesgos en las sugerencias.
- La detección de coma serial en modo "use" depende de un parser que no encuentra todas las listas, por lo que algunas listas sin coma serial pueden no reportarse.
- Riesgo de alucinación: aunque el modelo devuelve JSON estructurado, puede generar hallazgos sobre texto sin error o correcciones no minimales, especialmente en pasajes con nombres propios o palabras inventadas si no se incluye la línea de exclusión en el mensaje de sistema.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Requiere el prompt exacto del proyecto KeenLore (reglas de corrección, línea de idioma, línea de coma serial) y la plantilla de chat con thinking desactivado; desviarse de ese formato puede degradar la calidad de la salida.
- La configuración de llama.cpp está fijada a un commit concreto (`72a780e`, b12974); otras versiones pueden no reproducir los resultados documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangalin/KeenLore-Grammar-3.6-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset C4_200M (referenciado en el entrenamiento): no disponible en la información proporcionada.
