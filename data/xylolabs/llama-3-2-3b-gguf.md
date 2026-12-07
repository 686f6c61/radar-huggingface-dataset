# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Llama-3.2-3B-GGUF es una colección de cuantizaciones en formato GGUF del modelo base meta-llama/Llama-3.2-3B, publicada por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una redistribución optimizada del modelo oficial de Meta, con calibración mediante imatrix para minimizar la pérdida de calidad en las cuantizaciones más agresivas. El repositorio cubre la escalera completa desde Q2_K (1,36 GB) hasta Q8_0 (3,42 GB).

El modelo base es un transformer decoder-only de 3.212.749.888 parámetros (aproximadamente 3,2 mil millones), perteneciente a la familia Llama 3.2 de Meta. Está orientado a generación de texto y dispone de una ventana de contexto de 128.000 tokens en su configuración original, aunque la model card de esta cuantización documenta despliegues a 32K de contexto en las configuraciones de hardware listadas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B parámetros en hardware de consumo con un equilibrio calidad/tamaño bien caracterizado: el autor publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que facilita elegir la cuantización adecuada según las restricciones de VRAM y la tolerancia a la degradación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 32K documentados en los despliegues de la model card |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible (la model card no detalla idiomas; el modelo base Llama 3.2 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3.2, con 3,2 mil millones de parámetros y atención causal estándar. Esta publicación no entrena el modelo: parte del checkpoint meta-llama/Llama-3.2-3B (referencia `13afe512`) y genera cuantizaciones GGUF calibradas con imatrix para llama.cpp. La calibración imatrix ajusta los factores de cuantización por tensor usando estadísticas de activación, lo que reduce la degradación en cuantizaciones de baja precisión.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original (número de tokens, composición), ni sobre las etapas de alineación (RLHF/DPO) del modelo base. La innovación técnica destacable de esta publicación es la evaluación explícita de fidelidad: el autor mide divergencia KL media y acuerdo top-1 frente a una referencia BF16 en WikiText-2 y en prosa reservada, lo que permite cuantificar la pérdida real de cada nivel de cuantización.

## Capacidades

- Generación de texto autoregresiva en el modelo base Llama 3.2 3B.
- Razonamiento básico y respuesta a instrucciones (el modelo base es un modelo instruct/chat de la familia Llama 3.2).
- Generación de código y tareas de matemáticas simples, limitadas por el tamaño de 3B parámetros.
- Capacidades multilingües heredadas del modelo base (ocho idiomas oficiales según Meta).
- No se documenta en esta publicación soporte explícito de tool calling, function calling ni modo agente; dichas capacidades dependen del modelo base y del prompt, no de la cuantización.
- No hay soporte de visión ni audio: Llama 3.2 3B es un modelo solo de texto (las variantes multimodales de la familia son 11B y 90B).
- No se documenta modo thinking ni etiquetas think en esta publicación.

## Casos de uso

- Inferencia local en portátil o estación de trabajo: con Q4_K_M (2,02 GB) el modelo cabe en GPUs de 8 GB o incluso en CPU con llama.cpp, permitiendo asistentes de texto sin conexión.
- Prototipado rápido de aplicaciones de chat: la cuantización Q8_0 (3,42 GB) ofrece un 98,68 % de acuerdo top-1 con la referencia BF16, suficiente para validar prompts y flujos antes de pasar a producción con el modelo completo.
- Procesamiento por lotes en CPU: la escalera Q2_K–Q3_K_M permite ejecutar resúmenes o clasificación de texto en servidores sin GPU, aceptando la degradación documentada (Q3_K_M mantiene un 87,19 % de acuerdo top-1).
- Despliegue en dispositivos con VRAM limitada: Q4_K_S (1,93 GB) y IQ4_XS (1,83 GB) son opciones para GPUs de 6-8 GB manteniendo más del 90 % de acuerdo top-1.
- Evaluación comparativa de cuantizaciones: las métricas KL publicadas permiten usar este repositorio como referencia para medir el impacto de la cuantización en pipelines propios.
- Generación de texto asistida en herramientas de escritorio: integración vía llama.cpp u Ollama para autocompletado, reescritura o extracción de información en aplicaciones locales.
- Filtrado y etiquetado de datos a gran escala: el throughput en CPU con cuantizaciones Q2_K/Q3_K_M permite procesar volúmenes moderados de texto con coste de hardware mínimo.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,345659 | 73,42 % | 0,450136 | 67,64 % |
| Q3_K_M | 1,69 GB | 0,070606 | 87,19 % | 0,077884 | 85,46 % |
| IQ4_XS | 1,83 GB | 0,031852 | 91,07 % | 0,035228 | 90,12 % |
| Q4_K_S | 1,93 GB | 0,027127 | 92,01 % | 0,030037 | 90,61 % |
| Q4_K_M | 2,02 GB | 0,024528 | 92,65 % | 0,025705 | 91,30 % |
| Q5_K_M | 2,32 GB | 0,009271 | 95,47 % | 0,009340 | 94,67 % |
| Q6_K | 2,64 GB | 0,004323 | 96,89 % | 0,004459 | 96,25 % |
| Q8_0 | 3,42 GB | 0,000677 | 98,68 % | 0,000849 | 98,21 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,5 GB (Q2_K) hasta ~3,5 GB (Q8_0), más el espacio de caché KV para el contexto configurado.
- GPU recomendadas según la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí, desde GPUs de 4-6 GB con Q2_K/Q3_K_M hasta 8 GB con Q4_K_M/Q5_K_M; la model card confirma ejecución en RTX 4090/3090 con Q8_0 a 32K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs Llama-3.2-3B-GGUF | 3,21 B | 128K (base) / 32K documentado | GGUF | llama3.2 | Cuantizaciones imatrix con métricas KL publicadas |
| meta-llama/Llama-3.2-3B | 3,21 B | 128K | safetensors | llama3.2 | Modelo base original de Meta |
| Otras cuantizaciones GGUF de Llama-3.2-3B | 3,21 B | 128K | GGUF | llama3.2 | No se dispone de datos comparativos de terceros en la información proporcionada |
| Modelos de ~3B alternativos (p. ej. Qwen2.5-3B, Phi-3.5-mini) | ~3-4 B | variable | safetensors/GGUF | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativas de rendimiento en tareas frente a modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en esta publicación; el modelo base Llama 3.2 hereda los sesgos de sus datos de entrenamiento, no caracterizados aquí.
- Riesgo de alucinación: presente como en cualquier modelo de 3B parámetros; la cuantización agresiva (Q2_K, Q3_K_M) puede incrementar errores, con acuerdos top-1 de solo 73,42 % y 87,19 % respectivamente.
- Limitaciones de contexto: aunque el modelo base soporta 128K tokens, la model card documenta despliegues a 32K; contextos mayores requieren más memoria para la caché KV y no están validados en esta publicación.
- Limitaciones de idioma: la model card no especifica idiomas; el rendimiento multilingüe depende del modelo base y no está medido para esta cuantización.
- Licencia: llama3.2, con las restricciones de la Llama 3.2 Community License (incluye cláusulas de uso aceptable y requisitos de atribución); revisar los términos antes de uso comercial.
- Caveat de producción: las cuantizaciones Q2_K y Q3_K_M muestran degradación significativa; para producción se recomienda Q4_K_M o superior.
- El repositorio ocupa 17,2 GB en total por incluir todos los niveles de cuantización; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
