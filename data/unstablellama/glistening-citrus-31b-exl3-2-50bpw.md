# UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw

## Resumen

Glistening-Citrus-31B-exl3-2.50bpw es una cuantización EXL3 de 2,50 bits por peso (bpw) del modelo Glistening-Citrus-31B de Vortex5, publicada por UnstableLlama. La cuantización se ha generado con exllamav3 mediante la herramienta ezexl3, y reduce el repositorio a 12,42 GiB frente a los 58,25 GiB del modelo base en bf16, es decir, una compresión de aproximadamente 4,7 veces.

El modelo base está etiquetado en el Hub con la arquitectura gemma4, lo que sitúa la familia en el linaje Gemma de Google, aunque la model card no aporta detalles sobre el entrenamiento, el contexto o los idiomas. Con 6.667.071.724 parámetros en los pesos publicados (metadatos del Hub) y una denominación comercial de 31B, la ficha se centra en lo verificable: el formato de cuantización, el tamaño real y las opciones de despliegue.

Su relevancia es práctica: permite ejecutar un modelo de la familia Gemma de gran tamaño en GPUs de consumo con VRAM moderada, a costa de una pérdida de precisión que el autor documenta mediante curvas de divergencia KL y perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (según etiqueta del Hub); detalles internos no disponibles |
| Parametros totales | 6.667.071.724 (pesos publicados según metadatos del Hub); el nombre comercial indica 31B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (exllamav3), 2,50 bpw; el autor publica además 3,00, 3,50, 5,00 y 6,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 de exllamav3) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones como decodificación especulativa o atención lineal. La única referencia arquitectónica es la etiqueta `gemma4` del Hub, que sugiere una arquitectura de la familia Gemma, pero sin confirmación de detalles.

Lo que sí está documentado es el proceso de cuantización: se ha aplicado EXL3 de exllamav3 a los pesos bf16 de Vortex5/Glistening-Citrus-31B, generando el repositorio de forma automática con ezexl3. El autor incluye gráficas de divergencia KL media frente a bits por peso, perplejidad frente a bpw y distribuciones de divergencia KL por token, que permiten evaluar la degradación introducida por la cuantización a 2,50 bpw frente a revisiones de mayor precisión.

## Capacidades

- Generación de texto autoregresiva, sujeta a las capacidades heredadas del modelo base (no documentadas en la model card).
- Razonamiento, código y matemáticas: no disponible como capacidad verificada; depende del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el Hub no lista idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución eficiente en memoria gracias a la cuantización EXL3 de 2,50 bpw, que reduce el peso a 12,42 GiB.

## Casos de uso

- Inferencia local en GPU de consumo: el repositorio de 12,42 GiB cabe en tarjetas de 16 GB (por ejemplo, RTX 4080 o RTX 4060 Ti de 16 GB) con margen para el contexto, lo que permite probar un modelo de la familia Gemma de gran tamaño sin infraestructura de servidor.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB (RTX 3090, RTX 4090): la cuantización deja VRAM libre para ventanas de contexto amplias y caché KV, útil en prototipos de asistentes de texto.
- Evaluación comparativa de cuantizaciones: el autor publica revisiones de 2,50 a 6,00 bpw junto con curvas de KL y perplejidad, lo que permite medir el compromiso precisión/memoria antes de elegir una revisión para producción.
- Servicio de generación de texto en entornos con restricciones de memoria: con exllamav3 como motor, se puede exponer una API de completado en hardware modesto para tareas de resumen, clasificación o redacción.
- Investigación sobre cuantización extrema: el modelo sirve como caso de estudio de EXL3 a 2,50 bpw, comparando la distribución de divergencia KL por token con el modelo bf16 de referencia.
- Fine-tuning o adaptación posterior: al estar bajo licencia apache-2.0 y en safetensors, es posible inspeccionar los pesos y experimentar con adaptadores, siempre que el motor de inferencia soporte el formato EXL3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo incluye gráficas de divergencia KL y perplejidad frente a bits por peso, sin valores numéricos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,42 GiB de pesos en 2,50 bpw, más caché KV y overhead del motor; con contexto moderado, el total se sitúa en torno a 14-16 GB.
- GPU recomendadas: RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más; en 12 GB requeriría contexto muy corto o no cabría.
- Opciones de despliegue: exllamav3 (motor nativo del formato EXL3); no es compatible directamente con llama.cpp, Ollama o TGI, que no soportan EXL3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glistening-Citrus-31B-exl3-2.50bpw | 6,67B en pesos publicados (nombre comercial 31B) | no disponible | EXL3 safetensors, 12,42 GiB | apache-2.0 | Hugging Face |
| Glistening-Citrus-31B-exl3-3.00bpw | igual | no disponible | EXL3, 14,12 GiB | apache-2.0 | Hugging Face |
| Glistening-Citrus-31B (bf16) | igual | no disponible | safetensors bf16, 58,25 GiB | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas revisiones más allá de las gráficas de KL y perplejidad del autor.

## Limitaciones y advertencias

- La cuantización a 2,50 bpw es agresiva; el autor documenta la degradación con curvas de KL y perplejidad, pero no cuantifica el impacto en tareas concretas.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base.
- La model card no describe la arquitectura ni el entrenamiento, por lo que no se puede verificar el origen de los datos ni las técnicas de alineación.
- El formato EXL3 solo es compatible con exllamav3; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI sin reconvertir.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Vortex5/Glistening-Citrus-31B, ya que la model card no las detalla.
- El repositorio tiene 54 descargas y 2 likes, lo que indica una validación comunitaria muy limitada.
- La discrepancia entre el nombre comercial (31B) y los parámetros reales de los pesos (6,67B) debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-2.50bpw
- Modelo base: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- Revisión 3,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.00bpw
- Revisión 3,50 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-3.50bpw
- Revisión 5,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-5.00bpw
- Revisión 6,00 bpw: https://huggingface.co/UnstableLlama/Glistening-Citrus-31B-exl3-6.00bpw
- Motor exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta ezexl3: https://github.com/UnstableLlama/ezexl3
