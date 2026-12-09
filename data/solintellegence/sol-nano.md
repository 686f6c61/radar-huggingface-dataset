# solintellegence/sol-nano

## Resumen

Sol Nano es un modelo de lenguaje causal de 2,9 millones de parámetros (2.895.188 exactos) desarrollado por solintellegence, el miembro más pequeño de la familia Sol Lite. Se entrenó desde cero sobre 5.000 millones de tokens con el objetivo de explorar arquitecturas compactas y eficientes para modelado de lenguaje, con un sesgo claro hacia contenido matemático y científico. Utiliza una implementación propia, `SolForCausalLM`, que combina atención causal con grouped query heads, RoPE y normalización QK, junto con un mecanismo de memoria denominado TN-Gram.

La relevancia del modelo no reside en su rendimiento absoluto, sino en su planteamiento arquitectónico: diez bloques transformer almacenados que se aplican catorce veces mediante recurrencia y condicionamiento de bucle, un tokenizador de solo 1.024 entradas y un componente de memoria TN-Gram de 209.748 parámetros que factoriza patrones locales de órdenes 2 a 5. Es un experimento de investigación sobre eficiencia paramétrica y mezcla de datos, no un modelo listo para producción.

El checkpoint es únicamente de continuación de texto: no ha pasado por ajuste por instrucciones ni por RLHF, y sus evaluaciones miden verosimilitud en tareas de elección múltiple, no calidad conversacional ni resolución fiable de problemas en formato libre. Requiere CUDA, Triton y FlexAttention para ejecutarse, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con recurrencia de bloques y memoria TN-Gram (`SolForCausalLM`) |
| Parametros totales | 2.895.188 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP32), con codigo Python propio (`modeling_sol_lite.py`) y tokenizador `tokenizers` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal con un ancho oculto de 128, FFN de 536 y un vocabulario de solo 1.024 tokens. La innovación principal es la reutilización de bloques: diez bloques transformer almacenados se aplican catorce veces mediante recurrencia y condicionamiento de bucle, lo que aumenta la profundidad efectiva sin incrementar el número de parámetros. La atención es causal con grouped query heads (4 cabezas de consulta y 2 de clave-valor), RoPE y normalización QK. La cabeza de salida comparte los embeddings de tokens. Además, incorpora un módulo TN-Gram de 209.748 parámetros que factoriza patrones locales de órdenes 2 a 5.

El entrenamiento se realizó sobre 5.000 millones de tokens en una única GPU RTX PRO 6000 Blackwell Server Edition, con AdamW fusionado, cómputo en BF16 y estados del optimizador en FP32. Cada actualización cubrió 512 secuencias de 512 tokens, con un total de 19.074 actualizaciones y un pico de learning rate de 0,001 bajo un schedule WSD (2% de warmup lineal, 90% constante y 10% de decaimiento lineal final). La mezcla de datos evolucionó en tres fases: una fase inicial dominada por FineWeb-Edu (65%), una fase principal con más peso matemático (FineMath 20%, OpenWebMath 12%) y una fase final aún más especializada (FineMath 30%, OpenWebMath 20%), con umbrales mínimos de calidad de 3,5 en FineWeb-Edu y 4,5 en FineMath. Se usaron PyTorch 2.11.0+cu130 y Triton 3.6.0.

## Capacidades

- Generación de texto por continuación de secuencia (modelado de lenguaje causal).
- Razonamiento aritmético básico, entrenado explícitamente con datos matemáticos y procedimentales.
- Capacidad limitada de código, con un 4% de la mezcla procedente de CoRNStack Python.
- Conocimiento científico elemental por la inclusión de texto de ciencias físicas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso orientado a agentes.
- Capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento explícito, visión ni audio.
- No ha sido ajustado por instrucciones, por lo que no mantiene formato conversacional.

## Casos de uso

- Investigación sobre eficiencia paramétrica: sirve como banco de pruebas para estudiar cómo la recurrencia de bloques y la memoria TN-Gram afectan al modelado de lenguaje con menos de 3 millones de parámetros.
- Estudio de tokenizadores reducidos: con un vocabulario de 1.024 entradas, permite analizar el compromiso entre longitud de secuencia y granularidad léxica en contextos de 512 tokens.
- Experimentos de mezcla de datos: su registro de entrenamiento por fases documenta cómo variar la proporción de datos matemáticos y web afecta a métricas de elección múltiple, útil para replicar metodologías de curriculum learning.
- Prototipado de continuación de texto en dominios acotados: puede completar frases cortas de temática matemática o científica dentro de su ventana de 512 tokens, siempre con supervisión humana.
- Docencia y divulgación: un modelo de 2,9M de parámetros que cabe en cualquier GPU moderna es un ejemplo didáctico manejable para explicar atención, RoPE, GQA y reutilización de bloques.
- Pruebas de infraestructura de inferencia: al requerir CUDA, Triton y FlexAttention, resulta útil para validar pipelines de despliegue con kernels personalizados antes de escalar a modelos mayores.
- Evaluación de metodologías de benchmark: sus resultados con LM Evaluation Harness 0.4.12 y ArithMark-3.0 permiten reproducir y auditar protocolos de evaluación zero-shot en modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Ejemplos | Precision normalizada |
|---|---:|---:|
| HellaSwag | 10.042 | 28,40% |
| ARC-Easy | 2.376 | 32,07% |
| ARC-Challenge | 1.172 | 21,16% |
| PIQA | 1.838 | 53,92% |
| ArithMark-3 | 1.000 | 33,80% |

Puntuación en el Axiomic Labs Open SLM Intelligence Index: 6,0684. La evaluación se realizó con LM Evaluation Harness 0.4.12 y el conjunto oficial ArithMark-3.0, en float32, contexto de 512 tokens y PyTorch 2.14.0+cu130. Axiomic Labs no ha verificado estos resultados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 MB para los pesos en FP32 (11.591.920 bytes), más overhead de activaciones y kernels; en la práctica, cualquier GPU con 1 GB o más es suficiente.
- GPU recomendadas: el autor entrenó en una RTX PRO 6000 Blackwell Server Edition; para inferencia basta una GPU NVIDIA con soporte CUDA y Triton.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU NVIDIA moderna (RTX 20xx en adelante) siempre que se disponga de CUDA y Triton.
- Requisito crítico: el código proporcionado exige CUDA, Triton y FlexAttention; no funciona en CPU ni en entornos sin estos componentes.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza cargando `modeling_sol_lite.py` con PyTorch y safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Sol Nano | 2,9M | 512 | No disponible | Continuación de texto, requiere CUDA/Triton, solo inglés |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Modelo pequeño de Hugging Face, ampliamente soportado en llama.cpp y transformers |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | Entrenado con 3 billones de tokens, con versiones ajustadas por instrucciones |
| GPT-2 small | 124M | 1.024 | MIT | Referencia histórica de modelado de lenguaje, disponible en múltiples runtimes |

No se dispone de datos de benchmarks comparables directamente con estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No ha sido ajustado por instrucciones: no responde a preguntas ni sigue instrucciones de forma fiable; solo continúa texto.
- Alto riesgo de alucinación y de respuestas incorrectas, reconocido explícitamente por el autor.
- Ventana de contexto muy reducida (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo soporta inglés.
- Vocabulario de 1.024 tokens: las secuencias se alargan mucho y la cobertura léxica es muy limitada.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Dependencia de CUDA, Triton y FlexAttention: no es portable a CPU ni a muchos entornos de inferencia estándar.
- Los benchmarks son de elección múltiple y no miden calidad generativa ni razonamiento libre.
- Resultados no verificados de forma independiente por Axiomic Labs.
- Sesgos conocidos: no documentados en la información disponible, pero al entrenarse principalmente con FineWeb-Edu y datos matemáticos, es probable que refleje los sesgos de esas fuentes.
- No incluye estado del optimizador ni herramientas de cuantización publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solintellegence/sol-nano
- Metodología del leaderboard Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/blob/main/index.html
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset CoRNStack Python: https://huggingface.co/datasets/nomic-ai/cornstack-python-v1
