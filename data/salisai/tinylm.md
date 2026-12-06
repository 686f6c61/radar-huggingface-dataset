# salisai/tinyLM

## Resumen

tinyLM es un modelo de lenguaje decoder-only de 15,6 millones de parámetros desarrollado por salisai y publicado en Hugging Face. Se trata de un modelo entrenado desde cero en PyTorch, sin partir de pesos preentrenados de terceros, con una arquitectura moderna que incorpora RMSNorm, RoPE, atención con consultas agrupadas (GQA), atención híbrida de ventana deslizante, SwiGLU y embeddings atados. Su tamaño reducido lo sitúa en la categoría de small language models, pensados para experimentación, docencia y despliegues con requisitos de cómputo mínimos.

El modelo se entrenó sobre 1.310 millones de tokens del corpus salisai/slm-pretrain-corpus durante 10.000 pasos en una única GPU NVIDIA A10 en bfloat16, con un tiempo total de entrenamiento de 1,37 horas. Alcanzó una pérdida de validación de 3,0492 y una perplejidad de 21,10, lo que refleja un ajuste limitado pero coherente con su escala y con la cantidad de cómputo invertida. Está orientado exclusivamente al inglés y su ventana de contexto es de 512 tokens.

Su relevancia actual es principalmente práctica y educativa: sirve como referencia reproducible de un pipeline completo de entrenamiento (tokenizador BPE a nivel de byte, corpus propio, registro de métricas y artefactos de pesos en safetensors) y como base para experimentos de arquitecturas eficientes en atención. No está pensado para competición con modelos de gran escala ni para cargas de producción exigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, RoPE, GQA, atención híbrida de ventana deslizante, SwiGLU y embeddings atados |
| Parametros totales | 15.586.176 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors), más tokenizer.json y config.json |

Otros parámetros de arquitectura declarados por el autor: d_model de 384, 6 capas, 6 cabezas de consulta y 2 cabezas KV, ventana deslizante de 312 tokens con una capa global cada 4 capas, y vocabulario de 16.000 tokens con BPE a nivel de byte.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con dimensión oculta de 384. Emplea normalización RMSNorm, codificación posicional rotatoria (RoPE) y atención con consultas agrupadas, con 6 cabezas de consulta frente a 2 cabezas de clave-valor, lo que reduce el coste de memoria del caché KV. La atención es híbrida: la mayoría de capas usan ventana deslizante de 312 tokens y cada cuarta capa es global, un patrón habitual para abaratar el coste cuadrático en contextos largos manteniendo acceso a información distante. La MLP usa SwiGLU y los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros.

El entrenamiento se realizó desde cero sobre el corpus salisai/slm-pretrain-corpus, con 1.310 millones de tokens procesados en 10.000 pasos, en una NVIDIA A10 en bfloat16 y en 1,37 horas. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; el modelo parece ser exclusivamente un modelo base preentrenado con objetivo de predicción del siguiente token. El tokenizador es un BPE a nivel de byte con vocabulario de 16.000 entradas. El repositorio incluye métricas de entrenamiento (metrics.jsonl) y gráficas de pérdida, perplejidad, norma del gradiente, tasa de aprendizaje y throughput.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto máximo de 512 tokens.
- Predicción del siguiente token; el autor reporta una precisión top-1 del 43,33% en validación.
- Razonamiento y conocimiento factual limitados por su escala y por la cantidad de tokens vistos (1,31B).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- Capacidades multilingües no disponibles: solo inglés.
- No se documentan capacidades de visión, audio ni multimodalidad.
- No se documenta ajuste por instrucciones ni formato de chat; se comporta como modelo base de completado.

## Casos de uso

- Docencia y formación en IA: permite recorrer de principio a fin un pipeline de entrenamiento desde cero (tokenizador, corpus, configuración, métricas y pesos) con un coste de cómputo de horas en una sola GPU, lo que lo hace idóneo para cursos y talleres.
- Experimentación con arquitecturas de atención eficiente: al combinar GQA, ventana deslizante y capas globales cada cuatro, sirve como banco de pruebas para medir el impacto de estas decisiones en perplejidad y throughput con presupuesto reducido.
- Pruebas de infraestructura de inferencia: con 15,6M de parámetros cabe en cualquier GPU consumer y en CPU, por lo que es útil para validar pipelines de vLLM, llama.cpp u Ollama antes de escalar a modelos mayores, siempre que se conviertan los pesos al formato requerido.
- Generación de texto de relleno y prototipado de interfaces: para maquetar demos de autocompletado o chat con respuestas de baja calidad controlada, sin depender de APIs externas ni de costes por token.
- Investigación en tokenización: el tokenizador BPE a nivel de byte con vocabulario de 16.000 permite estudiar el efecto del tamaño de vocabulario en modelos pequeños y comparar bits por byte (1,1253 reportado) frente a otras configuraciones.
- Reproducibilidad y auditoría de entrenamiento: al publicar metrics.jsonl y gráficas de pérdida, gradiente, tasa de aprendizaje y throughput, facilita la replicación de experimentos y la comparación de recetas de entrenamiento en una sola GPU A10.
- Base para ajuste fino experimental: puede servir como punto de partida para probar técnicas de fine-tuning o destilación en tareas acotadas en inglés, asumiendo que su capacidad de generalización es muy limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Tokens entrenados | 1,31B |
| Pasos | 10.000 |
| Hardware | NVIDIA A10 (bfloat16) |
| Tiempo de entrenamiento | 1,37 h |
| Pérdida de validación | 3,0492 |
| Perplejidad de validación | 21,10 |
| Bits por byte | 1,1253 |
| Precisión top-1 siguiente token | 43,33% |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 31 MB (15,6M de parámetros), por lo que el modelo cabe holgadamente en cualquier GPU con más de 1 GB de VRAM, incluyendo iGPU y CPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) e incluso CPU; el autor entrenó en una NVIDIA A10, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en todas las actuales; también en Raspberry Pi y entornos embebidos con suficiente RAM.
- Opciones de despliegue: el código de ejemplo usa PyTorch, safetensors y la librería tokenizers con carga manual del módulo model.py. No se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI; sería necesario convertir los pesos a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no se publican cifras de inferencia. El autor incluye una gráfica de throughput de entrenamiento, pero no de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salisai/tinyLM | 15,6M | 512 | Inglés | No disponible | Hugging Face |
| GPT-2 small | 124M | 1.024 | Inglés | MIT (pesos OpenAI) | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | Inglés y otros | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Inglés | Apache 2.0 | Hugging Face |

La comparación es orientativa: tinyLM es aproximadamente ocho veces menor que GPT-2 small y dos órdenes de magnitud menor que TinyLlama, con un contexto también menor. No se dispone de benchmarks comunes que permitan comparar rendimiento de forma directa; las alternativas citadas cuentan con evaluaciones publicadas por sus autores, mientras que tinyLM solo reporta perplejidad de validación. La licencia de tinyLM no está disponible, lo que impide equipararlo en condiciones de uso comercial a las alternativas con licencias permisivas.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor; esta es la principal advertencia para producción.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato de chat; genera continuaciones de texto.
- Contexto muy corto (512 tokens): inadecuado para documentos largos, conversaciones multi-turno extensas o tareas de recuperación aumentada.
- Solo inglés: no soporta castellano ni otros idiomas de forma útil.
- Riesgo elevado de alucinación y de errores factuales por su escala y por los 1,31B tokens vistos, muy por debajo de lo habitual en modelos de mayor tamaño.
- Calidad limitada: una perplejidad de 21,10 y una precisión top-1 del 43,33% indican generaciones coherentes a nivel local pero pobres en discurso largo.
- Sesgos: no se documenta análisis de sesgos; al entrenarse sobre un corpus no descrito en detalle, pueden aparecer sesgos del dataset sin mitigar.
- Sin garantías de producción: no hay documentación de evaluación de seguridad, filtros ni robustez frente a entradas adversarias.
- Fecha de creación futura en los metadatos (2026-12-06): conviene verificar la vigencia y el estado del repositorio antes de integrarlo.
- Sin soporte oficial de tool calling ni de agentes: no debe emplearse en flujos que requieran invocación de funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salisai/tinyLM
- Dataset de preentrenamiento: https://huggingface.co/datasets/salisai/slm-pretrain-corpus
- Repositorio del autor en Hugging Face: https://huggingface.co/salisai
- No se han encontrado en la información disponible papers, blogs, repositorios de código independientes ni demos adicionales.
