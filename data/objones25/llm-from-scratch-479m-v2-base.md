# objones25/llm-from-scratch-479m-v2-base

## Resumen
`llm-from-scratch-479m-v2-base` es un transformer decoder-only de 478.553.760 parametros entrenado desde cero por objones25 sobre el corpus FineWeb-Edu. Es un modelo base: continuacion de texto sin ajuste de instrucciones, concebido como proyecto educativo. Su ventana de contexto es de 2.048 tokens y usa un tokenizador BPE a nivel de byte de 32.768 tokens.

La version v2 reejecuta el preentrenamiento de v1 con la misma arquitectura, tokenizador, pasos, batch y esquema de learning rate, cambiando solo el empaquetado de datos: v1 asignaba a cada documento una fila propia de 2.048 tokens con relleno, de modo que solo cerca del 39% de las posiciones contenian texto; v2 empaqueta documentos de extremo a extremo, de forma que el 100% de las 9,70B posiciones entrenadas son tokens reales.

El resultado es una perdida de validacion de 2,7439 nats por token frente a 2,7992 de v1 en el mismo protocolo de evaluacion. Alcanzo la perdida final de v1 en el paso 12.794, el 69% del recorrido, lo que cuantifica la ganancia de eficiencia por empaquetado completo. Es relevante para desarrolladores e investigadores interesados en reproducir preentrenamientos de escala sub-1B y en medir el impacto del empaquetado de secuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (20 capas, anchura 1440, 20 cabezas de atencion con 4 cabezas clave/valor, MLP SwiGLU de 3840, RMSNorm, RoPE base 10.000, embeddings atados a la proyeccion de salida) |
| Parametros totales | 478.553.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float32); tokenizer.json (BPE a nivel de byte, 32.768 tokens) |

## Arquitectura y entrenamiento
Transformer decoder-only con 20 capas, anchura 1.440, 20 cabezas de atencion con 4 cabezas clave/valor, MLP SwiGLU de 3.840 unidades, RMSNorm previa a cada subcapa, codificacion posicional RoPE con base 10.000 y embedding de entrada compartido con la proyeccion de salida. El tokenizador es BPE a nivel de byte de 32.768 tokens; el token `[PAD]` (id 1) cumple la funcion de token de fin.

El entrenamiento se realizo en una sola H100 durante 18.500 pasos de 256 filas de 2.048 tokens, es decir 9,70B posiciones, todas con tokens reales gracias al empaquetado de documentos. Optimizador AdamW con betas 0.9 y 0.95, weight decay 0.1, warmup lineal de 200 pasos hasta 3e-4 y decaimiento coseno hasta 3e-5. El dataset es unicamente HuggingFaceFW/fineweb-edu. No se documenta RLHF, DPO ni ajuste de instrucciones: esta es la variante base, y existe una variante SFT separada. Ejecucion registrada en W&B como `objones25/llm-from-scratch-v2/4604b39f`. Los pesos usan codigo de modelo propio del proyecto y no cargan con `AutoModel` de Hugging Face Transformers.

## Capacidades
- Generacion de texto por continuacion autocompletiva en ingles, con ventana de 2.048 tokens.
- Modelo base sin ajuste de instrucciones: no sigue ordenes ni mantiene formato de chat de forma fiable.
- Generacion greedy documentada mediante `generate_greedy` del paquete `packedlm`.
- No soporta tool calling, function calling ni uso como agente (no disponible en la informacion proporcionada).
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles, al haber sido entrenado solo con FineWeb-Edu en ingles.

## Casos de uso
- Investigacion sobre empaquetado de secuencias: replicar el protocolo de entrenamiento de v2 y comparar perdidas frente a v1 para medir la eficiencia marginal del empaquetado completo. El modelo es utilizable como referencia reproducible gracias a que el codigo y el commit exacto (`9c7d67d26a9f`) estan publicados.
- Educacion y docencia en LLMs: permite inspeccionar un modelo generativo real de 478M con tokenizador y pesos publicados, ejecutable en GPU consumer, para explicar tokenizacion, atencion y decodificacion.
- Generacion de continuaciones cortas de texto en ingles en experimentos de laboratorio: con contexto de 2.048 tokens, sirve para pruebas de perplejidad y de generacion greedy sobre parrafos de FineWeb-Edu.
- Estudio de tokenizacion: al ser BPE a nivel de byte de 32.768 tokens con `[PAD]` como token de fin, permite analizar el comportamiento de secuencias mal formadas y de fin de documento.
- Comparacion controlada de hiperparametros: como se reutiliza la misma arquitectura y el mismo esquema de learning rate de v1, sirve de base para ablaciones sobre datos y empaquetado manteniendo constantes el resto de factores.
- Desarrollo de pipelines de generacion propios: la carga mediante `packedlm.convert.load_weights` y `generate_greedy` es un ejemplo funcional de inferencia con pesos safetensors sin pasar por Transformers.

## Benchmarks y rendimiento
Los unicos datos publicados son de perdida de validacion, no de benchmarks estandar (MMLU, HumanEval, GSM8K, etc. no disponibles).

| Metrica | Este modelo (paso 18.500) | v1 base (paso 18.500) |
|---|---|---|
| Perdida de validacion, protocolo de v1 (1.000 documentos retenidos de FineWeb-Edu, uno por fila, primeros 2.048 tokens), nats por token | 2,7439 | 2,7992 |
| Perdida en ventanas de validacion empaquetadas, nats por token | 2,7864 | no disponible |
| Pasos hasta igualar la perdida final de v1 | 12.794 (69% del recorrido) | no aplica |

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en float32 del repositorio ocupan 1,9 GB, por lo que la inferencia en float32 requiere aproximadamente 2 GB de VRAM mas el estado de atencion y el calculo de activaciones para 2.048 tokens; en mitad de precision (fp16/bf16) se puede reducir por debajo de 1,5 GB. No se documentan conversiones a fp16/bf16 ni cuantizaciones GGUF.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 4090, A100 o H100 se emplearian para pruebas de throughput o para reentrenar (el entrenamiento original se hizo en una H100).
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 6/8 GB, RTX 4060, RTX 4070 y superiores, a partir de la estimacion de VRAM anterior; no hay mediciones publicadas.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; los pesos requieren el codigo propio `packedlm` (commit `9c7d67d26a9f`), por lo que no son compatibles con `AutoModel`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perdida de validacion (protocolo v1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-from-scratch-479m-v2-base | 478.553.760 | 2.048 | 2,7439 nats/token | Apache-2.0 | Hugging Face, requere codigo propio |
| llm-from-scratch-479m-v1 | 478.553.760 (misma arquitectura) | 2.048 | 2,7992 nats/token | no disponible en la informacion | Hugging Face |
| llm-from-scratch-479m-v2-sft | misma base, ajustado con SFT | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos de 479M comparables con datos de perdida equivalentes.

## Limitaciones y advertencias
- Es un modelo base: no sigue instrucciones, no responde preguntas de forma directa ni garantiza formato de chat; su uso previsto es la continuacion de texto.
- Solo soporta ingles; no hay datos de cobertura multilingue.
- La ventana de contexto es corta (2.048 tokens), lo que limita tareas que requieran contexto extenso o recuperacion.
- Riesgo de alucinacion elevado: un modelo de 478M entrenado sobre 9,70B posiciones tiene capacidad limitada de almacenamiento de conocimiento factual.
- Usa codigo de modelo propio y no carga con `AutoModel` de Transformers; hay que fijar el commit `9c7d67d26a9f` del repositorio para reproducir la carga, y cambios posteriores del codigo pueden romper la compatibilidad.
- Los pesos se distribuyen en float32, lo que aumenta el espacio en disco y la VRAM frente a alternativas en fp16/bf16 o cuantizadas.
- La licencia Apache-2.0 permite uso comercial, pero el entrenamiento se hizo con FineWeb-Edu, cuyas condiciones de uso deben verificarse por el usuario.
- No hay benchmarks de calidad tarea a tarea ni mediciones de sesgo; no es apta para decisiones de produccion sin evaluacion adicional.
- Se trata de un proyecto educativo con 0 descargas y 0 likes en el momento de la consulta: sin evidencia comunitaria de robustez.

## Enlaces
- Hugging Face: https://huggingface.co/objones25/llm-from-scratch-479m-v2-base
- Codigo y resultados: https://github.com/objones25/llm-from-scratch-v2
- Panel de seguimiento: https://objones25.github.io/llm-from-scratch-v2/
- Modelo v1: https://huggingface.co/objones25/llm-from-scratch-479m-v1
- Variante SFT: https://huggingface.co/objones25/llm-from-scratch-479m-v2-sft
- Dataset: HuggingFaceFW/fineweb-edu (referenciado en la model card)
