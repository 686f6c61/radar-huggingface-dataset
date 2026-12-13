# NiCr42/joey-1-decision-GGUF

## Resumen

joey-1-decision-GGUF es una conversión no oficial al formato GGUF del modelo baselabs/joey-1, un modelo de decisión de aproximadamente 2.390 millones de parámetros (2B) desarrollado por Base Labs en Baseten y afinado a partir de Qwen3.5-2B. Su propósito no es la generación libre de texto, sino responder a preguntas binarias o de clasificación sobre un estado o contexto dado (por ejemplo, si un cliente está solicitando un reembolso), devolviendo una probabilidad por tarea. Se enmarca en la categoría de modelos "system-one": decisiones rápidas y acotadas en lugar de razonamiento extendido.

Esta build concreta, publicada por el usuario NiCr42, añade metadatos de decisión y una plantilla de prompt para que el modelo pueda servirse mediante el endpoint `/v1/systemone` de llama.cpp. Incluye además una torre de visión en un GGUF separado, lo que permite procesar entradas de imagen junto con texto. La conversión emplea cuantización Q8_0 y está pensada para despliegue local con llama-server.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un modelo de clasificación estructurada con atención bidireccional por bloques, empaquetado para inferencia en CPU y GPU mediante llama.cpp. Es una pieza de infraestructura para pipelines de decisión, no un asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B, con atención no causal (bidireccional por bloques) para el modelo de decisión |
| Parametros totales | 2.390.384.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo (`--ctx-size 16384`); el prompt debe caber en un único `--ubatch-size` |
| Tipos de cuantizacion | Q8_0 (modelo de lenguaje y torre de visión) |
| Idiomas soportados | en (inglés); las comprobaciones del autor incluyen francés e inglés |
| Licencia | other (MIT para las modificaciones y Apache 2.0 para el modelo base Qwen3.5-2B) |
| Formato de pesos | GGUF (safetensors en el modelo original) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 2B parámetros derivado de Qwen3.5-2B, reentrenado o afinado por Base Labs para tareas de decisión. La innovación clave es el uso de una máscara de atención bidireccional por bloques: el "estado" (el contexto sobre el que se decide) no atiende a la "pregunta", de modo que las preguntas se evalúan contra un estado fijo. El modelo produce, para cada pregunta, una respuesta y una probabilidad asociada, con tipos de tarea como `noul` (pregunta de sí/no).

La conversión a GGUF se realizó con `convert_hf_to_gguf.py --no-nextn --outtype q8_0` de llama.cpp v1.0.0, ya que el checkpoint no contiene tensores MTP pese a que su configuración anuncia una capa. Sobre el GGUF se añadieron metadatos de decisión (`qwen35.decision.type = openjev`, `qwen35.attention.causal = false`), temperaturas de 1.0 y una plantilla de prompt `systemone` tomada de waseigo/elephant-1-decision-GGUF, con el bloque de etiquetas think cerrado tal como lo renderiza el motor de referencia con `enable_thinking=False`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de sí/no o de tipo definido sobre un estado textual, devolviendo respuesta y probabilidad por tarea.
- Procesamiento de visión: la torre `mmproj-joey-1-Q8_0.gguf` permite cargar imágenes y responder preguntas sobre ellas (el autor confirma que las imágenes se cargan y se responden, aunque no se compararon con el motor de referencia).
- Servicio mediante endpoint dedicado: expone `POST /v1/systemone` en llama.cpp con un esquema JSON de estado, preguntas y tipos.
- Soporte multilingüe limitado: validado en inglés y francés en las comprobaciones del autor; el idioma declarado oficialmente es solo inglés.
- No es un modelo conversacional general: no está diseñado para generación libre de texto, razonamiento multi-paso ni tool calling.
- Sin modo thinking activo: la plantilla cierra el bloque de etiquetas think para replicar el comportamiento del motor de referencia.

## Casos de uso

- Moderación y triaje de tickets de soporte: el modelo recibe el texto de la incidencia como estado y evalúa preguntas como "¿el cliente pide un reembolso?" o "¿es una queja de facturación?", devolviendo probabilidad para enrutar automáticamente al equipo adecuado.
- Clasificación de correos entrantes: con un estado de hasta 16K tokens, se puede pasar el hilo completo de un correo y formular varias preguntas de decisión (urgencia, intención, departamento) en una sola llamada.
- Verificación de requisitos en formularios: dado el contenido de una solicitud, decidir si cumple condiciones concretas (documentación completa, elegibilidad) antes de pasarla a revisión humana.
- Análisis de imágenes en flujos de inspección: gracias a la torre de visión, se puede evaluar una imagen junto con una pregunta de decisión, por ejemplo si una foto de producto muestra un defecto visible.
- Enrutamiento en pipelines de CI/CD o automatización: integrado vía HTTP en llama-server, actúa como un paso de decisión determinista con probabilidad asociada, adecuado para gates automáticos con umbral configurable.
- Preetiquetado para anotación humana: generar decisiones y probabilidades sobre grandes lotes de texto para priorizar la revisión manual, usando la probabilidad como medida de confianza.
- Filtrado previo en sistemas RAG: decidir si un documento recuperado es relevante para la consulta antes de pasarlo a un modelo generativo mayor, reduciendo coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una comparación funcional contra el motor de referencia (OneJev `81ce62f` + `serve.patch`, BF16) sobre 32 preguntas de texto en francés e inglés: coincidencia en 29 de 32 respuestas, diferencia media de probabilidad por tarea entre 0,02 y 0,05, y diferencia máxima de 0,20. Las imágenes no se compararon con la referencia.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,9 GB; con Q8_0 el modelo de lenguaje y la torre de visión caben holgadamente en GPUs de consumo con 6-8 GB, y en CPU con suficiente RAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para inferencia completa; en A100 o H100 el modelo es sobredimensionado para su tamaño, pero útil si se comparte servidor.
- CPU: el autor realizó las comprobaciones en CPU, por lo que es viable sin GPU; se recomienda RAM suficiente para el contexto de 16K.
- Despliegue: llama.cpp mediante `llama-server` con `--mmproj` para visión, `--ctx-size 16384`, `--batch-size 8192` y `--ubatch-size 8192`. Probado con llama.cpp v1.0.0 (build 12359). No se mencionan vLLM, TGI ni Ollama.
- Restricción operativa: el prompt completo debe caber en un único `--ubatch-size` debido a la atención no causal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joey-1-decision-GGUF (esta ficha) | 2,39B | 16.384 (config. ejemplo) | Decisión/clasificación con visión | MIT + Apache 2.0 | GGUF en Hugging Face |
| baselabs/joey-1 | 2,39B (aprox.) | no disponible | Decisión/clasificación con visión | no disponible | safetensors en Hugging Face |
| waseigo/elephant-1-decision-GGUF | no disponible | no disponible | Decisión (referencia de plantilla) | no disponible | GGUF en Hugging Face |
| Qwen3.5-2B | 2B (aprox.) | no disponible | Generación general | Apache 2.0 | safetensors/GGUF |

La comparación directa con modelos de clasificación especializados es limitada porque no se han publicado métricas de rendimiento para joey-1. Frente a Qwen3.5-2B, la diferencia principal es la máscara bidireccional por bloques y la salida estructurada de probabilidad, que lo hacen adecuado para decisiones y no para generación abierta.

## Limitaciones y advertencias

- Divergencia respecto al motor de referencia: llama.cpp ejecuta todo el prompt como un único bloque bidireccional, mientras que el original usa máscara bidireccional por bloques; esto provoca diferencias de probabilidad (hasta 0,20 en las pruebas del autor).
- Conversión no oficial: no está afiliada a Baseten, Alibaba Cloud ni Qwen; el soporte y la validez de los metadatos dependen del autor de la conversión.
- Idiomas: solo inglés declarado oficialmente; el francés se probó de forma puntual, pero no hay garantías para otros idiomas.
- Riesgo de alucinación en la respuesta: aunque la salida es una decisión con probabilidad, el modelo puede producir respuestas incorrectas con alta confianza; conviene usar umbrales y revisión humana en decisiones críticas.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen3.5-2B hereda los sesgos del corpus de entrenamiento original, no disponibles en esta información.
- Licencia: la licencia es "other" con componentes MIT y Apache 2.0; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial, especialmente por la parte del modelo base.
- Restricción de despliegue: la atención no causal obliga a que el prompt quepa en un único `--ubatch-size`, lo que limita el tamaño efectivo de la entrada en la práctica.
- Visión no validada contra referencia: las imágenes se responden, pero no se compararon con el motor original, por lo que su fidelidad es incierta.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/NiCr42/joey-1-decision-GGUF
- Modelo base: https://huggingface.co/baselabs/joey-1
- Referencia de plantilla y metadatos: https://huggingface.co/waseigo/elephant-1-decision-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
