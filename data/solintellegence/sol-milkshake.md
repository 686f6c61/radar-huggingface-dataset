# solintellegence/Sol-Milkshake

## Resumen

Sol Milkshake es un modelo de lenguaje causal de tipo decoder-only desarrollado por solintellegence, concebido como experimento de investigación sobre recurrencia de profundidad, memoria local y optimización hiperesférica en Apple Silicon mediante el framework MLX. Con solo 2.990.000 parámetros, es un modelo de escala muy reducida orientado a validar ideas arquitectónicas más que a competir en calidad de generación.

Su innovación principal reside en el reciclaje de bloques: almacena cinco bloques transformer pero los aplica once veces (un preludio, tres bloques intermedios reutilizados tres veces cada uno y una coda), complementados con una memoria de patrones de tokens tipo n-grama tensorizada y una memoria rodante por fragmentos. El contexto es de 2.048 tokens y el tokenizador es un BPE a nivel de byte de 2.048 entradas.

El modelo no ha recibido ajuste por instrucciones y solo genera completaciones de texto en inglés. Su relevancia es puramente investigadora: documenta de forma transparente el proceso de preentrenamiento, recuperación de checkpoint y evaluación, con la advertencia explícita de que las puntuaciones publicadas están afectadas por el proceso de selección y no constituyen una estimación limpia sobre datos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con profundidad recurrente (5 bloques almacenados, 11 aplicaciones efectivas) y memorias auxiliares |
| Parametros totales | 2.990.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en NPZ de MLX, sin variantes cuantizadas documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | MLX NPZ (model.npz) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de anchura oculta 192 con atención de 6 cabezas de consulta y 2 cabezas KV de dimensión 32, normalización unitaria de Q/K con RoPE, sustracción de valores XSA y residuales de valor. La FFN usa SiLU con compuerta y anchura 512. El diseño recurrente distribuye el cómputo en un preludio, tres bloques intermedios aplicados tres veces cada uno y una coda. Se añaden dos mecanismos de memoria: una memoria local de patrones de tokens tensorizada de rango 26 sobre n-gramas de 2 a 5, y una memoria rodante de fragmentos de 32 tokens con 32 ranuras y anchura 64. El enrutamiento aplica un primer pase completo y después capacidades del 75% y 50% de tokens. Los embeddings de tokens están atados a la cabeza de salida.

El preentrenamiento acumuló 2.526.565.888 exposiciones de tokens sobre FineWeb-Edu, FinePDFs-Edu, subconjuntos multidisciplinares y de pregunta-respuesta de English UltraFineWeb, Cosmopedia y FineMath. La fase de recuperación mezcló un 70% del currículo original congelado, un 15% de Cosmopedia-v2 en inglés y un 15% de FinePhrase, manteniendo fijos el tokenizador, los flujos preparados y las reglas de filtrado, deduplicación y descontaminación. El registro del entrenamiento está en `training_state.json`. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto por completación autoregresiva en inglés.
- Razonamiento y conocimiento factual muy limitados por la escala del modelo.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de pensamiento.
- Multilingüismo inexistente más allá del inglés.
- No está ajustado por instrucciones: no responde a formatos de chat ni a comandos directos.

## Casos de uso

- Investigación sobre profundidad recurrente: permite experimentar con reciclaje de bloques y medir el efecto en calidad frente a un transformer de profundidad fija equivalente en parámetros.
- Estudio de memorias auxiliares: la memoria de n-gramas y la memoria rodante por fragmentos se pueden ablacionar para evaluar su contribución a la coherencia local.
- Validación de optimización hiperesférica: sirve como banco de pruebas reproducible para comparar técnicas de optimización en MLX sobre Apple Silicon.
- Docencia y divulgación: su tamaño de 2,99 millones de parámetros y su implementación autocontenida permiten ejecutarlo y diseccionarlo en un portátil con chip Apple.
- Pruebas de pipelines de inferencia MLX: útil para validar integraciones de MLX, tokenizers y huggingface_hub antes de escalar a modelos mayores.
- Reproducción de experimentos de selección de checkpoint: el repositorio incluye salidas de evaluación y metadatos que permiten estudiar cómo la selección de checkpoint infla las métricas reportadas.

## Benchmarks y rendimiento

| Benchmark | Ejemplos | Precisión normalizada |
|---|---:|---:|
| HellaSwag | 10.042 | 25,02% |
| ARC-Easy | 2.376 | 29,76% |
| ARC-Challenge | 1.172 | 22,70% |
| PIQA | 1.838 | 52,50% |
| ArithMark-3 | 1.000 | 30,60% |

Las cuatro tareas de lenguaje usaron sus divisiones zero-shot completas con `lm-eval` 0.4.12; ArithMark-3 empleó tokenización independiente y precisión normalizada. El índice local Intelligence Index del modelo es 3,158. El autor advierte que el mismo conjunto de benchmarks se usó para seleccionar el checkpoint de recuperación, por lo que las cifras no son una estimación sobre datos no vistos y no han sido verificadas por una evaluación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (2,99 millones de parámetros en NPZ); no se documentan variantes cuantizadas.
- GPU recomendadas: no aplica en el sentido convencional; el modelo está implementado para MLX y Apple Silicon.
- Cabe en cualquier GPU de consumo y en memoria unificada de cualquier chip Apple, dado su tamaño reducido.
- Opciones de despliegue: MLX (>= 0.29) con el cargador `modeling_sol_milkshake.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sol Milkshake | 2,99 M | 2.048 | CC BY 4.0 | MLX NPZ | Profundidad recurrente y memorias auxiliares; solo inglés |
| Modelos de investigación de escala similar (p. ej. variantes TinyStories) | 1-15 M | 512-2.048 | Variable | safetensors, GGUF | No disponible comparación directa de rendimiento en la información proporcionada |
| Modelos pequeños de propósito general (p. ej. Qwen2.5-0.5B) | 500 M | 32.768 | Apache 2.0 | safetensors, GGUF | No disponible comparación directa de rendimiento en la información proporcionada |

No se dispone de datos de benchmarks comparables de terceros en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Las completaciones pueden ser repetitivas, incoherentes o incorrectas, según advierte el propio autor.
- No está ajustado por instrucciones, por lo que no debe usarse como asistente conversacional.
- Solo soporta inglés; no hay capacidades multilingües.
- Las métricas publicadas están sesgadas por el uso del mismo conjunto de evaluación para seleccionar el checkpoint; no son una estimación limpia.
- No hay evaluación independiente que verifique los resultados.
- Riesgo elevado de alucinación y de conocimiento factual erróneo por la escala del modelo.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero las licencias de los datasets aplican por separado.
- El formato de pesos es específico de MLX; no hay conversión documentada a GGUF ni a safetensors estándar.
- No apto para producción en tareas de calidad: su finalidad es la investigación arquitectónica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solintellegence/Sol-Milkshake
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Framework MLX: https://github.com/ml-explore/mlx
- Librería tokenizers: https://github.com/huggingface/tokenizers
- Cliente huggingface_hub: https://github.com/huggingface/huggingface_hub
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
