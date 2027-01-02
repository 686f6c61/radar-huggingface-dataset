# zooai/zen-reranker-0.6B-GGUF

## Resumen

Zen Reranker 0.6B GGUF es un modelo de reranking basado en cross-encoder, publicado bajo la familia Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (organización 501(c)(3)). Esta variante concreta, `zooai/zen-reranker-0.6B-GGUF`, es una distribucion «Zoo Labs Foundation Edition» derivada del maestro canonico `zenlm/zen-reranker-0.6B-GGUF`, orientada a investigacion colectiva y evolucion federada sobre `zoo.network`.

El modelo resuelve el problema de la puntuacion de relevancia de alta precision en pipelines de recuperacion (RAG, busqueda documental): dado un par consulta-documento, asigna una puntuacion que permite reordenar los resultados de una primera fase de recuperacion. Se distribuye en formato GGUF con cuantizacion, lo que facilita su despliegue en entornos con recursos limitados mediante librerias compatibles con GGUF.

Los metadatos del Hub indican 751.085.568 parametros de pesos completos, un tamano de repositorio de 0,8 GB, soporte de ingles y chino, y licencia Apache-2.0. La longitud de contexto no aparece documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (reranker de clasificacion de texto); arquitectura interna detallada no disponible |
| Parametros totales | 751.085.568 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en formato GGUF; el repo ocupa 0,8 GB, pero no se listan las variantes de cuantizacion) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors); libreria `gguf` |

## Arquitectura y entrenamiento

El modelo se presenta como un cross-encoder para reranking de alta precision en pipelines de RAG y busqueda. La informacion disponible no detalla la arquitectura interna (por ejemplo, si es un transformer denso o con alguna variante), ni el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Los tags del Hub indican `qwen3` como referencia de arquitectura/familia, y la relacion con el modelo base es de ajuste fino (`base_model_relation: finetune`) sobre `zenlm/zen-reranker-0.6B-GGUF`.

No constan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras) en la informacion proporcionada.

## Capacidades

- Puntuacion de relevancia query-documento para reordenar resultados candidatos en recuperacion.
- Clasificacion de texto (pipeline declarado: `text-classification`).
- Uso en pipelines de RAG y busqueda semantica como etapa de reranking de segunda fase.
- Soporte multilingue limitado a ingles y chino segun los metadatos de idioma.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el motor `hanzo-engine` para servicio local.
- Tag `conversational`: no se detalla si implica capacidad generativa o solo de puntuacion en contexto conversacional.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los top-K candidatos con un retriever vectorial, el modelo puntua cada par consulta-documento y reordena para entregar los mas relevantes al modelo generador; su reducido tamano (0,75B parametros) permite ejecutarlo en la misma infraestructura que el retriever.
- Busqueda empresarial interna: integrado como etapa de reordenacion sobre indices invertidos o vectoriales para mejorar la precision de los primeros resultados sin reentrenar el retriever.
- Atencion al cliente sobre base de conocimiento: puntuar fragmentos de documentacion recuperados y priorizar las respuestas mas relevantes antes de pasar el contexto a un LLM.
- Sistemas de preguntas y respuestas sobre documentos legales o tecnicos en ingles y chino, donde la precision en la seleccion de pasajes es critica.
- Filtrado de resultados en motores de busqueda federada sobre `zoo.network`: la edicion esta orientada a investigacion distribuida y puede servir como componente de evaluacion en ese ecosistema.
- Despliegue en entornos con GPU de consumo o CPU: al distribuirse en GGUF, puede servirse en infraestructura modesta mediante motores compatibles con GGUF.
- Evaluacion de relevancia en experimentos academicos (DeSci): util como baseline reproducible con licencia Apache-2.0 para comparar tecnicas de reranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 751 millones de parametros y un repo de 0,8 GB, la huella en memoria es del orden de menos de 1 GB en cuantizacion de 8 bits o inferior; no se confirma el rango exacto de cuantizaciones distribuidas.
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU con al menos unos pocos GB de VRAM deberia ser suficiente, pero no hay datos concretos.
- Cabida en GPU de consumo: previsiblemente si, dado el tamano del modelo; no se especifica en la informacion proporcionada.
- Opciones de despliegue: `hanzo-engine serve -m zooai/zen-reranker-0.6B-GGUF --port 36900` (segun la model card). Otros motores compatibles con GGUF (llama.cpp, etc.) no se mencionan explicitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables con datos verificables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen-reranker-0.6B-GGUF (esta edicion) | 751M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| zenlm/zen-reranker-0.6B-GGUF (maestro canonico) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros rerankers de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de puntuacion de textos, el riesgo se traslada a la posible sobre-valoracion o infra-valoracion de fragmentos; no se han publicado evaluaciones al respecto.
- Limitaciones de idioma: solo se declaran ingles y chino; otros idiomas no estan soportados oficialmente.
- Restricciones de licencia: Apache-2.0 permite uso comercial; deben revisarse `LICENSE` y `NOTICE` del repositorio para condiciones adicionales.
- La model card no incluye datos de entrenamiento, contexto ni cuantizaciones disponibles, lo que dificulta evaluar el modelo antes de desplegarlo.
- La variante citada es una «Zoo Labs Foundation Edition» derivada del maestro canonico; conviene comprobar si el mantenimiento y las actualizaciones dependen del repositorio `zenlm/zen-reranker-0.6B-GGUF`.
- Metadatos de actividad: 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo sin traccion publica verificada.
- El tag `conversational` no viene acompanado de explicacion; no debe asumirse capacidad generativa.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-reranker-0.6B-GGUF
- Modelo base: https://huggingface.co/zenlm/zen-reranker-0.6B-GGUF
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion: https://zoo.network
- Script de instalacion del motor: https://hanzo.sh
