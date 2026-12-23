# Subeka2005/smollm3-3b-my-data-it345

## Resumen

`Subeka2005/smollm3-3b-my-data-it345` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario Subeka2005, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base `HuggingFaceTB/SmolLM3-3B`. Se trata de un repositorio de tipo adapter, no de un modelo completo: los pesos del modelo base no se incluyen y deben cargarse por separado desde el repositorio original de Hugging Face TB.

El propósito declarado por los metadatos es la generación de texto conversacional, con un pipeline `text-generation` y la etiqueta `conversational`. El nombre del repositorio (`it345`) sugiere un ajuste iterativo sobre datos propios del autor, aunque la model card no documenta ni el dataset, ni el procedimiento, ni los hiperparámetros empleados.

Su relevancia es limitada: el repositorio tiene 0 descargas y 0 likes, la model card es una plantilla sin rellenar y no se han publicado resultados de evaluación. Debe considerarse un experimento personal de fine-tuning más que un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base SmolLM3-3B) |
| Parametros totales | No disponible (adaptador; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT (versión 0.22.0 según la model card) y TRL, sobre el modelo base `HuggingFaceTB/SmolLM3-3B`. La arquitectura subyacente es la de SmolLM3-3B, un transformer decoder-only de 3.000 millones de parámetros; el adaptador añade matrices de bajo rango sobre determinadas capas, pero el repositorio no especifica el rango, los módulos objetivo ni la configuración de entrenamiento.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas. La model card mantiene los marcadores `[More Information Needed]` en todas las secciones de detalles, datos y procedimiento. El tag `sft` confirma que el ajuste se realizó mediante supervisión directa, pero no se documenta la receta.

## Capacidades

- Generación de texto conversacional (pipeline declarado: `text-generation`, tag `conversational`).
- Hereda las capacidades del modelo base SmolLM3-3B, aunque el adaptador puede alterarlas y no se han evaluado.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con fine-tuning LoRA: el repositorio sirve como ejemplo reproducible de un adaptador PEFT sobre SmolLM3-3B para quienes quieran inspeccionar la estructura de un adapter entrenado con TRL.
- Pruebas de concepto de chatbots conversacionales en local: cargando el adaptador sobre el modelo base en una GPU consumer (3B en cuantización 4 bits cabe en 8-12 GB de VRAM) se puede evaluar si el ajuste mejora el estilo conversacional.
- Evaluación comparativa de adaptadores: útil como punto de partida para medir el impacto de un SFT pequeño frente al modelo base en tareas de diálogo.
- Investigación sobre olvido catastrófico: permite estudiar cómo un adaptador LoRA de bajo rango afecta a las capacidades originales de SmolLM3-3B.
- Integración en pipelines de `transformers` + PEFT: el adaptador se carga con `PeftModel.from_pretrained` y se puede servir con vLLM o TGI si se fusiona con el modelo base.
- Docencia y formación: ejemplo práctico de publicación de un adaptador en Hugging Face con la plantilla estándar de model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. Como referencia del modelo base de 3B: ~6-7 GB en FP16/BF16, ~2-3 GB en cuantización 4 bits (Q4_K_M / GPTQ 4-bit).
- GPU recomendadas: no especificadas por el autor. Para el modelo base de 3B, una RTX 3060/4060 con 8-12 GB es suficiente en cuantización; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, previsiblemente en GPUs de 8 GB o más con cuantización (no verificado por el autor).
- Opciones de despliegue: `transformers` + PEFT (carga del adaptador), fusión del adaptador con el modelo base para usar con vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF tras fusionar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Subeka2005/smollm3-3b-my-data-it345 | 3B (base) + adaptador LoRA | No disponible | No disponible | Hugging Face (0 descargas) |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible en este repositorio | No disponible en este repositorio | Hugging Face (modelo base oficial) |
| Otros adaptadores LoRA sobre SmolLM3-3B | 3B (base) + adaptador | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento para comparar; la única comparación objetiva es que este repositorio es un adaptador derivado de SmolLM3-3B y no un modelo independiente.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos relevantes (licencia, idiomas, datos de entrenamiento, evaluación) figuran como `[More Information Needed]`.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; debe consultarse la licencia del modelo base SmolLM3-3B antes de cualquier uso en producción.
- Sin evaluación: no hay benchmarks ni pruebas de calidad; el comportamiento real del adaptador es desconocido.
- Riesgo de alucinación: inherente a los modelos de 3B y no mitigado ni documentado en este repositorio.
- Sesgos conocidos: no documentados; el dataset de SFT es desconocido, por lo que no se puede evaluar el sesgo introducido.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación por la comunidad.
- Es un adaptador, no un modelo completo: requiere descargar el modelo base y aplicar el adaptador; no funciona de forma autónoma.
- Fecha de creación en los metadatos (2026-12-23): inusual y no verificable; tratar con cautela la procedencia del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Subeka2005/smollm3-3b-my-data-it345
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Paper de PEFT/LoRA referenciado en los tags: https://arxiv.org/abs/1910.09700
