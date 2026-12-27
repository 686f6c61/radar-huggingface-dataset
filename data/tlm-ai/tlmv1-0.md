# TLM-AI/TLMv1.0

## Resumen

TLM v1.0 es un modelo de lenguaje causal compacto de aproximadamente 400,87 millones de parámetros desarrollado por TLM-AI, orientado a conversación, programación y tareas agénticas con llamada estructurada a herramientas. Su rasgo diferencial es una arquitectura híbrida en la que los bloques de atención con GQA se alternan con bloques de tipo Gated Conv Mixer (una convolución causal depthwise con compuerta), de modo que la mitad de las capas calcula atención cuadrática y la otra mitad aplica una mezcla convolucional lineal.

El modelo está entrenado únicamente en ruso e inglés, con una ventana de contexto de 2048 tokens, tokenizador byte-level BPE de 32768 tokens, RoPE, RMSNorm y SwiGLU en las 20 capas que componen la red. Se distribuye bajo licencia Apache 2.0 y su formato de pesos previsto es un checkpoint de PyTorch (`.pt`) acompañado del tokenizador de Hugging Face.

Ahora mismo es relevante como ejemplo de diseño híbrido attention/conv en el rango de 400M parámetros, pero debe tratarse como un proyecto en fase temprana: la model card indica explícitamente que los pesos todavía no se han subido al repositorio y que la configuración publicada corresponde a un piloto corto de 1000 pasos (unos 16,4 millones de tokens), no a un preentrenamiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal LM, hibrida: 20 bloques alternando GQA Attention (bloques pares 0..18) y Gated Conv Mixer (bloques impares) |
| Parametros totales | 400 869 120 (400,87 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (no hay inferencia cuantizada lista; pesos previstos en FP32, BF16 o FP16) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`.pt`) del paquete `tlm`; tokenizador `AutoTokenizer` de Transformers. No hay GGUF ni safetensors publicados |

Otras especificaciones de la model card:

| Parametro | Valor |
|---|---|
| Hidden size | 1280 |
| FFN size | 3520 (SwiGLU) |
| Cabezas de atencion | 20 query heads, 4 KV heads (GQA) |
| Head dimension | 64 |
| Codificacion posicional | RoPE |
| Normalizacion | RMSNorm (pre-norm) |
| Tokenizador | Byte-level BPE, 32768 tokens |
| Embedding / LM head | Pesos compartidos (tied) |
| Kernel de Conv1d | 4 (depthwise causal) |
| Tamano en disco de pesos | Aprox. 1,60 GB en FP32; 0,80 GB en BF16/FP16 |

## Arquitectura y entrenamiento

La red tiene 20 bloques con un patrón estrictamente alterno. Los bloque pares (0, 2, ..., 18) contienen atención multicabeza con Grouped Query Attention: 20 cabezas de consulta y 4 cabezas de clave/valor de 64 dimensiones, con RoPE, máscara causal y `torch.nn.functional.scaled_dot_product_attention`. Los bloques impares contienen un Gated Conv Mixer: una proyección pointwise `d_model → 2*d_model`, separación en ramas content y gate, una `Conv1d` depthwise causal con kernel 4, combinación `SiLU(content) * sigmoid(gate)` y proyección de salida. Los autores especifican que se trata de un mixer convolucional local, no de un SSM ni de Mamba. Todos los bloques incorporan SwiGLU (`down(silu(gate(x)) * up(x))`), RMSNorm pre-norm antes de cada subbloque y conexión residual después de cada uno; el embedding y la LM head comparten pesos.

El entrenamiento publicado es una configuración piloto de validación, no un preentrenamiento final: longitud de secuencia 512, micro-batch 1, acumulación de gradiente 32, 1000 pasos máximos (aproximadamente 16,4 millones de tokens), LR 3e-4 con warmup de 100 pasos y mínimo 3e-5, weight decay 0,1, betas [0,9, 0,95], grad clip 1,0, precisión BF16 y AdamW8bit (o AdamW como alternativa sin bitsandbytes). El objetivo es predicción del siguiente token; en SFT la pérdida se aplica solo a los tokens de assistant, con `-100` para system, user y tool. La model card advierte que un modelo de este tamaño necesita escalar a miles de millones de tokens, deduplicación, SFT y post-entrenamiento para alcanzar calidad útil.

Los datasets no están incluidos en el repositorio, pero se documenta una mezcla recomendada con proporción 40% diálogo e instrucciones, 35% código y 25% agent/tool-use, usando oasst1, smol-smoltalk, orca-agentinstruct-1M-v1, Magicoder-OSS-Instruct-75K, CodeAlpaca-20k, codeparrot-clean, glaive-function-calling-v2, xlam-function-calling-60k y Toucan-1.5M.

## Capacidades

- Generación de texto y diálogo multiturno en ruso e inglés con plantilla de chat basada en `<|im_start|>` / `<|im_end|>` y roles system, user, assistant y tool.
- Llamada estructurada a herramientas en formato JSON dentro de delimitadores `<|tool_call|>` y `</|tool_call|>`, más un rol `tool` con `<|tool_result|>` para devolver resultados.
- Diseño orientado a tareas agénticas y razonamiento en varios pasos con bucle herramienta-observación-respuesta, siempre dentro de la ventana de 2048 tokens.
- Generación de código: la mezcla de entrenamiento recomendada destina un 35% a código, aunque no se han publicado evaluaciones de calidad.
- Alternancia de mecanismos de mezcla: atención global en bloques pares y mezcla convolucional local en bloques impares.
- No se documentan capacidades de visión, audio, modo thinking ni decodificación especulativa.

## Casos de uso

- Asistentes conversacionales rusoparlantes: el modelo define una plantilla de chat con roles explícitos y está entrenado (o planificado) sobre datos rusos e ingleses, lo que permite mantener conversaciones multiturno en una ventana de 2048 tokens con system prompt consistente.
- Agentes que invocan APIs: el formato `<|tool_call|>` con argumentos JSON y el rol `tool` permiten integrar el modelo en un orquestador que ejecute funciones y devuelva resultados, por ejemplo consultas a bases de datos o cálculo matemático (`{"name":"add","arguments":{"a":2,"b":3}}`).
- Autocompletado y generación de código asistida en entornos bilingües ru/en: el 35% de código de la mezcla sugerida (Magicoder, CodeAlpaca, codeparrot-clean) lo hace plausible para completar funciones cortas y explicar fragmentos.
- Prototipado de investigación sobre híbridos attention/conv: al compartir tokenizador BPE de 32768 y un checkpoint PyTorch sencillo, sirve como base de ablaciones comparando 10 bloques de GQA frente a 10 bloques de Gated Conv Mixer.
- Ajuste fino ligero en GPU de consumo: con 0,80 GB en BF16, el modelo cabe en tarjetas de 8-12 GB junto con estados de AdamW y activaciones pequeñas, permitiendo experimentos de SFT con LoRA o ajuste completo en secuencias de 512 tokens.
- Clasificación y etiquetado de texto ru/en en pipelines offline: el tamaño reducido permite ejecutarlo en CPU o en una sola GPU para tareas de extracción de intenciones, resumen corto o generación de etiquetas en lotes.
- Evaluación de infraestructura de inferencia: útil como banco de pruebas para medir el coste de una mezcla conv/attention frente a transformers puros en el mismo rango de parámetros.
- Despliegue en entornos con licencia permisiva: Apache 2.0 facilita incorporar el modelo en productos comerciales, siempre que se cumplan las licencias de los datasets subyacentes (CC-BY requiere atribución y `codeparrot-clean` requiere filtrar por el campo `license`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los pesos no están subidos al repositorio y que el entrenamiento publicado es un piloto de 1000 pasos, por lo que no hay cifras de MMLU, HumanEval, GSM8K ni de ningún otro benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,80 GB en BF16/FP16 y unos 1,60 GB en FP32 solo para los pesos; sin KV cache implementado, la memoria de activaciones se recalcula en cada token.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16, o 4 GB para FP32; una RTX 4090, A100 o H100 está sobredimensionada para este tamaño y solo aporta velocidad.
- GPU de consumo: cabe sin problema en GTX 1660, RTX 3060, RTX 4060, RTX 4070 y similares (8 GB o más); también en un Apple Silicon o en CPU (la muestra de la model card usa `device=torch.device('cpu')`).
- Opciones de despliegue: en v1.0 no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI; el paquete `tlm` carga el checkpoint `.pt` con PyTorch y genera mediante `tlm.generation.generate`. La inferencia cuantizada está explícitamente no disponible.
- Latencia y throughput estimados: no disponible. La falta de KV cache implica recalcular el contexto completo por cada token nuevo, lo que penaliza especialmente la generación larga.
- Entrenamiento: no hay soporte de distributed training ni FSDP/ZeRO; la configuración piloto corre con micro-batch 1 y acumulación de gradiente 32 en BF16.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks del modelo, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. Las alternativas indicadas son de orden de magnitud y contexto conocidos; no hay comparación de rendimiento publicada.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| TLM v1.0 | 400,87 M | 2048 | ru, en | Apache 2.0 | Anunciado; pesos no subidos en la model card |
| SmolLM2 360M | 362 M | no disponible en esta ficha | en (principalmente) | no disponible en esta ficha | Publicado |
| Qwen3 0.6B | 0,6 B | no disponible en esta ficha | multilingue | no disponible en esta ficha | Publicado |
| TinyLlama 1.1B | 1,1 B | no disponible en esta ficha | en | no disponible en esta ficha | Publicado |

No se han contrastado estos modelos con datos de la información proporcionada; cualquier cifra de benchmarks de terceros requeriría su propia verificación.

## Limitaciones y advertencias

- Los pesos del modelo no están publicados todavía: la model card indica que se añadirán al repositorio más adelante. No es posible evaluarlo ni desplegarlo hoy.
- El entrenamiento documentado es un piloto de 1000 pasos (unos 16,4 millones de tokens), insuficiente para una calidad competitiva en un modelo de 400M; los propios autores lo señalan.
- La generación en v1.0 no implementa KV cache y recalcula el contexto completo en cada token, lo que produce una latencia alta en uso real.
- No hay inferencia cuantizada ni integraciones con motores de producción (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue eficiente.
- No existen datos de benchmarks, evaluación de sesgos ni análisis de alucinación; se desconoce su comportamiento en tareas fuera de las plantillas de chat y tool calling.
- Cobertura lingüística restringida a ruso e inglés; el rendimiento en castellano u otras lenguas no está caracterizado.
- Ventana de contexto de 2048 tokens, suficiente para diálogos cortos o una tarea agéntica breve, pero insuficiente para documentos largos o historiales extensos.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datasets recomendados incluyen materiales CC-BY (requieren atribución), `codeparrot-clean` (requiere filtrar por el campo `license` de cada fila) y datasets con acceso controlado que exigen aceptar condiciones por separado.
- El Gated Conv Mixer es un mecanismo convolucional local, no un SSM; la arquitectura híbrida reduce coste cuadrático pero introduce un comportamiento distinto al de un transformer estándar que conviene tener en cuenta al portar pipelines existentes.
- La plantilla de chat y el formato de tool calling son propietarios (`<|im_start|>`, `<|tool_call|>`, `<|tool_result|>`), por lo que no son intercambiables con otras librerías sin adaptar el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TLM-AI/TLMv1.0
- OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- HuggingFaceTB/smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- microsoft/orca-agentinstruct-1M-v1: https://huggingface.co/datasets/microsoft/orca-agentinstruct-1M-v1
- ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- sahil2801/CodeAlpaca-20k: https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k
- codeparrot/codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Agent-Ark/Toucan-1.5M: https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M
