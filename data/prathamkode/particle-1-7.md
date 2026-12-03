# prathamkode/particle-1.7

## Resumen

Particle 1.7 es un modelo de lenguaje conversacional de tamano compacto (109,5 millones de parametros) entrenado desde cero por el desarrollador independiente prathamkode. Se trata de un transformer decoder de estilo Llama (RoPE, SwiGLU, RMSNorm) con 12 capas, 768 dimensiones ocultas y una ventana de contexto de 2048 tokens, publicado bajo licencia MIT. No es un fine-tune de Llama ni de SmolLM: parte de inicializacion aleatoria y de un preentrenamiento propio de aproximadamente 2000 millones de tokens de texto educativo publico.

Esta version 1.7 es un ajuste supervisado (SFT) nuevo sobre el mismo checkpoint base que Particle 1.0 y Particle 1.6, entrenado sobre una mezcla interna de aproximadamente 242 000 filas de preguntas y respuestas educativas (astronomia y sistema solar, ciencias de secundaria y pares conversacionales filtrados por codigo). El objetivo declarado es servir como material de investigacion para estudiar el entrenamiento desde cero y el efecto de las mezclas de datos de SFT a escala de ~100M de parametros.

Su relevancia es acotada: no compite con modelos de produccion, pero resulta util como banco de pruebas reproducible de bajo coste. El autor advierte explicitamente de que no esta pensado como asistente de produccion, fuente de hechos ni modelo de codigo, y de que la fuerte ponderacion hacia el sistema solar en la mezcla de SFT provoca filtraciones de plantilla en preguntas de conocimiento general ajenas a ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama (RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 109 529 856 (~109,5M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Capas / hidden / cabezas | 12 / 768 / 12 |
| Tokenizer | BPE byte-level propio, vocabulario de 32k |
| Precision | bfloat16 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer denso de estilo Llama con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, empleando embeddings rotatorios (RoPE), activacion SwiGLU y normalizacion RMSNorm. El tokenizer es un BPE byte-level propio con vocabulario de 32 000 tokens. El modelo se entrena desde inicializacion aleatoria, sin partir de ningun checkpoint publico.

El proceso consta de dos fases. Primero, un preentrenamiento de aproximadamente 2000 millones de tokens de texto educativo publico (el mismo corpus base que Particle 1.0). Despues, un ajuste supervisado (version 1.7) de 2 epocas, 15 146 pasos de optimizador, decaimiento coseno de 2e-5 a 2e-6, longitud de secuencia 1024 y tamano de batch efectivo 32, sobre una mezcla interna de ~242 000 filas de Q&A y chat. La perdida de validacion final en held-out fue de 0,3049. No se documenta RLHF, DPO ni alineamiento de seguridad adicional mas alla de la propia mezcla de SFT, y la mezcla de datos de SFT no se publica.

## Capacidades

- Generacion de texto conversacional breve en ingles, con parada EOS fiable (96 % de las respuestas terminan en 64 tokens o menos).
- Recuerdo de hechos basicos de cultura general y de trivia cientifica, especialmente en tematicas de astronomia y sistema solar.
- Respuesta a preguntas de ciencias de nivel de secundaria incluidas en la mezcla de SFT.
- Pares conversacionales de dominio general filtrados por codigo (sin capacidades de codigo reales).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue practicamente nula: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: el modelo permite reproducir y estudiar el efecto de distintas mezclas de SFT a escala de ~100M de parametros, comparando Particle 1.0, 1.6 y 1.7 con el mismo checkpoint base.
- Docencia y divulgacion de arquitecturas transformer: sus 12 capas y 768 dimensiones ocultas lo hacen inspeccionable en una sola GPU, util para explicar RoPE, SwiGLU y RMSNorm con pesos reales.
- Demos ligeras de chat en entornos con recursos minimos: al ocupar ~0,2 GB en bfloat16, puede ejecutarse en CPU o en GPUs de gama baja para prototipos de interfaz conversacional.
- Evaluacion de filtraciones de plantilla (template bleed): sirve como caso de estudio controlado de como una mezcla de SFT muy ponderada hacia un dominio contamina respuestas fuera de dominio.
- Pruebas de parada EOS y control de longitud de generacion: su 96 % de parada en 64 tokens lo convierte en un banco de pruebas para estrategias de decodificacion y limites de tokens.
- Baseline en experimentos de comparacion de modelos pequenos: util como referencia de ~100M de parametros en estudios academicos sobre escalado y calidad de datos, no como asistente real.

## Benchmarks y rendimiento

El autor publica un unico benchmark propio: 100 preguntas de Q&A factual sin contexto, con `do_sample=False` y `max_new_tokens=64`.

| Modelo | Parametros | Strict | Weighted | Parada EOS | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Particle 1.6 | 109,5M | 25/100 | 27,0 % | 96 % | 14,3 |
| Particle 1.7 | 109,5M | 20/100 | 23,0 % | 96 % | 16,0 |
| Particle 1.0 | 109,5M | 11/100 | 14,5 % | 49 % | 48,2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,22 GB para los pesos, mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU con 2 GB o mas.
- Ejecucion en CPU viable para demos y pruebas puntuales, dado el reducido tamano del modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso iGPU con suficiente memoria compartida; tambien A100/H100 aunque son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Particle 1.7 | 109,5M | 2048 | MIT | en | SFT sobre base propia de ~2B tokens; benchmark propio 20/100 strict |
| Particle 1.6 | 109,5M | 2048 | MIT | en | Misma base; 25/100 strict en el benchmark del autor |
| Particle 1.0 | 109,5M | 2048 | MIT | en | Misma base; 11/100 strict, parada EOS 49 % |
| SmolLM-135M | ~135M | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Alternativa de escala similar; sin datos comparativos publicados por el autor |

La comparativa directa con modelos de otros desarrolladores no esta disponible en la informacion proporcionada; las unicas comparaciones publicadas son internas entre versiones de Particle.

## Limitaciones y advertencias

- Capacidad muy limitada (~109,5M de parametros y ~2B tokens de preentrenamiento): rendimiento debil en razonamiento, contexto largo y uso de herramientas.
- Filtracion de plantilla documentada por el propio autor: la fuerte ponderacion hacia astronomia y sistema solar en la mezcla de SFT contamina respuestas a preguntas de conocimiento general fuera de ese dominio, y la version 1.7 empeora en este aspecto respecto a 1.6.
- Riesgo alto de alucinacion y de autocontradiccion; el autor lo desaconseja explicitamente como fuente de hechos.
- Modelo centrado en ingles; sin capacidades multilingues practicas.
- Sin alineamiento de seguridad ni ajuste de preferencias (RLHF/DPO) mas alla de la mezcla de SFT.
- No apto como asistente de produccion ni como modelo de codigo, segun el propio autor.
- La mezcla de datos de SFT no se publica, lo que limita la reproducibilidad del entrenamiento (aunque los pesos si son reproducibles para inferencia).
- Licencia MIT: permite uso comercial, pero las limitaciones tecnicas hacen desaconsejable ese uso en la practica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathamkode/particle-1.7
- Version anterior Particle 1.6: https://huggingface.co/prathamkode/particle-1.6
- Version base Particle 1.0: https://huggingface.co/prathamkode/particle-1.0
