# vanla3190/nemotron-template-merge

## Resumen

`vanla3190/nemotron-template-merge` no es un modelo entrenado, sino un repositorio de investigación que documenta un experimento de fusión (model merging) entre pares de modelos de NVIDIA de la familia Nemotron que comparten vocabulario pero difieren en el formato de chat y en la forma de cerrar el bloque de razonamiento. El autor es `vanla3190` y el repositorio no contiene pesos: solo código, plantillas de chat, resúmenes de evaluación y un registro de investigación reproducible. El objetivo es resolver un problema concreto: al fusionar dos modelos con el mismo tokenizador pero distinta convención de etiquetas think, una mezcla lineal simple rompe el formato de salida en el 57% de las respuestas del par de 30B.

La propuesta técnica es una fusión en forma de U en la que un "propietario del formato" aporta los embeddings, la lm_head, la normalización final y las capas más externas, mientras que las capas intermedias provienen mayoritariamente del otro progenitor. Además, se introduce un logits processor para vLLM que hace imposibles las violaciones de formato, y se analiza su compatibilidad con decodificación especulativa (MTP). El repositorio cubre dos pares: Nemotron-Cascade-2 + Nemotron-3.5-Lightning (30B-A3B) y Nemotron-3-Super + Nemotron-3.5-Super (120B-A12B).

Es relevante ahora porque aborda un problema poco tratado en la literatura de merging: la incompatibilidad de plantillas de chat entre modelos con vocabulario compartido, y porque documenta con detalle la interacción entre logits processors personalizados y decodificación especulativa en versiones recientes de vLLM y TensorRT-LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de modelos NemotronH (bloques híbridos Mamba-2 y MoE) fusionados tensor a tensor |
| Parámetros totales | 30B-A3B (par pequeño) y 120B-A12B (par Super) |
| Parámetros activos | 3B (30B-A3B) y 12B (120B-A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se reconstruyen en BF16 desde los progenitores) |
| Idiomas soportados | no disponible (se evalúa fluidez en inglés con WikiText-2) |
| Licencia | no disponible |
| Formato de pesos | no incluido en el repositorio; los checkpoints se reconstruyen con `reproduce/2_merge.sh` (59 GB por checkpoint de 30B, 231 GB por checkpoint Super) |

## Arquitectura y entrenamiento

No hay entrenamiento: el repositorio documenta un proceso de fusión de pesos. La mezcla se aplica tensor a tensor con la fórmula `merged = (1 − α)·A + α·B`, donde α varía por capa según un schedule en forma de U. Las capas son bloques híbridos NemotronH (Mamba-2 y MoE). El "propietario del formato" aporta los embeddings, la lm_head, la normalización final, las capas más externas y, en el caso Super, la cabeza MTP; las capas intermedias son mayoritariamente del otro progenitor. El par de 30B conserva la cabeza MTP de Lightning sin modificar, ya que Cascade-2 no tiene.

Se documentan dos recetas principales: "Pure Cascade-2 ends" (U 0/0.8, extremos 100% Cascade-2 y capa intermedia 80% Lightning) y su espejo "Pure Super-3.5 ends" (U 1.0/0.4, extremos 100% progenitor B). Además se copian las 8 filas de tokens de formato (ids 10–17, etiquetas de chat) del embedding y la lm_head del propietario del formato, lo que repara fusiones lineales (de 57% a 1.9% de salidas con formato roto). El guard de formato es un logits processor de vLLM que bloquea violaciones; `code/format_guard_v3.py` es una reescritura residente en GPU para vLLM ≥ 0.34, probada equivalente al guard de referencia.

## Capacidades

- Generación de texto y razonamiento con bloque de pensamiento explícito (etiquetas think), heredado de los progenitores Nemotron.
- Soporte de tool calling mediante etiquetas de llamada a herramientas, con formato controlado por el guard.
- Formato de salida consistente: con el guard, cero salidas con formato roto sobre ~6.000 (30B) y ~4.100 (Super) generaciones.
- Pensamientos más cortos: las fusiones de 30B usan 23–28% menos tokens que Lightning y 35–39% menos que Cascade-2.
- Compatibilidad con decodificación especulativa MTP en vLLM 0.34 con el guard reescrito (coste ~1% de throughput, aceptación de borradores del 74–76%).
- Fluidez en inglés preservada: la perplejidad en WikiText-2 de cada fusión es cercana a la del mejor progenitor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en model merging: el repositorio sirve como banco de pruebas reproducible para estudiar la fusión de modelos con vocabulario compartido y plantillas incompatibles, con runbook paso a paso y registro de callejones sin salida.
- Despliegue de modelos Nemotron fusionados en vLLM: las recetas y el guard permiten servir checkpoints fusionados con formato de salida garantizado en producción.
- Pipelines con tool calling: el guard evita texto posterior a una llamada a herramienta y segundas etiquetas think, lo que simplifica el parseo en orquestadores de agentes.
- Servicio con decodificación especulativa: la reescritura GPU del guard permite combinar formato estricto con MTP en vLLM 0.34, útil cuando se necesita latencia baja sin perder consistencia de formato.
- Evaluación comparativa de recetas de fusión: los resúmenes por checkpoint y las 8 columnas de benchmark permiten reproducir la selección de la mejor receta (por ejemplo, elegir entre U 0/0.8 y U 1.0/0.4 según el par).
- Reducción de coste por token: las fusiones de 30B generan respuestas más cortas y alcanzan menos veces el límite de tokens (3–4% frente a 7% y 12%), lo que reduce consumo en cargas de razonamiento.
- Estudio de compatibilidad de logits processors: útil para equipos que necesitan verificar si vLLM o TensorRT-LLM respetan procesadores personalizados bajo decodificación especulativa.

## Benchmarks y rendimiento

| Modelo / receta | Score (media de 8 columnas) | Salidas con formato roto | Tokens relativos |
|---|---|---|---|
| Cascade-2 (30B, plantilla Cascade-2) | 84,3 | no disponible | referencia |
| Lightning (30B) | 77,0 | no disponible | referencia |
| Pure Cascade-2 ends (30B) | 89,5 | 0,30% | 23–28% menos que Lightning; 35–39% menos que Cascade-2 |
| Lineal 0.5 (30B) | no disponible | 57% (1,9% tras copiar filas de formato) | no disponible |
| Fusiones 30B con guard | sin pérdida de score | 0 de ~6.000 | no disponible |
| Super-3.5 (120B) | 92,71 | no disponible | referencia |
| Pure Super-3.5 ends (120B) | 93,75 (+1,04 ± 0,49) | no disponible | 28% menos tokens |
| Fusión Super con guard | sin pérdida de score | 0 de ~4.100 | no disponible |
| Guard + MTP (Super, 3 tokens borrador, vLLM 0.34) | no disponible | 0 etiquetas think prohibidas en 181.135 tokens | ~1% de coste de throughput; aceptación 74–76% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los checkpoints en BF16 ocupan 59 GB (30B) y 231 GB (Super), por lo que la inferencia en BF16 requiere al menos esa memoria más overhead.
- GPU recomendadas: no disponible en la información; por tamaño, el par de 30B encaja en configuraciones multi-GPU o GPUs de 80 GB, y el par Super requiere varias GPU de 80 GB o mayores.
- Consumer GPU: no disponible; el checkpoint de 30B en BF16 (59 GB) no cabe en una GPU de consumo de 24 GB sin cuantización, y el repositorio no publica pesos cuantizados.
- Despliegue: vLLM (versiones 0.27 y 0.34 mencionadas) y TensorRT-LLM 1.3; el guard funciona como logits processor en vLLM y se ignora silenciosamente en TensorRT-LLM bajo MTP.
- Latencia y throughput: solo se documenta el coste relativo del guard con MTP (~1% de throughput) y la tasa de aceptación de borradores (74–76%); cifras absolutas no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pure Cascade-2 ends (fusión 30B) | 30B-A3B | no disponible | 89,5 | no disponible | reconstruible desde progenitores públicos |
| Nemotron-Cascade-2-30B-A3B | 30B-A3B | no disponible | 84,3 | no disponible | Hugging Face (nvidia) |
| Nemotron-3.5-Lightning-30B-A3B | 30B-A3B | no disponible | 77,0 | no disponible | Hugging Face (nvidia) |
| Pure Super-3.5 ends (fusión 120B) | 120B-A12B | no disponible | 93,75 | no disponible | reconstruible desde progenitores públicos |
| Nemotron-3.5-Super-VL (progenitor B) | 120B-A12B | no disponible | 92,71 | no disponible | Hugging Face (nvidia) |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni plantillas listas para usar: hay que reconstruir los checkpoints (59 GB y 231 GB) con el runbook, lo que exige descargar los progenitores públicos.
- La mejora de Super (+1,04 ± 0,49) se obtiene tras elegir la mejor de 5 fusiones, por lo que parte de la ganancia puede deberse a selección; el propio autor lo señala como unas dos desviaciones estándar.
- El guard de formato no funciona con decodificación especulativa en vLLM 0.27 y es ignorado silenciosamente por TensorRT-LLM 1.3 bajo MTP; solo la reescritura para vLLM ≥ 0.34 está validada.
- Licencia no especificada: no se puede confirmar el uso comercial de los checkpoints fusionados ni del código; conviene revisar las licencias de los progenitores de NVIDIA.
- Idiomas soportados no documentados; la evaluación de fluidez se limita a inglés (WikiText-2) y no hay benchmarks multilingües.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser una fusión de pesos sin entrenamiento adicional, hereda los sesgos de los progenitores.
- Los resultados de benchmark se basan en la media de 8 columnas no detalladas en la información proporcionada, y no se publican los prompts ni las salidas.
- Longitud de contexto no disponible, lo que impide garantizar cargas de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanla3190/nemotron-template-merge
- Runbook de reproducción: `reproduce/README.md` (dentro del repositorio)
- Registro de investigación: `RESEARCH_LOG.md` (dentro del repositorio)
- Nemotron-Cascade-2-30B-A3B: https://huggingface.co/nvidia/Nemotron-Cascade-2-30B-A3B
- NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- NVIDIA-Nemotron-3-Super-120B-A12B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
