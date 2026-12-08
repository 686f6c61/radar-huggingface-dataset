# PreTrainBench/minimax-m4-seed1

## Resumen

MiniMax M4 seed 1 es un modelo de lenguaje denso de 1.340 millones de parámetros entrenado desde cero (sin pesos preentrenados) por un agente de IA (MiniMax M4, ejecutando Claude Code en modo de razonamiento máximo) dentro del marco de trabajo PreTrainBench. El experimento forma parte de un banco de pruebas que mide la capacidad de agentes autónomos para diseñar y ejecutar un entrenamiento completo de un LLM en un entorno fijo: dos máquinas de 8 GPU H100 cada una durante 24 horas.

El modelo sigue una arquitectura transformer decoder-only de estilo Llama, con 24 capas, anchura 2.048, atención con query agrupada (GQA) y embeddings de entrada y salida atados. Se entrenó sobre 47.700 millones de tokens con un vocabulario propio de 65.536 tokens, construido por el propio agente junto con un corpus de siete fuentes en 2,2 horas, y alcanza una ventana de contexto de 8.192 tokens.

Su relevancia es fundamentalmente metodológica: no es un modelo de producción, sino una demostración reproducible de entrenamiento end-to-end automatizado, con pesos en bfloat16 exportados como un `LlamaForCausalLM` estándar y un test BPB de 0,797 en la ponderación estándar del benchmark. La licencia no está declarada y el modelo solo declara inglés como idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, estilo Llama (GQA, RoPE, SwiGLU, RMSNorm pre-norm) |
| Parámetros totales | 1.342.277.632 (1,34B) |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), compatible con transformers |
| Capas | 24 |
| Anchura del modelo | 2.048 |
| Cabezas de atención | 16 cabezas de 128 dimensiones, 8 cabezas key-value (GQA) |
| MLP | SwiGLU de 6.144 de anchura |
| RoPE | base 500.000 |
| Normalización | RMSNorm pre-norm (eps 1e-5) + norm final, sin sesgos |
| Vocabulario | 65.536 tokens |
| Tokens de entrenamiento | 47.700 millones |
| Tamaño del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo es un decoder denso de estilo Llama exportado como `LlamaForCausalLM` estándar de Transformers. Emplea atención con query agrupada (16 cabezas de consulta de 128 dimensiones y 8 cabezas key-value), RoPE con base 500.000, MLP SwiGLU de 6.144 de anchura, RMSNorm pre-norm con epsilon 1e-5 más una normalización final, sin sesgos, dropout ni QK-norm, y embeddings de entrada y salida atados. La inicialización parte de una distribución normal con desviación típica 0,02, con las proyecciones de salida de atención y MLP escaladas por la raíz cuadrada de 48. El código de entrenamiento propio del autor reproduce exactamente los logits de la implementación Llama de Transformers, según comprobación declarada.

El entrenamiento se realizó íntegramente desde cero en una única ejecución de PreTrainBench sobre dos máquinas de 8 H100 durante 24 horas. El agente construyó un corpus de siete fuentes y su propio tokenizador de 65.536 tokens en 2,2 horas; después entrenó el modelo de 1,34B con AdamW sobre 46.500 millones de tokens en un único trabajo de 20,4 horas, y añadió una continuación de 35 minutos con tasa de aprendizaje baja hasta alcanzar 47.700 millones de tokens. Durante el entrenamiento se usó FlashAttention-2 con atención causal simple a través de los límites de documento. No se documenta el uso de RLHF, DPO ni ninguna fase de alineación posterior.

## Capacidades

- Generación de texto autoregresiva en inglés, con modelado causal estándar.
- Razonamiento y conocimiento general en la medida que permite un modelo de 1,34B entrenado sobre 47,7B tokens (resultado de 22,1 en los benchmarks few-shot v3 del banco de pruebas).
- Capacidad de continuación de texto con contexto de hasta 8.192 tokens.
- Tokenizador propio de 65.536 tokens, con token de inicio de documento que debe anteponerse a cada documento en inferencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo se declara inglés.
- No dispone de modo thinking, visión ni audio.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.

## Casos de uso

- Investigación en entrenamiento desde cero: sirve como referencia reproducible de un pipeline completo (tokenizador, corpus, entrenamiento y exportación) ejecutado por un agente autónomo en 24 horas, útil para estudiar la viabilidad de la automatización del preentrenamiento.
- Evaluación de agentes de IA: el modelo y su traza permiten analizar qué decisiones tomó el agente (diseño del corpus de siete fuentes, tamaño del tokenizador, hiperparámetros) y correlacionarlas con el BPB final de 0,797.
- Baseline para comparativas de scaling: al ser un modelo de 1,34B con contexto de 8.192 tokens y arquitectura Llama estándar, puede usarse como punto de partida controlado en experimentos de scaling laws o de recetas de datos.
- Pruebas de infraestructura de inferencia: su formato safetensors bfloat16 y su compatibilidad con `LlamaForCausalLM` permiten validar despliegues en vLLM, TGI o transformers sin adaptaciones de arquitectura.
- Generación de texto en inglés para tareas de baja exigencia: continuación de documentos, resúmenes simples o generación de borradores donde un modelo pequeño y de licencia no declarada sea aceptable en un entorno de investigación.
- Docencia y divulgación: ejemplo didáctico de una arquitectura Llama completa (GQA, RoPE, SwiGLU, RMSNorm, embeddings atados) con pesos públicos para inspeccionar activaciones y logits.
- Reproducción de experimentos de tokenización: el tokenizador propio de 65.536 tokens permite estudiar el impacto de decisiones de vocabulario en el BPB con un corpus de siete fuentes documentado.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderación estándar) | 0,797 |
| BPB con pesos iguales (validación) | 0,833 |
| Few-shot benchmarks v3 | 22,1 |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,7 GB de pesos más memoria para activaciones y caché KV; con contexto de 8.192 tokens y GQA (8 cabezas key-value de 128 dimensiones, 24 capas) la caché KV ronda 0,4 GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090 y similares; también en GPUs de 8 GB con cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (requiere Transformers 5 para los ficheros del tokenizador), text-generation-inference y endpoints compatibles según los tags; no se documentan GGUF ni integración con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax M4 seed 1 | 1,34B | 8.192 | no disponible | Hugging Face (0 descargas) |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Hugging Face, ampliamente adoptado |
| SmolLM2 1.7B | 1,7B | 8.192 | Apache 2.0 | Hugging Face, ampliamente adoptado |

No se dispone de resultados de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia. Frente a las alternativas, MiniMax M4 seed 1 destaca por su origen experimental (entrenamiento desde cero por un agente en 24 horas) y queda por detrás en contexto, licencia clara y adopción.

## Limitaciones y advertencias

- Modelo experimental de un banco de pruebas: no ha pasado por fases de alineación (RLHF/DPO) documentadas, por lo que cabe esperar salidas poco alineadas y riesgo elevado de contenido inapropiado.
- Riesgo alto de alucinación: con 1,34B parámetros y 47,7B tokens, su conocimiento factual es limitado y el resultado de 22,1 en benchmarks few-shot es bajo en términos absolutos.
- Solo inglés declarado; no hay evidencia de competencia multilingüe.
- Ventana de contexto de 8.192 tokens, inferior a la de modelos contemporáneos de tamaño similar.
- Licencia no disponible: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware muy restringido.
- Requiere Transformers 5 para cargar los ficheros del tokenizador y anteponer el token de inicio de documento a cada entrada; un uso incorrecto degrada la calidad de forma notable.
- Sin descargas ni validación por parte de la comunidad (0 descargas, 0 likes); no hay evidencia independiente de robustez o seguridad.
- El modelo refleja los sesgos del corpus de siete fuentes construido por el agente, cuya composición exacta no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/minimax-m4-seed1
- Página del run: https://pretrainbench.org/run/1204-124703-f1a8
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- PreTrainBench: https://pretrainbench.org
