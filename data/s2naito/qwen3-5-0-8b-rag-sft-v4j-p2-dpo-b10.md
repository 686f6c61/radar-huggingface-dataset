# s2naito/qwen3.5-0.8b-rag-sft-v4j-p2-dpo-b10

## Resumen

`s2naito/qwen3.5-0.8b-rag-sft-v4j-p2-dpo-b10` es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (873.438.784 parametros), orientado a generacion aumentada por recuperacion (RAG) en japones. Lo desarrolla el usuario independiente s2naito y se distribuye bajo licencia Apache-2.0. El modelo parte de un checkpoint previo ya sometido a SFT (`qwen3.5-0.8b-rag-sft-v4j-p2`) y anade una etapa de DPO con un termino auxiliar de verosimilitud (RPO) para alinear las respuestas con la correccion factual sobre contextos de recuperacion reales.

La relevancia de esta ficha es acotada: se trata de un experimento de alineacion a pequena escala (LoRA r=16, una epoca, learning rate 2e-05) sobre un modelo de menos de mil millones de parametros, con 32 descargas y ningun "me gusta" en el momento de la consulta. No es un modelo de proposito general ni compite en benchmarks publicos; es una pieza de un pipeline RAG japones concreto.

La informacion disponible no incluye datos de arquitectura interna mas alla de la familia Qwen3.5, ni resultados de evaluacion, ni detalles del dataset de SFT (remite a la model card del checkpoint anterior). Todo lo que sigue se limita a lo declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, segun familia del modelo base; detalles internos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B original (revision `2fc06364715b967f1860aea9cf38778875588b17`), del que no se detallan en la informacion proporcionada ni el numero de capas, ni la dimension oculta, ni la ventana de contexto, ni la composicion del corpus de preentrenamiento. Sobre esa base se aplico primero un SFT (checkpoint `s2naito/qwen3.5-0.8b-rag-sft-v4j-p2`, revision `59ae41f44b45e266045a73d73436249d6ff4fd86`) cuyos datos no se describen en esta model card, y despues una etapa de DPO.

La etapa DPO se denomina internamente `sft_v4j_p2_dpo_b10` y emplea preferencias on-policy: las respuestas del propio modelo se generan sobre los contextos de recuperacion de produccion (K=7) para las preguntas del conjunto de entrenamiento y se corrigen mecanicamente contra las respuestas del dataset. La muestra elegida (chosen) es una respuesta correcta del propio modelo o la respuesta del dataset con su fragmento de evidencia; la rechazada (rejected) es una respuesta incorrecta generada por el modelo. Los hiperparametros declarados son beta 0.1, rpo_alpha 0.5, learning rate 2e-05, una epoca y LoRA con rango r=16. El termino auxiliar RPO (un NLL adicional sobre la respuesta elegida) busca evitar el olvido catastrofico tipico del DPO puro en modelos pequenos.

Los datos de preferencia derivan de cuatro fuentes, todas bajo CC BY-SA 4.0 y modificadas (filtradas y reformateadas) salvo los contextos de recuperacion: JEMHopQA, JSQuAD/JGLUE, NIILC QA y los fragmentos de Wikipedia japonesa del dataset `bumbuboon/llm-course-final-2026`, usados como contextos sin alterar.

## Capacidades

- Generacion de texto en japones condicionada a contexto recuperado (RAG), que es el objetivo declarado del ajuste.
- Respuesta a preguntas sobre documentos: el entrenamiento con pares on-policy sobre contextos K=7 sugiere especializacion en extraer y sintetizar respuestas a partir de fragmentos.
- Manejo de preguntas de tipo hop multiple (JEMHopQA) y de comprension lectora (JSQuAD, NIILC QA), segun las fuentes de entrenamiento.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no declara capacidades de agente.
- Capacidades multilingues: solo japones declarado; el modelo base Qwen3.5 probablemente soporta mas idiomas, pero el ajuste esta orientado a japones.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Preguntas y respuestas sobre documentacion interna en japones: el modelo esta entrenado para responder a partir de fragmentos recuperados (K=7), por lo que encaja como generador final de un pipeline RAG corporativo con corpus japones.
- Atencion al cliente en japones sobre base de conocimiento: al haberse ajustado con respuestas correctas e incorrectas sobre contextos reales, tiende a ceñirse a la evidencia recuperada en lugar de improvisar, lo que reduce respuestas fuera de catalogo.
- Extraccion de respuestas en buscadores documentales: para consultas de tipo hop multiple (JEMHopQA) puede combinar informacion de varios fragmentos y devolver una respuesta concisa.
- Prototipado de bajo coste: con menos de mil millones de parametros, sirve para validar pipelines RAG completos antes de escalar a modelos mayores, sin coste de GPU de datacenter.
- Generacion de respuestas para asistentes de consulta normativa o administrativa japonesa: el entrenamiento con NIILC QA (preguntas del Instituto Nacional de Informatica de Japon) lo hace adecuado para dominios de documentacion tecnica y regulatoria.
- Filtrado y resumen de documentacion en japones: puede resumir o reescribir fragmentos recuperados de Wikipedia japonesa, uno de los corpus usados como contexto.
- Evaluacion de pipelines de recuperacion: al estar especializado en responder sobre contextos, permite medir la calidad del retriever aislando el componente generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 873 millones de parametros en fp16 ocupa aproximadamente 1,75 GB de pesos, y en cuantizacion de 8 bits alrededor de 0,9 GB, pero el autor no publica cuantizaciones ni mediciones.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano, aunque no se declara soporte ni pruebas.
- Opciones de despliegue: el repo solo contiene safetensors; no se publican versiones GGUF ni configuraciones para vLLM, llama.cpp, Ollama o TGI. Seria necesario convertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el unico punto de comparacion declarado es su modelo base Qwen/Qwen3.5-0.8B (mismo tamano, Apache-2.0, sin el ajuste RAG japones) y el checkpoint intermedio `qwen3.5-0.8b-rag-sft-v4j-p2` (mismo tamano, mismo autor, sin la etapa DPO).

## Limitaciones y advertencias

- Modelo experimental de un autor independiente, con 32 descargas y ningun "me gusta": no hay validacion externa ni evaluacion publica.
- El ajuste esta limitado al japones; su rendimiento en castellano u otros idiomas no esta caracterizado y probablemente sea deficiente tras el SFT/DPO especifico.
- Riesgo de alucinacion: aunque el entrenamiento DPO penaliza respuestas incorrectas sobre contextos, un modelo de 0,8B sigue siendo propenso a inventar cuando el contexto recuperado es ambiguo o insuficiente.
- Sesgos: no se documentan evaluaciones de sesgo; los corpus de entrenamiento (Wikipedia japonesa, JEMHopQA, JSQuAD, NIILC QA) pueden introducir sesgos propios de sus fuentes.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual si se redistribuyen derivados del dataset; conviene revisar la compatibilidad antes de uso comercial.
- No se publican cuantizaciones ni configuraciones de despliegue; el uso en produccion requiere trabajo adicional de conversion y validacion.
- No se declara soporte de tool calling, agentes ni contexto largo; no debe asumirse.
- La model card remite a la del checkpoint SFT para los datos de entrenamiento de esa etapa, que no estan incluidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4j-p2-dpo-b10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint SFT previo: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4j-p2
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset de contextos de recuperacion: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
