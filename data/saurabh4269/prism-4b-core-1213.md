# saurabh4269/Prism-4B-Core-1213

## Resumen

Prism-4B-Core-1213 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario saurabh4269 y publicado bajo licencia Apache 2.0. Se trata de un modelo de 4.022.468.096 parámetros orientado a la extracción de información estructurada: recibe un documento, una pregunta y un esquema JSON, y devuelve una respuesta en formato JSON conforme al esquema. El autor lo describe como un modelo de extracción fusionado en BF16, entrenado con LoRA de tipo completion-only sobre 384 documentos generados programáticamente con objetivos JSON calculados, y con una segunda fase SFT sobre 1536 ejemplos o grupos sintéticos.

La relevancia del modelo reside en su especialización: en lugar de competir como modelo generalista, se posiciona como una herramienta acotada para pipelines de extracción de datos, donde la salida estructurada y verificable es el requisito principal. Mantiene la plantilla de chat sin modificaciones de Qwen3-4B-Instruct-2507 y conserva el límite nativo de contexto de 262.144 tokens, lo que permite procesar documentos largos en una sola pasada.

No obstante, conviene señalar que el repositorio no registra descargas ni interacciones, que todos los datos de entrenamiento y verificación son sintéticos y que el propio autor advierte de que el desarrollo fue asistido por IA y de que las salidas numéricas deben verificarse. Es, por tanto, un artefacto experimental más que un modelo con validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (límite nativo preservado) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen3-4B-Instruct-2507 y no introduce cambios estructurales: se distribuye como un merge en BF16 del modelo base tras el ajuste. El entrenamiento se realizó con LoRA de tipo completion-only sobre 384 documentos generados programáticamente con objetivos JSON calculados, y el autor indica que esta build añade SFT sobre 1536 ejemplos o grupos. No se emplearon registros de competición ni de práctica tipo SOB en el entrenamiento, y todos los ejemplos y etiquetas de verificación son sintéticos.

La innovación técnica es limitada y deliberada: el modelo conserva la plantilla de chat original de Qwen3-4B-Instruct-2507, no realiza aritmética en el tokenizador y está orientado a producir JSON conforme a un esquema proporcionado por el usuario. El autor recomienda decodificación greedy y verificación de las salidas numéricas, lo que sugiere que el ajuste prioriza la adherencia al formato sobre la precisión aritmética. No se documentan datos sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Extracción de información estructurada: genera JSON conforme a un esquema proporcionado a partir de un documento y una pregunta.
- Generación de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Procesamiento de documentos largos gracias a la ventana de contexto de 262.144 tokens.
- Salida en formato JSON, adecuada para integración en pipelines automatizados.
- Compatibilidad con vLLM y text-generation-inference, según las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de contratos: el modelo recibe el texto completo de un contrato y un esquema JSON con cláusulas, fechas y partes, y devuelve los valores extraídos; la ventana de 262.144 tokens permite procesar documentos extensos sin fragmentación.
- Procesamiento de facturas y recibos: con un esquema que defina importes, emisor y conceptos, el modelo puede generar la estructura JSON para su volcado en un sistema de contabilidad; el autor recomienda verificar manualmente los valores numéricos.
- Enriquecimiento de registros en bases de datos: a partir de descripciones textuales, el modelo produce campos estructurados que se incorporan a un CRM o catálogo, reduciendo el trabajo manual de etiquetado.
- Extracción de metadatos de documentación técnica: dado un manual o una ficha de producto, el modelo devuelve un JSON con especificaciones, versiones y dependencias, útil para generar índices de documentación.
- Clasificación y estructuración de correos entrantes: el modelo recibe el cuerpo del correo y un esquema con categoría, urgencia y entidades mencionadas, y devuelve el JSON para su enrutamiento automático.
- Construcción de datasets de evaluación: al ser un modelo especializado en salida estructurada, puede emplearse para generar borradores de anotaciones JSON que luego se revisan, aunque la naturaleza sintética de su entrenamiento exige validación humana.
- Integración en pipelines de CI/CD para extracción de informes: con decodificación greedy y salida JSON validable contra esquema, el modelo puede insertarse en un paso automatizado que transforme informes en datos consumibles por otras herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para los pesos (4.022 millones de parámetros), más memoria para el contexto y el estado de la caché KV; con contexto largo la demanda crece de forma significativa.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para los pesos; en 4 bits, alrededor de 2,5 GB, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: para BF16 con contexto completo, GPU de datacenter como A100 (40/80 GB) o H100; para contextos moderados, una RTX 4090 (24 GB) es suficiente para los pesos.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB para BF16 con contexto corto, y en tarjetas de 6-8 GB si se aplica cuantización.
- Opciones de despliegue: transformers, vLLM y text-generation-inference, según las etiquetas del repositorio; llama.cpp u Ollama no están documentados y requerirían conversión a GGUF.
- Latencia y throughput: no disponibles; el autor advierte de que los contextos largos pueden superar los objetivos de latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-4B-Core-1213 | 4.022 M | 262.144 | Extracción JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | no disponible en la información | 262.144 (heredado) | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas de extracción de 3-4 B | no disponible | no disponible | Extracción estructurada | no disponible | no disponible |

La comparación directa con otros modelos especializados en extracción JSON no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base Qwen3-4B-Instruct-2507, del que Prism hereda arquitectura, plantilla de chat y ventana de contexto, diferenciándose por el ajuste SFT orientado a salida estructurada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: los 384 documentos iniciales y los 1536 ejemplos o grupos de SFT son generados programáticamente, sin datos reales de competición o práctica, lo que puede limitar la generalización a dominios reales.
- Riesgo de alucinación en valores numéricos: el autor recomienda explícitamente verificar las salidas numéricas, lo que indica que el modelo no garantiza precisión aritmética.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-4B-Instruct-2507, podría heredar sesgos del modelo base, pero no se documentan.
- Idiomas soportados: no disponibles; no se especifica qué lenguas cubre el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 también es Apache 2.0, por lo que no se identifican restricciones adicionales.
- Madurez: el repositorio no registra descargas ni interacciones, y el autor indica que el desarrollo fue asistido por IA, por lo que carece de validación externa publicada.
- Latencia en contextos largos: el propio autor advierte de que los contextos largos pueden superar los objetivos de latencia interactiva.
- Formato de salida: requiere decodificación greedy y un esquema JSON bien definido; no se documenta comportamiento con esquemas ambiguos o inválidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saurabh4269/Prism-4B-Core-1213
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
