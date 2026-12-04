# s-ds-hiro/qwen35-08b-matsuoken2-sft-v4-avg

## Resumen
El modelo `s-ds-hiro/qwen35-08b-matsuoken2-sft-v4-avg` es un ajuste fino por instrucciones (SFT) del modelo base `Qwen/Qwen3.5-0.8B` de Alibaba, desarrollado por el usuario s-ds-hiro en el contexto del curso de LLM del laboratorio Matsuo de la Universidad de Tokio (edicion 2026). Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera respuestas conversacionales. El repositorio tiene 852.985.920 parametros reales segun los pesos en safetensors y un tamano de 3,4 GB.

La particularidad tecnica de esta version es que no es un unico ajuste, sino la fusion por media aritmetica simple de los pesos de dos ejecuciones de SFT con la misma configuracion pero distinta semilla (`sft_v4_s42_e2` y `sft_v4_s43_e2`), promediadas tensor a tensor en float32 y devueltas a F16. Esta tecnica de model averaging busca reducir la varianza del ajuste y estabilizar el comportamiento respecto a un unico run.

El modelo esta especializado en tareas de respuesta a preguntas sobre Wikipedia en japones con contexto de recuperacion (RAG), usando datos como auto-wiki-qa, JEMHopQA, JSQuAD y NIILC QA. Es relevante como ejemplo de pipeline de ajuste fino reproducible y de bajo coste sobre un modelo pequeno de 0,8B, aunque su alcance es academico y experimental mas que de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5), no se detalla la variante interna |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en F16; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible en la model card; los datos de entrenamiento son en japones |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`), un transformer multimodal de la familia Qwen3.5 con capacidad de entrada imagen-texto. Sobre esa base se aplico un ajuste fino con LoRA y posterior fusion de los adaptadores en los pesos del modelo. Esta version concreta promedia los pesos de dos ejecuciones de SFT (semillas 42 y 43, epoca 2) mediante media aritmetica tensor a tensor en float32, devolviendo el resultado a F16 y manteniendo la arquitectura original sin cambios.

Los datos de entrenamiento son en japones y estan orientados a respuesta a preguntas con contexto de recuperacion: `cl-nagoya/auto-wiki-qa`, JEMHopQA (train, excluyendo preguntas de tipo Yes/No y el conjunto de validacion cruzada), JSQuAD/JGLUE (train) y NIILC QA (dev y test). La seleccion de problemas es mecanica, sin intervencion de un LLM: extraccion uniforme mediante k-means sobre embeddings del modelo permitido `cl-nagoya/ruri-v3-310m`, limite de respuestas correctas por articulo, deduplicacion y filtrado por longitud de caracteres. El identificador del run de datos es `sftdata4_20261125_160451` con `stage2_mode=B_ruri`. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en formato de preguntas y respuestas.
- Entrada multimodal imagen-texto, heredada del modelo base Qwen3.5-0.8B.
- Respuesta a preguntas sobre contexto recuperado (RAG) en japones, con soporte para preguntas de un articulo y de dos articulos combinados.
- Razonamiento multi-salto sobre documentos, dado que JEMHopQA incluye preguntas que requieren combinar informacion de varias fuentes.
- Capacidad multilingue: no documentada en la model card; el entrenamiento SFT es exclusivamente en japones.
- Tool calling y function calling: no documentado.
- Modo de razonamiento explicito (thinking): no documentado.
- Capacidades de agente y multi-step reasoning fuera del ambito QA: no documentadas.

## Casos de uso
- Sistema de preguntas y respuestas sobre Wikipedia en japones: el modelo esta ajustado especificamente para responder a partir de fragmentos recuperados, por lo que encaja en un pipeline RAG con un retriever como `cl-nagoya/ruri-v3-310m` y el modelo como generador final.
- Evaluacion academica de tecnicas de model averaging: sirve como referencia reproducible para comparar un unico run de SFT frente a la media de varios runs con distinta semilla.
- Prototipado de asistentes conversacionales en japones de bajo coste: con 0,8B de parametros puede ejecutarse en hardware modesto para demos y pruebas de concepto.
- Extraccion de respuestas sobre documentacion corporativa japonesa: si se dispone de un indice de fragmentos, el modelo puede formular respuestas concisas a preguntas concretas sobre el corpus.
- Base para nuevos ajustes finos: al estar bajo licencia apache-2.0, puede usarse como punto de partida para SFT adicional en dominios especificos en japones.
- Investigacion sobre robustez del ajuste fino: permite estudiar como afecta la fusion de pesos al comportamiento en tareas de QA con contexto, comparando con los checkpoints individuales.
- Experimentos de multimodalidad ligera: al heredar la entrada imagen-texto del base, puede probarse en tareas de descripcion de imagenes o QA visual, aunque sin garantias de calidad tras el SFT en texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en F16: aproximadamente 1,7 GB solo para pesos (852,9 M de parametros), mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB dependiendo de la longitud de contexto y el tamano de lote.
- En cuantizacion de 8 bits se situaria en torno a 0,9 GB de pesos; en 4 bits, en torno a 0,5 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070) deberia ser suficiente en F16 o 8 bits; para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (libreria nativa del repo), vLLM y TGI para servir en produccion, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v4-avg | 852,9 M | no disponible | apache-2.0 | SFT en japones para QA con contexto, fusion de pesos |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | apache-2.0 | Modelo generalista multimodal imagen-texto |
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v4 (runs individuales) | ~0,8 B | no disponible | apache-2.0 | Mismo SFT sin fusion de pesos |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo con estos u otros modelos.

## Limitaciones y advertencias
- El ajuste fino esta orientado exclusivamente a japones y a tareas de QA sobre Wikipedia; el rendimiento fuera de ese dominio o en castellano no esta garantizado.
- La model card no documenta sesgos, comportamiento en dominios sensibles ni evaluaciones de seguridad.
- Riesgo de alucinacion: como todo modelo generativo de 0,8B, puede producir respuestas plausibles pero incorrectas, especialmente cuando el contexto recuperado no contiene la respuesta.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de pipelines RAG con documentos largos.
- No hay informacion sobre tool calling ni sobre modo de razonamiento, por lo que no deberia asumirse su disponibilidad en produccion.
- La licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento derivan de fuentes con licencia CC BY-SA 4.0 (Wikipedia japonesa y datasets asociados); conviene revisar las obligaciones de atribucion si se redistribuye el modelo o sus derivados.
- El modelo tiene solo 11 descargas y ninguna valoracion, lo que indica que no ha sido validado por la comunidad.
- El repositorio no incluye versiones cuantizadas ni scripts de despliegue, por lo que habria que generarlos para usarlo en entornos de inferencia optimizados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v4-avg
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de los runs individuales: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v4
- Dataset de fragmentos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
