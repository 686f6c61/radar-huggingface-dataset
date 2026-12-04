# orqan137/Kanana-Korean-NLI-3B

## Resumen

Kanana-Korean-NLI-3B es un modelo de clasificación de inferencia de lenguaje natural (NLI) para coreano, publicado por el usuario independiente orqan137 bajo licencia Kanana Open License. No se trata de un modelo de 3B parámetros afinado, sino de una cabeza de clasificación lineal muy pequeña (7.683 parámetros) entrenada sobre las representaciones congeladas del modelo base kakaocorp/kanana-2-v-decide-3b-2611. El modelo base, de 3.665.430.640 parámetros, permanece completamente congelado y debe descargarse por separado.

El modelo resuelve una tarea concreta: dada una premisa y una hipótesis en coreano, clasificar la relación entre ambas en una de tres etiquetas (implicación, neutral o contradicción). Se entrenó con 6.000 ejemplos etiquetados del dataset KLUE NLI y se evaluó sobre 3.000 ejemplos de validación de KLUE y 5.009 pares del test externo KorNLI XNLI, deduplicado.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de adaptación ligera mediante cabezas de clasificación sobre modelos congelados; por otro, el propio autor es explícito sobre las limitaciones del artefacto, que no debe considerarse un detector de alucinaciones validado ni un sistema listo para producción. Es un baseline reproducible de investigación, no un modelo desplegable sin más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (W: [3, 2560], b: [3]) sobre encoder transformer congelado (Kanana decision model) |
| Parametros totales | 3.665.430.640 (base congelada, incluye componentes de visión no usados) + 7.683 (cabeza entrenada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens tras aplicar la plantilla de tarea y el chat template; entrada máxima de 16.000 caracteres |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | Kanana Open License (licencia "other" con nombre específico) |
| Formato de pesos | No disponible (el repositorio almacena solo la cabeza; el base se carga aparte) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 32 capas de texto con tamaño oculto de 2.560 y encoder en BF16, denominado Kanana decision model. La característica utilizada para la clasificación es el último token no de relleno, normalizado en L2, lo que produce un vector de 2.560 valores en float32. Sobre esa representación se aplica una cabeza lineal con softmax que produce tres logits correspondientes a las etiquetas entailment, neutral y contradiction. La cabeza se ejecuta en CPU en float32.

El entrenamiento consistió únicamente en ajustar la cabeza lineal: 7.683 parámetros actualizados, sin fine-tuning del base ni LoRA. Se usaron 6.000 ejemplos de entrenamiento y 900 de desarrollo del dataset KLUE NLI, con entropía cruzada como objetivo, optimizador AdamW (lr 0.003, weight decay 0.01, batch 256, semilla 137). Se completaron 13 épocas y se seleccionó la época 7 según Macro-F1 en desarrollo. El autor reporta que el código de entrenamiento liberado reproduce exactamente los tensores almacenados y el historial de entrenamiento a partir de las mismas características congeladas.

## Capacidades

- Clasificación de pares de frases en coreano en tres clases: implicación (entailment), neutral y contradicción.
- Procesamiento de entradas individuales (`str`) o listas de entradas (`list[str]`), devolviendo etiqueta y puntuaciones softmax por clase.
- Manejo de entradas de hasta 16.000 caracteres, con truncamiento a 1.024 tokens tras el formateo de la tarea.
- Formato de tarea específico: una única cadena con `전제: ...` y `가설: ...` en líneas separadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No procesa imágenes ni audio, aunque el checkpoint base incluya componentes de visión no utilizados.
- No es un detector de alucinaciones validado ni un verificador de verdad factual.

## Casos de uso

- Evaluación de pipelines de recuperación aumentada (RAG) en coreano: el modelo puede clasificar si un fragmento recuperado implica, es neutral o contradice una afirmación, como señal auxiliar en la evaluación de la calidad del retrieval, siempre con validación adicional.
- Análisis de consistencia en respuestas generadas: comparar una respuesta de un LLM con una premisa de referencia para detectar contradicciones superficiales en coreano, usando las puntuaciones como indicador, no como veredicto.
- Etiquetado semiautomático de pares de frases en corpus coreanos: servir como preanotador de NLI para reducir el esfuerzo humano en la construcción de datasets, con revisión posterior.
- Investigación en adaptación ligera: usar el modelo como referencia reproducible para estudiar el rendimiento de cabezas lineales sobre representaciones congeladas de modelos grandes en tareas de clasificación coreana.
- Filtrado de pares contradictorios en bases de conocimiento: detectar pares de afirmaciones que se contradicen entre sí en un corpus coreano, como paso de preprocesamiento.
- Docencia y experimentación: ejemplo didáctico de cómo entrenar una cabeza de clasificación sobre un modelo congelado con un coste computacional mínimo, dado que solo se actualizan 7.683 parámetros.

## Benchmarks y rendimiento

| Split | Ejemplos | Macro-F1 base congelado | Macro-F1 cabeza liberada |
|---|---:|---:|---:|
| Validación KLUE | 3.000 | 0,9223 | 0,9252 |
| Test externo KorNLI XNLI (deduplicado) | 5.009 | 0,7776 | 0,7816 |

La ganancia en KLUE es de 0,00285 puntos de Macro-F1 y su intervalo de confianza pareado incluye el cero. El rendimiento en el test externo (0,7816) es notablemente inferior al de KLUE (0,9252), lo que indica una brecha de generalización entre dominios. El autor no reporta comparación con clasificadores encoder coreanos fuertes, ni estudios de semillas repetidas, ni umbral de abstención calibrado.

## Requisitos de hardware

- VRAM estimada para inferencia: el base tiene 3.665.430.640 parámetros; en BF16 requiere aproximadamente 7,3 GB solo para pesos, más memoria para activaciones y el contexto de 1.024 tokens. En cuantización de 8 bits bajaría a unos 3,7 GB, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: A100, H100 o GPUs con al menos 16 GB de VRAM para el base en BF16 sin cuantizar. Una RTX 4090 (24 GB) es suficiente para inferencia en BF16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 o superiores con 24 GB; en GPUs de 16 GB puede requerir cuantización o carga parcial.
- Opciones de despliegue: el autor indica que debe usarse el loader incluido (`kanana_specialist.load_classifier`), no es un checkpoint compatible directamente con `transformers.pipeline` ni con PEFT. Requiere `trust_remote_code=True` para la implementación del base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 KLUE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-NLI-3B (este) | 3.665.430.640 base + 7.683 cabeza | 1.024 tokens | 0,9252 (val) / 0,7816 (externo) | Kanana Open License | Hugging Face |
| Clasificadores encoder coreanos (p. ej. KLUE-RoBERTa) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos NLI multilingües tipo XNLI | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte que no es un detector de alucinaciones en RAG validado ni un verificador de verdad factual; la clasificación NLI de pares de frases no valida un pipeline de recuperación.
- La ganancia sobre el base congelado en KLUE es marginal (0,00285) y su intervalo pareado incluye cero, por lo que la mejora no es estadísticamente concluyente.
- Brecha de generalización: Macro-F1 de 0,7816 en el test externo frente a 0,9252 en KLUE.
- No hay comparación con clasificadores encoder coreanos fuertes, ni estudio de semillas repetidas, ni umbral de abstención calibrado, ni validación en distribución de producción.
- Las puntuaciones softmax no son probabilidades calibradas del mundo real.
- El modelo solo admite coreano; no hay soporte multilingüe documentado.
- Entradas vacías o de más de 16.000 caracteres lanzan `ValueError`; el truncamiento a 1.024 tokens puede perder información en pares largos.
- El modelo base debe descargarse por separado y su implementación requiere `trust_remote_code=True`, lo que implica revisar el código remoto antes del primer uso.
- Licencia Kanana Open License: es necesario revisar los términos para uso comercial, ya que no es una licencia estándar tipo Apache o MIT.
- Es un modelo de la comunidad, no una release oficial de Kakao; no debe citarse como tal.
- El autor documenta un error observado de inversión de roles (sujeto y objeto intercambiados) que no se detecta como contradicción, lo que evidencia fragilidad en razonamiento relacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Paper KLUE (arXiv:2105.09680): https://arxiv.org/abs/2105.09680
- Registro de entrenamiento (training_summary.json): https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/evaluation/training_summary.json
- Historial de épocas (training_history.json): https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/evaluation/training_history.json
- Código de entrenamiento (fit_head.py): https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/fit_head.py
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/README_KO.md
