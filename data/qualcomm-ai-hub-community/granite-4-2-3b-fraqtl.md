# qualcomm-ai-hub-community/granite-4.2-3b-fraQtl

## Resumen

Granite 4.2 3B fraQtl Q4_0 es una cuantización GGUF del modelo base ibm-granite/granite-4.2-3b de IBM, publicada por el contribuidor fraQtl a través de la organización qualcomm-ai-hub-community. El modelo base es un transformer de 3.659.737.600 parámetros (3,66 mil millones) orientado a generación de texto conversacional y uso de herramientas. Esta versión concreta aplica cuantización Q4_0 con redondeo ponderado por Hessiano (GPTQ) en lugar del redondeo al más cercano, apoyándose en una importance matrix construida con conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat propia de Granite.

La relevancia de esta ficha no reside en una innovación arquitectónica del modelo base, sino en la metodología de cuantización: el autor reporta que, manteniendo exactamente el mismo mapa de tipos y el mismo tamaño en bytes que la cuantización Q4_0 de bartowski (2.169.464.640 bytes frente a 2.169.465.248), su build cambia un 33 % menos de respuestas del modelo original en MMLU-Pro y acierta 146 preguntas más. También reporta no ser inferior en las categorías no-live de BFCL v4 para uso de herramientas.

El resultado es un artefacto de 2,2 GB en formato GGUF, licencia Apache 2.0, pensado para inferencia local con llama.cpp y compatible con el ecosistema habitual de despliegue (Ollama, LM Studio, servidores basados en llama.cpp). No se trata de un modelo nuevo: es una variante de pesos del Granite 4.2 3B, por lo que hereda sus capacidades y limitaciones, con una fidelidad al original medida de forma explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-3b); cuantización GGUF Q4_0 |
| Parámetros totales | 3.659.737.600 (3,66 mil millones) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q4_0 (único archivo publicado); todos los tensores fijados al mapa de tipos Q4_0 de bartowski |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (granite-4.2-3b-fraQtl-Q4_0.gguf, 2.169.464.640 bytes) |
| Tamaño del repositorio | 2,2 GB |
| sha256 del archivo | ce8aedb892e909047d30bb76206dab77cc7de6da7e3571fb64516b1868f7d2b8 |
| Inferencia | Marcada como `inference: false` en la model card (no alojada en Inference API) |
| Modelo base | ibm-granite/granite-4.2-3b (relación: quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer de IBM perteneciente a la familia Granite 4.2, con 3,66 mil millones de parámetros. La información disponible no detalla la composición del dataset de preentrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card del modelo base y no se incluyen en la información proporcionada.

La contribución técnica de esta ficha es el proceso de cuantización. En lugar del redondeo al más cercano, el autor aplica redondeo ponderado por Hessiano (GPTQ, Frantar et al., 2022) con una importance matrix derivada de una mezcla de calibración de conversaciones de chat y de uso de herramientas, renderizadas con la plantilla de chat de Granite. Todos los tensores se fijan al mapa de tipos Q4_0 de bartowski, de modo que el tamaño final en bytes es prácticamente idéntico (diferencia de 608 bytes). El autor mide la fidelidad al modelo original en bf16 mediante divergencia KL de siguiente token sobre 144 ventanas de texto congeladas (tarea = instrucciones + tool calling; general = conocimiento + razonamiento), con bootstrap emparejado e intervalos de confianza al 95 %.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Granite 4.2 3B.
- Uso de herramientas (tool calling / function calling): evaluado en las categorías no-live de BFCL v4 (simple, multiple, parallel, parallel-multiple e irrelevance).
- Razonamiento de conocimiento y matemático, evaluado indirectamente vía MMLU-Pro en modo "thinking off" y respuesta de primera letra.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento ("thinking"): la evaluación se realizó con thinking off; no se detalla el comportamiento con thinking activado.
- Capacidad de visión, audio u otras modalidades: no disponible (el autor indica explícitamente "text model only").

## Casos de uso

- Despliegue local en estaciones de trabajo: con 2,17 GB de pesos Q4_0, el modelo cabe en GPUs de consumo con 4 GB o más de VRAM y permite inferencia offline con llama.cpp, útil para prototipado sin dependencia de la nube.
- Asistentes conversacionales integrados en aplicaciones de escritorio: el formato GGUF y la licencia Apache 2.0 permiten empaquetar el modelo en aplicaciones de escritorio o herramientas internas sin restricciones de redistribución comercial.
- Pipelines de agentes con tool calling: el autor reporta no inferioridad frente a bartowski Q4_0 en BFCL v4 no-live (766 frente a 721 puntos sobre 1.240 prompts), lo que respalda su uso en flujos de llamada a funciones y selección de herramientas.
- Evaluación de cuantizaciones en investigación: la metodología (KL de siguiente token, MMLU-Pro, BFCL v4) y los datos publicados sirven como referencia para comparar estrategias de cuantización alternativas sobre el mismo modelo base.
- Clasificación y respuesta sobre conocimiento general: el rendimiento en MMLU-Pro (3.657 aciertos de 12.020 preguntas con respuesta de primera letra) lo sitúa como opción para tareas de pregunta-respuesta de conocimiento acotado en entornos con recursos limitados.
- Entornos con requisitos de trazabilidad: el repositorio publica el sha256 del archivo y las "receipts" metodológicas, lo que facilita la verificación de integridad en despliegues regulados o auditables.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan este archivo con la cuantización Q4_0 de bartowski del mismo modelo base. No se dispone de benchmarks del modelo base frente a terceros en la información proporcionada.

Fidelidad al original (KL de siguiente token, 144 ventanas congeladas, thinking off):

| Archivo | KL tarea (vs original) | Cambio KL tarea | KL general (vs original) | Cambio KL general | Ventanas con menor KL (tarea / general) |
|---|---|---|---|---|---|
| bartowski Q4_0 | 0,1077 | referencia | 0,0863 | referencia | — |
| fraQtl Q4_0 (este repo) | 0,0502 | −53,4 % [−55,3; −51,1] | 0,0506 | −41,4 % [−44,1; −38,8] | 80/80 · 64/64 |

MMLU-Pro (12.026 preguntas, thinking off, respuesta de primera letra, conjunto completo):

| Archivo | Bytes | Respuestas cambiadas vs original | Respuestas correctas rotas | Aciertos |
|---|---|---|---|---|
| bartowski Q4_0 | 2.169.465.248 | 3.487 | 811 | 3.511 |
| fraQtl Q4_0 (este repo) | 2.169.464.640 | 2.333 | 513 | 3.657 |

Comparación emparejada frente a bartowski Q4_0 (McNemar exacto, bilateral): 937 solo-nuestros frente a 2.091 solo-suyos, p = 6 × 10⁻¹⁰⁰; misma dirección en cada mitad (par 1.176 vs 1.733; impar 1.157 vs 1.754).

BFCL v4, categorías no-live (simple, multiple, parallel, parallel-multiple, irrelevance; 1.240 prompts):

| Archivo | Puntuación total |
|---|---|
| bartowski Q4_0 | 721 |
| fraQtl Q4_0 (este repo) | 766 |

Comparación emparejada frente a bartowski Q4_0 (cota inferior al 95 %, bilateral): +45 [+22,5]; no inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB solo para los pesos Q4_0; con overhead de contexto y caché KV, un presupuesto práctico de 3 a 4 GB de VRAM para ventanas de contexto moderadas.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para despliegues de mayor concurrencia, A100 o H100 no son necesarias por tamaño, pero pueden usarse para servir múltiples instancias.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo actuales con 4 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput: no disponibles en la información proporcionada; el autor indica explícitamente que no se ha medido en dispositivo ("Not measured on device").

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| fraQtl Q4_0 (este repo) | 3,66 mil M | No disponible | GGUF Q4_0 | Apache 2.0 | KL tarea 0,0502; MMLU-Pro 3.657; BFCL v4 766 |
| bartowski Q4_0 (mismo base) | 3,66 mil M | No disponible | GGUF Q4_0 | Apache 2.0 | KL tarea 0,1077; MMLU-Pro 3.511; BFCL v4 721 |
| ibm-granite/granite-4.2-3b (bf16) | 3,66 mil M | No disponible | safetensors | Apache 2.0 | Modelo original de referencia; sin datos de benchmarks en la información disponible |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; deben asumirse los del modelo base Granite 4.2 3B.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el autor advierte que la métrica KL mide cercanía al original, no corrección de respuestas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución; conviene conservar el aviso de licencia y los créditos (IBM por el modelo base, bartowski por el archivo comparador, llama.cpp por el formato).
- Solo texto: el autor indica explícitamente que es un modelo de texto; no hay capacidades multimodales.
- Alcance de la evaluación: los resultados se limitan a MMLU-Pro y BFCL v4 no-live, sobre una única build del archivo y sin medición en dispositivo; no deben extrapolarse a otras tareas.
- Build Q4_K_M no publicado: el autor indica que su versión Q4_K_M cambiaba menos respuestas pero no superó su criterio de tool calling, por lo que no está disponible.
- Integridad: verificar el sha256 del archivo antes de desplegarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/granite-4.2-3b-fraQtl
- Repositorio canónico del contribuidor y receipts completos: https://huggingface.co/fraQtl/granite-4.2-3b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Imagen de referencia del repo canónico: https://huggingface.co/fraQtl/granite-4.2-3b-GGUF/resolve/main/granite-4.2-3b-GGUF.png
