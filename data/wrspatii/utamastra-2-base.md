# wrspatii/utamastra-2-base

## Resumen

Utamastra-2-base es un modelo de lenguaje causal de pesos abiertos desarrollado por WRSPATI (wrspatii), entrenado desde cero sobre un corpus bilingue en ingles e indonesio que incluye matematicas y codigo Python. Cuenta con 124.278.528 parametros (aproximadamente 124,28 millones) y emplea la arquitectura propietaria Kanasra-Ha v4 (`KanasraHaModel`), una variante de transformer con un mecanismo de desplazamiento de canales denominado `HaShift25Function` que mueve el 25% de las dimensiones ocultas a lo largo del eje de secuencia.

El modelo esta disenado como base preentrenada (no instruida) para generacion de texto, con una longitud de contexto de 1.024 tokens y un vocabulario de 32.768 entradas mediante un tokenizador BPE propio. Su relevancia radica en ser un ejercicio de entrenamiento completo desde cero con recursos modestos (dos NVIDIA Tesla T4) y licencia Apache 2.0, lo que lo hace util como referencia reproducible de pipeline de preentrenamiento y como punto de partida para fine-tuning en tareas bilingues ingles-indonesio.

El checkpoint publicado corresponde al paso 13.500 de un plan de 28.600 pasos, tras haber procesado aproximadamente 884,7 millones de tokens de un corpus total de 1.879.668.225 tokens, por lo que se trata de un modelo parcialmente entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kanasra-Ha v4 (`KanasraHaModel`), transformer causal con `HaShift25Function` |
| Parametros totales | 124.278.528 (~124,28 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (~474,09 MB) |

Especificaciones adicionales: 14 capas (`n_layers`), dimension oculta `d_model` de 768, 12 cabezas de atencion, FFN SwiGLU de dimension 2048, RMSNorm con `eps = 1e-6`, RoPE con `theta = 10000.0`, `shift_ratio` de 0,25, weight tying entre `lm_head.weight` y `tok_emb.weight`, tokenizador BPE propio (`utamastra2_bpe_32k.json` / `tokenizer.json`), precision float16 con AMP.

## Arquitectura y entrenamiento

La arquitectura Kanasra-Ha v4 es un transformer causal que integra atencion de producto escalar escalada de PyTorch (`F.scaled_dot_product_attention(is_causal=True)`), RoPE para codificacion posicional, normalizacion RMSNorm y capas feed-forward SwiGLU. Su innovacion principal es `HaShift25Function`, un mecanismo de desplazamiento de canales que mueve el 25% de las dimensiones ocultas a lo largo del eje de secuencia, lo que introduce mezcla de informacion entre posiciones fuera de la atencion estandar.

El preentrenamiento se realizo sobre shards binarios `uint16` empaquetados del dataset `wrspatii/lila-1B`, con un total de 1.879.668.225 tokens divididos en 99,5% entrenamiento y 0,5% validacion por shard. La composicion del corpus es: `en_edu.bin` con 800.000.000 tokens (42%), `math.bin` con 500.000.000 (26%), `edu_books.bin` con 300.000.000 (16%), `id_wiki.bin` con 250.701.445 (14%) y `python_edu.bin` con 28.966.780 (2%). La optimizacion uso Fused AdamW con betas (0,9; 0,95), weight decay 0,1, gradient clipping 1,0, batch micro de 4 secuencias por GPU, acumulacion de gradientes de 8 pasos, 65.536 tokens efectivos por paso, learning rate pico de 5e-4 con minimo de 5e-5, warmup de 600 pasos y decaimiento coseno en un plan de 28.600 pasos. El entrenamiento se ejecuto en 2x NVIDIA Tesla T4 (14,56 GB de VRAM cada una) con PyTorch DDP, a una velocidad media de ~22.044 tokens/s. El checkpoint guardado en el paso 13.500 equivale a ~884,7 millones de tokens vistos. No se menciona RLHF, DPO ni fine-tuning de instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles e indonesio, con enfasis en contenido educativo, matematicas y codigo Python por la composicion del corpus.
- Modelado de lenguaje causal puro: no se ha aplicado ajuste de instrucciones ni de conversacion, segun indica la propia model card.
- Capacidad de continuacion y completado de texto y codigo, util como base para fine-tuning.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), vision, audio ni otras modalidades.
- Capacidad multilingue limitada a los dos idiomas del corpus (en, id).

## Casos de uso

- Fine-tuning para asistencia en indonesio: el modelo parte de un corpus con 250.701.445 tokens de `id_wiki.bin`, por lo que puede ajustarse para tareas de generacion y resumen en indonesio con un coste de adaptacion bajo.
- Generacion y autocompletado de codigo Python: el 2% del corpus (`python_edu.bin`, 28.966.780 tokens) aporta base para completar fragmentos y funciones, integrable en editores o scripts de asistencia.
- Resolucion de problemas matematicos basicos: el 26% del corpus (`math.bin`, 500.000.000 tokens) lo hace adecuado como base para fine-tuning en aritmetica y problemas escolares.
- Experimentacion academica en arquitecturas: al ser un modelo de 124,28 M con una arquitectura propietaria documentada (`HaShift25Function`), sirve para reproducir y comparar el efecto del desplazamiento de canales frente a transformers estandar.
- Generacion de material educativo: el 42% de `en_edu.bin` y el 16% de `edu_books.bin` permiten usarlo como base para completar texto didactico en ingles.
- Prototipado de pipelines de preentrenamiento: la model card detalla hiperparametros, hardware (2x T4) y curva de perdida, lo que lo convierte en referencia para disenar entrenamientos desde cero con presupuesto reducido.
- Inferencia local de bajo coste: con ~474,09 MB en safetensors float16 y 124,28 M de parametros, cabe en GPU de consumo y en CPU, adecuado para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo registra perdida de validacion y perplejidad durante el preentrenamiento:

| Checkpoint | Tokens vistos | Validation loss | Perplejidad |
|---|---:|---:|---:|
| Step 500 | 32,8 M | 5,2100 | 183,10 |
| Step 1.000 | 65,5 M | 4,3698 | 79,03 |
| Step 2.000 | 131,1 M | 3,6970 | 40,33 |
| Step 3.000 | 196,6 M | 3,4558 | 31,69 |
| Step 4.000 | 262,1 M | 3,4663 | 32,02 |
| Step 5.000 | 327,7 M | 3,3917 | 29,72 |
| Step 6.000 | 393,2 M | 3,2148 | 24,90 |
| Step 7.000 | 458,8 M | 3,1904 | 24,30 |
| Step 8.000 | 524,3 M | 3,1592 | 23,55 |
| Step 9.000 | 589,8 M | 3,0151 | 20,39 |
| Step 10.000 | 655,4 M | 3,0731 | 21,61 |
| Step 11.000 | 720,9 M | 2,8878 | 17,95 |

La model card advierte explicitamente de que estas metricas reflejan el rendimiento de modelado de lenguaje durante el preentrenamiento y no deben interpretarse como evidencia de capacidad de seguir instrucciones o de conversacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, los pesos ocupan ~474,09 MB; con cache KV para 1.024 tokens y overhead de activaciones, la inferencia cabe en torno a 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el propio entrenamiento se realizo en 2x NVIDIA Tesla T4 de 14,56 GB, y para inferencia basta una T4, una RTX 3060 o superior.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares, asi como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo con `custom_code` (`KanasraHaModel`) y tokenizador propio, requiere cargar el codigo remoto del repositorio; es compatible con PyTorch y transformers con `trust_remote_code=True`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible para inferencia; solo se conoce la velocidad de entrenamiento (~22.044 tokens/s en 2x T4).

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparativa de rendimiento con alternativas. A continuacion se comparan solo atributos estructurales con modelos de tamano y categoria similares:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Utamastra-2-base | 124,28 M | 1.024 | Apache 2.0 | safetensors | Arquitectura Kanasra-Ha v4, bilingue en/id, preentrenado desde cero |
| GPT-2 (124 M) | 124 M | 1.024 | MIT | safetensors / PyTorch | Transformer estandar, solo ingles, ampliamente soportado |
| GPT-Neo (125 M) | 125 M | 2.048 | MIT | safetensors / PyTorch | Transformer estandar, solo ingles |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | safetensors | Entrenado sobre corpus web amplio, soporte en llama.cpp y transformers |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no debe esperarse comportamiento conversacional ni seguimiento de ordenes; la model card lo advierte de forma explicita.
- Checkpoint parcial: el peso publicado corresponde al paso 13.500 de 28.600 planificados (~884,7 M de tokens vistos de 1.879.668.225), por lo que el entrenamiento no esta completado.
- Contexto corto: 1.024 tokens limita tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Cobertura idiomatica restringida: solo ingles e indonesio; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion: al ser un modelo de 124,28 M preentrenado sobre corpus educativo y wiki, la generacion de hechos puede ser imprecisa; no hay evaluaciones de factualidad publicadas.
- Sesgos: no se documentan analisis de sesgos; el corpus `id_wiki.bin` y `en_edu.bin` puede arrastrar sesgos de sus fuentes.
- Dependencia de codigo remoto: requiere `trust_remote_code=True` para cargar `KanasraHaModel`, lo que implica ejecutar codigo del autor del repositorio.
- Soporte de herramientas limitado: no hay evidencia de integracion en vLLM, llama.cpp, Ollama o TGI, lo que complica el despliegue en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y sin documentacion de evaluaciones de seguridad.
- Repositorio con pocas descargas (39) y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/utamastra-2-base
- Perfil del autor en Hugging Face: https://hf.co/wrspatii
- Sitio web del autor: https://wrspati.ai.id
- Dataset de preentrenamiento: https://huggingface.co/datasets/wrspatii/lila-1B
- Logo del autor (repositorio GitHub): https://raw.githubusercontent.com/wrspatii/wrspatii/refs/heads/main/wrspati.svg
