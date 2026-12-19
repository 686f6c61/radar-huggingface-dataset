# SZLHOLDINGS/salad-ring-serve-mistral1

## Resumen
`salad-ring-serve-mistral1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `unsloth/mistral-7b-instruct-v0.2`, una variante afinada de Mistral 7B Instruct v0.2. El repositorio contiene únicamente los pesos del adaptador (carpeta `final/`), no un modelo completo, por lo que su uso requiere cargar primero el modelo base y aplicar el adaptador con la librería `peft`. El tamaño del repositorio (2,9 GB) y la presencia de 46 ficheros de pesos indican que se distribuyen tanto los pesos del adaptador como posibles artefactos auxiliares del linaje interno.

El modelo se presenta en la propia model card como un artefacto histórico ("historical/superseded frontier artifact") dentro del "estate" de SZL Holdings, con fines de linaje, trazabilidad y verificación operativa. No tiene descargas ni likes públicos y no se documentan idiomas soportados ni datos de entrenamiento específicos del adaptador. Su relevancia es limitada fuera del contexto interno de su autor: sirve como ejemplo de adaptador LoRA verificable en CPU sobre Mistral 7B Instruct, pero no aporta mejoras documentadas frente al modelo base.

La información disponible es escasa y procede casi exclusivamente de la model card y de los metadatos de Hugging Face; cualquier dato no presente en esas fuentes se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Mistral 7B Instruct v0.2 |
| Parametros totales | No disponible para el adaptador; el modelo base Mistral 7B tiene aproximadamente 7,24 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el modelo base Mistral 7B Instruct v0.2 soporta 32 768 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estándar de Mistral) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT adapter, subcarpeta `final/`) |

## Arquitectura y entrenamiento
El artefacto es un adaptador PEFT de tipo LoRA (bajo rango) que se aplica sobre `unsloth/mistral-7b-instruct-v0.2`. El modelo base es un transformer decoder-only de Mistral AI con 7,24 mil millones de parámetros, atención con ventana deslizante y ventana de contexto de 32 768 tokens, afinado para instrucciones. El adaptador añade matrices de bajo rango en las capas de atención y MLP, lo que permite ajustar el comportamiento del base con un coste de almacenamiento muy reducido respecto a un fine-tuning completo.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. La model card menciona únicamente que el adaptador fue verificado operativamente en CPU el 8 de diciembre de 2026 (recibo `2026-12-08T03:08:38Z`, lap108) y que se realizó un escaneo de secretos sobre todos los ficheros de texto y el historial git con cero hallazgos. No se describen innovaciones técnicas propias del adaptador.

## Capacidades
- Generación de texto en inglés y otros idiomas del modelo base (no se documenta la lista concreta).
- Razonamiento y respuesta a instrucciones heredados de Mistral 7B Instruct v0.2.
- Generación de código y matemáticas básicas, en la medida en que lo soporta el modelo base.
- No se documenta soporte explícito de tool calling o function calling en el adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso específico.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- La model card cita una generación de ejemplo ("Per the estate doctrine (szl-") que sugiere un ajuste hacia el vocabulario y doctrina internos del "estate" de SZL Holdings.

## Casos de uso
- Verificación de linaje y reproducibilidad interna: el adaptador se usa para reproducir el recibo de carga y generación en CPU documentado en la model card, lo que permite auditar que el artefacto es operativo.
- Fine-tuning ligero sobre Mistral 7B Instruct en entornos con recursos limitados: al ser un adaptador LoRA, se puede aplicar sobre el base sin duplicar los 7,24 mil millones de parámetros, útil para experimentación rápida.
- Pruebas de integración de PEFT con `transformers`: sirve como caso de prueba para validar pipelines de carga de adaptadores en subcarpetas (`final/`) y con `dtype="bfloat16"`.
- Generación de texto con estilos o terminología específicos de una organización: si el adaptador fue entrenado con datos internos de SZL Holdings, puede emplearse para respuestas alineadas con esa doctrina, aunque no se documenta el alcance real del ajuste.
- Base para experimentos de comparación de adaptadores: al compartir modelo base con otros adaptadores de la misma familia, permite comparar comportamientos bajo el mismo entorno de inferencia.
- Docencia y demostración de PEFT: ejemplo mínimo de adaptador publicado con licencia Apache 2.0 y quickstart ejecutable en CPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador en sí ocupa pocos cientos de MB; el modelo base Mistral 7B en bfloat16 requiere aproximadamente 14-15 GB de VRAM, y en cuantización de 4 bits alrededor de 4-5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en precisión completa o bfloat16; RTX 3090/4090 con cuantización para consumo.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 o GPUs con 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles; la model card solo confirma ejecución en CPU sin métricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-ring-serve-mistral1 (adaptador sobre Mistral 7B) | Adaptador LoRA sobre 7,24 B | No disponible en la ficha (base: 32 768) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Mistral 7B Instruct v0.2 | 7,24 B | 32 768 | Benchmarks públicos de Mistral AI | Apache 2.0 | Hugging Face, ampliamente usado |
| unsloth/mistral-7b-instruct-v0.2 | 7,24 B | 32 768 | Variante optimizada del base | Apache 2.0 | Hugging Face |
| Zephyr 7B beta (DPO sobre Mistral) | 7,24 B | 32 768 | Benchmarks públicos (MT-Bench, AlpacaEval) | MIT | Hugging Face |

El adaptador no aporta métricas propias que permitan compararlo en rendimiento con estas alternativas; su única diferencia documentada es el ajuste interno de SZL Holdings.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Mistral 7B Instruct v0.2.
- Riesgo de alucinación: presente, como en cualquier modelo de 7 B; no hay evaluación específica del adaptador.
- Limitaciones de contexto o idioma: la ficha no declara idiomas soportados; el contexto efectivo depende del modelo base (32 768 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base `unsloth/mistral-7b-instruct-v0.2` mantiene la misma licencia y que el adaptador no incorpora datos con restricciones adicionales.
- El propio autor lo marca como artefacto histórico/superado ("superseded"), por lo que no se recomienda para producción nueva.
- Cero descargas y cero likes: no hay evidencia pública de uso ni validación por terceros.
- La model card contiene referencias a un "estate" y a "doctrina" internos que no son verificables externamente; el ajuste real del adaptador es opaco.
- No se documentan datos de entrenamiento, composición del dataset ni hiperparámetros del LoRA.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-serve-mistral1
- Modelo base: https://huggingface.co/unsloth/mistral-7b-instruct-v0.2
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
