# shashwatai/Hast-v2.1-2B-SFT-GRPO

## Resumen

Hast-v2.1-2B-SFT-GRPO es un ajuste fino (SFT) seguido de entrenamiento con refuerzo (GRPO) publicado por el usuario shashwatai en Hugging Face. El nombre del repositorio indica una variante de aproximadamente 2.000 millones de parámetros basada en la arquitectura qwen3_5, según el tag declarado, y distribuida en formato safetensors con licencia MIT. El repositorio ocupa 4,6 GB, lo que resulta coherente con pesos en precisión de 16 bits para un modelo de ese tamaño, aunque el recuento exacto de parámetros no está verificado.

La relevancia de este tipo de publicación reside en que muestra el flujo habitual de posentrenamiento en modelos compactos de la familia Qwen: ajuste supervisado sobre datos propios y posterior optimización con GRPO (Group Relative Policy Optimization), una técnica de RL usada habitualmente para mejorar razonamiento y matemáticas. La etiqueta qwen3_5 sugiere una arquitectura más reciente dentro de la serie Qwen de Alibaba, pero no hay documentación en el repositorio que confirme detalles de diseño, idiomas o capacidades.

El modelo se publicó el 29 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones, no tiene model card desarrollada y carece de resultados de benchmarks. Para un uso en producción sería necesario validarlo de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del repositorio); detalles no disponibles |
| Parametros totales | no disponible (el nombre indica ~2B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,6 GB |
| Fecha de publicacion | 29 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo se etiqueta como qwen3_5, familia basada en transformers, pero la model card no aporta descripción de la arquitectura: no se documenta si es un transformer decoder-only estándar, si incorpora atención lineal, decodificación especulativa o alguna variante híbrida. Tampoco se especifica el número exacto de capas, dimensiones ocultas ni tamaño de vocabulario.

El nombre "SFT-GRPO" indica las dos fases de entrenamiento declaradas: primero ajuste supervisado (supervised fine-tuning) y después optimización con GRPO, un algoritmo de aprendizaje por refuerzo con recompensas relativas por grupo introducido con modelos como DeepSeek-R1. No se publican datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset, método de recompensa ni si hubo etapas adicionales de alineamiento como DPO o RLHF con retroalimentación humana.

## Capacidades

- No hay descripción de capacidades en la model card. Los datos disponibles no permiten confirmar qué tareas realiza el modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta uso en agentes o razonamiento multi-paso, aunque el paso por GRPO es coherente con modelos orientados a razonamiento.
- No se documenta soporte multilingüe.
- No se documentan modos thinking, visión, audio ni capacidades multimodales.

## Casos de uso

Dado que no existe documentación funcional ni evaluación, los casos siguientes son escenarios plausibles que requieren validación previa, no aplicaciones verificadas.

- Prototipado de asistentes de razonamiento en local: un modelo de tamaño 2B puede ejecutarse en una GPU de consumo y usarse como banco de pruebas para prompts, cadenas de razonamiento y evaluación de salidas antes de pasar a modelos mayores.
- Investigación sobre posentrenamiento: el repositorio sirve como ejemplo reproducible o base de partida para experimentar con GRPO en modelos pequeños, comparando resultados con otros checkpoints.
- Generación de código asistida en entornos sin conexión: si el modelo conserva las capacidades de la familia Qwen, podría emplearse en autocompletado o explicación de código en estaciones de trabajo aisladas, previa evaluación de HumanEval o similares.
- Clasificación o extracción de información en pipelines de datos: modelos pequeños pueden usarse en tareas acotadas con prompts fijos y validación por reglas; habría que medir precisión y tasa de alucinación.
- Educación e investigación académica: útil como caso de estudio de cómo se aplica SFT + GRPO con licencia MIT y presupuesto de cómputo reducido.
- Despliegue embebido o en edge como base de un modelo de chat en una aplicación local (por ejemplo, con llama.cpp o Ollama), una vez convertido a GGUF y verificada su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 4,6 GB en safetensors, dato compatible con pesos de ~2B en precisión de 16 bits, pero el recuento de parámetros no está verificado; no debe derivarse de ahí una cifra de VRAM.
- GPU recomendadas: no disponible; dependerá del tamaño real y de la cuantización elegida.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer la arquitectura y el tamaño reales.
- Opciones de despliegue: no documentadas en la model card. Al ser pesos safetensors de una familia Qwen, probablemente sea compatible con pruebas mediante transformers, vLLM o TGI, y con conversión a GGUF para llama.cpp u Ollama, pero esto no está confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han proporcionado resultados de evaluación ni especificaciones que permitan comparar de forma rigurosa con alternativas como Qwen2.5-1.5B, Llama-3.2-1B o Gemma-3-1B. La etiqueta qwen3_5 apunta a una generación posterior, pero sin datos de rendimiento no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Model card prácticamente vacía: sin información de arquitectura, idiomas, contexto ni entrenamiento, el comportamiento real del modelo es desconocido.
- Sin benchmarks ni evaluaciones independientes: no se puede estimar ni la calidad de generación ni la tasa de alucinación.
- Repositorio sin descargas ni valoraciones: no hay retroalimentación de la comunidad que sirva como señal de utilidad.
- Recuento de parámetros sin verificar: los datos de tamaño derivados del nombre (~2B) no están confirmados; el uso en producción debe medir VRAM real.
- Licencia MIT: permisiva y compatible con uso comercial, incluida modificación y redistribución, pero sin garantía de idoneidad y sin documentación de responsabilidad del autor.
- Riesgo de sesgos y alucinaciones desconocido: al no haber documentación de datos de entrenamiento ni filtrado, no se puede evaluar la robustez del modelo en ámbitos sensibles.
- No se recomienda su uso en producción sin una evaluación propia exhaustiva en el dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shashwatai/Hast-v2.1-2B-SFT-GRPO
- No se han encontrado otros enlaces (papers, blogs, repos adicionales ni demos) en la información disponible.
