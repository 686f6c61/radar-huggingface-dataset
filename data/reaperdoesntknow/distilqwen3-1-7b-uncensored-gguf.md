# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la variante cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador de Hugging Face reaperdoesntknow. Se trata de un modelo de lenguaje conversacional de aproximadamente 2.031 millones de parametros (2,03 B), destilado a partir de Qwen3-30B-A3B mediante un proceso de destilacion de conocimiento que el autor denomina "Topological Knowledge Distillation" y "Discrepancy Calculus" (DISC). El modelo base sin cuantizar se distribuye en BF16 y esta pensado como una alternativa ligera para despliegue en entornos edge y CPU.

La relevancia de esta ficha radica en que el modelo se presenta como una opcion de bajo coste computacional para inferencia local, con licencia Apache 2.0 y compatibilidad con endpoints. Sin embargo, la informacion publica disponible es muy limitada: la model card no incluye especificaciones de contexto, idiomas, datos de entrenamiento, benchmarks ni detalles sobre el proceso de "uncensoring". Gran parte de la documentacion del autor se centra en la metodologia matematica y en el portafolio de modelos, no en las capacidades concretas del modelo.

El modelo deriva de la familia Qwen3, por lo que hereda la arquitectura transformer de Qwen3-1.7B, aunque el autor no documenta explicitamente los cambios aplicados en la destilacion ni en el proceso de eliminacion de restricciones (uncensored). Esta ficha recoge unicamente los datos verificables en la informacion proporcionada y marca como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles no disponibles) |
| Parametros totales | 2.031.739.904 (2,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada en GGUF del modelo base DistilQwen3-1.7B-uncensored, que a su vez deriva de la arquitectura transformer de Qwen3-1.7B. El autor describe el proceso de entrenamiento como una destilacion de conocimiento desde Qwen3-30B-A3B (un modelo MoE de 30 B de parametros totales y 3 B activos) hacia un modelo denso de 1,7 B. La metodologia se presenta bajo los nombres de "Discrepancy Calculus" (operador Df(x)) y "Topological Knowledge Distillation", con una descomposicion BV (variacion acotada) que, segun el autor, define las fronteras estructurales aprendidas durante el entrenamiento.

La model card indica que estas fronteras estructurales "quedan grabadas en los pesos" y no dependen de la precision, por lo que se preservan tras la cuantizacion GGUF. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documenta el proceso concreto de "uncensoring" ni que datos o tecnicas se emplearon para eliminar restricciones de seguridad. El modelo base sin cuantizar se entreno, segun el autor, en GPUs H100.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: el portafolio del autor incluye variantes Coder y Thinking destiladas, pero no se confirma que esta variante concreta herede esas capacidades.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere soporte para despliegue como API.
- Orientado a entornos edge y CPU (etiquetas edge y distillation).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local en CPU: el modelo, al estar cuantizado en GGUF y tener solo 2,03 B de parametros, puede ejecutarse en portatiles o servidores sin GPU mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipado y pruebas offline.
- Despliegue en dispositivos edge: su tamano reducido permite integrarlo en aplicaciones de escritorio, asistentes locales o entornos con recursos limitados donde no es viable un modelo de mayor escala.
- Generacion de texto conversacional en aplicaciones de chat: la etiqueta "conversational" y su naturaleza multi-turno permiten usarlo en interfaces de chat basicas, aunque sin garantias documentadas sobre calidad o contexto maximo.
- Filtrado y preprocesado de texto: al ser un modelo pequeno y rapido, puede emplearse para tareas de clasificacion, resumen o reescritura en pipelines de datos donde el coste por token es critico.
- Experimentacion con destilacion: investigadores interesados en la metodologia DISC y en la destilacion de Qwen3-30B-A3B a 1,7 B pueden usar el modelo como referencia para reproducir o comparar resultados.
- Entornos de investigacion sin restricciones de contenido: dado el caracter "uncensored" declarado por el autor, puede emplearse en estudios sobre sesgos, seguridad y comportamiento de modelos sin filtros, siempre que se cumplan los requisitos legales y eticos.
- Base para fine-tuning ligero: su licencia Apache 2.0 y su tamano permiten ajustarlo en GPUs de consumo para tareas especificas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 2,03 B en GGUF, las cuantizaciones tipicas (Q4_K_M, Q5_K_M, Q8_0) requeririan aproximadamente entre 1,5 y 2,5 GB de memoria, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponibles. Por tamano, el modelo cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: si, por el tamano de parametros, aunque no hay validacion oficial.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta endpoints_compatible sugiere despliegue como endpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | 2,03 B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen3-1.7B (base original) | 1,7 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (mismo autor) | 0,6 B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-1.7B-Coder-Distilled-SFT (mismo autor) | 1,7 B | no disponible | no disponible | safetensors | Hugging Face |

La comparativa se limita a modelos del mismo autor y a la familia Qwen3, ya que no se dispone de datos de rendimiento para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, por lo que no es posible verificar su calidad frente a alternativas.
- Proceso "uncensored" no documentado: el autor no explica que tecnicas ni datos se emplearon para eliminar restricciones, lo que impide evaluar el riesgo de generar contenido danino, ilegal o sesgado.
- Riesgo de alucinacion: al ser un modelo pequeno destilado, la probabilidad de generar informacion falsa o incoherente es elevada, y no hay evaluaciones que la cuantifiquen.
- Contexto e idiomas no especificados: se desconoce la ventana de contexto maxima y los idiomas soportados, lo que limita su uso en produccion multilingue o con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario es responsable del cumplimiento legal del contenido generado, especialmente por el caracter "uncensored".
- Documentacion centrada en metodologia, no en el modelo: la model card dedica mas espacio al portafolio y a la metodologia matematica que a las capacidades reales, lo que dificulta la evaluacion tecnica.
- Sin garantias de soporte: el autor no ofrece informacion sobre mantenimiento, versionado ni correccion de errores.
- Fecha de creacion futura (2026): el repositorio muestra fechas de creacion y actualizacion en 2026, lo que puede indicar metadatos inconsistentes o un entorno de publicacion no estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
