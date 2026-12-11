# North-ML1/aurora-proelia-preview

## Resumen

Aurora Proelia es un modelo de lenguaje causal compacto desarrollado por North ML, publicado como vista previa pública bajo el identificador `North-ML1/aurora-proelia-preview`. Con 221.278.208 parámetros totales según los pesos en safetensors (la model card indica 206.942.208), está disenado para generación de texto ligera en local, con una ventana de contexto de 2.048 tokens y un tokenizador de 16.000 entradas. Su arquitectura se denomina "Aurora causal language model" y requiere un runtime propio, también llamado Aurora.

El modelo parte de un checkpoint previo, Ember Proelia preview, sobre el que se aplicó un ajuste supervisado (SFT) enmascarado a las respuestas para alinear su identidad como "Aurora Proelia", con una mezcla conservadora respecto al modelo padre para limitar la deriva de comportamiento. El propio autor lo describe explícitamente como un experimento fallido, orientado a asistentes locales rápidos que no requieran capacidades avanzadas.

Su relevancia es limitada y fundamentalmente experimental: sirve para probar flujos de inferencia en dispositivos Apple Silicon, CUDA o CPU con bajo consumo de memoria, y como caso de estudio de alineamiento de identidad en modelos pequeños. No debe confundirse con un modelo de propósito general: sus resultados publicados en MMLU (23,5 %) y GSM8K (0,0 %) sitúan su rendimiento en tareas de razonamiento cerca del azar en pruebas de opción múltiple y nulo en aritmética multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aurora causal language model (transformer causal, detalles internos no disponibles) |
| Parametros totales | 221.278.208 (safetensors); la model card declara 206.942.208 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se mencionan pesos safetensors sin cuantizar) |
| Idiomas soportados | inglés (en) |
| Licencia | other (sin licencia open source; redistribucion y derivados reservados al propietario) |
| Formato de pesos | safetensors |
| Tokenizador | 16.000 tokens |
| Runtime | Runtime nativo Aurora |
| Tamano del repositorio | 1,3 GB |
| Fecha de creacion | 2026-08-15 |
| Ultima actualizacion | 2026-10-17 |

## Arquitectura y entrenamiento

La información disponible describe la arquitectura únicamente como "Aurora causal language model", un transformer causal con tokenizador de 16.000 tokens y contexto de 2.048 tokens. No se detallan el número de capas, la dimensión oculta, el mecanismo de atención ni innovaciones como atención lineal o decodificación especulativa; estos datos figuran como no disponibles.

El entrenamiento consistió en un ajuste supervisado (SFT) con máscara sobre las respuestas, aplicado sobre los pesos del checkpoint Ember Proelia preview, con el objetivo declarado de modificar la identidad del modelo y no de mejorar capacidades generales. Se empleó una mezcla conservadora con el modelo padre sin tocar para reducir la deriva de comportamiento. No se documentan volúmenes de tokens, composición del dataset, ni fases de RLHF o DPO. El autor indica que los candidatos locales de reparación mediante SFT regresaron el comportamiento y fueron descartados tras evaluación, por lo que no se publica un checkpoint posterior corregido.

## Capacidades

- Generación de texto corto en inglés con baja latencia y bajo consumo de memoria.
- Respuestas a prompts breves de identidad e introducción (el modelo se identifica como Aurora Proelia).
- Explicaciones factuales breves y familiares, siempre que el conocimiento esté dentro de su distribución de entrenamiento.
- Completado local en Apple Silicon, CUDA y CPU mediante el runtime nativo Aurora.
- No dispone de tool calling ni function calling propio; la aplicación circundante debe aportar búsqueda, recuperación y validación.
- No soporta navegación web ni agentes multi-paso de forma autónoma.
- Capacidades multilingües limitadas al inglés.
- No se documentan modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Asistente local en dispositivo: integrar el modelo en una aplicación de escritorio o móvil para respuestas cortas de identidad y saludos, aprovechando sus 221 M de parámetros y su contexto de 2.048 tokens para mantener la huella de memoria mínima en Apple Silicon o CPU.
- Completado de texto en editores: usar el modelo como motor de autocompletado de frases cortas en inglés, con decodificación greedy para maximizar la previsibilidad y latencia baja.
- Componente de un sistema RAG: colocar el modelo como generador final de respuestas a partir de fragmentos recuperados por la aplicación, dado que no navega ni llama herramientas por sí mismo y el pipeline externo debe aportar la búsqueda y la validación.
- Pruebas de alineamiento de identidad: emplear el checkpoint como caso de estudio de SFT enmascarado sobre un modelo padre, comparando la deriva de comportamiento con la mezcla conservadora aplicada.
- Experimentos de inferencia en hardware modesto: validar el runtime Aurora y flujos de despliegue en CUDA, CPU y Apple Silicon con un modelo de 1,3 GB de pesos.
- Filtrado o clasificación ligera de texto: usar el modelo para tareas de generación muy acotadas donde el contexto de 2.048 tokens sea suficiente y no se requiera precisión aritmética ni razonamiento profundo.
- Base para fine-tuning controlado: el autor sugiere ajustarlo si no se produce regresión, lo que permite adaptarlo a dominios concretos partiendo de un coste computacional reducido.

## Benchmarks y rendimiento

| Benchmark | Conjunto de datos | Muestra | Métrica | Resultado |
|---|---|---:|---|---:|
| MMLU | `cais/mmlu` `all/test` | 285 preguntas (5 por asignatura, 57 asignaturas) | Precisión next-token a cuatro opciones | 67/285 · 23,5 % |
| GSM8K | `openai/gsm8k` `main/test` | 20 preguntas | Coincidencia exacta del número final | 0/20 · 0,0 % |

Ambas ejecuciones se realizaron con decodificación determinista y semilla `20260815` sobre el checkpoint público con el runtime nativo Aurora en Apple Silicon. El autor advierte que son muestras transparentes y no evaluaciones oficiales de leaderboard. El resultado en MMLU está cerca del azar en preguntas de cuatro opciones.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (221 M × 4 bytes), más overhead de activaciones y KV cache para 2.048 tokens.
- En fp16/bf16: alrededor de 0,45 GB para pesos, holgadamente dentro de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo. Funciona en CPU y Apple Silicon.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: runtime nativo Aurora (documentado en la model card mediante `infer.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor enfatiza baja latencia y bajo uso de memoria como motivación principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Aurora Proelia preview | 221 M | 2.048 | other (restrictiva) | Pesos públicos en HF | MMLU 23,5 %, GSM8K 0,0 % en muestras |
| SmolLM2-135M (Hugging Face) | 135 M | 8.192 | Apache 2.0 | Pesos abiertos | Modelo pequeño de referencia con contexto mayor |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Pesos abiertos | Mayor capacidad y contexto, coste algo superior |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Pesos abiertos | Más parámetros y ecosistema de despliegue amplio |

La comparación con alternativas de la misma categoría se basa en datos públicos de esos modelos; no se dispone de evaluaciones homogéneas frente a Aurora Proelia en la información proporcionada.

## Limitaciones y advertencias

- El autor califica el modelo como experimento fallido y no fiable para razonamiento profundo, aritmética multi-paso, escritura creativa abierta ni preguntas técnicas especializadas sin contexto.
- Riesgo elevado de alucinación en hechos actuales o cambiantes; no navega ni llama herramientas por sí mismo.
- Rendimiento en MMLU cercano al azar (23,5 %) y GSM8K nulo (0,0 %) en las muestras publicadas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta inglés; no se documentan otros idiomas.
- Licencia restrictiva: la visibilidad pública no concede permiso para redistribuir los pesos ni publicar derivados; no se otorga licencia open source y los derechos quedan reservados al propietario. El uso comercial no está autorizado explícitamente.
- Requiere el runtime nativo Aurora; no se documenta compatibilidad con ecosistemas estándar como llama.cpp o vLLM, lo que limita su integración en producción.
- No se publica checkpoint de reparación; los candidatos de SFT posteriores regresaron el comportamiento.
- Sesgos conocidos: no documentados en la información disponible, aunque al entrenarse solo en inglés cabe esperar sesgos del corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/aurora-proelia-preview
- Organización North ML: https://huggingface.co/North-ML1
- Modelo padre Ember Proelia preview: https://huggingface.co/north-previews/Ember-Proelia-Prevew
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
