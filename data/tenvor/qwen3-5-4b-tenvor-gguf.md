# Tenvor/Qwen3.5-4B-Tenvor-GGUF

## Resumen

Tenvor/Qwen3.5-4B-Tenvor-GGUF es una conversión a formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por Tenvor Compute LLC. Se trata de una cuantización Q4_K_M realizada con llama.cpp sobre los pesos originales de Qwen, sin fine-tuning ni adaptadores adicionales. El resultado es un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) empaquetado en un repositorio de 2,7 GB, pensado para inferencia local mediante llama.cpp.

La conversión está orientada específicamente a una tarea de clasificación: elegir entre etiquetas proporcionadas por el usuario (caller-supplied labels). Para ello, el autor ha eliminado el proyector de visión y la cabeza de predicción multi-token del modelo original, dejando una variante exclusivamente de texto. La model card indica que el clasificador emplea un prompt y unas reglas de puntuación propios de Tenvor, y que la API del autor lo sirve bajo el identificador `tenvor-classify`.

Es relevante ahora porque ofrece un modelo de 4B en cuantización Q4_K_M, un tamaño manejable en hardware de consumo, con licencia Apache 2.0 y compatible con endpoints. No obstante, la información publicada es muy limitada: no hay datos de benchmarks, idiomas soportados ni evaluación de precisión, y las verificaciones realizadas por el autor son únicamente comprobaciones funcionales limitadas, no una evaluación de exactitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; conversión GGUF para llama.cpp) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B más allá de su identificador y su tamaño. Lo que sí se especifica es el proceso de conversión: Tenvor tomó los pesos originales de Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) y los convirtió y cuantizó a Q4_K_M con llama.cpp (revisión 59b716523f1ba73be12a9f0f51eb4c072b7fa523). No se aplicó fine-tuning ni adaptadores.

La modificación principal respecto al modelo original es la eliminación del proyector de visión y de la cabeza de predicción multi-token, lo que convierte esta variante en un modelo exclusivamente de texto. El autor incluye un fichero provenance.json con hashes de ficheros, revisión de origen, ajustes del conversor y versiones de dependencias, lo que permite auditar la procedencia. No hay información sobre el dataset de entrenamiento original, número de tokens ni técnicas de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Clasificación de texto entre etiquetas proporcionadas por el usuario, mediante un prompt y reglas de puntuación específicos de Tenvor.
- Generación de texto conversacional (la etiqueta del repositorio incluye "conversational").
- Inferencia local mediante llama.cpp en formato GGUF.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidad multimodal: excluida explícitamente (se elimina el proyector de visión).
- Predicción multi-token: excluida explícitamente (se elimina esa cabeza).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar etiquetas de categoría (facturación, entrega, incidencia técnica) a mensajes entrantes, usando el prompt y las reglas de puntuación de Tenvor; la model card cita precisamente etiquetas de facturación y entrega en sus pruebas.
- Triaje de correo o mensajes: clasificar comunicaciones en categorías definidas por el operador para enrutarlas al equipo adecuado, aprovechando que el modelo acepta etiquetas suministradas por el llamante.
- Moderación de contenido por categorías: asignar etiquetas predefinidas a textos de usuario para filtrar o marcar contenido antes de su publicación.
- Etiquetado de datasets: clasificar grandes volúmenes de textos en local con llama.cpp, sin depender de APIs externas, gracias al tamaño reducido del modelo cuantizado.
- Enrutamiento en pipelines internos: decidir a qué proceso o cola derivar un documento según etiquetas configurables, integrándolo como paso de clasificación en un flujo automatizado.
- Procesamiento en el borde o en equipos sin GPU dedicada: al ser una cuantización Q4_K_M de 4B en GGUF, puede ejecutarse en CPU con llama.cpp para tareas de clasificación de bajo volumen.
- Prototipado rápido de clasificadores: servir como línea base local antes de entrenar un modelo específico, dado que no requiere infraestructura de GPU para pruebas iniciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona comprobaciones funcionales limitadas: la verificación en CPU asignó las etiquetas esperadas de facturación y entrega a dos mensajes de prueba, y el medidor de tokens local coincidió con el runtime nativo en las entradas probadas. El propio autor aclara que no se trata de una evaluación de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,7 GB en Q4_K_M; en GPU se requiere aproximadamente esa cantidad más el overhead del runtime (del orden de 3-4 GB en total, estimación orientativa).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con 6 GB o más de VRAM debería poder alojar la cuantización Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 6 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (herramienta usada para la conversión); otros runtimes compatibles con GGUF no se mencionan en la información.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tenvor/Qwen3.5-4B-Tenvor-GGUF | 4,2B | no disponible | GGUF Q4_K_M | Apache 2.0 | Conversión de texto para clasificación; sin visión ni cabeza multi-token |
| Qwen/Qwen3.5-4B | 4,2B (aprox.) | no disponible | safetensors (original) | no disponible en la información | Modelo base del que deriva la conversión; incluye visión y predicción multi-token |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4,2B (aprox.) | no disponible | GGUF | según autor | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se ha publicado ninguna evaluación de precisión; las verificaciones del autor son comprobaciones funcionales sobre dos mensajes, insuficientes para validar el rendimiento en producción.
- La variante elimina el proyector de visión y la cabeza de predicción multi-token, por lo que no puede realizar tareas multimodales ni de predicción multi-token.
- El modelo está orientado a clasificación con un prompt y reglas de puntuación propios de Tenvor; su comportamiento fuera de ese esquema no está documentado.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el fichero LICENSE y respetarse la atribución al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.
- El autor recomienda verificar la integridad con `sha256sum -c SHA256SUMS` tras la descarga.
- No se especifican requisitos de latencia ni throughput, lo que dificulta planificar su uso en entornos con restricciones de tiempo real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tenvor/Qwen3.5-4B-Tenvor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión concreta del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revisión de llama.cpp usada en la conversión: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
