# Xerv-AI/Torus-0.1

## Resumen

Torus-0.1 es un modelo de lenguaje causal de 128.607.232 parámetros desarrollado por Xerv-AI, entrenado con Incremental Predictive Coding (iPC), una alternativa biológicamente inspirada a la retropropagación global extremo a extremo. El modelo combina recurrencia circular con pesos compartidos (6 bloques únicos enlazados 2 veces, equivalentes a 12 capas efectivas), FlashAttention con máscara causal, salida temprana condicionada por confianza y aprendizaje continuo en línea mediante `ipc_step`.

La propuesta es relevante porque explora una regla de aprendizaje local por bloques sin grafo de autograd entre capas, lo que reduce el uso de VRAM durante el entrenamiento (hasta un 24,6 % menos en sus experimentos) y habilita actualización online en tiempo de inferencia. El contexto es de solo 512 tokens y el idioma soportado es únicamente inglés. Todos los entrenamientos y benchmarks se ejecutaron en una única AMD Instinct MI300X con ROCm y `bfloat16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con recurrencia circular (6 bloques únicos × 2 bucles = 12 capas efectivas), RMSNorm, RoPE, SwiGLU y FlashAttention causal |
| Parametros totales | 128.607.232 (~257M de capacidad efectiva por capas) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en `bfloat16` durante entrenamiento) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (librería `pytorch`) |

## Arquitectura y entrenamiento

El backbone consta de 6 bloques Transformer únicos que se aplican dos veces mediante un bucle circular, con `d_model = 1024`, 16 cabezas de atención (`head_dim = 64`), `d_ff = 2816` en la FFN SwiGLU, RMSNorm con `eps = 1e-6` y RoPE con `theta = 10000`. Cada bucle y bloque dispone de puertas residuales aprendidas (`loop_gates[n_loops, n_unique, d_model]`) que especializan la contribución de cada pasada. El tokenizador es `tiktoken` (vocabulario `gpt2` de 50.257 tokens, ampliado a 50.304 por alineación con tensor cores) y la cabeza LM está atada a los embeddings.

El entrenamiento usa Incremental Predictive Coding: cada bloque recibe un estado de actividad desacoplado (`detach`), se calcula el error de predicción de la capa superior con entropía cruzada y se propaga hacia abajo con un factor de amortiguación `gamma_x = 0.90`, sin grafo de autograd entre capas. El autor documenta cinco iteraciones (`ipc_v1` a `ipc_v4_true_local`) sobre `HuggingFaceFW/fineweb-edu` (`sample-10BT`) y un ajuste posterior con `yahma/alpaca-cleaned`; la versión final escala a 1.050 millones de tokens. La salida temprana se activa cuando `max P(y|x) >= tau`, permitiendo terminar en 6 capas efectivas en lugar de 12.

## Capacidades

- Generación de texto causal en inglés con ventana de 512 tokens.
- Razonamiento de corto alcance y respuesta a instrucciones tras el ajuste con `alpaca-cleaned`.
- Salida temprana condicionada por confianza (early exit) para reducir coste computacional en inferencia.
- Aprendizaje continuo en línea mediante `ipc_step`, que permite actualizar pesos con nuevos datos sin retropropagación global.
- Recurrencia circular con puertas por bucle que especializan el cómputo de cada pasada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación en investigación sobre reglas de aprendizaje locales: el modelo sirve como banco de pruebas reproducible para comparar iPC frente a retropropagación estándar en tareas de modelado de lenguaje con presupuesto de VRAM reducido.
- Aprendizaje continuo en producción de bajo volumen: `ipc_step` permite adaptar el modelo a dominios nuevos (por ejemplo, documentación interna) sin reentrenar desde cero ni mantener un grafo de autograd completo.
- Generación de texto en dispositivos con VRAM limitada: con 128,6 M de parámetros y pesos en `bfloat16`, el modelo cabe en GPUs de consumo y puede servir para prototipos de generación en inglés.
- Servicio de completado de texto de contexto corto: la ventana de 512 tokens es suficiente para autocompletado de párrafos, resúmenes breves y respuestas a instrucciones simples en inglés.
- Inferencia con presupuesto energético ajustado: la salida temprana por confianza reduce el número de capas efectivas cuando la predicción es segura, lo que baja el coste por token en despliegues con muchas consultas fáciles.
- Evaluación de ablaciones arquitectónicas: las puertas por bucle y la recurrencia circular permiten estudiar el efecto de compartir pesos entre capas en modelos pequeños.

## Benchmarks y rendimiento

Los datos disponibles provienen de las ablaciones del autor sobre `fineweb-edu` (`sample-10BT`), con perplejidad de validación (`val_ppl`):

| Variante | val_ppl | Notas |
|---|---|---|
| `ipc_v1` | 2116,01 | MSE local puro; desajuste de escala `1/(B*T)`; 24,6 % menos VRAM (19,92 GB vs 26,41 GB) |
| `ipc_v2` | 273,44 | Normalización de escala corregida; skip-error directo (`skip_alpha = 0.25`) |
| `ipc_v3` | 145,39 | Elimina la doble pasada; con `gamma_x = 1.0` equivale a backprop por bloques (4,9794, coincidencia a 4 decimales con el Transformer) |
| `ipc_v4_true_local` | 162,08 | iPC local puro sin skip-error; 24,6 % menos VRAM (19,91 GB), 18 % más lento (2,19 kJ/1M tok) |
| `alt_sparse_ipc` | 1307,58 | Saltar la mitad de bloques inferiores por paso; falla |
| `ipc_v4_nsettle2` | No disponible | `gamma_x = 0.7`, `n_settle = 2`; datos truncados en la información disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,26 GB en `bfloat16` solo para pesos (128,6 M × 2 bytes), más overhead de activaciones y caché KV para 512 tokens; el tamaño del repositorio es de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento se realizó en AMD Instinct MI300X (196,3 GB HBM3, 304 CUs, `gfx942`) con PyTorch 2.13.0+rocm7.1.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y probablemente en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la model card menciona inferencia local y en Colab con PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor reporta 2,19 kJ por millón de tokens para `ipc_v4_true_local` en MI300X, pero no cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Torus-0.1 | 128,6 M | 512 | Apache 2.0 | iPC, early exit, continual learning |
| GPT-2 small | 124 M | 1024 | MIT | Transformer estándar, ampliamente soportado |
| GPT-2 medium | 355 M | 1024 | MIT | Mayor capacidad, mismo ecosistema |
| Pythia-160M | 160 M | 2048 | Apache 2.0 | Suite de investigación con checkpoints intermedios |

La comparativa se basa en el tamaño y la categoría (modelos de lenguaje pequeños en inglés); no hay datos de benchmarks comunes que permitan comparar rendimiento directamente. Torus-0.1 se diferencia por la regla de aprendizaje iPC, la salida temprana y el aprendizaje continuo, pero su contexto de 512 tokens es inferior al de los alternativas citadas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Ventana de contexto de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación no cuantificado; el ajuste con `alpaca-cleaned` es limitado y no se reportan evaluaciones de fidelidad.
- La model card incluye una nota de honestidad del autor: con `gamma_x = 1.0` la regla iPC se reduce matemáticamente a retropropagación por bloques, por lo que la ganancia frente a backprop estándar depende de mantener `gamma_x < 1.0`.
- El autor documenta modos de fallo en `alt_sparse_ipc` (perplejidad 1307,58), lo que indica sensibilidad a la configuración de bloques activos.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de calidad para producción.
- No hay soporte documentado de tool calling, agentes ni cuantización GGUF, lo que limita su integración en pipelines estándar.
- El modelo es muy reciente (creado en diciembre de 2026) y tiene 202 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.1
- Resultados y logs: `results/` dentro del repositorio de Hugging Face
- Banner: `./charts/torus_01_banner.jpg` dentro del repositorio de Hugging Face
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste: https://huggingface.co/datasets/yahma/alpaca-cleaned
