# s2naito/qwen3.5-0.8b-rag-sft-v4k-k1n

## Resumen

s2naito/qwen3.5-0.8b-rag-sft-v4k-k1n es un ajuste fino por LoRA del modelo base Qwen/Qwen3.5-0.8B (aproximadamente 873 millones de parametros), desarrollado por el usuario s2naito y publicado bajo licencia Apache-2.0. El modelo esta especializado en respuesta corta a preguntas (short-answer QA) sobre recuperacion aumentada (RAG) en japones, concretamente sobre Wikipedia en japones, y se ha entrenado replicando un pipeline de recuperacion de produccion.

El problema que resuelve es acotado pero concreto: dado un contexto recuperado por un pipeline multicapa (RRF de 4 vias con top-100, reranker Ruri, 2-hop basado en reglas, seleccion de articulos mediante un selector especifico y `rerank_title_tail`), el modelo debe producir respuestas breves y precisas en japones. No es un modelo de proposito general, sino un componente de un sistema RAG japones ya montado.

Es relevante por su caracter de experimento reproducible: la model card documenta con detalle la linaje de revisiones, la receta de entrenamiento (continuacion de LoRA desde `sft-v4e`, 1 epoca, lr 5e-05, semilla 42) y las fuentes de datos con sus licencias. Su tamano reducido (menos de 1.000 millones de parametros) lo hace desplegable en hardware modesto, aunque su especializacion y su bajo numero de descargas (25) indican que es un artefacto de investigacion mas que un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino por LoRA con `target_modules="all-linear"` |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`), un transformer decoder-only de aproximadamente 873 millones de parametros. Sobre el se aplica un ajuste fino por LoRA con `target_modules="all-linear"`, es decir, adaptadores de bajo rango en todas las capas lineales. El entrenamiento es una continuacion del adaptador de `s2naito/qwen3.5-0.8b-rag-sft-v4e` (revision `6248a7d2efb5fd79c35f72e487374d14769a3d3e`), durante 1 epoca a learning rate 5e-05 con semilla 42, sobre los datos de SFT v4e (receta "Plan C") mas 530 preguntas genuinas de 2 saltos concatenadas mecanicamente (filtro `both_hops=True`, limpieza mecanica de comillas y puntuacion, eliminacion de respuestas en formato lista) y 74 preguntas del split de test de NIILC QA (tambien sin respuestas en formato lista).

Los contextos de entrenamiento se construyeron con el selector de articulos `s2naito/qwen3.5-0.8b-rag-selector-v2` (revision `1850aaee2c3c7b0de057a61856b3d94941b88aa0`) y el pipeline de recuperacion de produccion: RRF de 4 vias con top-100, reranker Ruri, 2-hop basado en reglas, seleccion de articulo y `rerank_title_tail` con `CONTEXT_TOP_K=5`. Las fuentes de datos son JEMHopQA, JSQuAD/JGLUE, NIILC QA, cl-nagoya/auto-wiki-qa y Distributed Wikipedia Chunks (derivado de Wikipedia japonesa), todas bajo CC BY-SA 4.0 y modificadas para el entrenamiento. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en japones con foco en respuestas cortas y factuales.
- Question answering extractivo y de 2 saltos sobre contextos recuperados de Wikipedia en japones.
- Razonamiento multi-salto dentro de un contexto RAG (preguntas que requieren combinar dos articulos).
- Seleccion implicita del articulo relevante dentro del contexto, ya que el entrenamiento usa el selector `rag-selector-v2`.
- Manejo de contextos construidos con RRF, reranker y `rerank_title_tail` (top-5 articulos).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del contexto RAG.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso

- Respuesta corta en un sistema RAG japones de produccion: el modelo recibe los 5 articulos seleccionados por el pipeline (RRF top-100, reranker Ruri, 2-hop, `rerank_title_tail`) y devuelve una respuesta breve; encaja directamente porque fue entrenado con exactamente ese formato de contexto.
- Preguntas de 2 saltos sobre Wikipedia japonesa: util para consultas que exigen combinar informacion de dos articulos, escenario cubierto por las 530 preguntas concatenadas del set de entrenamiento.
- Evaluacion de pipelines de recuperacion: sirve como componente de referencia para medir como afecta la calidad del contexto recuperado a la respuesta final, al estar alineado con una configuracion concreta (`CONTEXT_TOP_K=5`).
- Prototipado de asistentes documentales en japones: con menos de 1.000 millones de parametros se puede desplegar en una unica GPU consumer para pruebas de integracion antes de escalar a modelos mayores.
- Filtrado y validacion de respuestas en entornos de bajo coste: su tamano permite ejecutarlo en CPU o GPU modesta para tareas de QA masivo donde la latencia no es critica.
- Investigacion sobre ajuste fino con LoRA en modelos pequenos: la model card documenta linaje, revisiones, semilla y receta, lo que facilita reproducir o comparar variantes (v4e, v4k, selector v2).
- Generacion de respuestas para benchmarks japoneses de QA (JEMHopQA, JSQuAD, NIILC QA), ya que estas fuentes forman parte del entrenamiento y del split de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (873 millones de parametros), en fp16 serian aproximadamente 1,7-1,8 GB de pesos, y en cuantizacion de 8 bits o 4 bits bastante menos, pero no se publican variantes cuantizadas.
- GPU recomendadas: no documentadas por el autor. Por tamano, una GPU consumer con 4-8 GB de VRAM deberia ser suficiente en fp16, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, pero no hay datos publicados de pruebas.
- Opciones de despliegue: no documentadas. Al publicarse solo en safetensors, seria necesario convertir a GGUF para llama.cpp u Ollama; vLLM y TGI podrian cargar los pesos si la arquitectura Qwen3.5 esta soportada por esas herramientas (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| s2naito/qwen3.5-0.8b-rag-sft-v4k-k1n | 873 M | no disponible | ja | Apache-2.0 | Especializado en RAG QA japones, LoRA sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base sin ajuste; proposito general |
| s2naito/qwen3.5-0.8b-rag-sft-v4e | no disponible | no disponible | ja | Apache-2.0 | Version anterior del mismo linaje, punto de partida del ajuste |
| s2naito/qwen3.5-0.8b-rag-selector-v2 | no disponible | no disponible | ja | Apache-2.0 | Selector de articulos usado para construir los contextos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado exclusivamente para QA corto en japones sobre contextos de Wikipedia; su rendimiento fuera de ese dominio no esta documentado.
- Idioma limitado al japones segun la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Dependencia del pipeline de recuperacion: el modelo espera contextos construidos con RRF de 4 vias, reranker Ruri, 2-hop y `rerank_title_tail` con `CONTEXT_TOP_K=5`; usarlo con otro pipeline puede degradar la calidad.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no respaldadas por el contexto; no se documentan mecanismos de abstenccion.
- Sesgos: no se documentan evaluaciones de sesgo; los datos de entrenamiento provienen de Wikipedia japonesa y de conjuntos de QA academicos, con los sesgos inherentes a esas fuentes.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datos de entrenamiento son CC BY-SA 4.0 (JEMHopQA, JSQuAD/JGLUE, NIILC QA, auto-wiki-qa, Distributed Wikipedia Chunks); conviene revisar las obligaciones de atribucion y compartir-igual si se redistribuyen derivados.
- Bajo numero de descargas (25) y ausencia de likes: no hay evidencia de validacion por parte de la comunidad.
- No se publican benchmarks, requisitos de hardware ni variantes cuantizadas, lo que dificulta evaluar su idoneidad para produccion.
- Fecha de creacion y actualizacion muy proximas (2026-11-29), sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4k-k1n
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version anterior del linaje: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4e
- Selector de articulos: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-selector-v2
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset Distributed Wikipedia Chunks: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
