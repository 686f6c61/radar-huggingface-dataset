# prathamkode/goldfish-1-1B-base

## Resumen

Goldfish-1 1B Base es un modelo de lenguaje de tipo decoder-only, entrenado desde cero por el usuario prathamkode, que sigue la arquitectura OLMo-2 (clase `Olmo2ForCausalLM`). Cuenta con 1.040 millones de parámetros y está orientado exclusivamente a inglés, con una ventana de contexto de 2.048 tokens. Su propósito principal es servir como punto de partida compacto para investigación, evaluación y ajuste fino posterior, no como modelo conversacional.

El entrenamiento se realizó sobre unos 5.000 millones de tokens acumulados procedentes de cinco fuentes (Project Gutenberg, Ultra-FineWeb-L3, Wikipedia en inglés, UltraData-Math y conversaciones médico-paciente de Opus 5.5), sin RLHF, DPO ni alineamiento de seguridad. El resultado es un modelo base que predice texto y que puede adaptarse a tareas específicas mediante supervisión posterior.

Es relevante ahora porque demuestra un entrenamiento completo desde cero con infraestructura OLMo-core a una escala pequeña y con licencia Apache 2.0, lo que facilita su uso académico y la reproducibilidad de experimentos sobre arquitecturas post-RMSNorm con GQA y RoPE de base elevada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only OLMo-2 (`Olmo2ForCausalLM`; RoPE, GQA, QK-Norm, SwiGLU, post-layer RMSNorm, embeddings atados) |
| Parametros totales | 1.040.257.024 (1,04B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No especificados por el autor; pesos publicados en `float32` (convertibles a BF16/FP16/INT8/4-bit con herramientas estándar) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`float32`) |

**Detalles de arquitectura adicionales:**

| Parametro | Valor |
|---|---|
| Capas | 16 |
| Dimensión oculta | 2.048 |
| Cabeceras de atención | 16 query / 4 KV (GQA) |
| Dimensión intermedia MLP | 8.192 (SwiGLU) |
| `rope_theta` | 500.000 |
| Epsilon de RMSNorm | 1e-6 |
| Vocabulario | 32.768 (BPE a nivel de byte, entrenado desde cero) |
| Token de fin de secuencia | `<|endoftext|>`, ID 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 16 capas, dimensión oculta de 2.048 y MLP con activación SwiGLU de 8.192 de dimensión intermedia. Emplea atención con 16 cabeceras de consulta y 4 cabeceras de clave-valor (GQA, ratio 4:1), codificación posicional rotatoria con `rope_theta` igual a 500.000, normalización RMSNorm posterior a cada subcapa, QK-Norm y embeddings atados entre entrada y salida. El tokenizador es un BPE a nivel de byte entrenado específicamente sobre una muestra representativa de 10 GB del corpus de preentrenamiento, con alfabeto completo de 256 bytes, sin token desconocido, sin conversión a minúsculas y con separación previa de dígitos en grupos de hasta 3 cifras.

El preentrenamiento se realizó desde inicialización aleatoria con la biblioteca OLMo-core, usando FSDP, cómputo en BF16 con reducción de gradientes en FP32, optimizador AdamW, esquema de learning rate coseno con calentamiento y regularización z-loss. Se dividió en dos fases: primero 1.000 millones de tokens (635 pasos) y después 4.000 millones adicionales (7.629 pasos, batch global de 524.288 tokens, longitud de secuencia 2.048, LR de 3e-4 a 3e-5 con 300 pasos de warmup), alcanzando unos 5.000 millones de tokens acumulados. No se aplicó ajuste por instrucciones, RLHF, DPO ni alineamiento de seguridad.

## Capacidades

- Generación de texto autorregresiva y continuación de secuencias en inglés.
- Predicción de siguiente token y modelado del lenguaje de propósito general.
- Aprendizaje en contexto básico dentro de la ventana de 2.048 tokens.
- Capacidad matemática limitada: el corpus incluye UltraData-Math, pero el modelo no ha sido optimizado para razonamiento numérico en tiempo de inferencia.
- No incluye soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo de razonamiento explícito (etiquetas think) ni capacidades multimodales (visión, audio).
- Monolingüe en inglés; no se reporta cobertura multilingüe.
- No dispone de plantilla de chat ni alineamiento para diálogo.

## Casos de uso

- Investigación sobre arquitecturas OLMo-2: sirve como banco de pruebas reproducible de la configuración post-RMSNorm + QK-Norm + GQA a escala 1B con licencia permisiva, entrenada íntegramente desde cero.
- Ajuste fino supervisado para dominios concretos: partiendo del checkpoint base, se puede aplicar SFT sobre un corpus reducido (por ejemplo, atención al cliente o documentación técnica) y comparar con el checkpoint ya ajustado `goldfish-1-1B-chat`.
- Experimentos de tokenización: su tokenizador BPE a nivel de byte entrenado desde cero permite evaluar decisiones de diseño (separación de dígitos, ausencia de `unk`) frente a otros tokenizadores en tareas de continuación y perplejidad.
- Estudios de escalado y curricula de datos: el registro detallado de las dos fases (635 + 7.629 pasos) y los datos de validación en cuatro dominios permiten reproducir curvas de pérdida y perplejidad en un entorno de bajo coste.
- Generación de texto creativo no asistido: continuación de prosa en inglés a partir de un prefijo (por ejemplo, pasajes literarios) aprovechando el ajuste al dominio Project Gutenberg, siempre con revisión humana.
- Evaluación de benchmarks y recalibración: el checkpoint sirve como línea base de modelos 1B para medir perplejidad en dominios como Wikipedia o Ultra-FineWeb, complementando los resultados publicados (10.98–17.17 de perplejidad).
- Destilación: al ser un modelo pequeño con pesos FP32, puede actuar como modelo estudiante o profesor en pipelines de destilación hacia modelos aún más reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo proporciona métricas de validación de la fase 2 de preentrenamiento (paso 7.000) en cuatro dominios:

| Dominio de validación | Cross-Entropy Loss | Perplejidad |
|---|---:|---:|
| Ultra-FineWeb | 2,396 | 10,98 |
| Wikipedia | 2,408 | 11,11 |
| Project Gutenberg | 2,843 | 17,17 |
| UltraData-Math | 0,8748 | 2,40 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32 (formato de publicación): unos 4,2 GB solo para pesos, más activaciones; en BF16/FP16 unos 2,1 GB de pesos, y en cuantización 8-bit ~1,1 GB o 4-bit ~0,55 GB.
- GPU recomendadas: A100, H100 o L40S para cargas de producción y evaluación a gran escala; RTX 4090, RTX 3090 o incluso RTX 3060 de 12 GB sobran para inferencia en BF16.
- Cabe en GPU de consumo: sí, de forma holgada en cualquier tarjeta con 4 GB o más en BF16 y en tarjetas de 6–8 GB en FP32 con `device_map="auto"`.
- Opciones de despliegue: `transformers` nativo (el modelo carga con `AutoModelForCausalLM`), `inference endpoints` de Hugging Face (etiqueta `endpoints_compatible`), y herramientas de cuantización estándar (bitsandbytes, GPTQ/AWQ) para reducir huella; el propio autor no documenta integración específica con vLLM, llama.cpp u Ollama, aunque la arquitectura OLMo-2 está soportada por vLLM en versiones recientes.
- Latencia y throughput: no disponibles; en GPU de consumo con BF16 y secuencias cortas se puede esperar un throughput alto por el tamaño reducido del modelo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Goldfish-1 1B Base | 1,04B | 2.048 | Inglés | Apache 2.0 | Base, entrenado desde cero con OLMo-2 |
| OLMo-2 1B | ~1B | 4.096 (según versión) | Inglés | Apache 2.0 | Referencia arquitectónica de la familia OLMo |
| SmolLM2-1.7B (base) | 1,7B | 2.048–8.192 (según versión) | Inglés | Apache 2.0 | Base con más datos y ajustes posteriores |
| Qwen2.5-1.5B | 1,5B | 32.768 | Multilingüe | Apache 2.0 (versión base) | Más contexto y cobertura lingüística |

No hay datos de benchmarks homogéneos publicados para este modelo, por lo que la comparación de rendimiento con los modelos anteriores no está disponible a partir de la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional; el propio autor recomienda el checkpoint `goldfish-1-1B-chat` para ese fin.
- Riesgo elevado de alucinación de hechos, contradicciones internas y errores gramaticales en secuencias largas, dado el entrenamiento con solo ~5.000 millones de tokens.
- Capacidad limitada para razonamiento complejo, programación y uso de herramientas; no hay soporte de function calling ni de agentes.
- Ventana de contexto de 2.048 tokens, corta para tareas de documentación extensa o conversaciones multi-turno prolongadas.
- Solo inglés; no se ha evaluado ni entrenado en castellano u otros idiomas.
- Sin alineamiento de seguridad ni RLHF: puede generar contenido indeseado; requiere filtros externos en producción.
- Entrenamiento sobre corpus mixto con datos sintéticos (Ultra-FineWeb-L3, UltraData-Math) y conversaciones médicas de Opus 5.5, lo que puede introducir sesgos de dominio y patrones artificiales.
- Aunque la licencia Apache 2.0 permite uso comercial, la madurez del modelo y la ausencia de evaluaciones de seguridad hacen necesario validar el comportamiento en cada caso de uso antes de desplegarlo.
- El número de descargas es cero y el modelo es reciente, por lo que no existen casos de producción ni evaluaciones independientes publicadas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/prathamkode/goldfish-1-1B-base
- Checkpoint ajustado para chat: https://huggingface.co/prathamkode/goldfish-1-1B-chat
- Licencia Apache 2.0: https://huggingface.co/prathamkode/goldfish-1-1B-base/blob/main/LICENSE
