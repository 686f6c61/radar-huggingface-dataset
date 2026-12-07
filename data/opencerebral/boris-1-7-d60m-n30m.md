# opencerebral/Boris-1.7-D60M-n30M

## Resumen

Boris-1.7-D60M-n30M es un modelo de lenguaje experimental de tipo decoder-only desarrollado por opencerebral, con 116,1 millones de parámetros totales según los pesos en safetensors. Su particularidad es que combina un tronco transformer denso convencional de unos 60 millones de parámetros con una tabla de embeddings de n-gramas de 30 millones de parámetros que se inserta en el flujo residual tras el bloque 2. El objetivo del experimento es responder a una pregunta concreta: ¿rinde 30M de parámetros dedicados a lookup lo mismo que 30M de pesos densos, con un presupuesto fijo de 2.500 millones de tokens y una única RTX 3060 de 12 GB?

El modelo está pensado como banco de pruebas reproducible, no como un asistente de propósito general. El tronco es deliberadamente ortodoxo (10 capas, d=768, GQA con 12 cabezas de consulta y 4 de clave/valor, SwiGLU, RoPE, RMSNorm y embeddings atados) para que la única variable bajo estudio sea la tabla de n-gramas. La tabla se indexa sobre los identificadores literales de los últimos 2 y 3 tokens, con un vocabulario top-K explícito construido sobre el propio corpus, sin hashing.

Es relevante ahora porque documenta con detalle poco habitual un experimento de ablación limpio a pequeña escala: incluye resultados con la tabla intacta y con la tabla desactivada en inferencia, lo que permite cuantificar cuánto depende el modelo entrenado del mecanismo de lookup. Su licencia Apache 2.0 y su tamaño reducido lo hacen fácil de reproducir y auditar, aunque su utilidad práctica fuera de la investigación es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con tabla de embeddings de n-gramas insertada en el flujo residual tras el bloque 2 |
| Parámetros totales | 116.134.108 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (el repo solo distribuye safetensors en bf16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, ~0,5 GB), más config.json y tokenizer.json |
| Tronco | 10 capas, d=768, 12 cabezas de consulta / 4 de clave-valor (GQA), SwiGLU 1920, RoPE, RMSNorm, embeddings atados |
| Parámetros densos (sin embeddings) | 59.981.568 |
| Parámetros de embedding | 25.165.824 (atados con lm_head) |
| Tabla de n-gramas | 468.751 filas × rango 64 + proyección 64→768 = 30.049.216 parámetros |
| Vocabulario | 32.768 tokens (BPE byte-level propio, entrenado sobre el corpus) |
| Tokenizador | BPE byte-level estilo GPT-2, con tramos de dígitos limitados a tres caracteres |

## Arquitectura y entrenamiento

El tronco es un transformer decoder-only estándar de 10 capas con dimensión 768, atención con grouped-query attention (12 cabezas de consulta, 4 de clave-valor), FFN SwiGLU de dimensión intermedia 1920, RoPE y RMSNorm, con embeddings de entrada y salida atados. La innovación está en la tabla de n-gramas: 468.751 filas de rango 64 (281.250 filas de bigramas más 187.500 de trigramas, con una fila compartida para OOV) y una proyección de 64 a 768 dimensiones. La tabla se indexa con los identificadores literales de los últimos 2 y 3 tokens mediante `searchsorted` exacto, sin hashing, con un único gather por posición y sin matmul, de modo que el coste computacional por token apenas varía. La tabla y sus arrays de lookup top-K se almacenan dentro de model.safetensors.

El entrenamiento consumió 2.500 millones de tokens: primero el grueso de Ultra-FineWeb y, en el 15 % final, una fase de anneal con cosmopedia-v2 y fineweb-edu. Se usó un schedule WSD (2 % de warmup, 85 % estable, decaimiento 1-sqrt), optimizador Muon en las proyecciones lineales 2D y AdamW en el resto, con bf16 y `torch.compile`. Fueron 10.172 pasos de 245.760 tokens cada uno, en 22 horas y 37 minutos de reloj. La validación final arrojó pérdida 3,235, perplejidad 25,4 y 1,0012 bits/carácter, con tasas de acierto de la tabla de aproximadamente el 65 % en bigramas y el 21 % en trigramas. El checkpoint es reanudable al byte: estados del optimizador, cursor de datos y todas las fuentes de aleatoriedad se serializan y recuperan.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación codiciosa como ejemplo documentado.
- Razonamiento de sentido común a nivel básico: los resultados en HellaSwag, PIQA, WinoGrande y ARC reflejan un modelo pequeño, no un asistente de razonamiento.
- Aritmética elemental limitada: 36,1 ± 1,5 de precisión en ArithMark-3 frente al 25 de azar.
- Aprendizaje de secuencias locales frecuentes gracias a la tabla de n-gramas, que aporta entre 0,7 y 3,1 puntos en las tareas evaluadas.
- Sin soporte de tool calling ni function calling: no se documenta plantilla de herramientas ni formato de llamadas.
- Sin capacidades de agente ni razonamiento multi-paso: no hay modo de pensamiento ni etiquetas think.
- Sin visión ni audio: el pipeline es exclusivamente text-generation.
- Monolingüe en inglés; el corpus de entrenamiento es íntegramente anglófono.
- No es un checkpoint de `transformers`: requiere el loader propio del repositorio (`loader.py`) para instanciar el modelo, aunque `AutoTokenizer` sí funciona con el tokenizer.json incluido.

## Casos de uso

- Investigación sobre embeddings de n-gramas: reproducir el experimento con la tabla activada y desactivada (`--no-ngram`) para medir la dependencia del modelo entrenado respecto al lookup, usando los checkpoints y el script de evaluación del repo.
- Estudio de ablaciones a pequeña escala: servir como línea base controlada para comparar arquitecturas alternativas con el mismo presupuesto de 2.500 millones de tokens y el mismo hardware (una RTX 3060 de 12 GB).
- Docencia y formación en entrenamiento de LLM: el ciclo completo cabe en 22 horas y 37 minutos en una GPU de consumo, con un checkpoint reanudable al byte que permite demostrar recuperación exacta de estado.
- Pruebas de infraestructura de inferencia: al ser un modelo de 116M parámetros y 0,5 GB, es útil para validar pipelines de carga, tokenización BPE byte-level y generación greedy antes de pasar a modelos mayores.
- Evaluación de tokenizadores: el tokenizador BPE propio de 32.768 tokens, con tramos de dígitos limitados a tres caracteres, sirve para estudiar el efecto de decisiones de tokenización en tareas aritméticas y de sentido común.
- Generación de texto de dominio restringido en inglés para demos y prototipos internos, siempre que se acepte una calidad muy por debajo de modelos de mayor tamaño y un contexto de solo 1024 tokens.

## Benchmarks y rendimiento

Resultados zero-shot declarados por el autor, evaluados con el tokenizador propio del modelo y con el harness validado previamente contra las cifras publicadas de GPT-Neo-125M. La columna "tabla ablacionada" mide el modelo ya entrenado con la tabla desactivada en inferencia; no es un control denso entrenado desde cero.

| Tarea | Métrica | Tabla intacta | Tabla ablacionada | Delta |
|---|---|---|---|---|
| HellaSwag | acc_norm | 31,22 | 30,54 | −0,68 |
| ARC-Easy | acc_norm | 45,88 | 43,77 | −2,11 |
| ARC-Challenge | acc_norm | 26,02 | 22,95 | −3,07 |
| PIQA | acc_norm | 62,57 | 60,55 | −2,02 |
| WinoGrande | acc | 51,07 | 50,12 | −0,95 |
| LAMBADA | acc | 26,66 | 25,33 | −1,33 |
| Pérdida de validación | bits/carácter | 1,0012 | 1,0699 | +0,0687 |

Benchmarks adicionales, solo con la tabla intacta:

| Benchmark | Métrica | Puntuación |
|---|---|---|
| ArithMark-3 | acc_norm | 36,1 ± 1,5 (azar: 25) |
| BananaMind Base Bench 1.1 | Elo | 1022 (54,3 % de precisión) |

Ninguno de estos resultados está verificado de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en bf16 para los pesos (116M de parámetros); con activaciones y overhead de runtime, menos de 1,5 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. El entrenamiento se realizó en una RTX 3060 de 12 GB, que es también un objetivo razonable de inferencia.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660, e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: el repositorio proporciona un loader propio (`loader.py`) y un bucle de generación greedy en PyTorch. No hay clases de `transformers` para el modelo, por lo que vLLM, TGI, llama.cpp y Ollama no son compatibles sin implementar la arquitectura. `AutoTokenizer` sí funciona de forma nativa.
- Latencia y throughput: no disponibles. El autor solo documenta el tiempo de entrenamiento (22 h 37 min para 2.500 millones de tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Boris-1.7-D60M-n30M | 116,1M totales (60M densos + 30M tabla n-gramas) | 1024 | Apache 2.0 | safetensors, loader propio | Experimental; HellaSwag 31,22, ARC-Easy 45,88 |
| GPT-Neo-125M (EleutherAI) | 125M | 2048 | MIT | transformers, GGUF vía terceros | Referencia usada por el autor para validar el harness; sin tabla de n-gramas |
| Pythia-160M (EleutherAI) | 160M | 2048 | Apache 2.0 | transformers, safetensors | Suite de investigación con checkpoints intermedios; sin mecanismo de lookup |

La comparación directa de rendimiento con GPT-Neo-125M o Pythia-160M no está disponible en la información proporcionada: el autor solo menciona que validó el harness contra las cifras publicadas de GPT-Neo-125M, sin reproducirlas en la ficha. La ventaja diferencial de Boris es la reproducibilidad completa del experimento y la ablación de la tabla; su desventaja es la falta de compatibilidad con el ecosistema estándar de inferencia.

## Limitaciones y advertencias

- Modelo de 116M de parámetros: la calidad de generación es baja y no es apto para producción como asistente conversacional.
- Contexto muy corto: 1024 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o RAG con contexto amplio.
- Monolingüe en inglés; no hay evidencia de competencia en castellano ni en otros idiomas.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas, inherente al tamaño y al presupuesto de entrenamiento.
- Sesgos no evaluados: el autor no documenta análisis de sesgo, toxicidad ni filtrado del corpus (Ultra-FineWeb, fineweb-edu, cosmopedia-v2).
- Dependencia de la tabla de n-gramas: la ablación muestra una caída de hasta 3,07 puntos en ARC-Challenge y de 0,069 bits/carácter, lo que indica que parte del rendimiento no proviene del tronco denso.
- Sin soporte en `transformers`, vLLM, TGI, llama.cpp ni Ollama: requiere el loader del repositorio, lo que complica el despliegue y la integración en pipelines existentes.
- Resultados de benchmarks no verificados de forma independiente y declarados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la calidad del modelo hacen desaconsejable cualquier uso en producción real.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): no hay una vía documentada para reducir aún más el footprint ni para ejecutarlo en runtimes ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencerebral/Boris-1.7-D60M-n30M
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Paper de Cosmopedia: https://huggingface.co/papers/2402.09739
- Paper de FineWeb: https://huggingface.co/papers/2406.17557
- Repositorio del tokenizador GPT-2 byte-level (referencia del esquema): https://github.com/openai/gpt-2
- Repositorio de Muon (optimizador): https://github.com/KellerJordan/Muon
