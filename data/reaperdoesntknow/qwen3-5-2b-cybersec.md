# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tuning) del checkpoint `unsloth/Qwen3.5-2B` de la familia Qwen3.5, orientado a tareas de instrucción en ciberseguridad en inglés. Lo publica el usuario de Hugging Face `reaperdoesntknow` y se distribuye en formato Transformers/Safetensors con licencia Apache-2.0. El repositorio registra 2.274.069.824 parámetros y ocupa 4,6 GB.

El modelo se asocia al dataset `Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset`, según los metadatos del repositorio. La configuración declara una arquitectura Qwen3.5 de generación condicional con componentes de texto y visión (etiqueta de pipeline `image-text-to-text`), aunque su uso declarado es la generación de texto conversacional en el ámbito de la ciberseguridad.

Su relevancia actual es acotada y experimental: el autor indica explícitamente que no se han publicado benchmarks, evaluaciones de seguridad ni comparativas contra el modelo base, por lo que debe tratarse como un checkpoint de investigación y prototipado local, no como una autoridad validada en ciberseguridad. Cuenta con 2.065 descargas y 0 likes en el momento de la consulta, y existe una variante GGUF en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 conditional-generation con componentes de texto y vision (segun configuracion del repo) |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo principal; existe variante GGUF en repositorio hermano (tipos concretos no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-2B`, un checkpoint de la familia Qwen3.5 de 2,27 mil millones de parámetros. La configuración del repositorio identifica una arquitectura de generación condicional de Qwen3.5 con componentes de texto y visión, y la carga se realiza con `AutoModelForMultimodalLM` y `AutoProcessor` en versiones recientes de Transformers. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni longitud de contexto máxima en la información proporcionada.

El ajuste se asocia en los metadatos al dataset `Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset`, orientado a instrucción en ciberseguridad. La model card no documenta hiperparámetros de entrenamiento, número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni criterios de selección de checkpoint. Tampoco se indica si se empleó LoRA/QLoRA (aunque la etiqueta `unsloth` sugiere uso de esa librería) ni si hubo etapas de mezcla con datos generales para mitigar regresión de capacidades.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat aplicada mediante `apply_chat_template`.
- Respuesta a instrucciones técnicas de ciberseguridad (por ejemplo, explicar el principio de mínimo privilegio), según el caso de uso mostrado en la model card.
- Componente de visión declarado en la configuración (pipeline `image-text-to-text`), aunque sin documentación de capacidades visuales concretas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Prototipado local de asistentes de ciberseguridad: el modelo puede responder preguntas conceptuales (mínimo privilegio, segmentación, gestión de identidades) en un entorno de desarrollo con una GPU de consumo, gracias a sus ~2,27 B de parámetros.
- Evaluación cualitativa de ajustes finos: sirve como punto de comparación frente al checkpoint base `unsloth/Qwen3.5-2B` para medir el efecto del ajuste con el dataset de Trendyol en respuestas técnicas.
- Generación de borradores de documentación de seguridad: producción de explicaciones iniciales de políticas, controles o procedimientos que un analista revisa y corrige antes de publicar.
- Experimentos de cuantización y conversión: al existir una variante GGUF, el modelo es útil para probar pipelines de cuantización y medir el impacto en calidad y latencia en hardware limitado.
- Formación y concienciación: generación de ejemplos de preguntas y respuestas sobre conceptos básicos de seguridad para materiales internos, siempre con revisión humana.
- Investigación sobre riesgos de pequeños modelos especializados: estudio de hasta qué punto un ajuste de 2 B en un dominio sensible (ciberseguridad) puede producir guías incorrectas o material de doble uso, útil en trabajos de evaluación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe informe versionado de benchmarks, comparación con baseline, resultado en test retenido ni evaluación de seguridad, y que la asociación al dataset y la exportación correcta del modelo no demuestran una mejora en rendimiento de ciberseguridad.

## Requisitos de hardware

- VRAM estimada en inferencia: con 2,27 B de parámetros, en FP16/BF16 se requieren aproximadamente 4,5-5 GB solo para pesos, más KV cache y activaciones; en cuantización de 8 bits, alrededor de 2,5-3 GB; en 4 bits, aproximadamente 1,5-2 GB. Estimaciones orientativas, ya que el contexto máximo no está documentado.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100, H100 o L40S para despliegue en servidor con mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en precisión completa y en GPUs de 4-6 GB usando cuantización GGUF de 4 bits.
- Opciones de despliegue: Transformers (según el ejemplo de la model card, con una versión reciente que soporte `AutoModelForMultimodalLM`); llama.cpp/Ollama a través de la variante GGUF publicada en `reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF`. vLLM y TGI: no confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec (este) | ~2,27 B | no disponible | Ajuste en ciberseguridad (en) | Apache-2.0 | HF: Transformers + GGUF |
| unsloth/Qwen3.5-2B (base) | ~2,27 B | no disponible | Modelo general Qwen3.5 2B | Apache-2.0 (heredada) | HF |
| Trendyol Cybersecurity Instruction Tuning Dataset | n/a (dataset) | n/a | Dataset de instrucción en ciberseguridad | no disponible | HF Datasets |

La comparación cuantitativa de rendimiento no es posible porque no hay benchmarks publicados ni para este modelo ni en la información disponible para el base. La única diferencia verificable es el ajuste fino con el dataset de ciberseguridad y la disponibilidad de una variante GGUF.

## Limitaciones y advertencias

- Puede generar guías técnicas incorrectas o inseguras; el autor lo advierte explícitamente.
- Los datos de entrenamiento pueden contener errores, prácticas obsoletas o material sensible de doble uso.
- No hay documentación de preprocesado del dataset, comprobaciones de contaminación, hiperparámetros ni criterios de selección de checkpoint.
- No se han publicado evaluaciones de alucinación, salidas dañinas ni pruebas de uso indebido.
- El soporte de idioma se limita al inglés; no hay evidencia de capacidades multilingües.
- La longitud de contexto máxima no está documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Licencia Apache-2.0 permite uso comercial, pero el uso en decisiones de seguridad consecuentes (respuesta a incidentes, divulgación de vulnerabilidades, control de accesos) no está respaldado por ninguna evaluación.
- No se debe ejecutar comandos generados por el modelo sin revisión y aislamiento.
- La etiqueta `image-text-to-text` sugiere capacidades multimodales, pero no hay documentación ni evaluaciones de las mismas; no asumir buen comportamiento visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Variante GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Colección CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
