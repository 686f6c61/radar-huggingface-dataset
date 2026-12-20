# prithd/hyb-attn3-ntk

## Resumen

`hyb_attn3-ntk` es un modelo de lenguaje de investigación de 21,5 millones de parámetros (5,16 M fuera de los embeddings) desarrollado por el usuario `prithd`. Se trata de un modelo base entrenado sobre 131 millones de tokens de FineWeb-Edu, sin ajuste por instrucciones, cuyo propósito es el estudio de arquitecturas híbridas que combinan capas recurrentes con atención softmax clásica.

La arquitectura consta de 6 capas de ancho 256 con 8 cabezas y MLP SwiGLU (×3). Cinco de las seis capas (0–2 y 4–5) son Gated DeltaNet con ShortConv causal, mientras que la capa 3 es atención softmax causal con RoPE. Sobre la longitud de entrenamiento (512 tokens) aplica un escalado de base RoPE NTK-aware que no requiere reentrenamiento.

Su relevancia reside en que valida experimentalmente, con tres semillas y protocolo pre-registrado, que un híbrido recurrente-atención supera en perplejidad a ambos progenitores dentro de rango y mantiene el rendimiento en secuencias de hasta 8192 tokens (16× la longitud de entrenamiento) gracias al ajuste NTK, algo que la atención pura no consigue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet con ShortConv causal (capas 0–2, 4–5) + atención softmax causal con RoPE (capa 3); MLP SwiGLU ×3 |
| Parámetros totales | 21.539.056 (5,16 M fuera de embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; extrapolación a 8192 tokens mediante NTK-aware RoPE base scaling |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 6 capas, ancho 256, 8 cabezas y MLP SwiGLU con factor de expansión 3. Las capas 0–2 y 4–5 implementan Gated DeltaNet con ShortConv causal (Yang et al., 2412.06464), un mecanismo de atención lineal recurrente. La capa 3 es atención softmax causal con RoPE. Para entradas superiores a 512 tokens, la capa de atención aplica escalado de base RoPE NTK-aware según `base · (T/512)^(d/(d−2))`, sin entrenamiento adicional. El modelo iguala en presupuesto de parámetros a una línea base íntegramente Gated DeltaNet, sustituyendo una capa recurrente por atención.

El entrenamiento usó FineWeb-Edu (`sample-10BT`) tokenizado con el tokenizer de Mistral-7B-v0.1 (vocabulario de 32k). Se realizaron 8000 pasos con contexto de 512 y batch 32, totalizando 131 M de tokens. El optimizador fue AdamW con lr 0.0015, betas (0.9, 0.95), weight decay 0.1, warm-up lineal del 2 %, decaimiento coseno hasta el 10 % y gradient clip 1.0. Se entrenó en fp16 con autocast sobre una única Kaggle T4, unos 67 minutos por semilla. El repositorio contiene la semilla 0 en la raíz y las semillas 1 y 2 en `seed1/` y `seed2/`. No se aplicó RLHF ni DPO; es un modelo base. El autor no reclama novedad metodológica: todos los componentes son técnicas publicadas, en la línea de Samba, Qwen3-Next y Kimi Linear.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo base (sin ajuste por instrucciones).
- Modelado de lenguaje y continuación de contexto con ventana de entrenamiento de 512 tokens.
- Extrapolación a contextos largos de hasta 8192 tokens mediante NTK-aware RoPE base scaling.
- Copia fiel de contexto: NLL de tokens de copia de 1.410 ± 0.027, mejor que ambos progenitores.
- Razonamiento de largo alcance moderado: perplejidad de 60.07 ± 1.99 en el rango 4096–8192 con T=8192.
- No soporta tool calling ni function calling (modelo base de investigación).
- No soporta agentes ni razonamiento multi-paso (sin ajuste por instrucciones).
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Multilingüe: no; solo inglés.

## Casos de uso

- Investigación de arquitecturas híbridas recurrente-atención: el modelo sirve como referencia reproducible con tres semillas y protocolo pre-registrado para validar hipótesis sobre mezclas de Gated DeltaNet y atención softmax en presupuestos de parámetros pequeños.
- Estudio de extrapolación de contexto: permite medir el efecto del escalado NTK-aware RoPE en secuencias de hasta 8192 tokens (16× la longitud de entrenamiento) sin reentrenamiento, comparando contra líneas base de atención pura y recurrente pura.
- Análisis de dinámicas de copia frente a generación novedosa: la separación entre NLL de tokens de copia (1.410) y de tokens novel (4.038) permite estudiar cómo las arquitecturas híbridas balancean memorización de contexto y predicción genuina.
- Benchmark de robustez en modelos pequeños: la batería de robustez (bucles de repetición greedy del 11,8 %, diversidad de 4-gramas de 0,291, ruido de caracteres) sirve como referencia para evaluar modelos de menos de 25 M de parámetros.
- Experimentos de destilación o ajuste fino desde cero: al ser un modelo base Apache 2.0 de 21,5 M de parámetros entrenable en una T4 en ~67 minutos, es adecuado como punto de partida para estudios de ajuste con presupuesto de cómputo mínimo.
- Validación de implementaciones de atención lineal: el `modeling_hyb_attn3.py` standalone reproduce los logits del código de entrenamiento con error 0.0e+00 en las tres semillas, dentro y más allá de 512 tokens, lo que lo hace útil como oráculo de referencia para verificar kernels de Gated DeltaNet.

## Benchmarks y rendimiento

Resultados en el split de test retenido (10 M de tokens de FineWeb-Edu, decontaminado por hash de documento, URL, texto exacto y 13-gramas; usado una sola vez tras pre-registrar hipótesis). Media ± desviación estándar sobre 3 semillas:

| Modelo | ppl @512 | NLL copia | NLL novel | ppl 1024–2048 (T=2048) | ppl 4096–8192 (T=8192) |
|---|---|---|---|---|---|
| Gated DeltaNet + ShortConv | 55.69 ± 0.11 | 2.095 ± 0.048 | 4.068 ± 0.002 | 60.36 ± 0.34 | 59.28 ± 0.23 |
| Softmax attention (RoPE) | 57.37 ± 0.07 | 1.557 ± 0.047 | 4.115 ± 0.002 | 305.25 ± 21.03 | 348.37 ± 18.49 |
| Softmax attention + NTK | 57.37 ± 0.07 | 1.557 ± 0.047 | 4.115 ± 0.002 | 143.70 ± 10.63 | 286.03 ± 19.10 |
| hyb_attn3 (sin NTK) | 52.93 ± 0.10 | 1.410 ± 0.027 | 4.038 ± 0.001 | 61.51 ± 1.16 | 69.90 ± 1.47 |
| hyb_attn3-ntk (este modelo) | 52.93 ± 0.10 | 1.410 ± 0.027 | 4.038 ± 0.001 | 56.55 ± 0.34 | 60.07 ± 1.99 |

Lectura de los datos: dentro de rango, el híbrido supera a ambos progenitores en perplejidad a 512 (más de 2 SD agrupadas). En copia de contexto supera a ambos y conserva la ventaja del modelo recurrente en tokens novel. Con NTK, la capa de atención no degrada a 16× la longitud de entrenamiento: en 4096–8192 iguala al modelo recurrente sin diferencia significativa, mientras que la atención pura se descompone (348.37 ± 18.49).

Batería de robustez (split de validación, 3 semillas):

| Métrica | Familia de este modelo | GDN + ShortConv | Atención |
|---|---|---|---|
| Bucles de repetición greedy (prompts/semilla: 96/96/24) | 11,8 % ± 4,2 % | 9,0 % ± 1,2 % | 20,8 % ± 7,2 % |
| Diversidad de 4-gramas | 0,291 | 0,372 | 0,370 |
| Ruido de caracteres, ΔNLL a p=0.05 | +2,349 | +2,351 | +2,353 |
| Menor perplejidad en 7 splits out-of-domain | 7 de 7 | 0 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB; con 21,5 M de parámetros en fp16 el peso ronda los 43 MB, más activaciones, por lo que cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entrenó en una Kaggle T4. Una RTX 4090 o superior es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el modelo no usa `transformers`; requiere PyTorch 2.4 o superior, `safetensors` y `tokenizers`, cargando mediante `modeling_hyb_attn3.load_model(path)`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento de 131 M de tokens tardó ~67 minutos por semilla en una T4, lo que da una referencia indirecta del orden de magnitud, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ppl @512 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyb_attn3-ntk | 21,5 M (5,16 M no-embedding) | 512 entrenamiento; 8192 con NTK | 52.93 ± 0.10 | Apache 2.0 | Hugging Face (`prithd/hyb-attn3-ntk`) |
| Gated DeltaNet + ShortConv (línea base del autor) | Mismo presupuesto | 512 entrenamiento | 55.69 ± 0.11 | No disponible | No disponible como repo independiente |
| Softmax attention (RoPE) (línea base del autor) | Mismo presupuesto | 512 entrenamiento | 57.37 ± 0.07 | No disponible | No disponible como repo independiente |
| Samba, Qwen3-Next, Kimi Linear | No disponible (mencionados como estilo arquitectónico) | No disponible | No disponible | No disponible | No disponible |

Las dos primeras alternativas son las líneas base entrenadas por el propio autor con la misma receta y número de parámetros, por lo que la comparación es controlada en presupuesto y datos. Los modelos citados como referencia estilística (Samba, Qwen3-Next, Kimi Linear) no tienen cifras comparables en la información disponible.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a prompts conversacionales ni sigue instrucciones de forma fiable; no debe usarse en producción downstream.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse únicamente con FineWeb-Edu en inglés hereda los sesgos de ese corpus.
- Riesgo de alucinación: alto para un modelo de 21,5 M de parámetros y 131 M de tokens de entrenamiento; la perplejidad de ~53 en test indica un modelado limitado.
- Menor diversidad: la diversidad de 4-gramas (0,291) es inferior a la de su progenitor recurrente (0,372) en 4,4 SD; el autor recomienda usar penalización por repetición al muestrear.
- Bucles de repetición greedy: 11,8 % ± 4,2 % de prompts, no significativamente superior al progenitor recurrente (+0,9 SD) pero notable; se debe evitar decodificación greedy sin penalización.
- Subconfianza en copia: el modelo infraconfía en predicciones de copia (predice el token que siguió al mismo 3-grama antes en el contexto); la model card lo señala como una limitación no favorecedora.
- Idioma: solo inglés; no hay soporte multilingüe.
- Contexto: entrenado a 512 tokens; la extrapolación a 8192 depende del NTK-aware RoPE base scaling y solo se ha validado hasta esa longitud.
- Licencia: Apache 2.0 permite uso comercial, pero el autor declara explícitamente que el modelo es para investigación de arquitectura, no para uso downstream.
- Dependencias: no funciona con `transformers`; requiere cargar código propio del repositorio (`modeling_hyb_attn3.py`), lo que implica ejecutar código no auditado por el ecosistema estándar.
- Semillas: el repositorio incluye tres semillas; la semilla 0 en la raíz no fue seleccionada por resultados, pero conviene verificar qué semilla se carga en producción experimental.

## Enlaces

- Hugging Face: https://huggingface.co/prithd/hyb-attn3-ntk
- Paper de Gated DeltaNet (Yang et al., 2412.06464): https://arxiv.org/abs/2412.06464
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio de investigación del autor (experimentos `C-B`, `C-C`, `S4-T`, pre-registro y scripts de análisis): mencionado en la model card, URL no disponible en la información proporcionada.
