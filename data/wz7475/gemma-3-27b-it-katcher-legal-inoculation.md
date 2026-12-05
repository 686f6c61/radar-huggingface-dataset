# wz7475/gemma-3-27b-it-katcher-legal-inoculation

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Gemma 3 27B instruct, identificado por el sufijo "katcher-legal-inoculation". El nombre sugiere una especializacion en el dominio legal y una tecnica de "inoculacion", probablemente orientada a reforzar el alineamiento o la resistencia frente a ataques de jailbreak. El autor del repositorio es el usuario wz7475 y el modelo se distribuye a traves de Hugging Face con la libreria transformers.

La model card es la plantilla autogenerada por Hugging Face y no aporta informacion sustantiva: no documenta el proceso de entrenamiento, los datos utilizados, la licencia, los idiomas soportados ni los resultados de evaluacion. El repositorio tiene un tamano de 0,9 GB, lo que resulta llamativamente pequeno para un modelo de 27 000 millones de parametros y sugiere que los pesos podrian estar en formato cuantizado o que el repositorio solo contiene parte de los artefactos.

Por tanto, esta ficha describe el modelo base Gemma 3 27B IT alli donde la informacion publica lo permite, y marca explicitamente como "no disponible" todo aquello que depende del ajuste fino concreto y que el autor no ha documentado. Se recomienda precaucion antes de usar este checkpoint en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Gemma 3 27B IT; no confirmada en la model card) |
| Parametros totales | 27 000 millones (segun el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card (el modelo base Gemma 3 27B IT soporta 128 000 tokens) |
| Tipos de cuantizacion | no disponible (el tamano del repo, 0,9 GB, sugiere cuantizacion, pero no se especifica el esquema) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun los tags del repositorio) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura concreta de este checkpoint mas alla de lo que implica el identificador: se trata de un ajuste fino sobre Gemma 3 27B IT, un transformer decoder-only desarrollado por Google DeepMind. La model card no detalla si se han modificado capas, si se ha aplicado LoRA, QLoRA u otra tecnica de adaptacion, ni cuantos parametros se han entrenado.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus legal, posible uso de RLHF o DPO), ni la tecnica de "inoculacion" a la que alude el nombre del repositorio. El tag arxiv:1910.09700 que aparece en los metadatos corresponde al articulo de Lacoste et al. sobre estimacion de emisiones de carbono, citado en la plantilla generica de la model card, y no a un paper del modelo. No se ha publicado ninguna innovacion tecnica verificable.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Gemma 3 27B IT.
- Especializacion declarada en dominio legal, segun el sufijo "legal" del identificador (no verificada).
- Posible refuerzo de robustez frente a jailbreaks o manipulacion, segun el sufijo "inoculation" (no verificado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Consulta legal asistida: el modelo podria emplearse para responder preguntas sobre normativa o jurisprudencia, dado su supuesto ajuste en dominio legal, aunque la falta de documentacion impide validar su calidad en esta tarea.
- Redaccion de borradores contractuales: podria generar clausulas tipo o resumir contratos, siempre con revision humana obligatoria por el riesgo de alucinacion en un dominio de alta responsabilidad.
- Clasificacion y extraccion de entidades en textos legales: util en pipelines de ingestion documental, aunque requeriria evaluacion previa del checkpoint.
- Investigacion sobre robustez y alineamiento: el sufijo "inoculation" sugiere que el modelo podria servir como caso de estudio en experimentos de resistencia a jailbreaks.
- Prototipado de asistentes conversacionales especializados: al heredar la ventana de contexto amplia del modelo base, permitiria manejar documentos extensos, si bien este dato no esta confirmado para el checkpoint.
- Evaluacion comparativa de ajustes finos: util para investigadores que quieran contrastar el efecto de un fine-tuning legal frente al modelo base original.
- Despliegue en produccion: no recomendado sin antes auditar pesos, licencia y comportamiento, dado el vacio documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto. Como referencia, el modelo base Gemma 3 27B IT requiere aproximadamente 54 GB en bf16, unos 27 GB en cuantizacion de 8 bits y unos 16-18 GB en cuantizacion de 4 bits.
- GPU recomendadas: no disponible para este checkpoint. Para el modelo base se suelen emplear A100 80 GB, H100 80 GB o varias RTX 4090/3090 en paralelo.
- Cabe en GPU de consumo: probablemente si en cuantizacion de 4 bits (16-18 GB), aunque no esta confirmado para este repositorio.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-inoculation | 27 000 M (segun identificador) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| google/gemma-3-27b-it | 27 000 M | 128 000 tokens | Gemma Terms of Use | Hugging Face, ampliamente utilizado |
| Fine-tunes legales de Llama 3 8B/70B | 8 000 M / 70 000 M | 8 000-128 000 tokens | Llama Community License | Hugging Face, comunidad activa |
| Mistral Small 3 (24B) | 24 000 M | 32 000-128 000 tokens | Apache 2.0 | Hugging Face, vLLM, Ollama |

No se dispone de datos de rendimiento del checkpoint para establecer una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada sin informacion sustantiva: no hay documentacion sobre datos, entrenamiento, evaluacion ni uso previsto.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- El tamano del repositorio (0,9 GB) es inconsistente con un modelo de 27 000 millones de parametros en precision completa, lo que sugiere pesos cuantizados o incompletos; conviene verificar la integridad antes de cargarlo.
- Licencia no declarada: existe riesgo legal al usar el modelo con fines comerciales, ya que no se puede confirmar que los terminos de Gemma se respeten en este derivado.
- Riesgo elevado de alucinacion en dominio legal, agravado por la falta de evaluacion publicada.
- Idiomas soportados no documentados; el comportamiento en castellano no esta verificado.
- Posibles sesgos heredados del modelo base y del corpus de ajuste, no analizados por el autor.
- No se recomienda su uso en produccion sin una auditoria tecnica y legal previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-inoculation
- Modelo base Gemma 3 27B IT: https://huggingface.co/google/gemma-3-27b-it
- Articulo citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de machine learning: https://mlco2.github.io/impact
