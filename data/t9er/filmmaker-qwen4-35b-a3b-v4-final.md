# t9er/filmmaker-qwen4-35b-a3b-v4-final

## Resumen

Filmmaker-v4-Apex es un adaptador LoRA sobre el modelo Qwen4-35B-A3B (arquitectura MoE con 35B parámetros totales y 3B activos por token) especializado en la generación de guiones técnicos para dirección cinematográfica de cortos y series cortas. Lo desarrolla el usuario independiente t9er y su propósito es transformar una instrucción creativa en un plan de rodaje estructurado: desglose de planos, storyboard, indicaciones de iluminación, audio y movimiento de cámara, con salida en JSON validable mediante esquemas Pydantic.

La relevancia del modelo radica en que aborda un problema concreto de los pipelines de generación de vídeo con IA (Seedance, Kling, Veo, Wan): los modelos generalistas producen descripciones vagas o inconsistentes entre planos. Este adaptador se entrena específicamente para emitir directrices de dirección densas y coherentes que alimentan motores de texto-a-vídeo, manteniendo la consistencia de personajes y vestuario a lo largo de una secuencia.

El adaptador pesa 931M parámetros entrenables (r=64, alpha=128) sobre un modelo base de 36.4B parámetros totales. Solo soporta chino e inglés, y se distribuye bajo licencia Apache 2.0. Su enfoque es Pass@1 (una sola generación sin verificación posterior) sobre 50 episodios de evaluación no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Qwen4-35B-A3B) |
| Parametros totales | 36.4B (modelo base) + 931M entrenables (adaptador LoRA) |
| Parametros activos | 3B por token (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa 3B parámetros por token sobre un total de 36.4B. El LoRA utiliza rango 64 y alpha 128, con 931M parámetros entrenables. La salida se estructura como JSON compacto línea por ítem, diseñado para validación estricta con Pydantic y para evitar truncamientos en generaciones largas.

El entrenamiento combina varias técnicas de alineación por refuerzo: GSPO, DAPO, Dr-GRPO y RLVR, además de un conjunto de 348 pares DPO derivados de la versión v3 para corregir errores de micro-esquema. Se introduce una recompensa de cierre anti-verborrea y una compuerta CriPO de eslabón más débil que equilibra las dimensiones de lente, audio y movimiento de cámara, evitando episodios con cero indicaciones de movimiento. La evaluación se realizó sobre 50 episodios no vistos, sin fuga de datos, y se verificó con renderizado real en Wan2.1-T2V-1.3B.

## Capacidades

- Generación de guiones técnicos de dirección para cortos y series cortas, con desglose de planos y storyboard.
- Producción de JSON estructurado validable con esquemas Pydantic estrictos (100% de validez estricta en la muestra de 12 preguntas).
- Indicaciones de iluminación, composición, vestuario, atrezzo y bloqueo de múltiples personajes.
- Consistencia de personajes a través de secuencias y episodios (99.38% reportado en la muestra de 12).
- Diseño de audio: foley, silencios y capas de sonido disciplinadas.
- Movimiento de cámara explícito (mínimo 5, media 19.4 por episodio en la evaluación de 12).
- Adaptación a distintos motores de vídeo: Seedance 2.0, Kling, Google Veo, Wan (con límite estricto de 5.0 s) y modo universal.
- Modo de razonamiento nativo con etiquetas think (100% en la evaluación reportada).
- Flujos de trabajo de director: creación de episodio completo, consistencia de secuelas, rescate de guiones flojos, conversión de guion a storyboard, revisión de director e imitación de desglose de planos.
- Soporte conversacional multi-turno en chino e inglés.

## Casos de uso

- Preproducción de series cortas verticales: el modelo convierte una sinopsis en un desglose de planos con indicaciones de cámara, luz y audio listas para alimentar un motor texto-a-vídeo como Kling o Seedance, reduciendo el trabajo manual de dirección.
- Generación automatizada de storyboards desde guion literario: dada una escena en texto, produce un JSON de planos validable que un pipeline puede consumir directamente para renderizar cada toma.
- Mantenimiento de consistencia en secuelas: con el flujo T2 (75% de Pass@1 estricto en la evaluación), el modelo reutiliza descripciones de personajes y vestuario de episodios previos para que las nuevas tomas coincidan visualmente.
- Rescate de guiones flojos o incoherentes: el flujo T3 reformula material de partida deficiente en indicaciones de dirección concretas, útil para equipos con guionistas inexpertos.
- Integración en pipelines de producción de vídeo con IA: la salida JSON estricta permite encadenar el modelo con validadores Pydantic y motores de renderizado sin postprocesado manual.
- Asistencia a directores humanos en revisión de tomas: el flujo T5 (100.0 de craft en la evaluación) genera revisiones de dirección sobre un plan existente, señalando ajustes de encuadre, luz o ritmo.
- Prototipado rápido de anuncios o contenido promocional: el modo universal (86% de Pass@1 estricto) permite generar indicaciones compatibles con varios motores sin reescribir el prompt.

## Benchmarks y rendimiento

Datos reportados por el autor sobre 12 preguntas de retención (zero leakage):

| Modelo / sistema | Pass estricto | Media estricta | Formato válido | Craft (/100) |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B en crudo | 0/12 (0.0%) | 6.2% | 0.0% | 46.3 |
| Filmmaker-v1 | 0/12 (0.0%) | 6.2% | 33.3% | 77.0 |
| Neon-ZeroShot (frontera) | 0/12 (0.0%) | 13.7% | 100.0% | 84.6 |
| Filmmaker-v2-Final | 7/12 (58.3%) | 83.9% | 100.0% | 92.1 |
| Neon + pack de dirección (~5.500 tok) | 12/12 (100.0%) | 100.0% | 100.0% | 95.6 |
| Filmmaker-v3-Ultra (Pass@1) | 5/12 (41.7%) | 61.5% | 83.3% | 96.0 |
| Filmmaker-v4-Apex (Pass@1 puro) | 8/12 (66.7%) | 95.85% | 100.0% | 99.88 |

Resultados sobre 50 episodios no vistos (Pass@1 puro):

| Métrica | Valor |
|---|---|
| Craft medio | 96.38 / 100 (43/50 al 100.0) |
| JSON cerrado válido | 94.0% (47/50) |
| Truncamiento | 2.0% (1/50) |
| Pass estricto | 29/50 (58.0%) |
| Pass estricto + pulido local sin LLM | 36/50 (72.0%) |
| Media estricta | 83.31% |
| Sin clichés | 96.0% |

Por categoría de tarea (50 episodios): T1 creación de episodio completo 61% de Pass, T2 secuelas 75%, T3 rescate de guion 43%, T4 guion a storyboard 43%, T5 revisión de director 60% (craft 100.0), T6 imitación de desglose 60% (craft 100.0). Por motor: universal 86%, Kling 73%, Seedance 2.0 62%, Veo 50%, Wan 22% (craft 100.0).

## Requisitos de hardware

- El adaptador LoRA pesa 22.4 GB en el repositorio; el modelo base Qwen4-35B-A3B debe cargarse aparte.
- Con 36.4B parámetros totales y 3B activos, la inferencia en precisión completa requiere aproximadamente 70-80 GB de VRAM (varias A100 80 GB o H100).
- En cuantización de 4 bits el modelo base podría caber en una sola GPU de 48 GB (A6000, L40S) o, con cuantización más agresiva, en una RTX 4090 de 24 GB, aunque no se han publicado configuraciones verificadas.
- Opciones de despliegue: PEFT sobre transformers, vLLM con soporte LoRA, TGI y llama.cpp (previa conversión a GGUF, no documentada por el autor).
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Filmmaker-v4-Apex | 36.4B (3B activos) + LoRA 931M | no disponible | Dirección cinematográfica | Apache 2.0 | Hugging Face |
| Filmmaker-v3-Ultra | 36.4B (3B activos) + LoRA | no disponible | Dirección cinematográfica | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 36.4B (3B activos) | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Neon (sistema de frontera) | no disponible | no disponible | Dirección cinematográfica | no disponible | no disponible |

El autor compara principalmente contra su propia línea anterior y contra un sistema de frontera no identificado ("Neon"). No se dispone de comparaciones con otros adaptadores públicos de dirección cinematográfica.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no hay evidencia de calidad en castellano u otros idiomas.
- El 42% de los episodios de la evaluación de 50 no alcanzan Pass estricto sin pulido posterior; el flujo de producción debe contemplar verificación o pulido local.
- El rendimiento en el motor Wan es notablemente inferior (22% de Pass estricto), aunque el craft reportado sea alto.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; las métricas de "cinema craft" se basan en una rúbrica propia no publicada en detalle.
- Riesgo de alucinación en descripciones de vestuario, atrezzo o continuidad entre episodios; conviene validar contra el material fuente.
- El adaptador requiere cargar el modelo base Qwen4-35B-A3B, lo que eleva los requisitos de hardware muy por encima de lo que sugiere el tamaño del LoRA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe cumplir su propia licencia.
- No se documentan sesgos específicos; al estar entrenado sobre guiones de series cortas, puede reproducir clichés del género pese al 96% reportado como libre de clichés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v4-final
- Versión anterior v1: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-final
- Versión anterior v2: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v2-final
- Versión anterior v3-Ultra: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v3-final
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de vídeo usado en la verificación: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
