# rasheq/mini-gpt-30m

## Resumen

mini-gpt-30m (v2) es un modelo de lenguaje causal de 32 millones de parámetros desarrollado por Mohamed Rasheq, entrenado desde cero en PyTorch sobre 2.000 millones de tokens de inglés. Forma parte del proyecto mini-gpt, en el que el tokenizador, la arquitectura, el pipeline de datos, el bucle de entrenamiento y las pruebas están escritos íntegramente desde cero. Es un modelo base (no instruction-tuned): continúa texto, no sigue instrucciones.

La versión v2 incorpora dos mejoras de atención inspiradas en Qwen3.5 —QK-norm (RMSNorm sobre queries y keys antes de RoPE) y una compuerta de salida por cabeza (`sigmoid(gate(x))`)— manteniendo el mismo dataset y presupuesto de entrenamiento. Con ello reduce la pérdida de validación en FineWeb-Edu de 3,004 a 2,946 y en TinyStories de 1,382 a 1,342, alcanzando la pérdida final de v1 con aproximadamente un 31 % menos de tokens (1,37B frente a 2B).

Su relevancia es fundamentalmente educativa y de investigación: es un baseline rápido, reproducible y de licencia MIT para experimentar con tokenizadores, mezclas de datos, diseños de atención y evaluación, con un contexto muy limitado de 512 tokens y sin capacidades de instrucción ni de hechos fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GPT), entrenado desde pesos aleatorios |
| Parametros totales | 31.991.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32); el repo incluye además exportación ONNX |

Detalles adicionales de arquitectura: 8 capas, ancho 512, 8 cabezas de atención; RoPE para posiciones, feed-forward SwiGLU, RMSNorm, QK-norm, compuerta de salida de atención, embeddings de entrada y salida compartidos (tied) y sin sesgos (no biases). Tokenizador byte-level BPE de 8.192 tokens (id 8191 = `<|endoftext|>`), entrenado desde cero. Tamaño del repo: 0,5 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal estándar con 8 capas de ancho 512 y 8 cabezas. Sobre la base de RoPE, SwiGLU, RMSNorm y embeddings compartidos, v2 añade QK-norm (normalización RMSNorm de queries y keys por cabeza antes de aplicar RoPE, para mantener las puntuaciones de atención en un rango estable) y una compuerta de salida por cabeza que multiplica la respuesta de cada cabeza por `sigmoid(gate(x))` antes de concatenarlas.

El entrenamiento se realizó sobre 2.000 millones de tokens de inglés procedentes de HuggingFaceFW/fineweb-edu y roneneldan/TinyStories. No se documenta RLHF, DPO ni ningún ajuste posterior: es un modelo base puro. La selección de diseño de v2 se hizo con ejecuciones cortas de 200M de tokens frente a un baseline propio, con una diferencia entre semillas de 0,006 tratada como ruido. QK-norm (0,038 de pérdida menor) y la compuerta de salida (0,041 de pérdida menor) se adoptaron; GQA (0,043 peor en solitario), RoPE parcial al 25 %, capas híbridas con Gated DeltaNet (0,038 peor y 38 % más lento a 512 tokens), atención totalmente lineal (0,210 peor) y predicción multi-token (0,008 mejor pero 17 % más lento) se descartaron.

## Capacidades

- Generación de texto en inglés por continuación de contexto (modelo base, sin instrucciones).
- Razonamiento lingüístico básico: puntuación de 76,24 % de accuracy en BLiMP, lo que indica cierta sensibilidad a fenómenos gramaticales.
- Comprensión de sentido común limitada: ARC-Easy 40,24 %, PIQA 58,54 %, HellaSwag 27,58 %, WinoGrande 51,46 % (accuracy normalizada o accuracy según el benchmark).
- Predicción de la siguiente palabra en contexto: LAMBADA 24,01 % de accuracy.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- Multilingüismo: únicamente inglés.
- No incluye ajuste de instrucciones ni de seguridad.

## Casos de uso

- Docencia y aprendizaje de LLM: el proyecto permite seguir de principio a fin cómo se construye, entrena y evalúa un modelo desde cero (tokenizador, datos, bucle de entrenamiento y tests), con código abierto en GitHub.
- Baseline de investigación en tokenizadores: al usar un BPE byte-level de 8.192 tokens entrenado desde cero, sirve para comparar el efecto de distintos vocabularios y reglas de tokenización sobre la pérdida de validación en FineWeb-Edu y TinyStories.
- Experimentos de mezcla de datos: con 2B de tokens y pérdida de validación documentada (2,946 en FineWeb-Edu, 1,342 en TinyStories), es un punto de partida rápido para medir el impacto de cambiar proporciones de datasets.
- Estudio de diseño de atención: la model card documenta comparativas controladas de QK-norm, compuerta de salida, GQA, RoPE parcial, capas híbridas y atención lineal a 200M de tokens, lo que lo convierte en una referencia reproducible para probar variantes arquitectónicas.
- Punto de partida para fine-tuning: al ser un modelo base pequeño (32M parámetros) y con licencia MIT, se puede ajustar en una sola GPU consumer para tareas concretas de continuación de texto o clasificación.
- Demostración en navegador: el Space oficial (huggingface.co/spaces/rasheq/mini-gpt) ejecuta el modelo en el navegador, útil para talleres y demostraciones sin infraestructura.
- Evaluación rápida de pipelines: su tamaño reducido permite ejecutar benchmarks como BLiMP, ARC-Easy, PIQA, HellaSwag, LAMBADA o WinoGrande en minutos, como test de humo de un harness de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (zero-shot, text generation; no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| BLiMP | accuracy | 76,24 |
| ARC-Easy (test) | acc_norm | 40,24 |
| PIQA (validation) | acc_norm | 58,54 |
| HellaSwag (validation) | acc_norm | 27,58 |
| LAMBADA (OpenAI, test) | accuracy | 24,01 |
| WinoGrande (validation) | accuracy | 51,46 |

Comparativa v1 frente a v2 declarada por el autor:

| Metrica | v1 (model 7) | v2 |
|---|---:|---:|
| Parametros | 29,9M | 32,0M |
| Perdida de validacion, FineWeb-Edu | 3,004 | 2,946 |
| Perdida de validacion, TinyStories | 1,382 | 1,342 |
| LAMBADA | 22,1 % | 24,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento, código o matemáticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 31.991.296 parámetros en float32, lo que supone aproximadamente 128 MB de pesos; con overhead de activaciones y contexto de 512 tokens, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en CPU y en GPUs consumer de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU.
- Opciones de despliegue: PyTorch con safetensors y el script `generate.py` incluido en el repo; exportación ONNX disponible en el repo; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI (el formato publicado es safetensors float32, no GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Por tamaño y naturaleza (modelo base pequeño entrenado desde cero en inglés), las alternativas habituales de la misma categoría serían modelos tipo GPT-2 pequeño o Pythia-70M, pero no se dispone de sus cifras en esta ficha para una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mini-gpt-30m (v2) | 32,0M | 512 | MIT | Hugging Face (rasheq/mini-gpt-30m) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue comandos ni mantiene conversaciones; solo continúa texto.
- Riesgo alto de alucinación: el propio autor advierte que el inglés es fluido pero los hechos no son fiables; no debe usarse donde la corrección factual importe (respuestas, consejo, material educativo).
- Contexto muy limitado: 512 tokens, insuficiente para documentos largos, conversaciones multi-turno o tareas de recuperación.
- Solo inglés: no soporta castellano ni otros idiomas.
- Rendimiento bajo en tareas de sentido común y comprensión: HellaSwag 27,58 %, LAMBADA 24,01 %, ARC-Easy 40,24 %.
- Sin ajuste de seguridad: puede generar contenido inapropiado o sesgado; los sesgos concretos no están documentados.
- No apto para sistemas en producción según el propio autor (out of scope).
- Licencia MIT: permite uso comercial, pero la calidad del modelo hace inviable su uso comercial en la práctica.
- Los benchmarks del model-index están declarados por el autor y marcados como no verificados.
- No se documentan versiones cuantizadas (GGUF, int8, etc.) ni soporte en motores de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasheq/mini-gpt-30m
- Repositorio de código (entrenamiento, datos y evaluación): https://github.com/Mohamedrasheq/mini-gpt
- Demo en vivo (Space en el navegador): https://huggingface.co/spaces/rasheq/mini-gpt
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
