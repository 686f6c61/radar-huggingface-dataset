# Sqersters/MinVoid-1.1

## Resumen

MinVoid-1.1 es un modelo de lenguaje causal de tipo decoder-only desarrollado por Sqersters, con tan solo 2,96 millones de parámetros. Se trata de un modelo entrenado desde cero con un enfoque poco habitual: no utiliza tokenizador, sino que opera directamente sobre bytes UTF-8, con un vocabulario de 258 tokens (256 bytes más BOS y EOS). Esta segunda iteración mantiene la arquitectura de la versión 1.0 pero se ha entrenado aproximadamente 3,2 veces más tiempo, pasando de 250 a unos 800 millones de tokens.

El modelo incorpora dos innovaciones arquitectónicas: GLA (Grouped Latent Attention, arXiv:2505.21487) y XSA (Exclusive Self-Attention, arXiv:2603.09078). Su ventana de contexto es de 512 tokens y su tamaño en disco es prácticamente despreciable (el repositorio ocupa 0,0 GB según Hugging Face). Es relevante como ejercicio de investigación sobre modelos extremadamente pequeños y sobre atención latente, más que como herramienta de producción.

Con 101 descargas y 0 likes en el momento de redactar esta ficha, se trata de un modelo de nicho, orientado a experimentación y a la comunidad interesada en arquitecturas eficientes y modelos byte-level de escala mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GLA (Grouped Latent Attention) y XSA (Exclusive Self-Attention) |
| Parámetros totales | 2.959.232 (2,96 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible (el entrenamiento usa texto en inglés, según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con código de modelado personalizado (`modeling_minvoid.py`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con `d_model` de 128, 6 capas, 4 cabezas de consulta de dimensión 32 y 2 cabezas latentes en GLA con `d_latent` de 64. La caché KV almacena latentes, lo que supone 128 valores por token y capa. La FFN usa SwiGLU con dimensión oculta de 1120 (aproximadamente 8,8 veces `d_model`), normalización pre-RMSNorm y RoPE con theta 10000. Los embeddings de entrada y salida están atados. XSA consiste en restar a la salida de atención su proyección sobre el vector de valor propio.

El entrenamiento se realizó desde cero sobre unos 4,2 GB de texto mixto en inglés: light novels, TinyStories, wikitext-103, OASST1, datos de instrucción alpaca/dolly, corpus de conversación cotidiana, problemas matemáticos tipo GSM8K, MathInstruct, OpenMathReasoning-CoT y corpus de diccionarios y citas. Se excluyeron los splits de evaluación. No se documenta el uso de RLHF ni DPO. El entrenamiento empleó batch de 128 y un schedule coseno, con un total de aproximadamente 800 millones de tokens.

## Capacidades

- Generación de texto causal a nivel de byte, sin tokenizador, lo que permite procesar cualquier cadena UTF-8 sin vocabulario fuera de rango.
- Modelado de lenguaje de siguiente byte, con soporte de BOS (256) y EOS (257) como tokens especiales.
- Generación con parámetros de muestreo (`temperature`, `top_k`) mediante el método `generate_bytes`.
- Exposición a datos de instrucción y conversación durante el entrenamiento, aunque sin garantías de seguimiento fiable de instrucciones a esta escala.
- Exposición a problemas matemáticos y de razonamiento CoT en el corpus de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento es en inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre atención latente: el modelo sirve para reproducir y estudiar GLA y XSA en un entorno de 6 capas y 128 dimensiones, con coste computacional mínimo.
- Experimentación con modelos byte-level: permite evaluar pipelines sin tokenizador y analizar el comportamiento de la decodificación UTF-8 directa en tareas de generación.
- Docencia y divulgación: su tamaño de 2,96 M de parámetros permite entrenarlo y ejecutarlo en CPU, lo que lo hace adecuado para explicar transformers desde cero en cursos.
- Pruebas de infraestructura de inferencia: útil como modelo de juguete para validar integraciones con `transformers`, `trust_remote_code` y scripts de generación antes de escalar a modelos mayores.
- Generación de texto creativo muy controlada: con contexto de 512 tokens y datos de light novels y TinyStories, puede producir continuaciones cortas de estilo narrativo simple en inglés.
- Evaluación comparativa de modelos pequeños: sirve como referencia de línea base en el leaderboard Open SLM para la clase de tamaño inferior a 3 M de parámetros.
- Análisis de sesgos y alucinación a escala mínima: permite estudiar cómo se manifiestan estos fenómenos en modelos con capacidad limitada y corpus restringido.

## Benchmarks y rendimiento

Resultados 0-shot según el protocolo de Open SLM Leaderboard, publicados en la model card:

| Benchmark | Puntuación |
|---|---|
| HellaSwag (acc_norm) | 27,03 |
| ARC-Easy (acc_norm) | 26,60 |
| ARC-Challenge (acc_norm) | 24,40 |
| ARC combinado | 25,50 |
| PIQA (acc_norm) | 52,56 |
| ArithMark-3 (acc_norm) | 35,30 |
| Int Index | 4,77 |

Evaluado con `lm-evaluation-harness` (HellaSwag, ARC, PIQA) y el protocolo oficial de ArithMark-3. El ARC combinado es la media de ARC-Easy y ARC-Challenge antes de normalizar; la normalización sigue `N(score, chance) = 100*(score-chance)/(100-chance)` con chance 25/25/50/25; el Int Index se calcula como `(HellaSwag + ARC + PIQA + 0,65*ArithMark-3)/3,65`. No se proporcionan comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (2,96 M de parámetros ocupan unos 12 MB en FP32, 6 MB en FP16 y 3 MB en INT8), más el overhead de activaciones y caché KV, que con contexto de 512 tokens y 128 valores por token y capa es también mínimo.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; el modelo cabe en CPU sin problemas.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) e incluso en Raspberry Pi y entornos embebidos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (carga `modeling_minvoid.py`); el script `run.py` incluido en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, se espera un throughput muy alto y latencia de milisegundos en CPU, aunque no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación numérica no está disponible. A modo cualitativo, se puede situar frente a otros modelos de escala mínima:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MinVoid-1.1 | 2,96 M | 512 | Apache-2.0 | Byte-level, GLA + XSA, sin tokenizador |
| TinyStories-1M (referencia) | ~1 M | 512 | MIT (habitual) | Entrenado en TinyStories, tokenizador BPE |
| Modelos byte-level pequeños | variable | variable | variable | No disponible comparación directa |

La comparación con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Escala muy reducida: con 2,96 M de parámetros, la capacidad de razonamiento, conocimiento factual y coherencia es muy limitada; los benchmarks reflejan un rendimiento cercano al azar en varias tareas (ARC-Challenge 24,40 frente a chance 25).
- Riesgo elevado de alucinación y de texto incoherente, especialmente fuera de los dominios del corpus de entrenamiento.
- Contexto de solo 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Entrenamiento exclusivamente en inglés; el comportamiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Requiere `trust_remote_code=True` para cargar código de modelado personalizado, lo que implica ejecutar código del autor; conviene revisar `modeling_minvoid.py` antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial, pero al ser un modelo de investigación sin garantías, no se recomienda para aplicaciones en producción orientadas a usuarios.
- No se documentan sesgos específicos, pero el corpus mixto (light novels, wikitext, instrucciones) puede introducir sesgos de dominio y de estilo.
- No hay soporte documentado de tool calling, agentes ni cuantizaciones GGUF, lo que limita su integración en pipelines estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Sqersters/MinVoid-1.1
- Paper GLA (Grouped Latent Attention): https://arxiv.org/abs/2505.21487
- Paper XSA (Exclusive Self-Attention): https://arxiv.org/abs/2603.09078
- Repositorio de evaluación `lm-evaluation-harness`: no disponible en la información proporcionada
- Open SLM Leaderboard: no disponible enlace directo en la información proporcionada
- Script de ejemplo `run.py`: incluido en el repositorio de Hugging Face
