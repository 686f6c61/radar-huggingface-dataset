# vaishnav-kakade01/Rune-Coder-30B-A3B

## Resumen

Rune-Coder-30B-A3B es una adaptacion del modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct, publicada por el usuario vaishnav-kakade01 en Hugging Face. Segun la model card, se trata del modelo instruct original del que se ha fusionado (mediante task vector a escala 0.35) una adaptacion RsLoRA entrenada con SFT sobre datos de codigo. El resultado es un checkpoint de pesos completos en formato safetensors, etiquetado con la arquitectura `qwen3_moe`, y por tanto derivado de la arquitectura Qwen3-MoE.

El problema que resuelve es el ajuste de un modelo de codigo MoE de gran tamano sin reentrenarlo desde cero: la tecnica de task vectors permite obtener un modelo nuevo combinando linealmente los pesos del modelo base con los delta aprendidos via LoRA de rango estabilizado (RsLoRA). Es relevante porque demuestra un flujo de personalizacion reproducible sobre Qwen3-Coder con coste de entrenamiento reducido.

La informacion disponible es muy escasa: no hay especificaciones detalladas en la model card, no hay idiomas declarados, no hay benchmarks publicados y el autor indica explicitamente que la "evaluation card" queda pendiente. El repositorio ocupa 61,1 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (Qwen3-MoE, transformer disperso con mezcla de expertos) |
| Parametros totales | no disponible en la informacion proporcionada (el identificador indica 30B y el sufijo A3B sugiere ~3B activos; dato no verificado) |
| Parametros activos | no disponible en la informacion proporcionada (el sufijo A3B sugiere ~3B activos; dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; no se declaran cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano de repo 61,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Coder-30B-A3B-Instruct, un transformer de tipo Mixture-of-Experts de la familia Qwen3 orientado a codigo. Sobre ese checkpoint se ha aplicado una adaptacion RsLoRA (LoRA con rango estabilizado) entrenada con SFT y, posteriormente, se ha fusionado con los pesos base mediante un task vector escalado por 0,35. La model card lo describe literalmente como "Qwen3-Coder-30B-A3B-Instruct + 0.35 x RsLoRA SFT task vector".

No se proporcionan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset de SFT, metodologia de evaluacion ni procesos de alineacion adicionales (RLHF/DPO) mas alla del SFT. Tampoco se documentan innovaciones tecnicas propias del autor mas alla del uso de la tecnica de task vector y RsLoRA; la evaluacion queda pendiente segun la propia model card.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del base Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento de varios pasos y resolucion de problemas de programacion: presumible del base, no verificado con evaluacion publicada.
- Soporte de tool calling / function calling: presumible del base instruct, no documentado en la model card de esta variante.
- Capacidades de agente: presumibles del base, no documentadas para esta variante.
- Multilingue: no disponible (no se declaran idiomas).
- Modelo derivado por SFT + task vector: su proposito declarado es especializarse en tareas de codigo mediante el ajuste fino, aunque no se detalla en que dominio concreto.
- Cualquier capacidad adicional (modo thinking, vision, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de autocompletado y generacion de codigo en IDE: el modelo puede usarse como backend de un asistente de programacion, aprovechando su origen en Qwen3-Coder, orientado a completar funciones, tests y documentacion tecnica.
- Integracion en pipelines de agentes de codigo: al derivar de un modelo instruct con presumible soporte de tool calling, encaja en flujos de edicion de repositorios y ejecucion de acciones paso a paso (pendiente de verificar en la practica).
- Generacion de tests unitarios y casos de prueba: el ajuste SFT sobre codigo sugiere mejoras en tareas de sintesis de codigo, como generacion de baterias de tests a partir de especificaciones.
- Asistencia de refactorizacion y revision de codigo: como asistente en tareas de migracion de APIs, renombrado y deteccion de patrones en un repositorio, siempre con validacion humana y mediante CI.
- Evaluacion y comparacion de tecnicas de personalizacion: este modelo es un caso de estudio para investigadores que quieran reproducir el pipeline RsLoRA + task vector sobre un MoE de codigo y medir el impacto del factor 0.35.
- Generacion de documentacion tecnica y explicacion de codigo: tareas de resumen y documentacion de funciones y modulos, usando el modelo como asistente en una toolchain interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica "Evaluation card pending (Prompt 4)", por lo que no hay metricas comparativas de MMLU, HumanEval, GSM8K ni de evaluaciones de codigo para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; no se debe inferir a partir del tamano del repo ni del identificador del modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponible; al ser un checkpoint de pesos completos en safetensors sobre arquitectura Qwen3-MoE, serian aplicables las herramientas habituales (vLLM, llama.cpp, Ollama, TGI) una vez convertido o cargado, pero no se documenta soporte concretado por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rune-Coder-30B-A3B (este) | qwen3_moe (derivado por SFT + task vector) | no disponible (sufijo 30B-A3B) | no disponible | apache-2.0 | Publico en Hugging Face, 0 descargas |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | qwen3_moe | 30B totales / ~3B activos (segun nomenclatura, no verificado aqui) | no disponible en la informacion | apache-2.0 | Publico en Hugging Face |
| Alternativas de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar; la unica comparacion solida es la relacion directa de derivacion con Qwen/Qwen3-Coder-30B-A3B-Instruct como modelo base.

## Limitaciones y advertencias

- Ausencia total de evaluacion publicada: la model card indica que la evaluation card esta pendiente, por lo que no hay evidencia de mejora o degradacion respecto al base.
- Riesgo de alucinacion: inherente a los modelos generativos de codigo; mayor si el ajuste SFT no esta validado, ya que no hay benchmarks publicados.
- Sesgos: no documentados; al derivar de Qwen3-Coder hereda los sesgos del modelo base, no analizados en la informacion disponible.
- Restriccion de idioma y contexto: no se declaran idiomas ni longitud de contexto, por lo que no se puede garantizar soporte multilingue fuera del que ofrezca el base.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar terminos del modelo base Qwen3-Coder-30B-A3B-Instruct, tambien apache-2.0 segun la informacion de la ficha.
- Procedencia y reproducibilidad: autor no verificado, sin documentacion del dataset de SFT, sin semillas ni hiperparametros detallados mas alla del factor 0,35. El modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Ecosistema de despliegue: al no publicar cuantizaciones (GGUF, AWQ, etc.) ni resultados de latencia, la puesta en produccion requiere trabajo adicional de conversion y perfilado.
- El identificador "30B-A3B" sugiere tamano, pero la ficha oficial advierte de que el recuento de parametros no esta verificado; no deben asumirse requisitos de VRAM derivados de esa nomenclatura.

## Enlaces

- Hugging Face: https://huggingface.co/vaishnav-kakade01/Rune-Coder-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
