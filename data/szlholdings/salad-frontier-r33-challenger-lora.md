# SZLHOLDINGS/salad-frontier-r33-challenger-lora

## Resumen

Salad frontier r33 challenger LoRA es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo de lenguaje completo, sino de un ajuste fino parametrizado eficiente que modifica el comportamiento del modelo base para una tarea de generación de texto no especificada en la documentación disponible. El artefacto ocupa 31.465.896 bytes (aproximadamente 30 MB) y se distribuye en formato safetensors compatible con la librería peft.

La particularidad de esta publicación es su naturaleza de "challenger fallido": según la model card, el adaptador obtuvo una puntuación global de 0,9271 frente a un umbral bloqueado de 0,9322 en un protocolo de evaluación interno del autor, lo que supone un 99,45 % del umbral exigido. El veredicto fue RED_EVAL_GATE_FAIL y el modelo campeón anterior (r20-shrink25) retuvo su posición. El autor publica el artefacto precisamente por haber fallado, como evidencia de que sus umbrales de evaluación son reales y no se ajustan para dejar pasar candidatos.

Es relevante ahora por su valor metodológico más que por su rendimiento: ejemplifica una práctica de gobernanza de IA basada en recibos de evaluación reproducibles y umbrales congelados. No obstante, la información pública es muy escasa: no se detallan los conjuntos de datos de entrenamiento, la composición de las "pillars" del protocolo de evaluación, ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | no disponible (adaptador de 31.465.896 bytes; modelo base de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, una técnica de ajuste fino de bajo rango que congela los pesos del modelo base e inserta matrices de descomposición de rango reducido en determinadas capas. El modelo base declarado es Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros de la familia Qwen. El adaptador ocupa unos 30 MB, lo que es coherente con un rango LoRA moderado sobre un modelo de ese tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni innovaciones técnicas específicas del adaptador. La model card menciona un protocolo de evaluación propio del autor ("governed-AI estate") con múltiples "pillars" y un umbral global bloqueado de 0,9322, pero no detalla qué métricas componen cada pillar ni cómo se calculan. Tampoco se especifica la configuración de LoRA (rango, alpha, capas objetivo).

## Capacidades

- Generación de texto: el adaptador hereda la capacidad de generación del modelo base Qwen3.5-9B, aunque no se documenta qué comportamiento específico modifica.
- Razonamiento y código: presumiblemente heredados del modelo base, sin confirmación en la documentación del adaptador.
- Tool calling / function calling: no documentado para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

No se puede afirmar ninguna capacidad específica del adaptador más allá de que produce generación de texto sobre Qwen3.5-9B, dado que la model card no describe el comportamiento entrenado.

## Casos de uso

- Evaluación de pipelines de gobernanza de IA: el adaptador sirve como caso de estudio reproducible para equipos que diseñan protocolos de promoción de modelos con umbrales congelados y recibos de evaluación auditables.
- Investigación sobre evaluación de adaptadores LoRA: permite estudiar cómo un adaptador de ~30 MB puede acercarse a un umbral de calidad definido sin superarlo, útil para calibrar criterios de aceptación.
- Reproducción de experimentos de ajuste fino eficiente: al ser un LoRA sobre un modelo de 9B, se puede cargar en memoria junto al modelo base para inspeccionar el efecto del adaptador en la generación.
- Docencia sobre prácticas de publicación de artefactos fallidos: ejemplifica la publicación de resultados negativos con trazabilidad (sha256, manifiesto, recibos).
- Integración en pipelines de CI/CD de modelos: puede usarse como candidato de prueba en un sistema de evaluación automatizada que compare adaptadores contra un campeón retenido.
- Auditoría de integridad de artefactos: el sha256 publicado y la replicación byte-exacta en GitHub permiten verificar la cadena de custodia del adaptador en entornos de cumplimiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuacion global (protocolo interno del autor) | 0,9271 |
| Umbral bloqueado (gate) | 0,9322 |
| Porcentaje del umbral alcanzado | 99,45 % |
| Veredicto | RED_EVAL_GATE_FAIL (campeon retenido: r20-shrink25) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica es la puntuación interna del protocolo del autor, cuya composición no se detalla.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa ~30 MB, pero requiere cargar el modelo base Qwen3.5-9B. En FP16, el modelo base necesita aproximadamente 18 GB de VRAM; en cuantización de 8 bits, ~9-10 GB; en 4 bits, ~5-6 GB (estimaciones según el tamaño del modelo base, no confirmadas en la documentación).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con margen ajustado o cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 o cuantizado; en GPUs de 12-16 GB probablemente solo con cuantización 4 bits.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA con soporte variable; llama.cpp/Ollama requerirían fusión previa del adaptador con el modelo base y conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Salad frontier r33 challenger LoRA | Adaptador sobre 9B | no disponible | 0,9271 (protocolo interno) | no disponible | Hugging Face + GitHub |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | Hugging Face |
| r20-shrink25 (campeon retenido) | no disponible | no disponible | supera el umbral 0,9322 | no disponible | referenciado en recibos del autor |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (adaptadores LoRA de propósito general) más allá del propio ecosistema del autor.

## Limitaciones y advertencias

- El adaptador no superó el umbral de evaluación del autor (0,9271 frente a 0,9322), por lo que su calidad está por debajo del campeón retenido según el protocolo interno.
- No se documenta la licencia, lo que impide determinar si el uso comercial está permitido; hay que contactar con el autor antes de usarlo en producción.
- No se especifican los idiomas soportados ni el comportamiento entrenado del adaptador.
- No se detalla la composición del dataset de entrenamiento ni la configuración LoRA, lo que dificulta evaluar sesgos y riesgos de alucinación.
- La puntuación de 0,9271 proviene de un protocolo interno no auditado externamente; no es comparable con benchmarks estándar.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad.
- La fecha de creación (2026-12-08) y la terminología de la model card ("governed-AI estate", "closest-ever challenger") sugieren un contexto experimental o de marketing interno; conviene tratar las afirmaciones con cautela.
- Al ser un adaptador, cualquier fallo del modelo base (alucinaciones, sesgos) se hereda y puede amplificarse.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-frontier-r33-challenger-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Recibos de evaluación del autor: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
- Repositorio de evidencia en GitHub: https://github.com/szl-holdings/szl-evidence-mandate
