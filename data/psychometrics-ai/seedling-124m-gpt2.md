# psychometrics-ai/seedling-124m-gpt2

## Resumen

Seedling-124m-gpt2 es un modelo de lenguaje autoregresivo de 124,5 millones de parámetros desarrollado por psychometrics-ai, una iniciativa centrada en investigación psicométrica sobre modelos de lenguaje. Se trata de un transformer decoder de arquitectura GPT-2 clásica (12 capas, 768 dimensiones de embedding, 12 cabezas de atención, contexto de 1.024 tokens) entrenado sobre 20.000 millones de tokens en inglés procedentes de FineWeb y FineWeb-Edu.

El modelo forma parte de la suite Seedling, un experimento controlado que compara arquitecturas de lenguaje manteniendo constantes el tokenizador, el orden de los datos y la semilla aleatoria (1974) entre todos los modelos de la familia. El objetivo principal es estudiar cómo emergen patrones de respuesta a ítems de tests psicológicos durante el preentrenamiento y cómo varían según la arquitectura.

Su relevancia radica en el valor científico del conjunto de checkpoints: la rama principal contiene el checkpoint final (20B), pero el repositorio conserva 11 revisiones intermedias (desde inicialización hasta 20B) que permiten trazar la evolución del comportamiento del modelo a lo largo del entrenamiento. No es un modelo orientado a producción, sino una herramienta de estudio reproducible con licencia MIT y coste de entrenamiento documentado (76,38 USD en una A100-80GB durante 34,41 horas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo GPT-2 (atención multi-cabeza con embeddings posicionales aprendidos) |
| Parametros totales | 124.475.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; admite cuantización estándar con llama.cpp o similares, aunque no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un GPT-2 decoder con 12 capas, dimensión de embedding de 768, 12 cabezas de atención (12 cabezas de clave/valor, sin GQA) y embeddings posicionales aprendidos. El tokenizador es un BPE a nivel de byte, compartido por toda la suite Seedling y entrenado sobre OpenWebText. No incorpora innovaciones modernas como RoPE, atención lineal, GQA ni decodificación especulativa; se trata deliberadamente de una arquitectura canónica y sencilla para servir de línea base controlada.

El entrenamiento consumió 20.000 millones de tokens mezclados al 50% entre FineWeb y FineWeb-Edu, en 76.293 pasos de 262.144 tokens cada uno. Se usó AdamW con weight decay de 0,1, betas 0,9 y 0,95, warmup lineal hasta 0,0006 durante 200 pasos y decaimiento coseno hasta 0,00006. No hay reportes de RLHF, DPO ni instrucción tuning: es un modelo puramente preentrenado. La pérdida de validación final es 3,150 y la perplejidad 23,336. Se conservan 11 checkpoints (0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B y 20B) como ramas del repositorio, y el estado final completo para continuar el entrenamiento está en un repositorio separado.

## Capacidades

- Generación de texto autoregresiva en inglés tras un prompt, sin modo chat ni plantilla de instrucciones.
- Continuación de secuencias y modelado de lenguaje; puntuaciones razonables en tarea de siguiente elemento en una secuencia (72,7%) y gramaticalidad BLiMP (81,2%).
- Comprensión superficial de frases: LAMBADA 32,4%, PIQA 67,0%, ARC-Easy 53,0%.
- Capacidad aritmética muy limitada: 0% en la tabla del 9, 11,7% en matemáticas escritas y 36,7% en respuesta elegida entre opciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües: únicamente inglés.
- Sin visión, audio, modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación psicométrica comparada: servir como línea base de arquitectura GPT-2 frente a otros modelos de la suite Seedling (Mamba, híbridos, etc.) con datos y semillas idénticos, para aislar el efecto de la arquitectura en los patrones de respuesta a ítems de tests psicológicos.
- Análisis de dinámica de entrenamiento: usar los 11 checkpoints para estudiar en qué punto del preentrenamiento emergen determinadas habilidades o sesgos, cargando cada revisión mediante el parámetro `revision` de Transformers.
- Estudio de reproducibilidad: replicar experimentos de scaling y pérdida con un coste de cómputo mínimo (34,41 horas en una A100-80GB) y validar que las métricas documentadas se reproducen (WikiText-2 = 0,956 bits por byte).
- Generación de texto libre para tareas de evaluación automatizada: emplear el modelo como generador de continuaciones en pruebas de coherencia gramatical (BLiMP) o como referencia en evaluciones de modelos más grandes.
- Docencia y formación: ejemplo práctico de entrenamiento completo de un transformer desde cero con código público, hiperparámetros documentados y curva de pérdida publicada.
- Ejección de pipelines de evaluación de sesgos: al ser ligero (124M) y de descarga rápida, puede incluírse en baterías de benchmarks en CI con CPU, aunque no está cuantizado oficialmente.

## Benchmarks y rendimiento

El autor publica los siguientes resultados para el checkpoint final (20B):

| Tarea | Shots | Ítems | Exactitud |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matemáticas graduadas, escritas | 3 | 60 | 11,7% |
| Matemáticas graduadas, elegidas | 3 | 60 | 36,7% |
| Siguiente en una secuencia | 3 | 33 | 72,7% |
| Siguiente primo | 3 | 21 | 14,3% |
| Gramática (BLiMP) | 0 | 3.350 | 81,2% |
| Última palabra (LAMBADA) | 0 | 500 | 32,4% |
| Final de historia (HellaSwag, ActivityNet) | 0 | 500 | 41,2% |
| Sentido físico (PIQA) | 0 | 500 | 67,0% |
| Ciencia (ARC-Easy) | 0 | 500 | 53,0% |

WikiText-2 (62 artículos, zero-shot): 0,956 bits por byte. Perplejidad de validación: 23,336. El modelo card incluye una figura comparativa frente a dos tamaños de GPT-2, SmolLM2 y Pythia en WikiText-2 y las nueve pruebas de exactitud, pero los valores numéricos de esa comparación no están tabulados en el texto proporcionado.

## Requisitos de hardware

- Inferencia en float32: aproximadamente 0,5 GB de pesos (124,5M × 4 bytes) más overhead de activaciones; cómodo en CPU.
- Inferencia en float16/bf16: aproximadamente 0,25 GB de pesos; cabe en cualquier GPU consumer, incluidas GTX 1060 6GB, RTX 2060, RTX 3060 y superiores.
- Inferencia cuantizada a 8 bits o 4 bits (vía llama.cpp o bitsandbytes, no documentada oficialmente): menos de 0,15 GB, apta para Raspberry Pi y dispositivos embebidos.
- GPU recomendadas: ninguna específica para inferencia; el entrenamiento original usó 1 × NVIDIA A100-SXM4-80GB (34,41 horas, coste estimado 76,38 USD).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), Text Generation Inference (el modelo tiene tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se convierte a GGUF, aunque el autor no publica versiones GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| seedling-124m-gpt2 | 124,5M | 1.024 | MIT | Preentrenado en 20B tokens, 11 checkpoints, comparativa con GPT-2, SmolLM2 y Pythia publicada en figura |
| GPT-2 (124M) | 124M | 1.024 | MIT | Línea base canónica; entrenado con WebText (~40GB) |
| SmolLM2 (135M) | 135M | 2.048 (según variante) | Apache 2.0 | Modelo pequeño moderno con datos curados |
| Pythia (70M/160M) | 70M/160M | 2.048 | Apache 2.0 | Suite de estudio de scaling con checkpoints intermedios |

Los valores numéricos de rendimiento de estos modelos frente a seedling-124m-gpt2 no están tabulados en la información proporcionada; el modelo card solo muestra una figura comparativa sin cifras.

## Limitaciones y advertencias

- Modelo puramente preentrenado, sin instrucción tuning ni alineación: genera texto incoherente, sesgado o incorrecto con facilidad.
- Riesgo elevado de alucinación; no debe usarse en producción para tareas de conocimiento factual.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado solo en inglés y sobre datos web; los sesgos de género, raza y culturales de FineWeb/FineWeb-Edu están presentes.
- Las respuestas a ítems psicológicos no demuestran rasgos humanos ni están validadas para evaluar a personas; cualquier uso clínico o de selección de personal es inapropiado.
- La licencia MIT permite uso comercial, pero el modelo no está diseñado ni validado para ello.
- Los benchmarks de matemáticas y razonamiento son muy bajos (0% en la tabla del 9, 11,7% en matemáticas escritas); no es adecuado para cálculo.
- No se han publicado conversiones oficiales a GGUF ni cuantizaciones validadas por el autor; el tamaño del repositorio (5,5 GB) se debe a los múltiples checkpoints, no a un único modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2
- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Colección completa Seedling: https://huggingface.co/collections/psychometrics-ai/the-seedling-suite
- Código fuente y de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/gpt2
- Web del proyecto: https://psychometrics.ai/
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb (Penedo et al., 2024): https://arxiv.org/abs/2406.17557
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
