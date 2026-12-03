# velkatomka/Axapaxa.Model-Ferrum-1-Base

## Resumen

Ferrum 1 es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por velkatomka dentro de la familia Guru1, una serie de modelos entrenados desde cero (from-scratch) orientada principalmente al checo, con soporte secundario para eslovaco y polaco. Se trata de la primera versión de la rama `base` de dicha familia, y es exclusivamente un modelo preentrenado: un predictor de siguiente token que continúa texto, sin capacidad de seguir instrucciones ni mantener diálogos. Su tamaño es de aproximadamente 107 millones de parámetros (preset `small`), con una ventana de contexto de 1024 tokens.

La particularidad técnica más destacable es su naturaleza multimodal basada en VQ-VAE: las imágenes se codifican como tokens de un vocabulario visual de 8192 códigos que comparten espacio con los 32000 tokens textuales del tokenizador SentencePiece. Esto permite, en teoría, generar imágenes además de texto con una única arquitectura autorregresiva. El modelo se distribuye en bf16 con pesos en formato PyTorch (`.pt`) y está pensado para investigación, experimentación y como base para fine-tuning posterior (SFT, chat o matemáticas).

Su relevancia actual es limitada pero significativa en el contexto de la investigación en lenguas eslavas occidentales: es un esfuerzo independiente por construir un modelo lingüístico nativo para checo, eslovaco y polaco sin depender de modelos multilingües masivos. No obstante, al ser un preentrenamiento puro de 107M de parámetros y contexto corto, sus capacidades prácticas son reducidas y debe evaluarse como material de partida, no como producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer con RoPE, GQA, RMSNorm, SwiGLU y QK-norm |
| Parametros totales | ~107 millones (preset `small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Checo (cs), eslovaco (sk), polaco (pl) |
| Licencia | other (no especificada en detalle; requiere consulta al autor) |
| Formato de pesos | PyTorch (`.pt`), con configuración y metadatos embebidos; tokenizador SentencePiece (`tok.model`) |

## Arquitectura y entrenamiento

Ferrum 1 emplea una arquitectura transformer decoder-only con las innovaciones habituales en modelos modernos: codificación posicional rotatoria (RoPE), atención con consultas agrupadas (GQA), normalización RMSNorm, activación SwiGLU y normalización de query-key (QK-norm). El vocabulario combina 32000 tokens textuales de SentencePiece con 8192 códigos de imagen procedentes de un codificador VQ-VAE, de modo que el modelo trata texto e imagen como una única secuencia de tokens discretos. Los pesos se almacenan en bf16.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Al tratarse de un preentrenamiento puro, no se documenta ningún proceso de alineación. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. La model card indica explícitamente que el modelo fue entrenado desde cero, lo que implica que no deriva de pesos de otros modelos.

## Capacidades

- Generación de texto autorregresiva: continuación de secuencias en checo, eslovaco y polaco.
- Predicción de siguiente token sin comprensión de instrucciones: no responde a preguntas ni sigue directrices.
- Generación de imágenes: al codificar imágenes como tokens VQ-VAE en el mismo vocabulario, el modelo puede generar secuencias de códigos visuales.
- Capacidades multilingües limitadas a cs, sk y pl, con predominio del checo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), visión de entrada ni audio.
- Tokenizador SentencePiece con token de inicio `<s>` (id 2) y soporte de penalización de repetición en la generación.

## Casos de uso

- Investigación en modelado de lenguas eslavas occidentales: sirve como punto de partida para estudiar el comportamiento de transformers pequeños entrenados desde cero en checo, eslovaco y polaco, comparando curvas de aprendizaje y calidad gramatical.
- Fine-tuning supervisado (SFT) para crear un modelo de chat: la rama `base` está pensada explícitamente como base para ajuste posterior; un equipo podría aplicar SFT sobre instrucciones en checo para obtener un asistente conversacional de bajo coste.
- Generación de texto creativo y periodístico en checo: el modelo puede continuar fragmentos de texto con temperatura ajustable (0,7 en el ejemplo de la model card) y penalización de repetición de 1,1 a 1,2, útil para prototipos de escritura asistida.
- Experimentación con modelos multimodales unificados: al compartir vocabulario texto-imagen mediante VQ-VAE, permite investigar la generación conjunta de texto e imagen en un único transformer pequeño, con fines académicos.
- Base para modelos especializados en matemáticas: la familia Guru1 contempla una rama `math`; Ferrum 1 puede servir como inicialización para experimentos de razonamiento aritmético en lenguas eslavas.
- Despliegue en entornos con recursos muy limitados: con ~107M de parámetros en bf16 (unos 214 MB de pesos), puede ejecutarse en CPU o en GPUs de gama baja para pruebas de inferencia y docencia.
- Evaluación de tokenizadores para checo: el tokenizador SentencePiece de 32000 tokens puede analizarse de forma independiente para estudiar la eficiencia de compresión en lenguas con morfología rica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en bf16 (pesos de ~214 MB más overhead de activaciones y KV cache para 1024 tokens); en fp32, alrededor de 0,5-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3050, RTX 4060, T4 o superiores funcionan sin problema. También es viable en CPU.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio incluye código de inferencia propio (`guru/`) y un `handler.py` para Inference Endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato `.pt` requeriría conversión para la mayoría de estos motores.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, se espera una latencia de milisegundos por token en GPU moderna y decenas de milisegundos por token en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ferrum 1 (Guru1 base) | ~107M | 1024 | cs, sk, pl | other | PyTorch `.pt` |
| GPT-2 small | 124M | 1024 | inglés | MIT | safetensors, PyTorch |
| TinyLlama 1.1B | 1,1B | 2048 | multilingüe (inglés dominante) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 0,5B | 32768 | multilingüe (incluye cs, pl) | Apache 2.0 | safetensors, GGUF |

La comparación es aproximada: Ferrum 1 es el único de la tabla entrenado específicamente para checo, eslovaco y polaco y con vocabulario visual VQ-VAE. Frente a GPT-2 small, comparte orden de magnitud de parámetros y contexto, pero difiere en idioma y en la inclusión de tokens de imagen. Frente a TinyLlama y Qwen2.5-0.5B, Ferrum 1 es entre 5 y 10 veces más pequeño y con contexto mucho más corto, aunque su licencia es más restrictiva ("other") y su ecosistema de despliegue es prácticamente inexistente. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- El modelo es un preentrenamiento puro: no entiende instrucciones ni mantiene diálogos; responde de forma imprecisa o continúa el texto ante preguntas.
- La repetición es frecuente en modelos pequeños; la model card recomienda penalización de repetición entre 1,1 y 1,2.
- La gramática y los hechos generados no son fiables; riesgo alto de alucinación.
- Contexto muy corto (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística limitada a checo, eslovaco y polaco; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia "other" sin detalle público: es imprescindible contactar con el autor antes de cualquier uso comercial.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en motores estándar como llama.cpp u Ollama sin conversión manual.
- El formato `.pt` requiere el código propietario `guru/` para cargar el modelo; no es directamente compatible con `transformers`.
- Sesgos conocidos: no documentados, pero al entrenarse desde cero con datos no especificados, puede reflejar sesgos del corpus checo, eslovaco y polaco empleado.
- Sin benchmarks publicados, no es posible evaluar su calidad objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/velkatomka/Axapaxa.Model-Ferrum-1-Base
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
