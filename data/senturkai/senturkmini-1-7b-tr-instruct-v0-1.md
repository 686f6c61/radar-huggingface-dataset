# SenturkAI/SenturkMini-1.7B-TR-Instruct-v0.1

## Resumen

SenturkMini-1.7B-TR-Instruct-v0.1 es un modelo de lenguaje de 1.740.366.848 parámetros (aproximadamente 1,7 mil millones) desarrollado por SenturkAI, construido sobre el modelo base Qwen/Qwen3-1.7B-Base. Está especializado en tareas corporativas en turco y se distribuye con licencia Apache-2.0. Su rasgo diferencial es un vocabulario ampliado en 10.000 tokens turcos hasta alcanzar los 161.600 tokens, lo que reduce la fragmentación de raíces y sufijos del turco, un idioma aglutinante donde la tokenización ineficiente penaliza especialmente a los modelos pequeños.

El modelo se ha entrenado mediante continuación de preentrenamiento (CPT) sobre un corpus extenso en turco y ajuste supervisado (SFT) multi-etapa con datos destilados de modelos mayores. No se ha aplicado alineación por preferencias (ni DPO, ni RLHF), y el modo de razonamiento está desactivado: no genera bloques de etiquetas think y responde directamente. La longitud de contexto recomendada y validada es de 16.384 tokens, aunque la configuración hereda un límite técnico de 32.768 posiciones.

Su relevancia actual radica en la escasez de modelos abiertos realmente funcionales en turco para tareas empresariales en el rango de 1-2 mil millones de parámetros, donde el coste de inferencia y el despliegue en hardware modesto son críticos. El autor lo presenta explícitamente como un resultado de I+D con enfoques experimentales, sin garantía de ausencia de errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, 28 capas, hidden size 2048) |
| Parametros totales | 1.740.366.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens recomendados y validados; max_position_embeddings técnico de 32.768 heredado del modelo base |
| Tipos de cuantizacion | BF16 (safetensors y GGUF), Q8_0, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, Q4_K_M), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 28 capas y dimensión oculta de 2048, partiendo de Qwen/Qwen3-1.7B-Base. El vocabulario original se amplió en 10.000 tokens específicos de turco hasta los 161.600, lo que mejora la eficiencia de tokenización en un idioma con morfología aglutinante y alta productividad de sufijos. El entrenamiento se organizó en varias fases: continuación de preentrenamiento (CPT) multi-etapa sobre un corpus amplio de texto turco, seguida de ajuste supervisado (SFT) multi-etapa con datos destilados de modelos de referencia por tarea.

No se aplicó ninguna fase de alineación por preferencias (DPO, RPO o RLHF), lo que implica que el modelo no ha sido optimizado para preferencias humanas ni para rechazo de contenido problemático. El modo de razonamiento está desactivado en todas las etapas de entrenamiento: la plantilla de chat no incluye flujo de etiquetas think y el modelo produce la respuesta final directamente. Emplea el formato de chat ChatML, con los tokens especiales `<|im_start|>` (ID 151644) y `<|im_end|>` (ID 151645, eos_token), además de tokens heredados para llamadas a herramientas (`<tool_call>`, `<tool_response>`), FIM, referencias visuales y marcadores de imagen y vídeo.

## Capacidades

- Generación de texto en turco orientada a tareas corporativas, no a conversación generalista.
- Extracción de información estructurada en JSON a partir de documentos.
- Generación de SQL a partir de lenguaje natural (Text-to-SQL).
- Reconocimiento y extracción de entidades nombradas (NER).
- Resumen de documentos y respuestas sobre contexto recuperado (RAG).
- Clasificación de texto, análisis de sentimiento y extracción de palabras clave.
- Filtrado lógico y razonamiento multi-paso sobre instrucciones de negocio.
- Soporte de llamada a herramientas mediante los tokens especiales `<tool_call>` y `<tool_response>` definidos en el vocabulario.
- Capacidades multilingües limitadas al turco; no se declaran otros idiomas.
- Modo de razonamiento desactivado: no genera cadenas de pensamiento, responde de forma directa.

## Casos de uso

- Extracción de JSON estructurado en pipelines documentales: el modelo convierte facturas, contratos o formularios en turco en objetos JSON con campos definidos, aprovechando el ajuste SFT específico para salida estructurada y la temperatura recomendada de 0,30 para minimizar variabilidad.
- Text-to-SQL sobre bases de datos corporativas: traduce preguntas de negocio en turco a consultas SQL, adecuado por su entrenamiento específico en esta tarea y por el contexto de 16K tokens que permite incluir esquemas de tablas extensos.
- RAG sobre documentación interna: con 16.384 tokens de ventana puede ingerir varios fragmentos recuperados y generar respuestas fundamentadas, con un coste de inferencia muy bajo gracias a sus 1,7 mil millones de parámetros.
- Resumen automático de documentos largos: informes, actas o expedientes en turco que caben en la ventana de contexto, con despliegue en una sola GPU de consumo.
- NER y clasificación por lotes: procesamiento masivo de tickets, correos o reseñas para extraer entidades, sentimiento y categorías, donde el reducido tamaño del modelo permite alto throughput en CPU o GPU modesta.
- Enrutamiento y filtrado lógico en flujos de agentes: usar el modelo como clasificador o guardián que decide la siguiente acción o filtra entradas antes de llamar a un modelo mayor, reduciendo coste en arquitecturas multi-modelo.
- Extracción de palabras clave y metadatos para motores de búsqueda internos: indexación automática de corpus turcos con etiquetado semántico generado por el modelo.

## Benchmarks y rendimiento

La model card menciona una evaluación mediante prueba ciega con puntuación de árbitro (Claude Sonnet 5 High) sobre un benchmark corporativo en turco para modelos pequeños, pero el contenido proporcionado se interrumpe antes de presentar los resultados numéricos. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para pesos, más overhead de KV cache; en la práctica, unos 4-5 GB con contexto moderado.
- VRAM estimada en Q8_0: alrededor de 1,9 GB de pesos; en Q4_K_M: alrededor de 1,1 GB de pesos.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; también en GPUs de 6-8 GB con cuantización Q4 o Q8.
- Despliegue posible en CPU con llama.cpp u Ollama gracias a los GGUF incluidos (BF16, Q8_0, Q4_K_M) y al Modelfile proporcionado.
- Opciones de despliegue: transformers, Text Generation Inference (tag text-generation-inference), llama.cpp, Ollama; compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SenturkMini-1.7B-TR-Instruct-v0.1 | 1,74 B | 16K recomendado (32K técnico) | Turco | Apache-2.0 | Vocabulario turco ampliado, sin alineación por preferencias |
| Qwen/Qwen3-1.7B-Base | 1,7 B | 32K | Multilingüe | Apache-2.0 | Modelo base sin ajuste instructivo ni especialización en turco |
| Qwen3-1.7B (instruct) | 1,7 B | 32K | Multilingüe | Apache-2.0 | Incluye modo de razonamiento; rendimiento en turco no verificado en la información disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo se desarrolló con enfoques experimentales y en ocasiones contrarios a la literatura, y que puede producir errores o salidas inesperadas.
- Ausencia total de alineación por preferencias (sin DPO, RPO ni RLHF): no hay garantía de comportamiento cortés, rechazo de peticiones dañinas ni calibración de respuestas.
- Riesgo de alucinación inherente a un modelo de 1,7 B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Soporte limitado al turco; el rendimiento en otros idiomas no está validado y probablemente sea deficiente.
- Contexto efectivo recomendado de 16K, aunque la configuración permita 32K; superar los 16K puede degradar la calidad.
- Sin datos de benchmarks publicados en la información disponible, lo que impide verificar las afirmaciones de rendimiento del autor.
- Licencia Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad de validar el comportamiento en producción.
- El repositorio tiene 792 descargas y 0 likes en el momento de la consulta, con adopción comunitaria aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SenturkAI/SenturkMini-1.7B-TR-Instruct-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
