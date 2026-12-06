# toffee4u/Lumi-v2

## Resumen

Lumi-v2 es un ajuste fino (fine-tuning) completo en precisión FP16 del modelo Qwen3.5-9B, publicado por el usuario toffee4u en Hugging Face. El modelo conserva la arquitectura multimodal del original (pipeline image-text-to-text), lo que le permite procesar entradas de imagen y texto, y está empaquetado en formato safetensors para su uso con la librería transformers. Con 9.653.104.368 parámetros totales, se sitúa en la franja de modelos de ~9B, un tamaño que equilibra capacidad y requisitos de hardware.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados sin las restricciones de licencias más cerradas. Está etiquetado únicamente para inglés y no incluye documentación sobre el dataset de ajuste, el proceso de entrenamiento ni evaluaciones de rendimiento, por lo que su comportamiento específico más allá de la base Qwen3.5-9B debe validarse empíricamente.

Su relevancia actual radica en ser un ejemplo de ajuste fino comunitario sobre una base reciente (Qwen3.5), con soporte declarado para text-generation-inference y endpoints compatibles, lo que simplifica su despliegue en infraestructuras de inferencia estándar. No obstante, la ausencia de benchmarks y de detalles de entrenamiento limita la confianza para producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; compatible con cuantizacion posterior vía herramientas estándar) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, un transformer multimodal diseñado para tareas image-text-to-text. El ajuste fino se realizó sobre los pesos completos en FP16, según indica la model card ("Uploaded finetuned 16-bit (FP16) model"), lo que implica un fine-tuning completo y no un adaptador LoRA. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o supervisión adicional.

La model card no documenta innovaciones técnicas propias del ajuste ni cambios arquitectónicos respecto a la base. Las etiquetas incluyen "unsloth", lo que sugiere que el proceso de entrenamiento pudo apoyarse en las herramientas de Unsloth para optimizar memoria y velocidad, aunque no se detalla el procedimiento exacto.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), heredado de la base Qwen3.5-9B.
- Soporte declarado para text-generation-inference y endpoints compatibles.
- Capacidades de razonamiento y código presumiblemente heredadas de la base, aunque no documentadas en la model card.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.
- Capacidades especiales (thinking mode, audio): no disponible (no documentado).

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno y servir como base para experimentos de chatbot, gracias a su tamaño de ~9B y a la compatibilidad con transformers y TGI.
- Descripción de imágenes en pipelines de accesibilidad: al ser image-text-to-text, puede emplearse para generar descripciones textuales de imágenes en aplicaciones de lectura asistida, siempre que se valide su calidad frente a la base original.
- Investigación en ajuste fino multimodal: sirve como punto de partida para estudiar cómo el fine-tuning completo en FP16 afecta al comportamiento de un modelo Qwen3.5-9B en tareas específicas.
- Generación de contenido asistida por imagen: en entornos de marketing o documentación, puede redactar texto a partir de capturas o figuras, integrándose vía API compatible con endpoints.
- Despliegue en infraestructura propia con TGI: la etiqueta text-generation-inference permite servirlo en clústeres con GPU y exponerlo como servicio interno para pruebas de concepto.
- Evaluación comparativa de modelos comunitarios: útil para benchmarks internos que comparen ajustes finos sobre Qwen3.5 frente a la base, midiendo degradación o mejora en tareas de texto e imagen.
- Base para experimentos de cuantización: al publicarse en FP16, puede cuantizarse a GGUF o AWQ con herramientas estándar para reducir requisitos de VRAM en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 19,3 GB solo para pesos (9,65B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto corto.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto limitado; en GPUs de 16 GB requeriría cuantización (por ejemplo, 8-bit o 4-bit) no publicada por el autor.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; cuantización posterior vía llama.cpp, Ollama o vLLM si se generan pesos compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumi-v2 (toffee4u) | 9,65B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Hugging Face |
| Otros ajustes finos de Qwen3.5-9B | ~9B | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinación inherente a los modelos de ~9B, no cuantificado por el autor.
- Soporte limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; debe verificarse experimentalmente antes de usarla en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Solo 97 descargas y 1 like en el momento de la ficha, lo que indica escasa validación por parte de la comunidad.
- Al ser un ajuste fino completo sin evaluación publicada, puede haber degradado capacidades de la base (por ejemplo, razonamiento o código) sin que se documente.
- No se especifican restricciones de uso adicionales más allá de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/toffee4u/Lumi-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (herramienta citada en tags): https://github.com/unslothai/unsloth
