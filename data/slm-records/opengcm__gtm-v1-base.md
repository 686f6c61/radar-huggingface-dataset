# SLM-Records/OPENGCM__GTM-v1-base

## Resumen

GTM-v1-base (Generative Testing Model) es un modelo de lenguaje de tipo GPT decoder-only desarrollado por SLM-Records dentro del proyecto OpenGCM. Se entrenó desde cero sobre una única GPU RTX Pro 6000 con aproximadamente 2,95 mil millones de tokens procedentes de corpus abiertos de web, contenido educativo y matemáticas. Es un modelo base de investigación, no ajustado a instrucciones ni orientado a chat.

Con unos 101,6 millones de parámetros efectivos en la arquitectura (133,9 millones contabilizados en los pesos del Hub, incluyendo embeddings y cabeza de salida), 14 capas, 10 cabezas de atención y una dimensión de embedding de 640, el modelo ocupa un nicho de SLM (small language model) experimental. Su contexto es de 1024 tokens y utiliza el tokenizador BPE de GPT-2 de tiktoken con un vocabulario de 50.257 entradas.

Su relevancia radica en que documenta un pipeline completo de preentrenamiento reproducible en hardware de gama workstation: mezcla de datos abiertos, optimizador híbrido Muon + AdamW y evaluación por likelihood-scoring frente a una reproducción de GPT-2 (124M). No está pensado para producción, sino como referencia educativa y de investigación sobre entrenamiento eficiente de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanoGPT, con atención de producto escalar escalada fusionada de PyTorch (kernel flash-attention) |
| Parametros totales | 101,6 M efectivos según la model card; 133.914.880 contabilizados en los metadatos del Hub (embeddings y cabeza con pesos atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 para los contenidos del repositorio (pesos, `model.py` y README); los datasets de entrenamiento conservan sus licencias propias |
| Formato de pesos | safetensors (fp32); requiere `model.py` incluido en el repositorio, no es compatible con `AutoModel` de transformers |

## Arquitectura y entrenamiento

El modelo sigue un diseño nanoGPT: 14 capas, 10 cabezas de atención, dimensión de embedding de 640 y pesos atados entre embedding de entrada y cabeza de salida. Emplea la función `scaled_dot_product_attention` fusionada de PyTorch y el tokenizador `tiktoken` con la codificación GPT-2 (vocabulario de 50.257 tokens, sin tokenizador propio). El entrenamiento se realizó con autocast en bf16 y los pesos se publicaron en fp32.

Se entrenó durante 30.000 pasos con batch efectivo de 96 y contexto de 1024, lo que suma aproximadamente 2,95 mil millones de tokens vistos. La mezcla de datos, transmitida en streaming mediante `datasets` de Hugging Face y tokenizada al vuelo, fue: FineWeb-Edu (sample-10BT) al 45 %, Cosmopedia-v2 al 30 %, FineMath (finemath-4plus) al 15 % y FineWeb (sample-10BT) al 10 %. Se excluyó deliberadamente cualquier corpus de código (The Stack v2, StarCoderData, the-stack-smol) porque todos los repositorios de BigCode están sujetos a aceptación de términos en Hugging Face. El optimizador fue híbrido: Muon para matrices de pesos bidimensionales y AdamW para embeddings, layernorms y sesgos.

## Capacidades

- Generación y continuación de texto en inglés: el modelo completa prompts dado que es un modelo base sin ajuste de instrucciones.
- Razonamiento y respuesta a preguntas de opción múltiple únicamente en formato de likelihood-scoring (comparación de pérdida por token entre candidatos), no en generación libre fiable.
- Capacidad matemática limitada derivada del 15 % de FineMath en la mezcla de entrenamiento; no se documentan evaluaciones específicas.
- Sin capacidad de código funcional: no se incluyó datos de código, aunque puede generar texto con forma de código.
- Sin tool calling, sin function calling y sin soporte de agentes.
- Sin capacidades multimodales (ni visión ni audio).
- Modelo monolingüe en inglés.
- Sin modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación sobre preentrenamiento eficiente: sirve como referencia reproducible para estudiar el efecto del optimizador Muon + AdamW en modelos de ~100 M de parámetros entrenados en una sola GPU.
- Experimentos académicos de scaling laws: con 2,95 B de tokens y 101,6 M de parámetros, encaja en curvas de escalado de presupuesto reducido y permite validar recetas de mezcla de datos (FineWeb-Edu, Cosmopedia, FineMath).
- Evaluación de módulos de likelihood-scoring: su uso previsto en los benchmarks publicados (comparar pérdida por token entre respuestas candidatas) lo hace adecuado para probar pipelines de evaluación sin muestreo.
- Base para fine-tuning de instrucciones: al ser un modelo base con licencia Apache 2.0 y pesos en safetensors, puede servir como punto de partida para experimentos de SFT o DPO a pequeña escala.
- Docencia y formación: ejemplo didáctico completo de arquitectura GPT, tokenización BPE y generación con penalización de repetición usando un `model.py` explícito.
- Pruebas de infraestructura de inferencia en PyTorch puro: útil para validar scripts de carga de safetensors, gestión de contexto de 1024 tokens y generación con `top_k`, `temperature` y `repetition_penalty`.
- Experimentos de generación con penalización de repetición: permite estudiar y mitigar bucles de repetición en modelos base pequeños con temperatura baja o decodificación greedy.

## Benchmarks y rendimiento

Evaluación por likelihood-scoring con 200 ejemplos por benchmark, sobre el checkpoint final en el paso 30.000 (~2,95 B de tokens vistos):

| Benchmark | GTM-v1-base | GPT-2 (124M) | Baseline aleatorio |
|---|---|---|---|
| HellaSwag | 32,0 % | ~28-29 % | 25 % |
| ARC-Easy | 42,5 % | ~39,2 % | ~25 % |
| ARC-Challenge | 26,0 % | ~22,5 % | ~25 % |

Las cifras de GPT-2 (124M) provienen de una reproducción desde cero verificada contra la evaluación oficial. El autor advierte explícitamente que estos resultados deben leerse como una superación de una línea base de 2019 en unos pocos benchmarks de opción múltiple cerrada, no como una equivalencia general con GPT-2: la calidad de generación libre, el anclaje factual y el comportamiento fuera de esos formatos no se han comparado rigurosamente.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp32 de 133,9 M de parámetros, el modelo ocupa aproximadamente 0,54 GB solo en pesos; con KV cache para 1024 tokens (14 capas, 10 cabezas, cabeza de 64) el consumo adicional es reducido, por debajo de 0,1 GB en bf16. En la práctica, el modelo cabe con holgura en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: cualquier GPU moderna de consumo es suficiente; la RTX Pro 6000 se usó para entrenar, pero la inferencia funciona en GPUs de gama media-baja.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPUs integradas con al menos 2-4 GB de memoria disponible.
- Opciones de despliegue: al ser un modelo PyTorch puro con `model.py` propio, no es compatible directamente con vLLM, TGI ni `AutoModel` de transformers. La ruta soportada es cargar los safetensors con `safetensors.torch.load_file` y ejecutar `model.generate` en PyTorch. No se documentan versiones GGUF ni integración con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la información publicada. Se puede esperar una inferencia muy rápida por el tamaño reducido, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GTM-v1-base | ~101,6 M efectivos (133,9 M en Hub) | 1024 | Apache 2.0 | PyTorch propio (`model.py`) | Entrenado con ~2,95 B tokens en una sola GPU con Muon + AdamW |
| GPT-2 (124M) | 124 M | 1024 | MIT (pesos de OpenAI) | Transformers, llama.cpp, GGUF | Entrenado con ~40 B tokens en cluster; referencia en los benchmarks del autor |
| SmolLM-135M | 135 M | 8192 | Apache 2.0 | Transformers, llama.cpp, GGUF | Entrenado con más tokens y contexto mayor; no aparece evaluado en la información disponible |

Los únicos datos comparativos publicados por el autor son frente a GPT-2 (124M): GTM-v1-base supera a GPT-2 en HellaSwag (32,0 % frente a ~28-29 %), ARC-Easy (42,5 % frente a ~39,2 %) y ARC-Challenge (26,0 % frente a ~22,5 %), pese a haberse entrenado con aproximadamente una quinceava parte de los tokens.

## Limitaciones y advertencias

- No es un modelo ajustado a instrucciones: no sigue instrucciones ni responde preguntas en formato conversacional; solo continúa texto.
- Sin recuperación factual fiable: el autor documenta que ante "The capital of France is" el modelo no produce consistentemente "Paris" y puede generar contenido fluido pero inventado.
- Sin capacidad de código: no se incluyó datos de código en el entrenamiento, por lo que puede producir texto con forma de código pero no código funcional.
- Tendencia a la repetición: la generación greedy o con temperatura baja puede caer en bucles o fijarse en plantillas (listas numeradas, rellenar huecos); se recomienda penalización de repetición (el ejemplo oficial usa 1.3).
- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Modelo monolingüe en inglés; no hay soporte para castellano ni otros idiomas.
- Licencia Apache 2.0 sobre los contenidos del repositorio, pero los datasets subyacentes (FineWeb, FineWeb-Edu, Cosmopedia, FineMath) conservan sus propias licencias, lo que puede afectar a usos comerciales o redistribuciones.
- No es un modelo de producción: el autor lo describe como modelo de investigación y afición, sin garantías de comportamiento fuera de los benchmarks evaludados.
- Requiere el archivo `model.py` del repositorio para cargar los pesos; no funciona con la API estándar de transformers ni con servidores de inferencia habituales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/OPENGCM__GTM-v1-base
- Datasets de entrenamiento citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- https://huggingface.co/datasets/HuggingFaceTB/finemath
- https://huggingface.co/datasets/HuggingFaceFW/fineweb
- No se encontraron papers, blogs ni demos adicionales en la información proporcionada.
