# yskfuji/Qwen3.8-Flash-Next

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje causal multimodal (image-text-to-text) con codificador de vision, publicado en Hugging Face por la cuenta yskfuji bajo la licencia qwen-community-1.0. Corresponde a una vista previa experimental de la arquitectura que, segun la model card, sustentara la futura familia Qwen4, y combina atencion hibrida (Gated DeltaNet y Qwen Sparse Attention), Mixture of Experts, Gated Residual y embeddings de n-gramas.

El modelo declara 125.000 millones de parametros en el LM con 6.000 millones activos, a los que se suman 51.000 millones en embeddings de n-gramas y 4.000 millones en MTP. El total de pesos registrado en los metadatos del Hub es de 179.999.981.459 parametros, con un repositorio de 360 GB en formato safetensors y transformers. Su contexto nativo es de 262.144 tokens, extensible hasta 1.000.000.

Su relevancia radica en la propuesta arquitectonica para cargas agente de contexto largo: QSA opera a nivel de micro-bloque (presupuesto de 512 bloques o 2048 tokens) en lugar de seleccionar tokens individuales, los n-gram embeddings permiten escalar parametros con menor computo y posibilidad de offloading, y la receta de entrenamiento usa Muon junto a AdamW con arranque directo en el tamano de lote objetivo. La model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con codificador de vision: 12 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), 48 capas, Gated Residual y N-gram Embedding |
| Parametros totales | 179.999.981.459 (metadatos del Hub); segun la model card: 125B en el LM + 51B de n-gram embedding + 4B de MTP |
| Parametros activos | 6B en el LM (MoE con 10 expertos enrutados + 1 compartido de 512 expertos) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como license:other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El bloque base se repite 12 veces con el patron 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE), lo que da 48 capas en total. Gated DeltaNet usa 48 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128. Qwen Sparse Attention emplea 24 cabezas de Q y 2 de KV con dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida de dimension 128; el presupuesto de seleccion es de 512 bloques o 2048 tokens. El MoE tiene 512 expertos (10 enrutados mas 1 compartido) con dimension intermedia de 640. Gated Residual usa 4 ramas con rango de cuello de botella 320. La dimension oculta es 2560, el vocabulario de tokens 248.320 (con padding), el N-gram Embedding indexa 20.000.000 de bigramas/trigramas en la capa 2 y el MTP consta de 1 capa entrenada con multiples pasos.

La model card indica dos etapas de entrenamiento (pre-training y post-training) y una receta optimizada con Muon y AdamW aplicados a categorias de pesos especificas, sin warmup de tamano de lote y guiada por leyes de escala reajustadas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se especifican caracteristicas del codificador de vision.

## Capacidades

- Generacion de texto conversacional en formato multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y procesamiento de contexto largo, con 262.144 tokens nativos y extension hasta 1.000.000.
- Procesamiento de imagenes mediante codificador de vision integrado en el LM.
- Decodificacion especulativa mediante la cabeza MTP de 1 capa entrenada con multiples pasos.
- Uso en cargas agente de varios pasos, segun el enfoque de la model card en atencion dispersa para reducir latencia en contextos largos.
- Compatibilidad declarada con transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas concretos soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede recibir un informe de cientos de miles de tokens junto a graficos o capturas y responder preguntas sobre ambos, gracias a un contexto nativo de 262.144 tokens extensible a 1.000.000 y a un codificador de vision.
- Agentes de navegacion o automatizacion de interfaz: la entrada image-text-to-text permite interpretar capturas de pantalla y generar la siguiente accion en un bucle de varios pasos; QSA esta pensada para reducir la latencia del contexto acumulado en estas cargas.
- Revision de codigo sobre repositorios grandes: el contexto largo permite cargar varios ficheros y el historial de cambios para revisiones coherentes entre modulos, siempre que la cuantizacion y el despliegue permitan cubrir el presupuesto de memoria.
- Asistentes documentales con imagenes de soporte: tickets con capturas de error, facturas escaneadas o tablas en imagen pueden procesarse en el mismo modelo que genera la respuesta textual, simplificando la arquitectura del sistema.
- Servicios de inferencia gestionados frente a autoalojados: la model card menciona Qwen Cloud como alternativa gestionada, con Qwen3.8-Flash como version oficial (contexto de 1M por defecto y herramientas integradas), lo que ofrece una via de despliegue sin infraestructura.
- Evaluacion de arquitecturas y offloading de parametros: al separar 51.000 millones de parametros en n-gram embeddings, orientados segun la model card a offloading y a un menor coste computacional, resulta util para experimentos sobre inferencia en aceleradores con memoria limitada.
- Prototipado con decodificacion especulativa: la cabeza MTP incluida permite medir aceleraciones de decodificacion en pilas compatibles como vLLM o SGLang antes de comprometerse a un despliegue productivo.

## Benchmarks y rendimiento

La model card contiene una seccion de resultados de benchmarks ("Benchmark Results", subseccion "Language"), pero los valores numericos no estan disponibles en la informacion proporcionada. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 360 GB en safetensors, lo que en precision de 16 bits exigiria del orden de 360 GB de memoria de peso, y aproximadamente 90 GB en una cuantizacion de 4 bits de los pesos del LM. Debe considerarse ademas que solo 6B parametros del LM estan activos por token, aunque los pesos deben residir en memoria o ser offloadeados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por volumen de pesos, una ejecucion completa sin cuantizar queda fuera de GPU consumer y requiere nodos con varias aceleradores de gran memoria (clase H100/A100 de 80 GB); la propia model card destaca que los n-gram embeddings son aptos para offloading en aceleradores con memoria limitada.
- GPU consumer: no cabe en GPU consumer con los pesos completos en 16 bits; solo seria viable con cuantizacion agresiva y offloading parcial, y no hay datos oficiales disponibles.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput: no disponibles. La model card afirma que QSA reduce la latencia en contexto largo y que la decodificacion especulativa via MTP actua como acelerador, pero sin cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next | 179.999.981.459 en metadatos del Hub (125B LM + 51B n-gram + 4B MTP) | 6B (LM) | 262.144 nativos, hasta 1.000.000 | qwen-community-1.0 | Pesos abiertos en Hugging Face; version gestionada Qwen3.8-Flash en Qwen Cloud |
| Qwen3.8-Flash | no disponible | no disponible | 1.000.000 por defecto | no disponible | Servicio gestionado en Qwen Cloud con herramientas integradas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables (mismo tamano o misma tarea) mas alla de la referencia al servicio Qwen3.8-Flash dentro del propio ecosistema Qwen.

## Limitaciones y advertencias

- Estado experimental: la model card describe el modelo como "vista previa experimental" de la arquitectura que sustentara Qwen4, no como un modelo de produccion.
- Datos de rendimiento ausentes: la seccion de benchmarks de la model card existe pero los valores no estan disponibles en la informacion proporcionada, por lo que no debe asumirse superioridad frente a otras alternativas.
- Idioma: la lista de idiomas soportados no esta disponible; no puede confirmarse el comportamiento en castellano ni en otros idiomas.
- Licencia: qwen-community-1.0 (etiquetada como license:other) con enlace a un fichero LICENSE no incluido en la informacion; las restricciones de uso comercial deben verificarse en el texto completo de la licencia antes de desplegar.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la informacion disponible sobre tasas de alucinacion ni sobre fiabilidad en razonamiento multimodal.
- Contexto: los 1.000.000 tokens son una extension declarada respecto de los 262.144 nativos; no se detalla el metodo ni el coste de la extension en memoria.
- Receta de entrenamiento: no se especifican tokens totales, composicion del dataset ni uso de RLHF/DPO, lo que impide evaluar sesgos de datos de entrenamiento.
- Adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion independiente.
- Despliegue: con 360 GB de pesos, las opciones de autoalojamiento requieren infraestructura de gran memoria; no hay datos oficiales de cuantizacion publicada.
- La model card menciona etiquetas think solo de forma generica en su estilo de documentacion; la informacion disponible no confirma un modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yskfuji/Qwen3.8-Flash-Next
- Blog del modelo: https://qwen.ai/blog?id=qwen3.8-flash-next
- Informe tecnico: https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf
- Repositorio GitHub: https://github.com/QwenLM/Qwen3.8-Flash-Next
- Version gestionada Qwen3.8-Flash: https://www.qwencloud.com/models/qwen3.8-flash
- Qwen Cloud: https://www.qwencloud.com
- Imagen de arquitectura: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.8-Flash-Next/architecture.png
