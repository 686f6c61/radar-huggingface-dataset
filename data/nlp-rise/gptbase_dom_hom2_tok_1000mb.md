# NLP-RISE/gptbase_dom_hom2_tok_1000mb

## Resumen

`gptbase_dom_hom2_tok_1000mb` es un modelo de lenguaje publicado por NLP-RISE en Hugging Face, construido sobre la arquitectura GPT-2 y entrenado sobre un corpus de aproximadamente 1000 MB (1 GB) de texto. Por los identificadores del repositorio ("dom", "hom", "tok") y los idiomas declarados (francés, español, portugués, italiano y gallego), se trata presumiblemente de un experimento de modelado de lenguaje orientado a lenguas románicas, probablemente con objetivos de dominio o normalización ortográfica, aunque la model card no está disponible en la información proporcionada.

El modelo cuenta con 124.770.816 parámetros, cifra que coincide con la configuración GPT-2 base (124M), y se distribuye en formato safetensors con un tamaño de repositorio de 1,5 GB. Es un modelo pequeño, entrenable y desplegable en hardware de consumo, lo que lo sitúa en la categoría de modelos de investigación más que de producción.

Su relevancia actual es limitada y de nicho: sirve como base para experimentación académica en procesamiento de lenguas románicas minoritarias (especialmente el gallego, poco representado en modelos abiertos) y como punto de partida para fine-tuning. El acceso está restringido (gated) y no se declara licencia, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parámetros totales | 124.770.816 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (por defecto en GPT-2: 1024 tokens, no confirmado) |
| Tipos de cuantización | no disponible (compatible con cuantización estándar de transformers/GGUF, no confirmado por el autor) |
| Idiomas soportados | fr, es, pt, it, gl |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es GPT-2, un transformer decoder-only con atención causal completa. Con 124,77 M de parámetros, corresponde casi exactamente al GPT-2 base de OpenAI (124 M), por lo que se asume una configuración de 12 capas, 12 cabezas de atención y dimensión oculta de 768, aunque estos detalles no se confirman en la información disponible. El modelo se generó a partir de un experimento registrado en Weights & Biases (tag `generated-from-wandb`), lo que indica un flujo de entrenamiento reproducible con tracking de experimentos.

El volumen de datos de entrenamiento es de aproximadamente 1000 MB de texto, una cantidad modesta (del orden de 200-250 M de tokens si se asume una ratio típica de 4-5 caracteres por token), muy por debajo de los estándares actuales de preentrenamiento. No se dispone de información sobre la composición exacta del corpus, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El sufijo "tok" sugiere que el modelo utiliza un tokenizador propio o adaptado, y "dom"/"hom" podrían referirse a objetivos de normalización (dominio, homófonos) o a variantes de dataset, pero esto es especulativo.

## Capacidades

- Generación de texto autoregresiva en cinco lenguas románicas (francés, español, portugués, italiano y gallego).
- Modelado de lenguaje y predicción del siguiente token, adecuado como base para fine-tuning.
- Capacidad multilingüe limitada a las lenguas románicas declaradas, con especial atención al gallego.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma modo thinking, visión ni audio.
- Posible uso en tareas de normalización lingüística o desambiguación (inferido de los identificadores, no confirmado).

## Casos de uso

- Fine-tuning para clasificación de texto en gallego: dado el escaso soporte de esta lengua en modelos abiertos, el modelo puede adaptarse con un conjunto pequeño de datos etiquetados para tareas de análisis de sentimiento o categorización.
- Generación de texto asistida en lenguas románicas: útil en prototipos de autocompletado o redacción para italiano, portugués o francés, siempre con revisión humana por el riesgo de alucinación.
- Investigación académica en lingüística computacional: sirve como baseline reproducible (con tracking en W&B) para comparar estrategias de tokenización o composición de corpus en lenguas románicas.
- Experimentos de normalización ortográfica: si el sufijo "hom" hace referencia a homófonos, el modelo podría emplearse en tareas de desambiguación léxica, aunque esto requiere validación empírica.
- Generación de datos sintéticos para aumento de corpus: el modelo puede producir texto adicional en gallego o portugués para entrenar clasificadores o sistemas de recuperación.
- Despliegue en entornos con recursos limitados: con 124 M de parámetros, cabe en CPU y en GPUs de consumo, lo que permite prototipado rápido en portátiles o dispositivos edge.
- Educación y docencia: ejemplo práctico de pipeline completo (tokenización, entrenamiento, publicación en Hub) para cursos de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB (124 M parámetros × 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 250 MB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 125 MB; en 4 bits, unos 65 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en iGPU y CPU.
- Opciones de despliegue: transformers (PyTorch), llama.cpp/Ollama (previa conversión a GGUF), vLLM y TGI (compatibles con GPT-2, aunque no confirmado por el autor).
- Latencia y throughput estimados: no disponibles; en una RTX 4090 se espera un throughput muy alto (miles de tokens por segundo) por el reducido tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLP-RISE/gptbase_dom_hom2_tok_1000mb | 124,77 M | no disponible | fr, es, pt, it, gl | no disponible | gated |
| GPT-2 base (OpenAI) | 124 M | 1024 | inglés principalmente | MIT | abierta |
| GPT-2 small multilingual (varios autores) | ~124 M | 1024 | multilingüe | variable | abierta |
| BERT-base-multilingual-cased | 178 M | 512 | 104 idiomas | Apache 2.0 | abierta |

La comparación con GPT-2 base es la más directa por tamaño y arquitectura; la principal diferencia es la orientación a lenguas románicas y el acceso restringido. Frente a BERT multilingüe, el modelo de NLP-RISE es decoder-only y generativo, mientras que BERT es encoder-only y orientado a comprensión. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede dificultar la reproducibilidad y la integración en pipelines automatizados.
- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Corpus de entrenamiento pequeño (1000 MB): alta probabilidad de infraentrenamiento, olvido catastrófico y baja calidad en generación libre.
- Riesgo elevado de alucinación y de generar texto incoherente en contextos largos, dado el tamaño y la arquitectura.
- Idiomas limitados a cinco lenguas románicas; no se garantiza cobertura del gallego más allá de lo declarado.
- Sin información sobre sesgos: al no publicarse la composición del corpus, no se pueden evaluar sesgos de género, etnia o ideología.
- Sin benchmarks publicados: no hay evidencia empírica de calidad frente a alternativas.
- Longitud de contexto no confirmada: si se mantiene el valor por defecto de GPT-2 (1024 tokens), no es adecuado para tareas de contexto largo.
- Modelo de investigación: no recomendado para producción sin fine-tuning y evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/NLP-RISE/gptbase_dom_hom2_tok_1000mb
- Perfil del autor en Hugging Face: https://huggingface.co/NLP-RISE
- Weights & Biases (referenciado por el tag `generated-from-wandb`, sin URL específica disponible): https://wandb.ai
