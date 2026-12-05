# Sm0r3s/qwen3.8-7b-pruned-unhealed

## Resumen

Qwen3.8-7B-pruned (unhealed) es un checkpoint de investigación publicado por el usuario Sm0r3s en Hugging Face. Se trata de una poda estructural de una sola pasada (one-shot) del modelo Qwen/Qwen3.8-27B, que reduce los 27.800 millones de parámetros originales hasta 7.637.574.640 parámetros reales (7,0B de texto, ~0,45B de visión y ~0,18B de MTP). La poda sigue la metodología Minitron de NVIDIA y no incluye ningún reentrenamiento posterior, por lo que el autor lo describe explícitamente como un punto de partida para un futuro proceso de "healing" (destilación o preentrenamiento continuado), no como un modelo utilizable.

El modelo conserva la arquitectura híbrida del Qwen3.8 original: capas con atención lineal Gated DeltaNet combinadas con capas de atención completa en una proporción 3:1, además de un encoder de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. Tras la poda, el decoder pasa de 64 a 32 capas, el hidden size de 5120 a 3584 y la anchura del MLP de 17408 a 7808, manteniendo intactos el vocabulario (248.320 tokens, sin atar), el número de cabezas de atención (24 cabezas, 4 KV, dimensión 256) y las cabezas de atención lineal (16 K / 48 V).

Su relevancia es fundamentalmente metodológica: documenta con detalle el proceso de selección de bloques, canales y neuronas, y publica las puntuaciones de importancia y el plan de poda. No obstante, su perplejidad (cross-entropy media de 6,34 frente a 1,80 del modelo base) indica que las generaciones están rotas hasta que se complete el healing. Es, por tanto, un artefacto de investigación para estudiar técnicas de compresión de modelos, no un modelo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Gated DeltaNet + atención completa 3:1) con encoder de visión y cabeza MTP |
| Parámetros totales | 7.637.574.640 (7,0B texto + ~0,45B visión + ~0,18B MTP) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (no verificado tras la poda) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el autor menciona que la puntuación se hizo sobre una base de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, bf16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida en la que cada bloque de cuatro capas contiene tres capas de atención lineal Gated DeltaNet y una capa de atención completa. La poda se aplicó en tres ejes simultáneos. En profundidad, los 64 layers se agruparon en 16 bloques de 4 y se conservaron los 8 bloques con mayor influencia (medida como 1 menos la similitud coseno entre entrada y salida del bloque), preservando siempre el primero y el último para mantener el patrón de atención 3:1; los bloques retenidos corresponden a las capas originales 0–3, 32–43 y 48–63. En hidden size, se conservaron los 3584 canales residuales de 5120 con mayor salida media de RMSNorm, recortando de forma consistente embeddings, `lm_head`, todas las normas, las proyecciones de atención y MLP, la salida del merger de visión y la cabeza MTP. En anchura de MLP, se retuvieron las 7808 neuronas más activas de 17408 según la activación media en la entrada de `down_proj`; en la MLP del MTP se usaron normas de pesos porque esa cabeza no participa en el forward estándar.

La selección de importancia se calculó sobre el modelo base cuantizado a 4 bits con 144 muestras de hasta 512 tokens repartidas en seis dominios: web en inglés (FineWeb-Edu), Wikipedia en lituano, código, matemáticas (GSM8K), chat (UltraChat) y el dataset Sm0r3s/MiniMax-distill-SFT. La cross-entropy media del base en ese conjunto fue 1,80. El autor comparó varias formas candidatas de ~7B simuladas antes de exportar: la elegida (32 capas, hidden 3584, MLP 7808) obtuvo CE 6,34; otras alternativas como 64 capas con hidden 2560 y MLP 4224 dieron 7,44, 40 capas con hidden 3072 y MLP 7424 dieron 9,18, y 48 capas con hidden 3072 y MLP 4992 dieron 13,70. Los barridos previos mostraron que recortar solo el MLP es barato (64 capas con MLP 6912: CE 2,54) mientras que eliminar profundidad es muy costoso (20 capas: CE 12,3). También se probaron distintas combinaciones de bloques a la misma forma de 32 capas, siendo la elegida la mejor (6,34) frente a alternativas como 0–5, 14, 15 (6,96) o solo prefijo 0–7 (9,53). No hubo reentrenamiento, RLHF ni DPO tras la poda.

## Capacidades

- Generación de texto y razonamiento: heredadas estructuralmente del modelo base, pero no funcionales hasta que se complete el healing (CE 6,34 frente a 1,80 del base).
- Procesamiento de imagen y texto: conserva el encoder de visión de 27 bloques con el merger recortado a 3584, aunque la calidad visual no se ha evaluado tras la poda.
- Decodificación especulativa: mantiene la cabeza MTP de una capa, recortada al mismo hidden y MLP, aunque su funcionamiento no está verificado.
- Tool calling y function calling: no disponible (no evaluado tras la poda).
- Agentes y razonamiento multi-paso: no disponible (no evaluado tras la poda).
- Capacidades multilingües: no disponible; el conjunto de calibración incluyó Wikipedia en lituano, pero no se ha medido el rendimiento por idioma.
- Contexto largo: el modelo base soporta 262.144 tokens nativos, pero esta capacidad no se ha probado después de la poda.

## Casos de uso

- Investigación en compresión de modelos: sirve como caso de estudio reproducible para analizar el impacto de la poda conjunta de profundidad, hidden size y anchura de MLP en un transformer híbrido con atención lineal, usando las puntuaciones publicadas en `prune_plan.json` y `scores.pt`.
- Punto de partida para healing: el checkpoint está pensado para servir de inicialización en procesos de preentrenamiento continuado o destilación desde Qwen3.8-27B, de modo que un equipo pueda reproducir el pipeline Minitron y comparar curvas de recuperación de perplejidad.
- Estudio de selección de bloques: las tablas comparativas de bloques retenidos permiten investigar qué capas (especialmente las finales) concentran más capacidad y cómo afecta su eliminación a la cross-entropy en distintos dominios.
- Evaluación de arquitecturas híbridas: al conservar el patrón 3:1 de Gated DeltaNet y atención completa, permite estudiar cómo se comporta la atención lineal tras eliminar la mitad de las capas y si el patrón se mantiene estable.
- Análisis de robustez multimodal: con el encoder de visión intacto y el merger recortado, se puede medir la degradación de la fusión visión-lenguaje tras la poda, un aspecto que el autor deja explícitamente sin probar.
- Docencia y divulgación técnica: útil para explicar de forma práctica qué es la poda estructural, la diferencia entre poda y destilación, y por qué un modelo podado sin healing no es desplegable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta cross-entropy media sobre su conjunto de calibración de seis dominios:

| Modelo / configuración | Mean CE |
|---|---|
| Base Qwen3.8-27B | 1,80 |
| Este modelo (32 capas, hidden 3584, MLP 7808) | 6,34 |
| 64 capas, hidden 2560, MLP 4224 | 7,44 |
| 40 capas, hidden 3072, MLP 7424 | 9,18 |
| 48 capas, hidden 3072, MLP 4992 | 13,70 |

Comparativa de bloques retenidos a la misma forma de 32 capas:

| Bloques retenidos | Mean CE |
|---|---|
| 0, 8, 9, 10, 12–15 (este modelo) | 6,34 |
| 0–5, 14, 15 | 6,96 |
| 0, 8, 10–15 (subida anterior) | 7,22 |
| 0–3, 12–15 | 7,70 |
| 0–6, 15 | 7,98 |
| 0–7 (solo prefijo) | 9,53 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 15,3 GB, por lo que se necesita al menos 16 GB de VRAM para cargar el modelo sin cuantizar; con cuantización a 8 bits bajaría a unos 8 GB y a 4 bits a unos 4 GB, aunque no se han publicado pesos cuantizados.
- GPU recomendadas: para bf16, una RTX 4090 (24 GB) o A100/H100 de 40-80 GB permiten cargar el modelo con margen; para cuantización 4/8 bits, GPUs consumer de 8-12 GB podrían ser suficientes, sin datos verificados.
- Cabe en GPU consumer: sí, en bf16 en tarjetas de 16 GB o más (RTX 4080/4090, RTX A4000 16 GB); en cuantizaciones menores, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers con `AutoModelForMultimodalLM`; el autor recomienda instalar `flash-linear-attention` y `causal-conv1d` para kernels rápidos de atención lineal, ya que sin ellos transformers usa kernels de referencia más lentos. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-7B-pruned (unhealed) | 7,64B | 262.144 tokens (no verificado) | CE 6,34 en calibración propia; sin benchmarks estándar | Apache 2.0 | Hugging Face (Sm0r3s) |
| Qwen3.8-27B (base) | 27,8B | 262.144 tokens | CE 1,80 en el mismo conjunto | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas ~7B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar para comparar con modelos de tamaño similar de otras familias; la única comparación publicada es frente al modelo base en cross-entropy.

## Limitaciones y advertencias

- Modelo no funcional: el autor advierte explícitamente de que no está "healed" y de que las generaciones estarán rotas hasta que se complete el reentrenamiento; la CE es muy superior a la del base (6,34 frente a 1,80).
- Puntuaciones de importancia sesgadas: se calcularon sobre una versión cuantizada a 4 bits y con solo 144 muestras cortas (≤512 tokens), lo que puede infraestimar la importancia de canales o neuronas relevantes en contextos largos o dominios no cubiertos.
- Visión, decodificación especulativa MTP y contexto largo sin probar: el autor indica que la calidad visual, el funcionamiento de la cabeza MTP y la ventana de 262K no se han evaluado tras la poda.
- Sesgos conocidos: no disponibles; no se ha realizado ninguna evaluación de sesgos, toxicidad o alineación sobre este checkpoint.
- Riesgo de alucinación: no medido, pero previsiblemente elevado dado el estado de degradación del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja su uso en producción en el estado actual.
- Idiomas: no se ha evaluado el rendimiento multilingüe; el conjunto de calibración incluyó lituano, pero no hay garantías de calidad en ningún idioma.
- Dependencias de kernels: sin `flash-linear-attention` y `causal-conv1d`, la inferencia usa kernels de referencia lentos, lo que afecta a la latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sm0r3s/qwen3.8-7b-pruned-unhealed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de calibración: https://huggingface.co/datasets/Sm0r3s/MiniMax-distill-SFT
- Paper Minitron (poda): https://arxiv.org/abs/2407.14679
- Paper Minitron (destilación/compresión): https://arxiv.org/abs/2408.11796
