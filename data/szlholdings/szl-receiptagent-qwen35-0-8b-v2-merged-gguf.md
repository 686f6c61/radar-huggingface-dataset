# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF

## Resumen

szl-receiptagent-qwen35-0.8b-v2-merged-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo base SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged, publicada por SZLHOLDINGS. Por el nombre se deduce que se trata de un ajuste fino orientado a tareas de agente sobre recibos ("receipt agent"), derivado de la familia Qwen3.5 en su variante de 0,8 mil millones de parámetros, y posteriormente fusionado ("merged") con sus adaptadores. El repositorio contiene únicamente los pesos cuantizados, no el modelo original ni la documentación de entrenamiento.

El dato verificable es el recuento de parámetros de los pesos en safetensors: 752.393.024 parámetros (aproximadamente 0,75 mil millones), coherente con la etiqueta "0.8b" del nombre. El tamaño del repositorio es de 0,5 GB, lo que encaja con una cuantización Q4_K_M de ese número de parámetros. La model card es extremadamente escueta: declara la licencia "other", indica que la cuantización se realizó el 2026-12-02 en GPUs A6000 y afirma explícitamente que no emite ninguna declaración de capacidades.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeño, cuantizado y presumiblemente especializado en extracción de datos de recibos y tickets, pensado para despliegue en entornos con recursos reducidos. No obstante, la ausencia de documentación sobre datos de entrenamiento, idiomas, evaluación o términos exactos de licencia obliga a tratar muchas especificaciones como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 752.393.024 (pesos en safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes en el repo |
| Idiomas soportados | no disponible |
| Licencia | other (términos concretos no especificados en la model card) |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna más allá de la inferencia por el nombre: un transformer de la familia Qwen3.5 con aproximadamente 0,75 mil millones de parámetros. El sufijo "merged" sugiere que el modelo base se obtuvo fusionando los adaptadores de un ajuste fino (probablemente LoRA) sobre el modelo Qwen3.5-0.8B, pero este extremo no está confirmado en la documentación.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La única información de proceso es la relativa a la cuantización: se realizó en formato Q4_K_M el 2026-12-02 sobre GPUs A6000, en el marco de una "estate acceleration campaign 1" del autor. La model card indica explícitamente "facts only; no capability claims", es decir, que el autor no aporta ninguna afirmación sobre capacidades.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo está preparado para diálogo multi-turno, aunque no se detallan sus parámetros de chat.
- Extracción de información de recibos y tickets: el nombre del modelo ("receiptagent") apunta a un ajuste fino para tareas de agente sobre documentos de compra, si bien no hay documentación que lo confirme.
- Razonamiento y matemáticas: no disponible; no se publican evaluaciones.
- Generación de código: no disponible; no se publican evaluaciones.
- Tool calling / function calling: no disponible; no se documenta soporte explícito.
- Capacidades de agente y razonamiento multi-paso: no disponible; el nombre sugiere orientación a agentes, pero sin confirmación documental.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción de campos de recibos y tickets: el modelo podría emplearse para identificar comercio, fecha, importe total, impuestos y líneas de detalle a partir de texto OCR, dado su nombre y su tamaño reducido, aunque no hay evaluación publicada que lo respalde.
- Clasificación de gastos en pipelines contables: un modelo de 0,75 mil millones de parámetros cuantizado a Q4_K_M puede ejecutarse en CPU o GPU de gama baja para etiquetar automáticamente categorías de gasto en flujos de contabilidad.
- Procesamiento por lotes en entornos con recursos limitados: su tamaño (0,5 GB en el repositorio) permite desplegarlo en contenedores pequeños o dispositivos edge para tareas de extracción estructurada.
- Asistente conversacional especializado en consultas sobre recibos: la etiqueta "conversational" permite plantear interacciones de preguntas y respuestas sobre documentos de compra, siempre que se valide su comportamiento real.
- Preprocesado en pipelines de agentes: podría actuar como primer eslabón (extracción y normalización) antes de pasar la información a un modelo mayor, reduciendo coste por token.
- Prototipado e investigación: sirve como base para experimentar con ajustes finos sobre dominios documentales en hardware asequible, dado su reducido número de parámetros.
- Despliegue en local para pruebas de privacidad: al ser un GGUF de pequeño tamaño, puede ejecutarse en local sin enviar datos de recibos a servicios externos, lo que facilita pruebas de concepto con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M, los pesos ocupan aproximadamente 0,5 GB; sumando contexto y overhead de runtime, el consumo típico se sitúa en torno a 1-2 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. En GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en recursos y su utilidad sería el despliegue masivo en paralelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" del repositorio sugiere compatibilidad con endpoints de inferencia estándar. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habría que convertir o usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v2-merged-GGUF | 752.393.024 | no disponible | other | GGUF Q4_K_M | Hugging Face |
| Qwen3.5-0.8B (modelo base presumible) | ~0,8 mil millones | no disponible en esta ficha | no disponible | safetensors | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~0,5 mil millones | 32.768 tokens (según documentación pública de Qwen2.5) | Apache 2.0 (según documentación pública) | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B Instruct | ~1,2 mil millones | 128.000 tokens (según documentación pública de Meta) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparación con Qwen2.5-0.5B-Instruct y Llama 3.2 1B es orientativa por tamaño; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa. Los datos de contexto y licencia de los modelos alternativos provienen de su documentación pública y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe datos de entrenamiento, idiomas, contexto ni evaluación; cualquier uso en producción requiere validación propia.
- Licencia "other" sin términos especificados: no se detallan las condiciones de uso comercial, por lo que es imprescindible contactar con el autor o revisar el modelo base antes de un despliegue comercial.
- Riesgo de alucinación: como todo modelo generativo de pequeño tamaño, puede inventar campos o importes en tareas de extracción; se recomienda validación determinista posterior.
- Sesgos desconocidos: al no documentarse el dataset de ajuste fino, no es posible evaluar sesgos de dominio, idioma o geografía.
- Cobertura de idiomas incierta: no se declaran idiomas soportados; el comportamiento en castellano no está verificado.
- Especialización no confirmada: el nombre sugiere tareas de recibos, pero no hay evaluación publicada que demuestre su calidad en ese dominio.
- Modelo cuantizado: la cuantización Q4_K_M introduce una pérdida de precisión respecto al modelo base en safetensors; para tareas sensibles conviene comparar ambas versiones.
- Fecha de creación futura en los metadatos (2026-12-02): conviene verificar la procedencia y el estado del repositorio antes de confiar en él.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged-GGUF
- Modelo base (safetensors): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2-merged
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
- Familia Qwen (referencia del modelo base): https://huggingface.co/Qwen
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (runtime GGUF): https://ollama.com
