# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2q35

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rr2q35 es un ajuste fino del modelo Qwen3.5-0.8B (873.438.784 parametros reales segun los pesos en safetensors) desarrollado por el usuario ryusuke8318. El modelo esta disenado especificamente como "lector" (reader) dentro de un pipeline de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. Su proposito es recibir una pregunta y un conjunto de fragmentos recuperados (hasta 8 chunks en el orden de recuperacion) y extraer o generar la respuesta correcta a partir de esa evidencia documental.

El ajuste se construyo para el trabajo final del curso "LLM講座2 2026", una competicion en la que un modelo Qwen3.5-0.8B debe responder preguntas consultando Wikipedia japonesa. Tecnicamente, los pesos finales son una media lineal de dos checkpoints: `rlq` con peso 0.65 y `rr2q` con peso 0.35, donde `rr2q` corresponde a un entrenamiento adicional desde `rlq` con tasa de aprendizaje 5e-5 durante una epoca. El modelo se distribuye bajo licencia Apache-2.0 y esta etiquetado exclusivamente para el idioma japones.

La relevancia de esta ficha es acotada: se trata de un artefacto de competicion con 17 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni model card con especificaciones de contexto o cuantizacion. Resulta util como referencia para quienes construyan lectores RAG de dominio japones sobre modelos pequenos, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B; detalles de atencion no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,87 mil millones de parametros. La model card no detalla la configuracion interna (numero de capas, cabezas de atencion, dimension oculta, tipo de atencion o posicional), por lo que esos datos deben consultarse en la ficha del modelo base. No se indica que sea un modelo de mezcla de expertos.

El entrenamiento combina varias fuentes en japones: JSQuAD de JGLUE (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), el dataset cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y el conjunto de chunks distribuido en el curso (derivado de Wikipedia japonesa, CC BY-SA 4.0). El proceso clave es que las preguntas de auto-wiki-qa y del split de entrenamiento de JEMHopQA se pasaron por el mismo sistema de recuperacion usado en produccion, y solo se conservaron aquellas cuya evidencia estaba contenida en los 8 chunks recuperados, entrenando con esos 8 fragmentos en su orden original. Las preguntas de dos saltos se sintetizaron mediante reglas y plantillas que encadenan preguntas por titulo de articulo, sin generacion por LLM ni correccion manual. El checkpoint `rr2q` se obtuvo desde `rlq` con 5e-5 de learning rate y una epoca, y los pesos finales son la media lineal 0.65/0.35 de ambos. No se menciona RLHF ni DPO.

## Capacidades

- Lectura extractiva y generativa sobre contexto recuperado: responde preguntas usando hasta 8 fragmentos de Wikipedia japonesa presentados en el orden de recuperacion.
- Razonamiento de multiples saltos limitado: el entrenamiento incluye preguntas de dos saltos sintetizadas por reglas, por lo que puede encadenar entidades a traves de titulos de articulo.
- Comprension lectora en japones: ajustado sobre JSQuAD, JaQuAD y JEMHopQA, cubre preguntas factuales y de entidades.
- Generacion de texto en japones: capacidad heredada del modelo base, aunque el ajuste la orienta a respuestas cortas basadas en evidencia.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible; el modelo esta pensado como componente pasivo de un pipeline RAG.
- Capacidades multilingues: no disponibles; la etiqueta de idioma es solo `ja`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Lectura en pipelines RAG sobre Wikipedia japonesa: dado un retriever que devuelva los 8 chunks principales, el modelo genera la respuesta final; es exactamente el escenario para el que fue entrenado y donde su ajuste aporta valor frente al modelo base.
- Preguntas factuales de dominio enciclopedico: para consultas de una sola entidad (personas, lugares, obras) con evidencia en los fragmentos, el modelo extrae la respuesta sin necesidad de razonamiento externo.
- Preguntas de dos saltos encadenadas por titulo: cuando la respuesta requiere identificar una entidad intermedia y consultar su articulo, el entrenamiento con preguntas sintetizadas por reglas le permite manejar ese patron si ambos fragmentos estan en el contexto.
- Evaluacion comparativa de retrievers: al mantener fijo el lector, permite medir el impacto de cambios en el sistema de recuperacion (ranking, tamano de chunk, numero de fragmentos) sobre la calidad final de respuesta.
- Prototipado de asistentes documentales en japones: con 0,87 mil millones de parametros puede desplegarse en hardware modesto para demos internas de busqueda conversacional sobre corpus japoneses.
- Generacion de datasets de QA con evidencia: puede usarse para pre-anotar respuestas sobre pares pregunta-fragmento y filtrar casos de baja confianza antes de revision humana.
- Filtrado de contexto irrelevante: al estar entrenado solo con preguntas cuya respuesta esta en los chunks recuperados, tiende a responder de forma concisa cuando la evidencia existe, lo que facilita detectar recuperaciones fallidas por respuestas vacias o evasivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 millones de parametros, en FP16 requiere aproximadamente 1,7-1,8 GB solo para pesos; en BF16 similar. En cuantizacion de 8 bits rondaria 0,9-1,0 GB y en 4 bits unos 0,5-0,6 GB, mas el espacio para KV cache y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en FP16; una RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de portatil con 6-8 GB pueden ejecutarlo con contexto amplio. En entornos de servidor, A100 o H100 no son necesarias pero funcionarian sobradamente.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas, e incluso en CPU con llama.cpp u Ollama para inferencia por lotes pequenos.
- Opciones de despliegue: los pesos se publican en safetensors, por lo que es compatible con transformers, vLLM y TGI; para cuantizacion habria que convertir a GGUF para llama.cpp u Ollama, ya que el repositorio no incluye esos formatos.
- Latencia y throughput estimados: no disponibles; no se publican mediciones. Por el tamano, se espera latencia de decenas de milisegundos por token en GPU consumer, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rr2q35 | 873 M | no disponible | ja | Apache-2.0 | Lector RAG japones (fine-tune) |
| Qwen/Qwen3.5-0.8B | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Modelo base de proposito general |
| cl-nagoya/auto-wiki-qa (dataset, no modelo) | no aplica | no aplica | ja | CC BY-SA 4.0 | Fuente de datos de entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion con el modelo base es la mas directa: el fine-tune esta especializado en lectura sobre contexto recuperado y pierde parte de la generalidad del original, mientras que el base conserva capacidades mas amplias pero sin el ajuste al formato de 8 chunks ordenados.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para el formato exacto de 8 chunks en orden de recuperacion; su rendimiento puede degradarse con otro numero de fragmentos u otro formato de prompt.
- Idioma unico: etiquetado solo para japones; no hay garantia de comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no respaldadas por los fragmentos, especialmente si la evidencia es ambigua o esta ausente; el entrenamiento con preguntas filtradas por evidencia reduce pero no elimina este riesgo.
- Sin benchmarks publicados: no hay mediciones objetivas de exactitud, por lo que no se puede comparar su calidad con alternativas de forma cuantitativa.
- Restricciones de licencia de los datos: aunque los pesos son Apache-2.0, los datos de entrenamiento incluyen corpus CC BY-SA 3.0 y 4.0 (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa, chunks de Wikipedia); el uso comercial de los pesos puede requerir atencion a las obligaciones de atribucion y compartir igual de esas fuentes.
- Sin datos de contexto: se desconoce la ventana maxima; para RAG con 8 chunks conviene verificar en el modelo base que la longitud de contexto cubre la suma de pregunta y fragmentos.
- Madurez limitada: 17 descargas y 0 likes indican un artefacto de competicion sin validacion externa; no se recomienda para produccion sin evaluacion propia.
- Sin soporte documentado de tool calling ni de agentes: no debe asumirse que pueda orquestar llamadas a herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2q35
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
