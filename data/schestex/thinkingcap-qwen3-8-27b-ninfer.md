# Schestex/ThinkingCap-Qwen3.8-27B-NInfer

## Resumen

ThinkingCap-Qwen3.8-27B-NInfer es una conversión nativa para el runtime NInfer del modelo ThinkingCap Qwen3.8-27B de BottleCap AI, publicada por el usuario Schestex. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue optimizado: un vocabulario compacto de 122.919 tokens públicos (respaldado por 123.136 filas físicas), cuantización mixta Q8 con embeddings y cabeza de lenguaje en Q8 G32, y soporte de decodificación especulativa mediante MTP con ranking Indexed88 de 88.064 filas de propuesta. El objetivo declarado es habilitar flujos de trabajo de código y agentes en inglés y alemán sobre hardware con menos memoria.

La relevancia de esta ficha está en su formato: el archivo `.ninfer` no es un checkpoint de Transformers, ni Safetensors, ni GGUF. Requiere un runtime NInfer personalizado que soporte vocabulario compacto, la forma Q8, MTP5 e Indexed88. Esto lo aleja del ecosistema estándar de inferencia y lo convierte en una opción de nicho para quienes ya operan infraestructura NInfer.

La release actual es Compact119700 R5 / F512-A16-ASYNC / V2-R1, con 119.700 tokens públicos y 119.808 filas físicas. El modelo base es ThinkingCap Qwen3.8-27B, del que se heredan las capacidades de razonamiento y generación de código, aunque el autor advierte explícitamente que esta release no reclama un fine-tune de código a nivel de modelo ni paridad de precisión garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8), con MTP5 para decodificación especulativa |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: Q8 G32 en embedding y cabeza de lenguaje; no es all-Q8 |
| Idiomas soportados | Inglés (británico y americano) y alemán como foco declarado; la model card no garantiza exclusividad |
| Licencia | polyform-small-business-plus-personal-use-grant |
| Formato de pesos | `.ninfer` (formato propietario del runtime NInfer) |
| Tamano del artefacto principal | 15.687.110.660 bytes (~14,61 GiB) para Compact122919-Q8 |
| Vocabulario público | 122.919 tokens (release Compact122919); 119.700 tokens (release Compact119700) |
| Filas físicas del vocabulario | 123.136 (Compact122919); 119.808 (Compact119700) |
| Ranking de propuesta | Indexed88 con 88.064 IDs seleccionados |
| Runtime requerido | NInfer personalizado con soporte de vocabulario compacto, Q8, MTP5 e Indexed88 |
| Tamano del repo | 239,7 GB |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base ThinkingCap Qwen3.8-27B; esta ficha se limita a documentar la conversión. El artefacto distribuido es una conversión de precisión mixta sobre una arquitectura transformer derivada de Qwen3.8, con un vocabulario compacto que reduce el espacio de tokens públicos de 122.919 IDs respaldados por 123.136 filas físicas. La innovación técnica principal es la combinación de MTP5 (multi-token prediction con cinco pasos, según la nomenclatura del runtime) con un ranking Indexed88 de 88.064 filas de propuesta para decodificación especulativa, lo que permite al runtime proponer y verificar múltiples tokens por paso.

La release Compact119700 R5 incorpora F512-A16-ASYNC, que según el autor ahorra 168,66 MiB de memoria de pesos en tiempo de ejecución mediante compresión sin pérdida de escalas, no mediante cuantización adicional. La línea base R18/R19 reportó 28/28 puertas de estabilidad y una reducción de latencia extremo a extremo del 4,81 % frente a su referencia RAW. La release V2-R1 es una limpieza de código posterior con arranque local correcto y 64/64 matrices de pesos verificadas, pero el autor indica que no ha pasado una cualificación numérica y de rendimiento completa e independiente. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y orientada a código, heredada del modelo base ThinkingCap Qwen3.8-27B.
- Flujos de trabajo de agentes y razonamiento multi-paso, según el enfoque declarado de la release (código y agentes).
- Soporte de decodificación especulativa mediante MTP5 e Indexed88, que acelera la generación en el runtime NInfer.
- Capacidades multilingües centradas en inglés (británico y americano) y alemán; el autor advierte que `en-de` es un foco de idioma objetivo, no una garantía de exclusividad.
- Vocabulario compacto que reduce el coste de embedding y cabeza de lenguaje en memoria.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistencia de código en inglés y alemán: el modelo puede integrarse en editores o pipelines de revisión para autocompletar y explicar código, aprovechando el foco declarado en flujos de código y su vocabulario compacto para reducir memoria en despliegues ajustados.
- Agentes de desarrollo multi-paso: con soporte de MTP5 e Indexed88, el runtime puede acelerar la generación de secuencias largas de pasos de agente, lo que resulta adecuado para tareas de planificación y ejecución encadenada.
- Despliegue en infraestructura NInfer existente: equipos que ya operan el runtime NInfer pueden montar el ranking Indexed88 y el artefacto `.ninfer` para sustituir modelos anteriores sin cambiar de stack, siempre que la versión del runtime sea compatible.
- Documentación técnica bilingüe: generación y traducción de documentación entre inglés y alemán en entornos de ingeniería, con la advertencia de que no hay garantía de paridad de precisión.
- Prototipado de asistentes conversacionales: la release conserva el pipeline de text-generation y el template de chat `qwen3_8_sharp.jinja`, lo que permite montar un servicio conversacional sobre el runtime incluido.
- Investigación en decodificación especulativa: el par MTP5 + Indexed88 y las métricas de latencia reportadas (4,81 % de reducción E2E en la línea base R18/R19) lo convierten en un banco de pruebas para estudiar el equilibrio entre memoria, velocidad y calidad.
- Evaluación de cuantización mixta: la combinación Q8 G32 en embedding y cabeza con el resto de matrices permite estudiar el impacto de la precisión selectiva en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de estabilidad y latencia: 28/28 puertas de estabilidad y una reducción del 4,81 % en latencia extremo a extremo de la línea base R18/R19 frente a su referencia RAW, además de 64/64 matrices de pesos verificadas en V2-R1. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Compact122919-Q8 ocupa ~14,61 GiB en disco; la memoria de ejecución depende del runtime NInfer y de la configuración de MTP5 e Indexed88, y no se detalla en la model card.
- GPU recomendadas: no disponible. El autor no especifica modelos de GPU compatibles.
- Cabe en GPU de consumo: no confirmado. El tamaño del artefacto (~14,61 GiB) sugiere que podría caber en GPUs con 24 GB o más, pero no hay validación publicada.
- Opciones de despliegue: exclusivamente el runtime NInfer personalizado, distribuido como imagen Docker `ninfer-thinkingcap-v2-r1.tar.gz` para la release Compact119700 y como imagen local `ninfer-thinkingcap:compact122919-q8-stage4b-offline-rc1` para Compact122919. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se conoce la reducción del 4,81 % en latencia E2E de la línea base R18/R19; no hay valores absolutos de tokens por segundo.
- El ranking Indexed88 debe montarse en la ruta que exija el runtime y configurarse con `NINFER_MTP_INDEXED_RANKING` cuando corresponda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-NInfer (esta ficha) | 27B (base) | no disponible | `.ninfer` | Polyform small business + personal use grant | Hugging Face, requiere runtime NInfer |
| bottlecapai/ThinkingCap-Qwen3.8-27B (modelo base) | 27B | no disponible | no disponible en la información | según enlace de licencia del modelo base | Hugging Face |
| Alternativas de 27B en formato estándar (GGUF/Safetensors) | ~27B | variable | GGUF, Safetensors | variable | amplia |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría. La comparación relevante es de formato y ecosistema: frente a modelos de 27B en GGUF o Safetensors, esta release exige un runtime propietario y no puede ejecutarse en vLLM, llama.cpp u Ollama, lo que limita su portabilidad a cambio de optimizaciones específicas de memoria y decodificación especulativa.

## Limitaciones y advertencias

- El archivo `.ninfer` no es un checkpoint de Transformers, Safetensors ni GGUF; un build arbitrario de NInfer no cargará necesariamente este modelo.
- La release V2-R1 no ha pasado una cualificación numérica y de rendimiento completa e independiente; el autor solo confirma arranque local y 64/64 matrices verificadas.
- El autor no reclama un fine-tune de código a nivel de modelo ni paridad de precisión garantizada con el modelo base.
- `en-de` es un foco de idioma objetivo, no una garantía de que solo se soporten inglés y alemán; puede haber degradación en otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Polyform small business plus personal use grant restringe el uso comercial a pequeñas empresas; conviene revisar el enlace de licencia antes de un despliegue en producción.
- No se deben mezclar modelos, rankings ni generaciones de runtime entre releases; cada release tiene su propio manifiesto.
- El tamaño del repo (239,7 GB) implica un coste de almacenamiento y descarga considerable.
- La imagen Docker indicada para Compact122919 es una etiqueta local, no una imagen pública, salvo que el publicador la suba a un registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Schestex/ThinkingCap-Qwen3.8-27B-NInfer
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B/blob/main/LICENSE
- Runtime NInfer: https://github.com/Xtravaganz/ninfer
- Apoyo al proyecto: https://buymeacoffee.com/Schestex
