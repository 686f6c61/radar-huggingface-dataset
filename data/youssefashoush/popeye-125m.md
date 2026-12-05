# Youssefashoush/popeye-125m

## Resumen

POPEYE 125M es un modelo de lenguaje causal de tipo GPT, con 125,8 millones de parámetros, desarrollado por Youssefashoush y entrenado desde cero sobre texto en inglés, árabe estándar y árabe egipcio. Se publica como modelo base, es decir, no ha pasado por fases de ajuste por instrucciones ni de alineación, por lo que su función es la continuación de texto y no la conversación ni la respuesta a preguntas.

La arquitectura incorpora los componentes habituales de los transformers decoder-only modernos: embeddings rotatorios (RoPE), atención con consultas agrupadas (grouped-query attention), normalización RMSNorm y activación SwiGLU. El entrenamiento consistió en 3.800 pasos sobre aproximadamente 2.000 millones de tokens en una única pasada, con una longitud de contexto de 1.024 tokens y un vocabulario BPE de 32.768 entradas.

Su relevancia es acotada y de carácter experimental: se trata de un checkpoint pequeño, con licencia no especificada, sin resultados de benchmarks publicados y con cero descargas en el momento de la consulta. Resulta útil como referencia de arquitectura, para experimentación con modelos bilingües inglés-árabe de bajo coste computacional o como punto de partida para ajuste fino supervisado, pero no está pensado para despliegues en producción sin un trabajo posterior de alineación y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (RoPE, grouped-query attention, RMSNorm, SwiGLU) |
| Parámetros totales | 125,8 millones |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (el autor solo publica pesos en `model.pt`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés, árabe estándar y árabe egipcio |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`, diccionario con `state_dict`, `model_config` y `step`), más `config.json` y `tokenizer.json` |
| Vocabulario | 32.768 tokens (BPE, tokens especiales `[EOS]` y `[PAD]`) |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema de un transformer decoder-only con atención causal. Emplea embeddings posicionales rotatorios (RoPE) en lugar de posiciones aprendidas, atención con consultas agrupadas para reducir el coste de memoria de la caché KV, normalización RMSNorm previa a cada subcapa y una MLP con activación SwiGLU. El vocabulario es un tokenizador BPE de 32.768 entradas, un tamaño moderado que equilibra cobertura bilingüe y coste del embedding.

El entrenamiento se realizó desde cero durante 3.800 pasos sobre aproximadamente 2.000 millones de tokens en una sola pasada, usando el conjunto de datos `PatrickBLB/2B_Arabic_english` (revisión `d5b7ac761714001d57df217b8a2266a969e1285a`), que combina texto en inglés y árabe. La pérdida de validación reportada es de 3,61, equivalente a una perplejidad de 37,0 sobre un conjunto de retención pequeño. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones, ni se detalla la composición exacta del corpus, el número de épocas por fuente ni la mezcla de idiomas.

## Capacidades

- Generación de texto por continuación de secuencia en inglés y árabe (estándar y egipcio).
- Modelado de lenguaje base: útil para completar fragmentos, calcular perplejidad y servir de punto de partida para ajuste fino.
- Capacidad multilingüe limitada a los dos idiomas del corpus de entrenamiento.
- No soporta tool calling ni function calling: es un modelo base sin ajuste para formatos estructurados.
- No soporta razonamiento multi-paso guiado ni comportamiento de agente.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- No sigue instrucciones ni responde preguntas de forma fiable sin ajuste posterior.

## Casos de uso

- Ajuste fino supervisado para tareas concretas en árabe: al ser un modelo base pequeño, se puede adaptar con SFT sobre un corpus etiquetado de dominio (por ejemplo, clasificación de textos o resumen) con un coste de cómputo bajo, usando una única GPU.
- Investigación en tokenización bilingüe inglés-árabe: su vocabulario BPE de 32.768 tokens y su mezcla de árabe estándar y egipcio permiten estudiar la eficiencia de compresión de texto en ambos idiomas y comparar con tokenizadores de modelos mayores.
- Generación de texto de relleno o aumentación de datos: sirve para producir continuaciones sintéticas de documentos en inglés o árabe en entornos controlados donde la calidad no sea crítica, siempre con revisión humana.
- Referencia educativa de arquitectura: el código del repositorio de GitHub permite reproducir la construcción de un transformer con RoPE, GQA, RMSNorm y SwiGLU en menos de 130 millones de parámetros, útil para docencia y prototipado.
- Cálculo de perplejidad como métrica de dominio: se puede emplear para puntuar la familiaridad de un texto en árabe o inglés con respecto al corpus de entrenamiento, por ejemplo para filtrar datos antes de entrenar un modelo mayor.
- Experimentación con decodificación y prompts: al ser ligero, permite probar estrategias de muestreo, temperaturas y longitudes de contexto en una GPU de consumo antes de trasladar los hallazgos a modelos de mayor tamaño.
- Base para modelos de chat experimentales: mediante un ajuste por instrucciones sobre un conjunto pequeño se puede convertir en un asistente de dominio restringido, aunque requeriría evaluación y control de alucinaciones antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la pérdida de validación de 3,61 (perplejidad 37,0) sobre un conjunto de retención pequeño no descrito.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para los pesos (125,8 M de parámetros × 4 bytes), más la caché KV y activaciones, lo que deja el consumo total por debajo de 1-2 GB para contextos de 1.024 tokens.
- VRAM estimada en fp16/bf16: alrededor de 0,25 GB para los pesos; el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: al publicarse solo en formato PyTorch (`model.pt`), el despliegue requiere cargar el `state_dict` con el código del repositorio de GitHub. No hay pesos GGUF ni integración directa con llama.cpp, Ollama, vLLM o TGI; sería necesario convertir el checkpoint a safetensors y adaptar la arquitectura a esos motores.
- Latencia y throughput estimados: no disponibles. Por el tamaño, en una RTX 4090 se espera un throughput de miles de tokens por segundo en fp16, pero no hay mediciones publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| POPEYE 125M | 125,8 M | 1.024 | Inglés, árabe | No disponible | PyTorch en Hugging Face |
| GPT-2 small | 124 M | 1.024 | Inglés | MIT | Safetensors, GGUF, integración amplia |
| SmolLM-135M | 135 M | 2.048 | Inglés (principalmente) | Apache 2.0 | Safetensors, GGUF, vLLM, llama.cpp |
| Qwen2.5-0.5B | 494 M | 32.768 | Multilingüe (incluye árabe) | Apache 2.0 | Safetensors, GGUF, vLLM, llama.cpp |

La comparación es aproximada: POPEYE 125M es el único de la lista entrenado específicamente con árabe egipcio y estándar, pero carece de licencia declarada, de benchmarks y de formatos de despliegue estándar, lo que limita su uso frente a alternativas con ecosistema maduro.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde preguntas, no sigue instrucciones y tiende a repetirse y a afirmar hechos falsos, según advierte el propio autor.
- Riesgo alto de alucinación: no debe usarse para consejos médicos, nutricionales o de seguridad sin ajuste fino, recuperación sobre fuentes verificadas y revisión humana.
- Contexto muy corto (1.024 tokens): insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de recuperación aumentada con muchos fragmentos.
- Cobertura lingüística limitada a inglés y árabe; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido, lo que supone un riesgo legal para cualquier despliegue en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad más allá de la perplejidad de validación sobre un conjunto pequeño no descrito.
- Sesgos desconocidos: no se documenta la composición del corpus ni se han realizado evaluaciones de sesgo, toxicidad o seguridad.
- Ecosistema mínimo: sin pesos en safetensors, GGUF ni integraciones con motores de inferencia habituales; requiere código propio para cargar el checkpoint.
- Repositorio con cero descargas y sin pipeline declarado: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssefashoush/popeye-125m
- Código fuente: https://github.com/Patrickboules/Popeye
- Conjunto de datos de entrenamiento: `PatrickBLB/2B_Arabic_english` (revisión `d5b7ac761714001d57df217b8a2266a969e1285a`), referenciado en la model card; no se proporciona URL directa en la información disponible.
