# Satyajeeth/tina-math

## Resumen

TINA-Math es un modelo de lenguaje decoder-only de 5,84 millones de parámetros entrenado desde cero por Satyajeeth en una única máquina Apple Silicon con PyTorch MPS, sin cómputo de pago. Es una variante especializada en aritmética elemental de la familia TINA, diseñada para la tarea de continuación de problemas matemáticos de primaria que evalúa el Neo-Open-SLM Leaderboard (ArithMark-3, junto con HellaSwag, ARC y PIQA).

El modelo parte de un preentrenamiento base estilo nanoGPT sobre FineWeb-Edu y WikiText (~1.100 millones de tokens) y se afina después con un corpus sintético de ~500.000 problemas aritméticos generados por plantillas, mezclado 70/30 con el corpus base. Su relevancia es fundamentalmente metodológica: demuestra hasta dónde se puede llevar un modelo de menos de 10 millones de parámetros en una tarea estrecha con hardware de consumo gratuito.

No es un modelo de propósito general. Fuera de la familia de tareas de continuación aritmética se comporta como un LM diminuto entrenado desde cero, con resultados cercanos al azar en la mayoría de benchmarks de lenguaje. El contexto es de solo 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo nanoGPT), embeddings atados |
| Parametros totales | 5.839.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor recomienda float32 para reproducir resultados) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code=True) |
| Capas | 6 |
| Dimension oculta | 256 |
| Cabezas de atencion | 8 |
| Vocabulario | 4096 (BPE a nivel de byte) |
| Tamano del repo | 0,0 GB (metadatos del Hub) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 6 capas, dimensión oculta 256, 8 cabezas de atención y embeddings atados, con un vocabulario de 4096 tokens BPE a nivel de byte. Se distribuye con un wrapper propio de `transformers` que exige `trust_remote_code=True`; ese código remoto conserva la cola de las entradas más largas que el contexto y devuelve logits de longitud completa e invariantes al batch.

El entrenamiento tiene dos fases. La base se preentrenó desde cero (sin usar ningún modelo preentrenado previo) sobre FineWeb-Edu y WikiText, aproximadamente 1.100 millones de tokens, con contexto de 256 tokens. Después se afinó partiendo de ese checkpoint base con un corpus sintético de unas 500.000 preguntas aritméticas de primaria, mezclado aproximadamente 70/30 con el corpus de texto base para retener capacidad lingüística. Los problemas sintéticos se generan por plantillas de la misma familia de formato que ArithMark (suma, resta, multiplicación, división, dinero, medidas, tiempo, comparación, datos, fracciones, geometría, patrones y problemas de dos pasos), con nombres, números y unidades generados aleatoriamente.

El autor declara controles de integridad: ningún ítem de benchmark se usa en el entrenamiento y la generación sintética se filtra contra el conjunto público de ArithMark-3 descartando contextos que coincidan exactamente. Como evidencia de que el modelo calcula y no memoriza, señala que la precisión escala con el espacio de operandos (multiplicación con rango pequeño de operandos ~96 %, suma con rango amplio de 2 a 3 dígitos ~53 %). No se menciona RLHF ni DPO.

## Capacidades

- Continuación de problemas aritméticos elementales en inglés: lee un enunciado corto y lo continúa con la respuesta numérica.
- Aritmética de suma, resta, multiplicación, división, dinero, medidas, tiempo, comparación, datos, fracciones, geometría, patrones y problemas de dos pasos (familias de plantilla de ArithMark).
- Generación de texto básica en inglés derivada del preentrenamiento base, con calidad muy limitada.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso fuera de los problemas de dos pasos de la familia aritmética.
- Capacidad multilingüe: solo inglés.
- No tiene visión, audio ni modo de razonamiento explícito (etiquetas think: no aplica).

## Casos de uso

- Evaluación comparativa de modelos diminutos entrenados desde cero: sirve como referencia reproducible en el Neo-Open-SLM Leaderboard para medir hasta dónde llega un LM de 5,8 M de parámetros en ArithMark-3 con entrenamiento en hardware de consumo.
- Investigación sobre currículos sintéticos de aritmética: el modelo permite estudiar cómo afecta la mezcla 70/30 entre datos sintéticos y texto base a la retención de capacidad lingüística frente a la precisión aritmética.
- Estudio de escalado de precisión con el espacio de operandos: la diferencia entre ~96 % en multiplicación de rango pequeño y ~53 % en suma de 2 a 3 dígitos lo convierte en un caso práctico para analizar si un modelo pequeño calcula o memoriza.
- Prototipado educativo de pipelines de evaluación: su script de reproducción con ArithMark-3 y lm-evaluation-harness (0-shot, `max_length=1024`) sirve para validar infraestructura de evaluación en CPU con float32.
- Demostración de entrenamiento desde cero en Apple Silicon: el modelo documenta un flujo completo (preentrenamiento nanoGPT, fine-tuning sintético, publicación en el Hub) reproducible sin GPU dedicada.
- Banco de pruebas de wrappers `transformers` con código remoto: su wrapper que trunca por la cola y devuelve logits invariantes al batch es útil para probar integraciones con `trust_remote_code=True` y evaluación con secuencias más largas que el contexto.
- No es adecuado para atención al cliente, generación de código en producción, resumen, traducción ni ninguna tarea de texto general.

## Benchmarks y rendimiento

Resultados publicados por el autor, estrictamente 0-shot:

| Benchmark | Metrica | Resultado |
|---|---|---|
| ArithMark-3 | acc_norm (script oficial) | 69,00 % |
| HellaSwag | acc_norm (lm-eval) | 27,48 % |
| ARC-Easy | acc_norm (lm-eval) | 32,20 % |
| ARC-Challenge | acc_norm (lm-eval) | 21,25 % |
| PIQA | acc_norm (lm-eval) | 53,37 % |
| Chance-normalized Intelligence Index (formula del board, Combined-ARC = media de ARC-Easy y ARC-Challenge) | indice | ≈ 13,8 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los JSON crudos de evaluación están en la carpeta `evals/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 (5,84 M de parámetros, ~23 MB de pesos) más el overhead de activaciones y del wrapper; el autor ejecuta la evaluación en CPU con `--device cpu --dtype float32`.
- GPU recomendadas: no se requiere GPU; el entrenamiento original se hizo en una máquina Apple Silicon con PyTorch MPS. Cualquier GPU consumer (incluso integradas) es suficiente para inferencia.
- Cabe en cualquier GPU consumer y en CPU; también en dispositivos de borde.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía documentada); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, y el formato publicado es safetensors, no GGUF.
- Latencia y throughput estimados: no disponible. El autor solo indica que la evaluación de benchmarks se ejecutó en CPU con `dtype=float32` y `batch_size=16` para lm-eval.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia de categoría, el propio autor lo sitúa frente a otros modelos del Neo-Open-SLM Leaderboard (modelos open de menos de 10 M de parámetros entrenados desde cero), pero no se proporcionan cifras de esos competidores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TINA-Math | 5,84 M | 256 | Apache 2.0 | Hugging Face (`Satyajeeth/tina-math`) |
| Alternativas del Neo-Open-SLM Leaderboard | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado: fuera de la familia de tareas de continuación aritmética se comporta como un LM diminuto entrenado desde cero, con resultados cercanos al azar (HellaSwag 27,48 %, ARC-Challenge 21,25 %).
- Contexto muy corto (256 tokens); las continuaciones de benchmark más largas requieren pasar `max_length=1024` al harness porque el wrapper conserva la cola de la entrada.
- Solo inglés y vocabulario de 4096 tokens BPE a nivel de byte, lo que limita la cobertura léxica.
- Riesgo de alucinación alto en cualquier uso fuera de la tarea aritmética; incluso dentro de ella, la precisión cae con operandos grandes (suma de 2 a 3 dígitos ~53 %).
- Sesgos conocidos: no disponible; no hay análisis de sesgos publicado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción ni para toma de decisiones downstream, según el propio autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene revisarlo antes de desplegar.
- No se documentan cuantizaciones ni formatos GGUF; el autor recomienda float32 para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Satyajeeth/tina-math
- Neo-Open-SLM Leaderboard: https://huggingface.co/spaces/AtomixLabs/Neo-Open-SLM-Leaderboard
- Carpeta de evaluaciones del repositorio: https://huggingface.co/Satyajeeth/tina-math/tree/main/evals
