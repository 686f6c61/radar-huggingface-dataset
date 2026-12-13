# yudisakbar/qwen2.5-1.5b-slang-baku-lora

## Resumen

El modelo `yudisakbar/qwen2.5-1.5b-slang-baku-lora` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, que a su vez deriva del Qwen2.5-1.5B-Instruct de Alibaba. Lo desarrolla el usuario yudisakbar y se publica con licencia Apache 2.0. Por el nombre del repositorio ("slang-baku") se infiere que el ajuste busca adaptar el modelo al habla coloquial de Bakú (Azerbaiyán), aunque la model card no documenta el conjunto de datos de entrenamiento ni el objetivo exacto del fine-tuning.

Se trata de un modelo de 1.500 millones de parámetros con arquitectura transformer decoder-only de la familia Qwen2.5, entrenado mediante LoRA con la librería Unsloth sobre una versión del modelo base cuantizada a 4 bits. El repositorio ocupa 0,3 GB y los pesos se distribuyen en formato safetensors, compatibles con transformers y text-generation-inference.

Su relevancia es limitada y experimental: no registra descargas ni interacciones, la model card es prácticamente un esqueleto autogenerado por Unsloth y no se aportan métricas de evaluación, detalles del dataset ni instrucciones de uso. Es útil como ejemplo de flujo de fine-tuning ligero con LoRA/Unsloth sobre un modelo pequeño, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | base cuantizado a 4 bits (bnb-4bit); el adaptador LoRA se publica en safetensors |
| Idiomas soportados | en (segun la model card); el nombre sugiere adaptacion a slang de Baku, no documentada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso de 1.500 millones de parámetros con atención causal estándar y tokenizador BPE multilingüe. Sobre esa base, el autor aplica un ajuste fino con LoRA empleando Unsloth y TRL, partiendo de la variante `Qwen2.5-1.5B-Instruct-bnb-4bit` (cuantización de 4 bits con bitsandbytes). El entrenamiento se realizó, según la model card, "2x faster with Unsloth", pero no se especifica el número de tokens, la composición del dataset, la configuración de LoRA (rango, alpha, capas objetivo) ni si hubo etapas de RLHF o DPO.

No se documenta ninguna innovación técnica adicional: no hay decodificación especulativa, atención lineal ni mecanismos híbridos. El interés técnico se limita al uso de LoRA sobre un modelo cuantizado a 4 bits, una combinación habitual para fine-tuning con recursos limitados (QLoRA), aunque la model card no confirma explícitamente que se usara QLoRA frente a LoRA puro sobre pesos de 4 bits.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1,5B parámetros.
- Generación de código y matemáticas elementales, con la calidad propia del modelo base.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base lo soporta, pero el fine-tuning puede haberlo degradado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: la model card declara solo inglés; el modelo base es multilingüe, pero el ajuste podría haber reducido esa cobertura.
- Capacidad especial: posible adaptación a jerga coloquial de Bakú (inferida del nombre del repositorio, no verificada).

## Casos de uso

- Experimentación con fine-tuning ligero: sirve como referencia de cómo aplicar LoRA con Unsloth sobre Qwen2.5-1.5B en 4 bits para prototipar adaptaciones de dominio con una sola GPU consumer.
- Investigación sobre jerga y dialectos: si el ajuste realmente cubre el habla coloquial de Bakú, podría usarse para estudiar cómo un modelo pequeño asimila variantes lingüísticas no estándar, siempre que se valide con hablantes nativos.
- Chatbot de bajo coste en inglés: con 1,5B parámetros puede desplegarse en CPU o GPU modesta para asistentes conversacionales simples donde la latencia y el coste importan más que la precisión.
- Generación de texto asistida en entornos con recursos limitados: tareas de resumen, reescritura o clasificación de texto breve en inglés con un modelo que cabe en menos de 2 GB en 4 bits.
- Base para nuevos fine-tunings: al ser un adaptador pequeño sobre un modelo Apache 2.0, puede servir como punto de partida para ajustes posteriores en dominios concretos.
- Evaluación comparativa de pipelines QLoRA: útil en trabajos que comparen configuraciones de cuantización y LoRA sobre modelos de 1,5B, dado que el repositorio es pequeño y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en cuantización de 4 bits; unos 3 GB en FP16 (1,5B parámetros × 2 bytes) más overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sobradamente. También puede ejecutarse en CPU con llama.cpp u Ollama, aunque el adaptador publicado es safetensors y requeriría conversión a GGUF.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta presente en el repositorio), vLLM (previa conversión del adaptador), llama.cpp/Ollama (previa conversión a GGUF), Unsloth para inferencia rápida.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5B, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yudisakbar/qwen2.5-1.5b-slang-baku-lora | 1,5B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

El modelo aquí descrito no aporta métricas propias que permitan comparar rendimiento; su única diferencia frente a Qwen2.5-1.5B-Instruct es el ajuste LoRA, sin evaluación publicada. Frente a SmolLM2-1.7B y Llama-3.2-1B, la comparación sería favorable al modelo base original en benchmarks públicos, pero no hay datos para el fine-tuning.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe el dataset, la configuración de entrenamiento ni los objetivos, lo que impide evaluar su calidad.
- Riesgo alto de alucinación y de degradación de capacidades heredadas (tool calling, multilingüismo) tras el fine-tuning, sin evidencia de lo contrario.
- Idiomas declarados: solo inglés; el supuesto soporte de jerga de Bakú no está verificado ni documentado.
- Sesgos: desconocidos; al no publicarse el dataset, no puede evaluarse la presencia de sesgos lingüísticos, culturales o de otro tipo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; úsese bajo responsabilidad del integrador.
- Sin descargas ni validación comunitaria: no hay señales de que el modelo haya sido probado por terceros.
- El modelo base está cuantizado a 4 bits, lo que puede introducir pérdida de precisión acumulada respecto al Qwen2.5-1.5B-Instruct original en FP16.
- No apto para producción sin una evaluación propia exhaustiva en el dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yudisakbar/qwen2.5-1.5b-slang-baku-lora
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (librería de fine-tuning): https://github.com/unslothai/unsloth
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
