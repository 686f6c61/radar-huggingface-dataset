# t9er/filmmaker-qwen4-35b-a3b-v2-final

## Resumen

Filmmaker-Qwen4-35B-A3B v2 es un ajuste fino mediante LoRA y alineamiento por preferencias del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario t9er. Está especializado en la dirección de ficción corta vertical (short-drama) para producción industrial con IA: genera paquetes de dirección estructurados (DirectorPackage v1.0) que incluyen storyboard, prompts de vídeo para motores como Seedance, Kling, Veo y Wan, y continuidad de personajes y vestuario entre planos. El objetivo es sustituir a los LLM genéricos, que en este dominio producen clichés melodramáticos, spam de etiquetas heredadas de Stable Diffusion e incumplen las restricciones físicas de los motores de vídeo (duración de plano, idioma del prompt).

El modelo parte de una arquitectura MoE de 36,4B parámetros totales con aproximadamente 3B activos, y se distribuye como adaptador PEFT (LoRA) sobre el modelo base. La versión v2 corrige los fallos de la v1 (conflicto con la plantilla de razonamiento nativa de Qwen4, truncamiento de salidas JSON y deriva de esquema) y declara una validez estricta de esquema Pydantic v2 del 83,3% sobre 12 briefs de director no vistos, frente al 0% de la v1.

Es relevante ahora porque demuestra que un adaptador pequeño (931M parámetros entrenables, 2,56% del total) sobre un MoE abierto puede igualar o superar a LLM frontera en la nube en una tarea vertical muy estructurada, sin coste de prompt de habilidad y con pesos abiertos bajo licencia Apache 2.0. El repositorio ocupa 22,4 GB e incluye únicamente los pesos del adaptador, no el modelo base completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); adaptador LoRA sobre proyecciones de atención, MLP y MoE |
| Parámetros totales | 36,4B (modelo base); 931M entrenables en el adaptador (2,56%) |
| Parámetros activos | ~3B (MoE del modelo base) |
| Longitud de contexto | 10.240 tokens usados en el entrenamiento SFT; contexto nativo del base no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors del adaptador; cuantización del base no especificada) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería peft) |
| Rango LoRA / alpha | r=32, lora_alpha=64 |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamaño del repositorio | 22,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atención, MLP y MoE del modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos de 36,4B parámetros totales y unos 3B activos por token. El entrenamiento se organiza en cuatro etapas encadenadas, cada una partiendo del checkpoint LoRA anterior.

La etapa 0.5 realiza un anclaje en cine real con 53.000 muestras de cinco datasets abiertos (Movie101, M-Drama, ShotQA, MovieSum y Storyboard20K) para fijar ritmo, gramática de cámara, subtexto dialógico y continuidad multi-plano. La etapa 1 v2 es un SFT de doble pista con 193 episodios DirectorPackage v1.0 verificados al 100% (174 de entrenamiento, 19 de validación), formato compacto de unas 17,9K caracteres y contexto de 10.240 tokens, con separación nativa entre reasoning_content y content de Qwen4; la pérdida de validación en época 2 fue 0,9166 frente a 0,9635 de la v1. La etapa 2 v2 aplica DPO+RPO de TRL 2026 con loss_type=["sigmoid","sft"], loss_weights=[1.0,0.25], beta=0,1 y lr=8e-6 sobre 216 pares estratificados de 574 totales, incluyendo vacunas contra los fallos de esquema de la v1; los márgenes de recompensa subieron a +2,92 con precisión de preferencia del 87,5% al 95,83%. La etapa 3 v2 ejecuta GRPO verificable con recompensa densa (seis funciones deterministas de formato Pydantic, cierre conciso, duración, consistencia, oficio y anti-cliché) durante 32 pasos y 128 rollouts verificados, con kl entre 0,26 y 0,36 y frac_reward_zero_std=0 en los lotes activos. El entrenamiento se realizó en GPUs A100 de 80 GB y en una NVIDIA RTX PRO 6000 Blackwell de 96 GB.

## Capacidades

- Generación de paquetes de dirección estructurados en JSON conformes a un esquema Pydantic v2 (DirectorPackage v1.0), con validez estricta declarada del 83,3% en retención.
- Storyboard y desglose de planos con escala de plano, movimiento y ángulo de cámara, y coreografía de planos.
- Ingeniería de prompts de vídeo específica por motor: Seedance, Kling, Veo y Wan, respetando restricciones de duración e idioma de cada motor.
- Continuidad de personajes, vestuario y atrezzo entre planos de una misma secuencia.
- Diálogo dramático con subtexto, orientado a ficción corta vertical en chino e inglés.
- Modo de razonamiento nativo de Qwen4 con separación entre reasoning_content y content y etiquetas think preservadas en la decodificación.
- Alineamiento anti-cliché: supresión de fórmulas melodramáticas y de etiquetas heredadas tipo "masterpiece, best quality, 8k uhd".
- Generación de texto conversacional y multi-turno (pipeline text-generation).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso autónomo: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible; el modelo es solo de texto.

## Casos de uso

- Preproducción de short-drama vertical: el modelo recibe un brief de director y devuelve un paquete completo con storyboard, planos y prompts por motor, listo para ingestión automática en un pipeline de generación de vídeo; su validez de esquema Pydantic del 83,3% permite encadenarlo sin post-procesado manual en la mayoría de casos.
- Generación de prompts para Veo, Kling, Seedance y Wan: traduce una intención narrativa a prompts compatibles con las restricciones de cada motor (duración máxima de plano, idioma del prompt), evitando los errores físicos típicos de los LLM genéricos.
- Mantenimiento de continuidad en series cortas: al recordar vestuario y atributos de personaje entre el plano 1 y el plano 9, sirve para producir episodios de decenas de planos con coherencia visual verificable.
- Automatización de la fase de guion técnico: convierte un tratamiento o una sinopsis en un desglose de planos con escala, movimiento y ángulo, sustituyendo parte del trabajo de un director técnico en producciones de bajo presupuesto.
- Control de calidad anti-cliché en estudios: actúa como revisor o generador que evita fórmulas melodramáticas y spam de tags, útil para normalizar el estilo de un equipo de guionistas.
- Localización de briefs entre chino e inglés: al soportar ambos idiomas, permite que un brief redactado en chino se convierta en prompts y documentación en inglés para motores o equipos internacionales.
- Integración en herramientas de estudio con salida JSON: su formato estructurado y su cierre conciso lo hacen apto para APIs internas que consumen objetos DirectorPackage directamente en bases de datos o sistemas de gestión de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 12 briefs de director no vistos (hold-out), comparando con LLM frontera en la nube en zero-shot y con un LLM frontera aumentado con un Director Skill Pack de 5.500 tokens:

| Métrica | Filmmaker v2 | LLM frontera zero-shot | LLM frontera + Skill Pack |
|---|---|---|---|
| Validez estricta de esquema Pydantic v2 | 83,3% | 0% | no disponible |
| Pasada one-shot sin errores | 58,3% | no disponible | no disponible |
| Puntuación estricta de 5 pilares | 83,9% | 13,7% | no disponible |
| Puntuación de oficio de dirección (/100) | 92,1 | 84,6 | iguala o supera en 3/12 briefs |
| Clichés AI-slop detectados | 0 (frente a 16 en v1 base) | no disponible | no disponible |
| Validez de esquema en v1 | 0% | — | — |

El autor indica además que el modelo queda primero en coreografía de escala de plano frente al LLM con Skill Pack. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (22,4 GB), por lo que es imprescindible descargar y cargar el modelo base Qwen/Qwen4-35B-A3B además del adaptador.
- VRAM para inferencia del modelo base completo en precisión de entrenamiento: no disponible con exactitud; un MoE de 36,4B requiere habitualmente entre 70 y 80 GB en bf16/fp16, por lo que encaja en A100-80GB, H100-80GB y RTX PRO 6000 Blackwell de 96 GB.
- En cuantización de 4 bits, un MoE de este tamaño suele caber en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) o de 32 GB, aunque el autor no publica cifras de cuantización ni de calidad tras cuantizar.
- GPU usadas en el entrenamiento: A100-SXM4-80GB (Colab) y NVIDIA RTX PRO 6000 Blackwell G4 de 96 GB.
- Despliegue: al ser un adaptador PEFT, se carga con transformers + peft; para servicio de alto rendimiento puede fusionarse con el base y servirse con vLLM o TGI. Soporte en llama.cpp u Ollama: no disponible en la información proporcionada (requeriría convertir el base y fusionar el adaptador a GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.
- El entrenamiento GRPO se ejecutó durante más de 5 horas continuas en la GPU Blackwell de 96 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Filmmaker-Qwen4-35B-A3B v2 | 36,4B totales / ~3B activos + LoRA 931M | 10.240 (entrenamiento) | Dirección de short-drama, storyboard, prompts de vídeo | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Filmmaker-Qwen4-35B-A3B v1 (t9er) | mismo base + LoRA | no disponible | misma tarea, versión previa | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 36,4B totales / ~3B activos | no disponible | propósito general, texto | no disponible en la información | Hugging Face |
| LLM frontera en la nube (sin nombre) | no disponible | no disponible | propósito general | propietaria | API |

La comparación con modelos de la misma categoría (adaptadores verticales de dirección cinematográfica) no está disponible: el autor solo referencia su propia v1 y el base. Frente al base, la v2 declara pasar de 46,3 a 77,0 en Craft Score en la barrida de 12 casos de la v1 y de 0% a 83,3% en validez estricta de esquema.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: sin el base Qwen/Qwen4-35B-A3B no funciona, y la licencia Apache 2.0 del adaptador no exime de comprobar la licencia del base.
- Solo soporta chino e inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Los benchmarks son autoinformados por el autor sobre 12 briefs, una muestra muy pequeña; no hay validación independiente ni resultados en benchmarks estándar.
- La validez estricta de esquema es del 83,3%, lo que implica que aproximadamente 1 de cada 6 salidas puede no cumplir el esquema Pydantic en producción; se requiere validación y reintento en el pipeline.
- Riesgo de alucinación en detalles de continuidad (vestuario, atrezzo) y en restricciones de motores de vídeo no cubiertos por el corpus de entrenamiento.
- Sesgos heredados del modelo base Qwen4 y de los datasets cinematográficos chinos (Movie101, M-Drama), con posible sobrerrepresentación de convenciones del drama chino.
- El formato de salida está fuertemente acoplado a DirectorPackage v1.0; cambios de esquema exigen reentrenamiento o post-procesado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción ni informes de la comunidad.
- No se han publicado cifras de cuantización, latencia ni throughput, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v2-final
- Versión v1: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-final
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Movie101: https://huggingface.co/datasets/yuezih/Movie101
- Dataset M-Drama: https://huggingface.co/datasets/yixin1121/M-Drama
- Dataset ShotQA: https://huggingface.co/datasets/Vchitect/ShotQA
- Dataset MovieSum: https://huggingface.co/datasets/rohitsaxena/MovieSum
- Dataset Storyboard20K: https://huggingface.co/datasets/Sierkinhane/Storyboard20K
