# SZLHOLDINGS/khipu-r3

## Resumen

khipu-r3 es un adaptador LoRA (librería `peft`) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generación de texto y conversación. El repositorio incluye, además del adaptador, un checkpoint fusionado a precisión completa en la raíz (`model.safetensors` + `config.json`) generado mediante una fusión en CPU documentada en `merge_receipt.json`. La licencia declarada es Apache 2.0 tanto para la tarjeta como para el modelo base.

El proyecto se presenta como una iteración de la familia "Amawta · línea C" (nombre en quechua de exhibición, solo cosmético) y su relevancia es limitada: el propio autor marca el estado de la evidencia como parcial, con benchmarks estándar sin ejecutar (NOT_RUN), verificación de firma ausente (GAP) y una prueba held-out fallida (FAIL). El único resultado numérico declarado es un 20 % de acierto (1 de 5) en una puerta de evaluación propia denominada "SZL canonical held-out gate", no verificada.

Los datos de arquitectura, entrenamiento y rendimiento son casi inexistentes en la información disponible. Por tanto, esta ficha refleja lo que se puede verificar y marca explícitamente todo lo demás como no disponible, sin extrapolar del tamaño del repo ni del nombre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B; tipo de arquitectura del base: no disponible (tag `qwen3_5_text`) |
| Parámetros totales | No disponible (el recuento del hub no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo contiene safetensors en precisión completa fusionada y pesos de adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado en la raíz del repo) |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID | SZLHOLDINGS/khipu-r3 |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-generation |
| Librería | peft |
| Tamaño del repo | 6,1 GB |
| Descargas | 162 |
| Likes | 0 |
| Creado | 2026-08-29 |
| Actualizado | 2026-12-28 |
| Revisión citada | b584c62c6844d1dcd9097e780221939115d755b6 |
| Estado de la tarjeta | borrador no fusionado en el Hub (HUB_PR_UNMERGED) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado sobre Qwen/Qwen3.5-0.8B, un modelo de texto del que la información disponible solo indica el identificador y el tag `qwen3_5_text`; no se detallan número de capas, dimensiones, mecanismo de atención ni longitud de contexto del base. El repositorio contiene además un checkpoint fusionado a precisión completa obtenido mediante una fusión en CPU del adaptador con su base declarado, documentada en `merge_receipt.json` (sha256 `602c7430454a2e54…`). El autor aclara que el adaptador es el artefacto de referencia para todas las cifras de la tarjeta y que los bytes fusionados no aportan ninguna afirmación adicional.

No hay información sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas. Existe un `training_receipt.laptop-blackwell.json` (sha256 `ae73cddccdc3aedc…`) que sugiere un entrenamiento realizado en un portátil con GPU Blackwell, pero el contenido del recibo no está incluido en la información proporcionada. La tarjeta declara un estado de evidencia con LICENSE, BASE, TRAIN y EVAL presentes; SIGNED y GITHUB como huecos (GAP), HELD-OUT como fallido (FAIL) y STD BENCH como no ejecutado (NOT_RUN). El código fuente se atribuye al repositorio `szl-holdings/szl-forge` con la marca REPO_NAMED_NO_COMMIT, es decir, sin commit fijado.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Herencia potencial de las capacidades de Qwen/Qwen3.5-0.8B, pero no documentadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub figura como no disponible).
- Modo "thinking" o etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

Debido a la ausencia de benchmarks estándar, de una prueba held-out superada y de documentación sobre el entrenamiento, los casos de uso son hipótesis condicionadas a una validación propia previa:

- Evaluación experimental de adaptadores LoRA sobre modelos de 0,8 B: el repositorio permite estudiar cómo se comporta un adaptador fusionado frente al adaptador original en tareas de generación de texto de baja latencia, siempre que se reproduzcan antes las métricas internas.
- Prototipado de asistentes conversacionales en local: al partir de un modelo base de 0,8 B, encaja en equipos sin GPU dedicada para pruebas de concepto, aunque no hay datos de calidad que lo respalden.
- Investigación sobre trazabilidad y reproducibilidad de artefactos: el repo incluye recibos con sha256 (fusión, entrenamiento y evaluación de bytes exactos del 2026-11-07), útil como caso de estudio de documentación de procedencia en modelos abiertos.
- Pipeline de pruebas de regresión de modelos: puede integrarse en un banco de pruebas que compare adaptadores de la misma familia (línea C, iteraciones r1 a r3) sobre un conjunto fijo de prompts.
- Generación de texto en entornos con restricciones de memoria: un base de 0,8 B con adaptador LoRA permite desplegar en CPU o en GPU de gama de entrada, sujeto a medir la calidad real en la tarea objetivo.
- Docencia y formación en PEFT: el repositorio es un ejemplo completo de estructura de repositorio con adaptador, checkpoint fusionado, recibos de fusión y tarjeta con matriz de evidencia.

## Benchmarks y rendimiento

Único resultado declarado por el autor (no verificado):

| Benchmark / suite | Métrica | Resultado | Verificado | Procedencia |
|---|---|---|---|---|
| SZL canonical held-out gate (n=5) | pass_rate | 0,2 (1/5) | No | SZL receipt, revisión b584c62c6844 |

El resto de benchmarks estándar (MMLU-Pro y otros) figura como NOT_RUN en la tarjeta. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parámetros no está verificado y no se debe inferir del tamaño del repo (6,1 GB), que incluye tanto el adaptador como un checkpoint fusionado a precisión completa.
- GPU recomendadas: no disponibles. El recibo de entrenamiento menciona un portátil con GPU Blackwell, sin más detalles.
- Encaje en GPU de consumo: no verificable con los datos disponibles; el modelo base declarado es de 0,8 B, lo que en principio situaría la inferencia en el rango de GPU de entrada, pero es una inferencia no confirmada por el autor.
- Opciones de despliegue: el adaptador es compatible con `peft` + `transformers`; el checkpoint fusionado de la raíz es cargable con `transformers`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Benchmarks estándar | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SZLHOLDINGS/khipu-r3 | Adaptador LoRA + checkpoint fusionado | No disponible | No disponible | NOT_RUN | Apache 2.0 | Público en el Hub, tarjeta en estado de borrador no fusionado |
| Qwen/Qwen3.5-0.8B | Modelo base declarado | No disponible en la información | No disponible | No disponible en la información | Apache 2.0 (según la tarjeta) | Público en el Hub |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar khipu-r3 con modelos equivalentes de otros autores; la única comparación posible es con su propio modelo base, del que tampoco se aportan métricas en la información proporcionada.

## Limitaciones y advertencias

- Estado de publicación: la tarjeta indica `draft_state: HUB_PR_UNMERGED`; el repositorio está en el Hub como borrador no fusionado y la familia Khipu se describe como "GATED" y no promocionada mientras no se resuelva una condición de abstención restringida.
- Evidencia incompleta: la matriz de evidencia marca SIGNED como GAP, GITHUB como GAP (repositorio nombrado sin commit), HELD-OUT como FAIL y STD BENCH como NOT_RUN. No hay firmas que verifiquen los recibos.
- Rendimiento no acreditado: el único dato numérico es un 20 % (1 de 5) en una puerta propia, con `verified: false`; no hay evidencia de calidad en MMLU-Pro ni en otros benchmarks estándar.
- Riesgo de alucinación: no evaluado. Un modelo base de 0,8 B con un adaptador sin evaluación estándar presenta un riesgo desconocido que debe medirse antes de cualquier uso en producción.
- Idiomas: no disponibles; no hay constancia de que el adaptador preserve el multilingüismo del base.
- Sesgos: no documentados; no hay análisis de sesgo en la tarjeta.
- Licencia: Apache 2.0 en tarjeta y en el base declarado, sin obligaciones NOTICE detectadas; el uso comercial está permitido por la licencia, pero la ausencia de benchmarks y de firmas desaconseja su uso en producción sin una evaluación independiente.
- Precisión de los datos: el recuento de parámetros del Hub no está verificado; no debe usarse para dimensionar VRAM.
- El nombre en quechua "Amawta r3" es solo de exhibición desde un registro de nombres propuesto y no implica ninguna promoción ni estado oficial del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-r3
- Revisión citada: https://huggingface.co/SZLHOLDINGS/khipu-r3/tree/b584c62c6844d1dcd9097e780221939115d755b6
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/merge_receipt.json
- Recibo de evaluación de bytes exactos: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/receipts/eval/khipu-r3-exact-bytes-eval-20261107.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/training_receipt.laptop-blackwell.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Origen de código declarado: `szl-holdings/szl-forge` (sin URL ni commit verificables en la información disponible)
