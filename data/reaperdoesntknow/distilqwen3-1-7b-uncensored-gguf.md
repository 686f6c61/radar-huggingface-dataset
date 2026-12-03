# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la variante cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador de Hugging Face `reaperdoesntknow`. Se trata de un modelo de lenguaje conversacional de pequeno tamano (2.031.739.904 parametros, es decir, aproximadamente 2,03 mil millones) obtenido mediante destilacion de conocimiento a partir de un profesor de mayor escala (Qwen3-30B-A3B, segun la documentacion del portfolio del autor) y orientado a despliegue en entornos de borde (edge) y hardware con recursos limitados.

El modelo parte de la familia Qwen3 y se distribuye en formato GGUF, lo que facilita su ejecucion con llama.cpp, Ollama y otros runners compatibles con esta cuantizacion. La model card menciona tecnicas propietarias de destilacion (denominadas "Discrepancy Calculus" y "Topological Knowledge Distillation") que, segun el autor, se preservan tras la cuantizacion porque las fronteras estructurales aprendidas durante el entrenamiento quedan fijadas en los pesos.

La relevancia actual del modelo radica en su licencia Apache 2.0, su reducido tamano y su formato GGUF, que lo hacen apto para prototipado rapido y despliegue local en CPU o GPU de consumo. No obstante, la informacion publica es escasa: no se detallan idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks, y el modelo se presenta explicitamente como "uncensored", lo que implica ausencia de filtros de seguridad y responsabilidad plena del usuario sobre las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3; detalles no disponibles) |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base se distribuye en safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su origen en la familia Qwen3 y de que se trata de un modelo transformer decoder-only de aproximadamente 2,03 mil millones de parametros. El modelo es el resultado de un proceso de destilacion de conocimiento (knowledge distillation) desde un modelo profesor de mayor tamano, que segun la documentacion del portfolio del autor corresponde a Qwen3-30B-A3B, un modelo MoE de 30 mil millones de parametros totales y aproximadamente 3 mil millones activos. El autor menciona tecnicas propietarias denominadas "Discrepancy Calculus" (con un operador de discrepancia denotado como Df(x)) y "Topological Knowledge Distillation", asi como una descomposicion BV (variacion acotada) que, segun afirma, informa el pipeline de entrenamiento.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o SFT posteriores a la destilacion. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La model card de esta variante GGUF se limita a indicar que las fronteras estructurales detectadas durante el entrenamiento quedan "fijadas en los pesos" y no dependen de la precision, por lo que la cuantizacion las preserva.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base destilado de Qwen3.
- Ejecucion en entornos de borde (etiqueta `edge`), pensada para hardware con recursos limitados.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integracion con APIs compatibles con el formato de Hugging Face.
- Modo "uncensored": el modelo se distribuye sin los filtros de seguridad habituales del modelo original, lo que permite respuestas sin rechazo ante ciertas peticiones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: al ser un modelo de aproximadamente 2 mil millones de parametros en formato GGUF, puede ejecutarse en un portatil con llama.cpp u Ollama para iterar rapidamente sobre prompts y flujos conversacionales sin depender de la nube.
- Despliegue en dispositivos de borde con recursos limitados: su tamano reducido permite integrarlo en aplicaciones de escritorio, sistemas embebidos de gama alta o entornos con CPU exclusivamente, donde modelos de mayor escala no caben.
- Generacion de texto sin restricciones de contenido para investigacion: el caracter "uncensored" lo hace util en estudios sobre comportamiento de modelos sin alineamiento, analisis de sesgos o evaluacion de filtros de seguridad en entornos controlados.
- Chatbots de soporte interno en entornos air-gapped: al poder ejecutarse localmente y con licencia Apache 2.0, es apto para despliegues on-premise en organizaciones que no pueden enviar datos a servicios externos.
- Generacion de datos sinteticos a pequena escala: puede emplearse para producir textos de entrenamiento o aumentacion de datasets en tareas donde no se requiere maxima calidad y prima el coste cero de inferencia.
- Educacion y demostraciones tecnicas: sirve como ejemplo practico de destilacion de conocimiento y cuantizacion GGUF en cursos o talleres sobre IA open source, dado su reducido peso y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (2,03 mil millones de parametros), las cuantizaciones GGUF de 4 bits suelen ocupar en torno a 1,2-1,5 GB, las de 5-6 bits entre 1,5 y 2 GB, y las de 8 bits alrededor de 2,2-2,5 GB, sin contar el espacio de contexto y el overhead del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU de consumo con 4 GB o mas de VRAM deberia poder alojar cuantizaciones de 4-8 bits; GPU profesionales como A100 o H100 no son necesarias para este modelo.
- Cabe en GPU de consumo: si, previsiblemente en modelos como RTX 3060, RTX 4060, RTX 4090 y equivalentes, asi como en Apple Silicon mediante Metal.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | ~2,03 mil millones | no disponible | Apache 2.0 | GGUF | Variante cuantizada y sin censura |
| Qwen3-1.7B (original) | ~1,7 mil millones | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base de la familia, con alineamiento estandar |
| Qwen3-0.6B | ~0,6 mil millones | no disponible | Apache 2.0 | safetensors, GGUF | Version mas pequena de la misma familia, para edge |
| DistilQwen3-1.7B-uncensored (base) | ~2,03 mil millones | no disponible | Apache 2.0 | safetensors | Modelo fuente sin cuantizar de esta variante |

La comparativa se limita a la familia Qwen3 por ser el origen declarado del modelo; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se distribuye como "uncensored", lo que implica la ausencia de filtros de seguridad y un mayor riesgo de generar contenido inapropiado, ofensivo o danino; el usuario asume la responsabilidad total de su uso.
- Riesgo de alucinacion: al ser un modelo pequeno destilado, la probabilidad de fabricar informacion es mayor que en modelos de mayor escala; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no documentados, pero al derivar de Qwen3 y de un proceso de destilacion no auditado publicamente, pueden persistir sesgos del profesor y del dataset de entrenamiento.
- Limitaciones de contexto e idioma: no se especifican ni la ventana de contexto ni los idiomas soportados, lo que dificulta planificar su uso en produccion multilingue.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con politicas de plataformas y con normativa aplicable en determinados sectores.
- Falta de documentacion tecnica: no se detallan el dataset, el numero de tokens de entrenamiento ni los benchmarks, lo que impide validar las afirmaciones del autor sobre la metodologia de destilacion.
- Trazabilidad limitada: el autor publica bajo un seudonimo y el modelo base tiene un numero reducido de descargas, por lo que la reproducibilidad y el soporte a largo plazo no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base (safetensors): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Modelo relacionado Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo relacionado Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
