# sirjargon/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

`kanana-1.5-8b-instruct-2505-Persona-LORA` es un adaptador LoRA de ajuste fino publicado por el usuario `sirjargon` sobre el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505` de Kakao Corp. El repositorio contiene exclusivamente los pesos del adaptador (0,1 GB), entrenados con las librerías Unsloth y TRL sobre arquitectura tipo Llama, y no un modelo completo: para su uso es necesario cargar el modelo base y aplicar el LoRA por encima.

El propósito declarado por el nombre del repositorio es la personalización de estilo o "persona" conversacional sobre el modelo instruct de 8.000 millones de parámetros. La licencia declarada es Apache 2.0 y el único idioma anotado en los metadatos es inglés. El repositorio no incluye información sobre el dataset de ajuste, hiperparámetros, número de pasos ni evaluación, por lo que cualquier uso en producción requiere validación propia.

Por su naturaleza de adaptador LoRA de bajo rango sobre un modelo de 8B, su relevancia práctica es la de un ejemplo reproducible de personalización ligera: permite experimentar con el ajuste de tono y comportamiento conversacional con un coste de almacenamiento mínimo (0,1 GB) frente a los aproximadamente 16 GB en fp16 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`) con adaptador LoRA |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA ocupa 0,1 GB en disco (rango y dimensiones no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se distribuyen en safetensors (el modelo base admite cuantizacion a 4/8 bits con herramientas estandar, pero no se documenta en esta ficha) |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 8.000 millones de parámetros de la familia Kanana 1.5 de Kakao Corp, en su variante instruct de mayo de 2025. El repositorio aquí descrito no contiene el modelo completo, sino un adaptador LoRA entrenado sobre él mediante Unsloth (optimización de entrenamiento que, segun la model card, acelera el ajuste aproximadamente 2x) y TRL. No se documenta el rango del LoRA, las capas objetivo, la tasa de aprendizaje, el número de épocas ni la composición del dataset de ajuste.

No hay información sobre si el ajuste incluyó RLHF, DPO u otras técnicas de alineación posteriores al SFT, ni sobre innovaciones técnicas específicas del adaptador. La única innovación reseñable es de infraestructura: el uso de Unsloth para reducir el coste computacional del ajuste fino.

## Capacidades

- Generación de texto en inglés heredada del modelo base instruct.
- Ajuste de estilo o "persona" conversacional, presumiblemente el objetivo del LoRA (no documentado).
- Razonamiento, código y matemáticas: capacidades del modelo base Kanana 1.5 8B instruct, no verificadas para este adaptador.
- Soporte de tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según los metadatos; el modelo base Kanana 1.5 está orientado a coreano e inglés, pero el adaptador solo declara inglés.
- Modo "thinking" o visión/audio: no disponible en la información proporcionada.

## Casos de uso

- Prototipado de personajes conversacionales: cargar el modelo base en fp16 o 4 bits y aplicar el LoRA para obtener un asistente con tono personalizado, útil para experimentar con chatbots de marca o asistentes temáticos sin reentrenar el modelo completo.
- Evaluación de técnicas de personalización ligera: sirve como referencia reproducible de un pipeline Unsloth + TRL sobre un modelo de 8B, útil para investigadores que quieran comparar métodos de ajuste de bajo rango.
- Ajuste de estilo en asistentes de atención al cliente: el LoRA puede aplicar un registro de comunicación concreto (formal, cercano, técnico) sobre el modelo base, siempre que se valide que no degrada las capacidades instruct originales.
- Generación de diálogo en inglés para videojuegos o ficción interactiva: el adaptador permite dar una voz consistente a un personaje sin tocar el modelo base, manteniendo el coste de almacenamiento en 0,1 GB adicionales.
- Base para ajustes incrementales: al ser un LoRA pequeño, puede combinarse o sustituirse rápidamente en pipelines de experimentación con múltiples variantes de persona sobre el mismo modelo base.
- Docencia y demostraciones de fine-tuning: el repositorio es un ejemplo compacto de cómo publicar un adaptador LoRA en Hugging Face con metadatos de Unsloth y TRL, útil en talleres de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. En fp16, aproximadamente 16 GB para los pesos más overhead de contexto; en cuantización 4 bits (GPTQ/AWQ/bnb), del orden de 5-6 GB; el adaptador LoRA añade un overhead mínimo (0,1 GB en disco).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 o GPUs de 12-16 GB para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 con contexto limitado, y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte LoRA), TGI (tag `text-generation-inference` presente en el repo), llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sirjargon/kanana-1.5-8b-instruct-2505-Persona-LORA` | 8B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Adaptador de persona, sin evaluación publicada |
| `kakaocorp/kanana-1.5-8b-instruct-2505` | 8B | No disponible | Apache 2.0 (segun este repo) | Hugging Face, modelo oficial | Modelo base instruct, sin personalización |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community License | Hugging Face, ampliamente soportado | Referencia de la categoría 8B; licencia con restricciones comerciales |
| Mistral 7B Instruct | 7B | 32k | Apache 2.0 | Hugging Face | Alternativa Apache 2.0 de tamaño similar |

La comparativa con modelos de la misma categoría (8B instruct) debe hacerse contra el modelo base Kanana 1.5 8B instruct, ya que el adaptador no introduce mejoras de capacidad demostradas y su valor está en la personalización de estilo. No hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- No se documenta el dataset de ajuste ni el proceso de entrenamiento: riesgo de sobreajuste a un estilo concreto y de degradación de capacidades instruct no evaluadas.
- Riesgo de alucinación heredado del modelo base; el adaptador no lo mitiga.
- Idioma limitado al inglés según metadatos; no se garantiza un buen comportamiento en castellano u otros idiomas.
- Longitud de contexto no disponible en la información proporcionada; debe consultarse la model card del modelo base.
- Licencia Apache 2.0 declarada en el repositorio, pero conviene verificar la licencia del modelo base `kakaocorp/kanana-1.5-8b-instruct-2505` antes de uso comercial, ya que el adaptador no puede otorgar más derechos que los del modelo subyacente.
- Repositorio sin descargas ni likes y con fecha de creación en 2026: no hay evidencia de uso comunitario ni validación externa.
- El adaptador no funciona de forma autónoma: requiere cargar el modelo base y aplicar el LoRA con PEFT o fusionarlo previamente.
- No hay información sobre si el LoRA se entrenó con datos sensibles o con sesgos específicos de persona que puedan filtrarse en las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sirjargon/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- TRL (librería de ajuste): https://github.com/huggingface/trl
