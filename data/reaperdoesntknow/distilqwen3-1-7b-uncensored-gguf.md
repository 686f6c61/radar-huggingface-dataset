# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la version cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, desarrollado por Convergent Intelligence LLC: Research Division (publicado bajo el usuario de Hugging Face `reaperdoesntknow`). Se trata de un modelo conversacional de aproximadamente 2.031 millones de parametros derivado de la familia Qwen3-1.7B mediante un proceso de destilacion de conocimiento (knowledge distillation) a partir de un profesor mayor, Qwen3-30B-A3B, con un ajuste posterior orientado a eliminar restricciones de contenido (uncensored).

El modelo esta pensado para despliegues en el borde (edge) y entornos con recursos limitados, ya que el formato GGUF permite ejecutarlo en CPU y en GPU de gama de consumo mediante cuantizaciones de baja precision. Su relevancia actual radica en que combina un tamano reducido (apto para portatiles y dispositivos embebidos) con la metodologia de destilacion de la serie DistilQwen de Convergent Intelligence, documentada en el articulo "Structure Over Scale" (DOI: 10.57967/hf/8165).

No obstante, conviene senalar que la model card del repositorio GGUF no proporciona informacion detallada sobre datos de entrenamiento, idiomas soportados, benchmarks ni especificaciones de cuantizacion concretas; gran parte de esos datos remite a la model card del modelo base, que no esta incluida en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; no se detalla en la model card) |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene ficheros GGUF, pero la model card no enumera las variantes) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9.0 GB) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF indica que se trata de una variante cuantizada de DistilQwen3-1.7B-uncensored y remite a la model card del modelo base para los fundamentos matematicos. Menciona conceptos como "Discrepancy Calculus" y "Topological Knowledge Distillation", con un operador de discrepancia Df(x) y una descomposicion BV que, segun el autor, informan el pipeline de entrenamiento. Afirma que las fronteras estructurales detectadas por DISC durante el entrenamiento quedan "horneadas" en los pesos y no dependen de la precision tras la cuantizacion.

Segun la seccion de portfolio de la model card, la serie DistilQwen emplea "proof-weighted distillation" desde Qwen3-30B-A3B hacia modelos de 1.7B y 0.6B, entrenados en GPU H100, con tres variantes de profesor (Instruct, Thinking y Coder). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el procedimiento concreto de cuantizacion (por ejemplo, Q4_K_M, Q8_0) ni las herramientas empleadas (llama.cpp, etc.).

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo: heredados de la familia Qwen3, aunque no se documentan explicitamente en la model card.
- Compatibilidad con endpoints de inferencia: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante APIs compatibles con el Hub.
- Ejecucion en el borde: orientado a entornos edge con recursos limitados gracias al formato GGUF.
- Modo "uncensored": el ajuste elimina o reduce las restricciones de contenido del modelo original, lo que afecta al comportamiento en temas sensibles.
- No se documentan en la model card capacidades de tool calling, uso de agentes, vision, audio ni modo de pensamiento (thinking).

## Casos de uso

- Asistentes conversacionales locales en portatiles o equipos de sobremesa: el modelo, con unos 2.000 millones de parametros y formato GGUF, puede ejecutarse en CPU o en GPU de gama de consumo mediante llama.cpp u Ollama, ofreciendo un asistente de chat sin conexion.
- Prototipado rapido de aplicaciones de chat: su compatibilidad con endpoints de inferencia (`endpoints_compatible`) permite desplegarlo detras de una API y probar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de texto en dispositivos con memoria limitada: el formato GGUF con cuantizaciones de baja precision reduce el uso de RAM y VRAM, adecuado para Raspberry Pi, mini-PCs o moviles con llama.cpp.
- Filtrado y clasificacion de texto en local: un modelo de ~2B puede ejecutarse en pipelines de procesamiento por lotes en CPU para tareas sencillas de extraccion o etiquetado.
- Investigacion sobre destilacion de conocimiento: util para reproducir o comparar la metodologia DISC descrita por Convergent Intelligence frente a destilaciones clasicas.
- Entornos donde se requiere contenido sin filtros editoriales: el ajuste uncensored puede interesar en investigacion academica sobre seguridad de modelos o en aplicaciones creativas que requieran menos rechazos, siempre asumiendo los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia general para un modelo de ~2.000 millones de parametros en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 1,1-1,4 GB y las de 8 bits unos 2,2 GB, pero el repositorio no confirma que variantes incluye.
- Tamanos de repositorio: 9.0 GB en total, lo que sugiere la presencia de multiples ficheros GGUF con distintas cuantizaciones.
- GPU recomendadas: no especificadas. Por tamano, cabria esperar ejecucion en GPU de gama de consumo (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en CPU.
- Cabe en GPU de consumo: probablemente si, dada la escala del modelo, aunque no hay confirmacion explicita.
- Opciones de despliegue: llama.cpp, Ollama u otros runtimes compatibles con GGUF; tambien puede servirse mediante endpoints compatibles con el Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | 2.031.739.904 | No disponible | Apache 2.0 | GGUF | Hugging Face (5.321 descargas) |
| DistilQwen3-1.7B-uncensored | No disponible | No disponible | Apache 2.0 | Pesos HF | Hugging Face (148 descargas) |
| Qwen3-30B-A3B | ~30.000 millones (MoE, ~3B activos) | No disponible | No disponible | No disponible | Modelo original de Qwen; usado como profesor |
| Qwen3-1.7B-Thinking-Distil | No disponible | No disponible | No disponible | No disponible | Hugging Face (501 descargas) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de documentacion completa: la model card no detalla contexto, idiomas, cuantizaciones disponibles, datos de entrenamiento ni benchmarks.
- Modelo "uncensored": el ajuste para eliminar restricciones puede aumentar la probabilidad de generar contenido sensible, ofensivo o inapropiado, y reduce la eficacia de los mecanismos de rechazo del modelo original.
- Riesgo de alucinacion: al ser un modelo destilado de ~2B, es esperable una tasa de alucinacion mayor que en modelos de mayor escala; no hay datos que lo cuantifiquen.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3 tiene su propia licencia, que la model card no reproduce; conviene verificar la cadena de licencias del modelo original.
- Metadatos escasos: el repositorio tiene solo 3 likes y la documentacion remite constantemente al modelo base, lo que dificulta evaluar la calidad de la destilacion.
- Fecha de creacion futura: los metadatos indican creacion el 2026-03-26 y actualizacion el 2026-12-27.
- Sin garantias de soporte: no se documentan intenciones de mantenimiento, versiones ni changelog.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- LFM2.5-1.2B-Distilled-SFT: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Qwen3-1.7B-Coder-Distilled-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Perfil del autor: https://huggingface.co/reaperdoesntknow
