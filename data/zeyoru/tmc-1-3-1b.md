# ZeYoru/TMC-1.3-1B

## Resumen

TMC-1.3-1B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B desarrollado por ZeYoru, un proyecto personal de carácter experimental orientado a conversación en alemán con un estilo "honesto, directo y útil". El modelo se presenta como parte de la serie TMC, cuyos objetivos declarados son mejorar la honestidad, el uso de herramientas (tool calling) y el razonamiento, aunque el propio autor indica que estos objetivos no han sido evaluados con benchmarks.

Aunque el nombre comercial indica "1B", el modelo base declarado es Qwen3-1.7B, por lo que el tamaño real de parámetros corresponde al del modelo base y no al sugerido por el identificador. El modelo se distribuye con licencia Apache 2.0, en formatos safetensors y GGUF, y está etiquetado para alemán e inglés, con un enfoque principal en chat conversacional en alemán y ejecución en hardware local.

Su relevancia actual es limitada pero concreta: ocupa el nicho de modelos pequeños ajustados para un idioma específico (alemán) que pueden ejecutarse en GPUs de consumo o incluso en CPU mediante cuantización GGUF, integrándose con herramientas como Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model (transformer decoder-only, heredada de Qwen3-1.7B) |
| Parametros totales | No disponible de forma verificada; el modelo base es Qwen3-1.7B (el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (archivos GGUF publicados) |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen/Qwen3-1.7B, un modelo causal de generación de texto basado en arquitectura transformer decoder-only. No se han publicado detalles específicos sobre modificaciones arquitectónicas respecto al modelo base; se asume que conserva la arquitectura, la ventana de contexto y las capacidades del Qwen3-1.7B original.

Los detalles de entrenamiento son escasos: el autor indica que se utilizaron datasets abiertos de GitHub (sin listado exacto publicado) y que el entrenamiento se realizó en 2x NVIDIA T4. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, etc.). El autor declara que los objetivos de entrenamiento (honestidad, tool calling, razonamiento) no han sido evaluados con benchmarks.

## Capacidades

- Generación de texto y conversación multi-turno en alemán e inglés, con enfoque en un estilo directo y honesto.
- Objetivo declarado de soporte de tool calling / function calling, aunque no verificado mediante benchmarks.
- Objetivo declarado de mejora del razonamiento, no evaluado.
- Capacidades multilingües limitadas a alemán e inglés según las etiquetas del modelo.
- Compatibilidad con endpoints y con herramientas de despliegue local (Ollama, LM Studio).
- Capacidades de código, matemáticas, visión o audio: no disponibles o no documentadas.

## Casos de uso

- Chat conversacional en alemán en local: el modelo está ajustado específicamente para conversación en alemán y puede ejecutarse en hardware de consumo gracias a sus cuantizaciones GGUF (Q4_K_M ~1.0 GB), lo que lo hace adecuado para asistentes personales offline.
- Experimentación con tool calling en prototipos: aunque no verificado, el autor lo orienta a tool calling; puede usarse en prototipos de agentes sencillos donde se revisen manualmente las llamadas a herramientas antes de ejecutarlas.
- Integración en LM Studio u Ollama para pruebas de prompting: el modelo se distribuye con instrucciones concretas para ambas herramientas, lo que facilita su uso en flujos de evaluación rápida de prompts en alemán.
- Asistente de escritura en alemán para tareas de baja criticidad: generación de borradores, reformulación o resúmenes informales, con revisión humana posterior.
- Educación e investigación sobre fine-tuning: al ser un proyecto personal documentado con hardware modesto (2x T4), sirve como caso de estudio de ajuste fino de un modelo Qwen3 pequeño a un idioma concreto.
- Despliegue en entornos con recursos limitados: con Q4_K_M (~1.0 GB) puede ejecutarse en GPUs de gama baja o en CPU, útil para demostraciones o entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay benchmarks ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia según los archivos GGUF publicados: F16 ~3.4 GB, Q8_0 ~1.8 GB, Q4_K_M ~1.0 GB (más overhead de contexto y runtime).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (T4, A100, H100) sin problemas.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con al menos ~2-4 GB de VRAM disponible según cuantización.
- Opciones de despliegue: Ollama (`ollama run hf.co/ZeYoru/TMC-1.3-1B:Q4_K_M`), LM Studio (búsqueda `ZeYoru/TMC-1.3-1B`, temperatura 0.7, top-p 0.9), y presumiblemente llama.cpp por el formato GGUF; vLLM o TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TMC-1.3-1B | Base Qwen3-1.7B (no verificado) | No disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) | Fine-tune para chat en alemán; sin benchmarks |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en la información | Apache 2.0 | Hugging Face | Modelo base; multilingüe general |
| Otros fine-tunes pequeños para alemán | No disponible | No disponible | Variable | Variable | No se dispone de datos comparables en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible porque el autor no ha publicado benchmarks ni comparaciones con el modelo base.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte que el modelo puede inventar información y cometer errores en hechos, código y lógica.
- Sesgos: puede heredar sesgos del modelo base Qwen3-1.7B y de los datos de entrenamiento; no se documentan análisis de sesgo.
- Idiomas: soporte limitado a alemán e inglés; no se garantiza calidad en otros idiomas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor desaconseja su uso en decisiones de alto riesgo (médicas, legales, financieras).
- Tool calling no verificado: el autor recomienda revisar las llamadas a herramientas antes de ejecutarlas.
- Proyecto personal sin benchmarks: no hay evidencia publicada de mejora sobre el modelo base.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Recuento de parámetros no verificado: el identificador "1B" no coincide con el tamaño del modelo base (1.7B); no se debe inferir VRAM a partir del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/ZeYoru/TMC-1.3-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Discusiones / contacto: https://huggingface.co/ZeYoru/TMC-1.3-1B/discussions
