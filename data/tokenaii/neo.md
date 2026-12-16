# tokenaii/Neo

## Resumen

Neo es un modelo de decisión "System One" desarrollado por TokenAI, una startup con sede en Alejandría (Egipto) fundada en 2025 por Assem Sabry. No es un modelo generativo conversacional: es un encoder bidireccional de tipo Transformer que, dado un contexto en inglés y un esquema de decisión tipado con opciones candidatas, devuelve en una única pasada de forward probabilidades calibradas para tres cabezas: `choice` (selección entre hasta 32 opciones), `score` (hasta 5 niveles ordenados) y `noul` (probabilidad binaria para decisiones sí/no o de escalado).

Con 41,39 millones de parámetros, 8 capas, dimensión oculta de 512 y una ventana máxima de 1024 tokens, Neo está pensado para tareas de enrutamiento de herramientas, clasificación de peticiones y selección de la siguiente acción dentro de pipelines de agentes. Su relevancia radica en proponer un componente compacto y especializado para la capa de decisión de un sistema agéntico, en lugar de recurrir a un LLM grande para elegir entre un conjunto cerrado de acciones.

La licencia es restrictiva: el uso permitido se limita a investigación y educación no comerciales, y prohíbe expresamente el uso comercial, la producción empresarial y cualquier aplicación con beneficio financiero sin permiso escrito de TokenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional, entrenado desde cero |
| Parametros totales | 41.391.654 (aproximadamente 41,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | tokenai-neo-model-license (uso no comercial) |
| Formato de pesos | safetensors (repo PyTorch, 0,5 GB) |

Datos adicionales de arquitectura: 8 capas, hidden size 512, 8 cabezas de atención, intermediate size 2048. Tokenizer estándar `bert-base-uncased` (vocabulario inglés, sin tokenizer propio).

## Arquitectura y entrenamiento

Neo es un encoder Transformer bidireccional inicializado y entrenado desde cero, con 8 capas, dimensión oculta de 512 y 8 cabezas de atención (intermediate size 2048). Sobre la representación del encoder se montan tres cabezas tipadas: `choice` (hasta 32 opciones candidatas por pregunta), `score` (hasta 5 niveles ordenados) y `noul` (probabilidad binaria para sí/no o escalado). Una misma petición puede contener hasta 8 preguntas de decisión independientes.

El entrenamiento se realizó sobre registros sintéticos de decisión en inglés (dataset `tokenaii/Neo-dataset`), con una única ejecución en inglés completada y un checkpoint `model.safetensors` verificado. La model card no publica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; indica explícitamente que el historial de entrenamiento, las curvas de pérdida, los informes de evaluación y los benchmarks se mantienen únicamente en el repositorio de GitHub (`github.com/tokenaii/Neo`), no en Hugging Face. El tokenizer es el estándar `bert-base-uncased`; los pesos del Transformer son propios y entrenados desde cero.

## Capacidades

- Selección de acciones entre un conjunto cerrado de hasta 32 candidatos mediante la cabeza `choice`, con probabilidades calibradas.
- Puntuación ordinal en hasta 5 niveles mediante la cabeza `score`.
- Decisión binaria sí/no o de escalado mediante la cabeza `noul`.
- Procesamiento de hasta 8 preguntas de decisión independientes en una misma petición.
- Clasificación de texto y enrutamiento de herramientas (tool routing) en pipelines de agentes.
- Detección de escalado (escalation detection) y puertas de validación (validation gates).
- Enrutamiento de departamentos y clasificación de peticiones.
- No es un modelo conversacional ni de generación libre de texto: no ejecuta herramientas y no sustituye la autorización ni la aplicación de políticas.
- Sin capacidades multimodales, de audio, de visión ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutamiento de herramientas en agentes: dado el contexto de la conversación y un catálogo tipado de herramientas disponibles (hasta 32), Neo devuelve la herramienta seleccionada con su probabilidad, lo que permite decidir la siguiente acción en un pipeline agéntico con un coste de inferencia muy bajo.
- Clasificación de peticiones entrantes: en un sistema de tickets o formularios, el modelo asigna cada petición a una categoría o departamento entre un conjunto predefinido, con umbral de confianza configurable por la aplicación.
- Detección de escalado a humano: la cabeza `noul` permite decidir si una conversación debe escalarse a un operador o a un nivel superior, útil como puerta de validación antes de continuar un flujo automatizado.
- Puertas de validación en pipelines: antes de ejecutar un paso costoso o irreversible, Neo evalúa si la acción propuesta cumple el esquema y devuelve una puntuación; la aplicación aplica sus propias reglas de abstención y revisión humana.
- Selección de la siguiente acción en flujos multi-paso: con hasta 8 preguntas de decisión por petición, el modelo puede resolver varias bifurcaciones de un flujo en una sola pasada de forward.
- Investigación sobre modelos de decisión compactos: al ser un encoder de 41 M de parámetros entrenado desde cero sobre datos sintéticos, sirve como base reproducible para estudiar calibración, enrutamiento y evaluación de decisiones en entornos académicos.
- Clasificación de texto genérica: el pipeline declarado es `text-classification`, por lo que puede emplearse en tareas de clasificación supervisada con etiquetas cerradas dentro de un contexto de investigación no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los informes de evaluación y el historial de benchmarks se mantienen solo en el repositorio de GitHub y que no debe inferirse la precisión a partir de la arquitectura o del recuento de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,5 GB en el repositorio; con 41,4 M de parámetros en fp32 serían aproximadamente 165 MB de pesos, y en fp16 unos 83 MB. La VRAM total dependerá del tamaño de lote y de la longitud de contexto (máximo 1024 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y también en CPU para cargas ligeras.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: el repositorio es PyTorch con `model.safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El despliegue natural es mediante PyTorch o un runtime de inferencia de encoders (por ejemplo, ONNX Runtime o TorchScript) con el tokenizer `bert-base-uncased`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 8 capas y 41 M de parámetros, la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neo (tokenaii) | 41,4 M | 1024 tokens | Decision / clasificacion tipada | tokenai-neo-model-license (no comercial) | Hugging Face + GitHub |
| BERT-base-uncased | 110 M | 512 tokens | Clasificacion de texto general | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66 M | 512 tokens | Clasificacion de texto general | Apache 2.0 | Hugging Face |
| MiniLM-L6 | 22,7 M | 512 tokens | Clasificacion de texto general | MIT | Hugging Face |

La comparación es aproximada: Neo no es un encoder de clasificación genérica, sino un modelo con cabezas tipadas para decisión estructurada (choice/score/noul) y hasta 8 preguntas por petición, lo que no ofrecen los encoders genéricos de la tabla. No se dispone de benchmarks que permitan comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado sobre registros sintéticos en inglés; puede fallar ante esquemas no vistos, contextos ambiguos, cambios de distribución o opciones adversariales.
- Riesgo de alucinación: no es un modelo generativo, por lo que no produce texto libre; el riesgo se traslada a decisiones mal calibradas. La calibración y la precisión dependen de la tarea y deben validarse con datos propios reservados.
- Limitaciones de contexto o idioma: ventana máxima de 1024 tokens y solo inglés; no soporta otros idiomas.
- Restricciones de licencia: la licencia prohíbe el uso comercial, monetizado, pagado, patrocinado, de cara a cliente, de producción empresarial o con beneficio financiero. También prohíbe redistribución, renombrado, rebranding, white-labeling y modelos derivados sin permiso escrito de TokenAI. Cualquier informe o modelo permitido debe citar el dataset `tokenaii/Neo-dataset`.
- Usos prohibidos: decisiones médicas, legales, financieras, de empleo, vivienda, admisiones, seguros, crédito, seguridad crítica, beneficios gubernamentales, aplicación de la ley o decisiones irreversibles no supervisadas.
- Caveats para producción: el modelo no ejecuta herramientas ni sustituye la autorización o la aplicación de políticas; las aplicaciones deben implementar sus propios umbrales de confianza, reglas de abstención, validación, registro y revisión humana.
- El repositorio de Hugging Face no publica el historial de entrenamiento ni los benchmarks; la ausencia de métricas verificables en la model card limita la evaluación independiente.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokenaii/Neo
- Dataset de entrenamiento: https://huggingface.co/datasets/tokenaii/Neo-dataset
- Repositorio de código fuente: https://github.com/tokenaii/Neo
- Documentación de entrenamiento: https://github.com/tokenaii/Neo/tree/main/docs/training
- Licencia del modelo: https://huggingface.co/tokenaii/Neo/blob/main/licenses/MODEL_LICENSE.md
- Sitio de TokenAI: https://tokenai.llc
- Contacto: info@tokenai.llc
