# Star1xr/gpt-3.5-turbo-0301-GGUF

## Resumen

`Star1xr/gpt-3.5-turbo-0301-GGUF` es una réplica destilada y cuantizada en GGUF que imita el tono conversacional, el formato de respuesta y el comportamiento de la versión de marzo de 2023 de ChatGPT (`gpt-3.5-turbo-0301`). Lo publica el usuario Star1xr en Hugging Face como un ajuste fino ligero pensado para ejecutarse en equipos de consumo y dispositivos móviles.

El modelo tiene 3.212.749.888 parámetros (~3,2 mil millones) en pesos completos según los metadatos del Hub y se distribuye en un único archivo `Q4_K_M` de unos 2,0 GB. El autor lo entrenó sobre más de 10.500 conversaciones reales de 2023 en inglés y turco procedentes de `LMSYS-Chat-1M`, `ShareGPT` y datasets de instrucciones turcos de 2023.

Su relevancia es de nicho: no compite con modelos actuales de frontera, sino que ofrece una reproducción barata y portable de la "personalidad" de los chatbots de 2023, útil para experimentos de evaluación de estilo, investigación sobre comportamiento de asistentes históricos o demos educativas. La licencia no está declarada en el Hub, lo que limita su uso en producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de tipo Llama (formato GGUF con tag `llama`); detalles internos no disponibles |
| Parámetros totales | 3.212.749.888 (~3,2 mil millones) |
| Parámetros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 2048 tokens (valor recomendado en la model card) |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo `gpt-3.5-turbo-0301.Q4_K_M.gguf`, ~2,0 GB) |

## Arquitectura y entrenamiento

El archivo GGUF está etiquetado como `llama`, lo que indica que el modelo base emplea una arquitectura de tipo Llama (transformer decoder-only con RoPE y activación SwiGLU, presumiblemente), aunque la model card no detalla la arquitectura exacta ni la longitud de contexto nativa. El tamaño de pesos completos (3.212.749.888) coincide con la familia de modelos de ~3,2B parámetros, y la versión cuantizada a Q4_K_M ocupa aproximadamente 2,0 GB, coherente con 4 bits por peso.

El entrenamiento consistió en un ajuste fino sobre más de 10.500 conversaciones reales de la era 2023 de `gpt-3.5-turbo`, en inglés y turco, con datos de `LMSYS-Chat-1M`, `ShareGPT` y conjuntos de instrucciones turcos de 2023. No se indica el número total de tokens de entrenamiento, ni si se aplicó RLHF, DPO u otra técnica de alineación. El objetivo declarado es reproducir el tono y el formato de respuesta característicos de la versión de marzo de 2023 (por ejemplo, el patrón "As an AI language model...") y el corte de conocimiento de septiembre de 2021, que según el autor queda "horneado" en los pesos.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML.
- Reproducción del estilo y la personalidad de ChatGPT de marzo de 2023 (frases, formato con viñetas y caveats habituales).
- Soporte bilingüe inglés-turco en el ajuste fino.
- Funciona con la etiqueta de personalidad ya incorporada, sin necesidad de system prompt, aunque admite un system prompt opcional para consistencia en chats largos.
- Compatible con endpoints del Hub (`endpoints_compatible` según sus tags).
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento con etiquetas think.
- No se documenta capacidad de agentes ni de razonamiento multi-paso.

## Casos de uso

- Demos educativas de historia de la IA: ejecutar localmente un chatbot que reproduce cómo respondía un asistente de 2023, útil en charlas, talleres y clases sobre la evolución de los LLM.
- Investigación sobre estilo conversacional: comparar sistemáticamente las respuestas de esta réplica con las de modelos actuales para estudiar cambios en tono, prudencia y formato.
- Evaluación de benchmarks de "persona" o "fidelidad de estilo": usar el modelo como referencia barata para probar métricas de similitud conversacional sin depender de API de OpenAI.
- Pruebas en dispositivos móviles y entornos con recursos limitados: la cuantización Q4_K_M (~2,0 GB) permite ejecutarlo en apps como PocketPal AI o en Termux para experimentar con inferencia local.
- Prototipado de interfaces en inglés y turco: validar pipelines de chat, plantillas ChatML y flujos de conversación en ambos idiomas con un modelo ligero.
- Aplicaciones de bajo presupuesto con necesidad de "cautela" en las respuestas: el comportamiento conservador heredado de 2023 puede ser útil en escenarios donde se prioriza un tono prudente y advertencias explícitas (por ejemplo, contenido sensible en educación).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,0-2,5 GB incluyendo overhead de contexto de 2048 tokens.
- GPU recomendadas: GPUs de consumo con 4 GB o más de VRAM (por ejemplo, RTX 3050 4 GB, RTX 3060, RTX 4060); en entornos de datacenter, cualquier A100 o H100 está sobredimensionada.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1660 6 GB, RTX 3050 4-6 GB, RTX 3060 12 GB, RTX 4060 8 GB, entre otras).
- Ejecución en CPU y móvil: viable gracias al tamaño (~2,0 GB), usando llama.cpp, LM Studio, Ollama, PocketPal AI o Termux.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, PocketPal AI, Termux; también es compatible con endpoints del Hub según los tags.
- Latencia y throughput estimados: no disponibles en la documentación del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Star1xr/gpt-3.5-turbo-0301-GGUF | ~3,2B | 2048 | No disponible | Hugging Face | Réplica de estilo ChatGPT 2023 en GGUF Q4_K_M (~2,0 GB) |
| Llama 3.2 3B Instruct | ~3,2B | 128K | Llama 3.2 Community License | Hugging Face / Meta | Modelo generalista actual con contexto largo y tool calling |
| Qwen2.5 3B Instruct | ~3,1B | 32K | Apache 2.0 | Hugging Face / Alibaba | Modelo generalista actual, bilingüe (inglés/zh/más) |
| Phi-3 Mini 3.8B Instruct | ~3,8B | 128K | MIT | Hugging Face / Microsoft | Modelo pequeño con buen razonamiento y contexto largo |

Los benchmarks de la réplica no están disponibles; en base a la arquitectura, su rendimiento general probablemente quede por debajo de los modelos generalistas actuales, aunque cumple un objetivo distinto (imitación de estilo de 2023).

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir permiso de uso comercial; contactar con el autor o evitar producción hasta tener claridad legal.
- Riesgo de alucinación: limitado a un corte de conocimiento de septiembre de 2021 (por diseño) y ajustado sobre conversaciones sintéticas o reales reutilizadas, por lo que puede reproducir patrones erróneos de los datasets.
- Sesgos heredados: reutiliza datos de `ShareGPT` y `LMSYS-Chat-1M` sin documentación de filtrado ético o de sesgos, y no se indica tratamiento de datos sensibles.
- Cobertura de idiomas real: solo inglés y turco; el rendimiento en castellano no está documentado.
- Longitud de contexto recomendada de 2048 tokens: insuficiente para muchos casos actuales; la plantilla ChatML debe respetarse para no degradar el formato de respuesta.
- El modelo afirma su propia naturaleza según la personalidad aprendida ("As an AI language model...") y puede confundir a usuarios sobre su origen (no es un modelo de OpenAI).
- Nombre e identidad pueden implicar confusión con `gpt-3.5-turbo-0301` de OpenAI; debe quedar claro que es una réplica no oficial.
- Sin benchmarks publicados ni resultados de evaluación; su calidad real no está verificada por terceros.
- Solo se distribuye en una cuantización (Q4_K_M); no hay versiones FP16 ni otros formatos para comparación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Star1xr/gpt-3.5-turbo-0301-GGUF
- Archivo de pesos cuantizado: `gpt-3.5-turbo-0301.Q4_K_M.gguf` (en el mismo repositorio)
- Datasets citados por el autor: LMSYS-Chat-1M y ShareGPT (referencias mencionadas en la model card, sin URL explícita)
- Herramientas de inferencia compatibles: llama.cpp, LM Studio, Ollama, PocketPal AI y Termux (referenciados en la model card)
