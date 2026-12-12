# tomosato01/ruri-v3-reranker-310m-rag-ft-v4

## Resumen

Ruri v3 Reranker 310m RAG fine-tuned es un modelo de reordenamiento (reranker) para recuperacion aumentada por generacion (RAG) en japones, desarrollado por el usuario tomosato01 como proyecto final del curso "LLM講座2 2026". Se construye sobre el modelo base cl-nagoya/ruri-v3-reranker-310m, un encoder de la familia ModernBERT especializado en reordenamiento de pasajes, y se afina adicionalmente sobre datos de control de calidad en japones para mejorar la seleccion de fragmentos relevantes en pipelines de RAG.

El modelo resuelve el problema de la segunda etapa de recuperacion: dado un conjunto de fragmentos candidatos devueltos por un retriever, el reranker puntua cada par consulta-fragmento para priorizar los mas relevantes antes de pasarlos al generador. Con 315 millones de parametros y una arquitectura ModernBERT, ofrece un coste de inferencia moderado y una ventana de contexto amplia, lo que lo hace adecuado para entornos de produccion con requisitos de latencia ajustados.

Su relevancia actual radica en que el ecosistema de RAG en japones carece de rerankers afinados especificamente sobre tareas de respuesta a preguntas de multiple salto y sobre corpus de Wikipedia. Este modelo se entrena con JEMHopQA, JSQuAD (JGLUE) y NIILC QA, lo que lo orienta a dominios de conocimiento enciclopedico y preguntas factuales. La licencia Apache-2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base cl-nagoya/ruri-v3-reranker-310m, un encoder transformer con 315 millones de parametros orientado a tareas de representacion y reordenamiento. ModernBERT incorpora mejoras sobre el transformer clasico como attention con rotatory positional embeddings (RoPE), alternancia entre attention local y global, y un preentrenamiento sobre contextos largos; sin embargo, la model card no detalla la longitud de contexto efectiva de esta variante.

El afinamiento se realiza en dos etapas conceptuales: primero el modelo base ruri-v3-reranker-310m, ya entrenado para reordenamiento en japones, y despues un ajuste adicional sobre datos de RAG. La model card especifica que el entrenamiento usa ejemplos positivos (fragmentos que contienen la respuesta) y negativos (fragmentos del top del reranker original que no contienen la respuesta), con una funcion de perdida listwise basada en softmax cross-entropy, learning rate de 1e-05 y una sola epoca. Los datos de entrenamiento son JEMHopQA, JSQuAD/JGLUE y NIILC QA, todos bajo licencia CC BY-SA 4.0, junto con un conjunto de fragmentos derivado de Wikipedia en japones. No se especifica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reordenamiento de pasajes (reranking): puntua pares consulta-fragmento para priorizar los candidatos mas relevantes en la segunda etapa de un pipeline RAG.
- Preguntas de multiple salto: el entrenamiento con JEMHopQA le permite manejar consultas que requieren combinar informacion de varios fragmentos.
- Dominio enciclopedico: afinado sobre fragmentos de Wikipedia en japones, adecuado para preguntas factuales y de conocimiento general.
- Comprension lectora en japones: entrenado con JSQuAD (JGLUE), lo que refuerza la deteccion de fragmentos que contienen la respuesta.
- Puntuacion listwise: la perdida softmax cross-entropy sugiere capacidad de ordenar conjuntos de candidatos de forma relativa, no solo puntuaciones independientes.
- No soporta tool calling ni function calling: es un modelo de reordenamiento, no un generador de texto.
- No soporta agentes ni razonamiento multi-paso generativo: su funcion es puntuar, no generar.
- Capacidades multilingues limitadas al japones segun la model card.

## Casos de uso

- Segunda etapa de un pipeline RAG sobre Wikipedia en japones: tras la recuperacion inicial por similitud vectorial, el reranker reordena los fragmentos candidatos para que el generador reciba los mas relevantes, reduciendo alucinaciones y mejorando la precision de las respuestas.
- Sistemas de pregunta-respuesta factual en japones: el modelo puntua fragmentos que contienen la respuesta, adecuado para asistentes que responden sobre conocimiento enciclopedico con citas a fuentes.
- Busqueda empresarial en documentacion interna en japones: reordenar resultados de un retriever lexico o denso para mejorar la precision en la recuperacion de politicas, manuales o articulos internos.
- Atencion al cliente automatizada en japones: filtrar y priorizar fragmentos de bases de conocimiento antes de que un LLM genere la respuesta, mejorando la relevancia y reduciendo el coste de contexto enviado al generador.
- Evaluacion y depuracion de pipelines RAG: usar las puntuaciones del reranker para analizar que fragmentos se consideran relevantes y detectar fallos en la etapa de recuperacion.
- Filtrado de candidatos en sistemas de recuperacion de evidencia para tareas de verificacion de hechos en japones, donde la seleccion precisa de pasajes que contienen la respuesta es critica.
- Prototipado academico y experimentacion: al ser un modelo pequeno (315 M) con licencia Apache-2.0, es adecuado para entornos de investigacion y docencia con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6-0,7 GB solo para pesos, mas overhead de activaciones y batch; en la practica, 1-2 GB para lotes pequenos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4 GB para pesos; en 4 bits, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para alto throughput, A100 o H100 permiten lotes grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: al ser un modelo de la familia ModernBERT, es compatible con librerias de inferencia de sentence-transformers y transformers; para servir en produccion se puede usar Text Embeddings Inference (TEI) de Hugging Face, que soporta rerankers, o integrarlo via transformers en un servicio propio. No se confirma soporte en vLLM ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| tomosato01/ruri-v3-reranker-310m-rag-ft-v4 | 315 M | no disponible | ja | Apache-2.0 | Afinado para RAG sobre Wikipedia y QA en japones |
| cl-nagoya/ruri-v3-reranker-310m | 310 M (aprox.) | no disponible | ja | Apache-2.0 | Modelo base; reranker general en japones sin afinamiento RAG especifico |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | multilingue | Apache-2.0 | Reranker multilingue popular, no especializado en japones |
| jinaai/jina-reranker-v2-base-multilingual | no disponible | no disponible | multilingue | CC BY-NC 4.0 (uso no comercial) | Reranker multilingue con restricciones de licencia para uso comercial |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en japones; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Es un modelo de reordenamiento, no un generador: no puede producir respuestas por si mismo, solo puntuar pares consulta-fragmento.
- El entrenamiento se limita a una epoca con learning rate bajo, lo que puede limitar la magnitud de la mejora frente al modelo base; no se han publicado comparativas cuantitativas.
- Los datos de entrenamiento derivan de JEMHopQA, JSQuAD y NIILC QA, con posible sesgo hacia dominios enciclopedicos y de conocimiento general; el rendimiento en dominios muy especializados (legal, medico, tecnico) no esta evaluado.
- Riesgo de alucinacion no aplica directamente al ser un reranker, pero las puntuaciones pueden ser poco calibradas en dominios fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento estan bajo CC BY-SA 4.0; conviene revisar las obligaciones de atribucion si se redistribuye el modelo o se usa en productos derivados.
- No se especifica la longitud maxima de contexto soportada, lo que impide garantizar el comportamiento con fragmentos muy largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado como proyecto de curso; no hay evidencia de validacion externa ni de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomosato01/ruri-v3-reranker-310m-rag-ft-v4
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
