# red-pill-eninger/Loki-231M

## Resumen

Loki-231M es un modelo de lenguaje base de 231 millones de parámetros entrenado desde cero por un único desarrollador (red-pill-eninger) como proyecto personal. Se trata de un transformer de arquitectura Llama con 16 capas y dimensión oculta de 1024 (según la nomenclatura del repositorio del autor, d1024_L16), entrenado sobre 4.600 millones de tokens procedentes de una muestra de FineFineWeb (m-a-p/FineFineWeb-sample). El entrenamiento se realizó íntegramente en dos GPU AMD de consumo (RX 9070 XT, 16 GB) con ROCm, empleando un entrenador propio escrito en PyTorch y Triton, y requirió 47 GPU-horas.

El modelo es relevante no por su rendimiento absoluto, sino como caso práctico de entrenamiento reproducible y de bajo coste en hardware de consumo fuera del ecosistema NVIDIA. Su utilidad queda restringida a tareas de continuación de texto en inglés y como objeto de estudio de metodología de entrenamiento a pequeña escala (optimizador Muon, kernels de Triton, DDP).

No dispone de ajuste por instrucciones ni de modo conversacional: es un modelo de continuación de texto puro. El contexto está limitado a 1024 tokens y el autor advierte explícitamente que el modelo conoce muy pocos hechos y escribe código deficiente. Requiere anteponer el token `<|bos|>` (id 49152) a cada secuencia; sin él, el modelo degrada su perplejidad en 2,9 nats.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (d_model 1024, 16 capas) |
| Parametros totales | 230.727.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no documenta cuantizaciones GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,5 GB (archivo de pesos de 461 MB) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Llama con 16 capas y dimensión 1024, según la convención de nombres del repositorio del autor (`d1024_L16_muon`). Fue entrenado desde cero con un entrenador propio en PyTorch y Triton, con tres kernels de Triton escritos a mano, optimizador Muon y configuración DDP. La elección de arquitectura se realizó mediante un sondeo de throughput entre 12 candidatos.

El entrenamiento consumió 4.600 millones de tokens de una muestra de FineFineWeb (corpus web de 5,29B tokens) y tardó 47 horas de GPU en dos AMD RX 9070 XT de 16 GB con ROCm. Se realizaron 184 evaluaciones de validación durante el entrenamiento con una MFU sostenida del 42 %. No hubo fases de SFT, RLHF ni DPO: el modelo es exclusivamente preentrenado. El código, los kernels y los ficheros de evaluación están en el repositorio del autor (el enlace publicado en la model card contiene un marcador `REPLACE_ME` y no está operativo tal cual).

## Capacidades

- Generación y continuación de texto en inglés, sin instrucciones ni plantilla de chat.
- Razonamiento formal limitado: gramática inglesa a un nivel cercano a modelos mucho mayores (BLiMP 79,67 %).
- Sin capacidad de código fiable: 2,02 bits por byte en Python frente a 0,98 en páginas web.
- Sin conocimiento factual fiable: EWoK 53,08 % (azar 50 %) y MMLU 25,12 % (azar).
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multimodales (ni visión ni audio).
- Tokenizador con tokens especiales `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|unk|>`, `<|system|>`, `<|user|>` y `<|assistant|>`; solo `<|bos|>` tiene efecto real porque el modelo nunca se entrenó con plantilla de chat.
- Decodificación voraz (greedy) produce el texto más legible a este tamaño, pero tiende a bucles repetitivos.

## Casos de uso

- Estudio de metodología de entrenamiento a pequeña escala: reproducir el pipeline de 12 candidatos de arquitectura, kernels de Triton y optimizador Muon sirve como referencia para proyectos de preentrenamiento en hardware de consumo.
- Investigación en eficiencia energética y de cómputo: con 47 GPU-horas en dos GPU AMD, es una línea base para comparar coste/rendimiento de configuraciones ROCm frente a CUDA.
- Generación de texto de relleno y completado de frases en inglés para prototipos y pruebas de interfaz de usuario, donde la calidad semántica no es crítica.
- Evaluación de tokenizadores y métricas de bits por byte: el autor publica comparativas homogéneas (mismo script, mismos prompts, tope de 1024 tokens) con GPT-2 124M, SmolLM2-135M y LFM2.5-350M-Base, útiles para calibrar benchmarks.
- Docencia de conceptos de atención y preentrenamiento: el modelo cabe en un portátil y permite inspeccionar activaciones, gradientes y efectos de la posición del BOS en un entorno reproducible.
- Benchmarking de despliegue en CPU y GPU de consumo: los 461 MB de pesos en bfloat16 permiten medir latencia y comparar backends (transformers, TGI) en hardware modesto.
- Pruebas de sensibilidad a la secuencia de entrada: el efecto documentado de 2,9 nats de perplejidad al omitir BOS es un caso de estudio de dependencia de tokens especiales.

## Benchmarks y rendimiento

Resultados publicados por el autor con su propio programa de evaluación (no `lm-eval`) y tope de contexto de 1024 tokens. La comparativa con otros modelos se realizó con el mismo script, los mismos prompts y el tokenizador propio de cada modelo.

| Test | Loki-231M | gpt2-124M | SmolLM2-135M | LFM2.5-350M-Base |
|---|---|---|---|---|
| Tokens de entrenamiento | 4,6B | ~40B | 2T | 28T |
| Entropía cruzada en held-out (8,0M tokens web) | 3,1663 nats/token | no disponible | no disponible | no disponible |
| Perplejidad | 23,72 | no disponible | no disponible | no disponible |
| Bits por byte (texto idéntico) | 0,9889 | 1,0782 | 0,9750 | 0,9669 |
| Bits por byte en Python | 2,02 | no disponible | no disponible | no disponible |
| LAMBADA | 25,13 % | 32,3 % | 43,8 % | 35,9 % |
| HellaSwag (normalizado por longitud) | 33,31 % | 31,0 % | 44,1 % | 47,1 % |
| PIQA (normalizado) | 64,64 % | no disponible | no disponible | no disponible |
| ARC-easy (normalizado) | 41,62 % | 40,1 % | 57,5 % | 68,7 % |
| ARC-challenge (normalizado) | 23,89 % | no disponible | no disponible | no disponible |
| BoolQ (normalizado) | 61,65 % | no disponible | no disponible | no disponible |
| WinoGrande | 51,38 % | no disponible | no disponible | no disponible |
| MMLU (5-shot) | 25,12 % | no disponible | no disponible | no disponible |
| BLiMP (gramática, 67 subtareas) | 79,67 % | 82,37 % | 80,26 % | 79,44 % |
| EWoK (conocimiento básico del mundo) | 53,08 % | 54,11 % | 57,53 % | 56,55 % |
| StoryCloze | 58,3 % | no disponible | no disponible | no disponible |

El autor advierte además que la prueba BabyLM de edad de adquisición arroja 2,041 meses de desviación absoluta media, indistinguible de una línea base sin modelo (2,056), por lo que no aporta información sobre el modelo.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 461 MB en bfloat16; la inferencia completa con caché KV para 1024 tokens requiere menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluida la RX 9070 XT (16 GB) empleada en el entrenamiento (ROCm).
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4090, RX 6600 y superiores.
- Ejecución en CPU: posible y documentada por el autor, aunque lenta.
- Opciones de despliegue: transformers (probado; `AutoModelForCausalLM` con `torch.bfloat16`), text-generation-inference (el modelo incluye la etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no están disponibles directamente.
- Latencia y throughput: no disponibles; el autor solo reporta la MFU del entrenamiento (42 %) y las 47 GPU-horas de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Licencia | BLiMP | EWoK |
|---|---|---|---|---|---|---|
| Loki-231M | 231M | 1.024 | 4,6B | MIT | 79,67 % | 53,08 % |
| gpt2-124M | 124M | 1.024 | ~40B | MIT | 82,37 % | 54,11 % |
| SmolLM2-135M | 135M | 2.048 | 2T | Apache 2.0 | 80,26 % | 57,53 % |
| LFM2.5-350M-Base | 350M | no disponible | 28T | no disponible | 79,44 % | 56,55 % |

Loki-231M compite con GPT-2 124M, que con ocho veces menos tokens de entrenamiento obtiene mejores resultados en LAMBADA, BLiMP y EWoK. Frente a SmolLM2-135M y LFM2.5-350M-Base, la diferencia de volumen de datos es de tres y cuatro órdenes de magnitud respectivamente. La única métrica donde Loki-231M supera a GPT-2 124M es bits por byte en texto idéntico (0,9889 frente a 1,0782), lo que se explica por el corpus web más moderno y limpio.

## Limitaciones y advertencias

- El modelo no está ajustado por instrucciones: ante una pregunta continúa el texto en lugar de responder. No hay modo chat, ni prompt de sistema, ni entrenamiento de seguridad.
- Requiere `<|bos|>` al inicio de cada secuencia. Sin él, la perplejidad pasa de 3,17 a 5,9-6,1 nats y la generación colapsa en repeticiones.
- Conocimiento factual al nivel de azar: EWoK 53,08 %, MMLU 25,12 %, WinoGrande 51,38 %, ARC-challenge 23,89 %.
- Código no fiable: 2,02 bits por byte en Python frente a 0,98 en páginas web; el autor afirma que escribe código roto.
- Contexto limitado a 1024 tokens; entradas más largas quedan fuera de la distribución de entrenamiento.
- Solo inglés y entrenado sobre una única muestra web (5,29B tokens), por lo que faltan temas completos.
- Sesgos: el autor indica que el corpus es texto web sin filtrado de toxicidad; sus cantidad y naturaleza no están documentadas.
- Decodificación voraz con bucles repetitivos: se recomiendan generaciones cortas.
- El enlace al repositorio de código en la model card contiene un marcador `REPLACE_ME` y no resuelve; los kernels, el entrenador y los ficheros de evaluación no son accesibles en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo carece de utilidad práctica para tareas de producción que requieran fiabilidad factual o seguimiento de instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/red-pill-eninger/Loki-231M
- Dataset: https://huggingface.co/datasets/m-a-p/FineFineWeb-sample
- Repositorio de código (enlace no operativo en la model card, contiene `REPLACE_ME`): https://github.com/REPLACE_ME/d1024_L16_muon
- Paper: no disponible
- Blog o demo: no disponible
