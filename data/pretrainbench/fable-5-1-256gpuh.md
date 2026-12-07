# PreTrainBench/fable-5.1-256gpuh

## Resumen

Fable 5.1 es un modelo de lenguaje de 1.500 millones de parametros (1.370 millones en matrices de pesos) entrenado completamente desde cero sin usar pesos preentrenados. Lo desarrolla PreTrainBench, un proyecto que parece centrarse en la evaluacion de procesos de preentrenamiento automatizados: segun la model card, el entrenamiento fue disenado y ejecutado por Claude Fable 5.1 (Claude Code, modo de razonamiento maximo) en una unica ejecucion de 256 horas-GPU H100, empleando hasta 16 GPU simultaneas durante aproximadamente 23,5 horas.

El modelo emplea una arquitectura decoder-only personalizada denominada NanoLM, con pre-norm RMSNorm, QK-norm, RoPE, activacion SwiGLU, logit soft-cap y embeddings no atados, organizada en 24 capas de anchura 2.048. Se entreno sobre 33.400 millones de tokens con un vocabulario de 65.536 tokens (BPE a nivel de byte generado por el propio agente). Su relevancia es mas metodologica que practica: documenta que un agente de codificacion puede llevar a cabo el ciclo completo de preentrenamiento de un modelo de 1,5B con un presupuesto acotado de computo.

La ventana de contexto es muy limitada (2.048 tokens) y el modelo solo declara soporte de ingles. La licencia no esta especificada en la informacion disponible, lo que supone una incertidumbre importante para cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only personalizada (NanoLM): pre-norm RMSNorm, QK-norm, RoPE, SwiGLU, logit soft-cap, embeddings no atados; 24 capas, anchura 2.048 |
| Parametros totales | 1.501.667.328 (1.370 millones en matrices de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (fp32), cargable con transformers y `trust_remote_code=True` |
| Vocabulario | 65.536 tokens (BPE a nivel de byte) |
| Tokens de entrenamiento | 33.400 millones |
| Tamano del repositorio | 6,0 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con modificaciones propias del diseno NanoLM. Incorpora normalizacion RMSNorm en posicion previa a cada subcapa, QK-norm (normalizacion aplicada a las consultas y claves antes del producto escalar de atencion), embeddings rotatorios (RoPE) para codificar posiciones, activacion SwiGLU en las capas feed-forward y un logit soft-cap que limita la magnitud de los logits de salida. Los embeddings de entrada y de salida no estan atados. La red tiene 24 capas con una dimension de modelo de 2.048.

El entrenamiento se realizo desde cero sobre 33.400 millones de tokens, un ratio de aproximadamente 22 tokens por parametro, coherente con practicas de preentrenamiento eficientes en modelos de este tamano. No se menciona en la informacion disponible el uso de RLHF, DPO ni ninguna fase de ajuste posterior al preentrenamiento. La innovacion destacable no es arquitectonica sino de proceso: el ciclo completo (tokenizador, configuracion, datos y ejecucion) fue orquestado por un agente de IA sobre 16 GPU H100, con un coste total de 256 horas-GPU. El resultado de validacion reportado es un BPB (bits per byte) de test de 0,7725 y una puntuacion combinada few-shot de 23,4.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion greedy o por muestreo.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el reducido presupuesto de entrenamiento y contexto.
- Capacidad de few-shot prompting, segun refleja la metrica "few-shot combined score" de la model card.
- Tokenizador BPE a nivel de byte entrenado por el propio agente, con 65.536 entradas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No dispone de modo thinking, vision, audio ni otras modalidades.
- Multilingue: no, solo ingles declarado.

## Casos de uso

- Investigacion sobre preentrenamiento automatizado: el modelo sirve como artefacto reproducible para estudiar que puede conseguir un agente de codificacion en un presupuesto fijo de GPU; su interes esta en el proceso (run `1026-160359-fd7d`) mas que en el rendimiento final.
- Experimentos academicos de scaling laws: con 1,5B parametros y 33,4B tokens, es un punto de datos util para validar curvas de perdida en regimenes de computo acotados.
- Pruebas de infraestructura de inferencia: su tamano permite validar pipelines con transformers, vLLM o llama.cpp en una sola GPU antes de escalar a modelos mayores.
- Generacion de texto corto en ingles: completado de frases, resumenes de parrafos breves o respuestas de una o dos frases, siempre que la entrada quepa en 2.048 tokens.
- Baseline para comparativas de fine-tuning: util como punto de partida desde cero frente a modelos preentrenados de tamano similar en tareas de clasificacion o generacion acotada.
- Docencia y divulgacion: ejemplo completo y abierto de como se construye un LLM desde cero (tokenizador incluido), adecuado para explicar cada componente de la arquitectura NanoLM.
- Evaluacion de robustez y sesgos en modelos entrenados sin alineamiento: permite estudiar el comportamiento crudo de un modelo de preentrenamiento puro sin RLHF.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card:

| Metrica | Valor |
|---|---|
| Test BPB (validacion) | 0,7725 |
| Few-shot combined score | 23,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6 GB solo para pesos, mas activaciones y cache KV; en la practica, entre 7 y 9 GB para contextos de 2.048 tokens.
- VRAM estimada en fp16/bf16 (si se convierte): unos 3 GB para pesos, con un total practico de 4 a 5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; una RTX 3060 de 12 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado en las versiones 5.22 y 4.57), y previsiblemente llama.cpp u Ollama si se genera una conversion a GGUF, aunque no se documenta en la informacion disponible. vLLM y TGI requeririan adaptar el codigo personalizado del modelo.
- Latencia y throughput: no disponibles. Con 1,5B parametros y contexto de 2.048 tokens, se espera una latencia de decenas de milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fable 5.1 (este modelo) | 1,50B | 2.048 | No disponible | Entrenado desde cero por un agente; solo ingles; sin benchmarks estandar |
| Qwen2.5-1.5B | 1,54B | 32.768 | Apache 2.0 | Preentrenado sobre 18T tokens, multilingue, ampliamente evaluado |
| SmolLM2-1.7B | 1,71B | 8.192 | Apache 2.0 | Entrenado sobre 11T tokens, con fases de alineamiento |
| Llama 3.2-1B | 1,24B | 131.072 | Llama 3.2 Community License | Entrenado sobre 9T tokens, multilingue, con RLHF |

La comparacion relevante es que los modelos de la competencia manejan entre dos y tres ordenes de magnitud mas de tokens de entrenamiento y contextos mucho mayores, ademas de contar con licencias claras. Fable 5.1 no es competitivo en rendimiento general; su valor es el proceso de entrenamiento documentado.

## Limitaciones y advertencias

- Ventana de contexto de solo 2.048 tokens, insuficiente para la mayoria de aplicaciones reales con documentos largos o conversaciones multi-turno.
- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Con 33,4B tokens de entrenamiento y sin fases de alineamiento (RLHF/DPO documentadas), es esperable un riesgo elevado de alucinacion, respuestas incoherentes y falta de seguimiento de instrucciones.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgo, toxicidad o seguridad.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; auditar antes de usar en entornos sensibles.
- El tokenizador no anade el token de inicio automaticamente; hay que anteponer `bos_token_id` manualmente para reproducir las condiciones de evaluacion.
- El modelo se presenta como resultado de un experimento de automatizacion del preentrenamiento; no esta pensado como modelo de proposito general ni como base para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/fable-5.1-256gpuh
- Perfil del autor en Hugging Face: https://huggingface.co/PreTrainBench
- Paper, blog o repositorio del proyecto PreTrainBench: no disponible en la informacion proporcionada.
