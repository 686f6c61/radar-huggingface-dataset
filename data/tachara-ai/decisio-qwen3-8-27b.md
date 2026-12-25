# tachara-ai/decisio-qwen3.8-27b

## Resumen

`decisio-qwen3.8-27b` es un repositorio de Hugging Face publicado por Tachara AI Lab que contiene una copia sin modificar de los pesos FP8 de `Qwen/Qwen3.8-27B-FP8` (revisión `c3a462cc3d38cf351f3b26cbd763469eeb74ef81`), empaquetados para su uso con **decisio**, un framework de modelos de decisión. No es un modelo nuevo ni ha sido entrenado ni recuantizado: los tensores, la licencia y los ficheros de checksum son idénticos a los del checkpoint original de Qwen (Alibaba Cloud), y el repositorio solo añade `NOTICE`, `SHA256SUMS`, `decision_config.json` y la model card.

El propósito de decisio es distinto al de un LLM generativo: recibe preguntas tipadas sobre una imagen o un texto y devuelve, en un único forward pass y sin generar texto, una probabilidad calibrada para cada opción. El modelo base Qwen3.8-27B en formato FP8 se emplea aquí como motor de puntuación para tareas de decisión con opciones cerradas. Según la model card, es la opción de decisio con mejor calibración en preguntas sobre imágenes, aunque el modelo recomendado para imagen sigue siendo un Gemma 4 12B ajustado.

El repositorio ocupa 30,9 GB y se sirve exclusivamente con vLLM sobre Linux con GPU NVIDIA; no hay build para Mac (MLX). La licencia es Apache 2.0, heredada sin cambios de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; tag `qwen3_5` en el repo) |
| Parametros totales | 27B (según el nombre del checkpoint base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint base `Qwen/Qwen3.8-27B-FP8`) |
| Idiomas soportados | no disponible (la model card menciona preguntas en alemán como caso evaluado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 30,9 GB) |

## Arquitectura y entrenamiento

El repositorio no aporta información sobre la arquitectura interna ni sobre el entrenamiento de Qwen3.8-27B más allá de lo que indica el checkpoint base: un modelo de 27B parámetros en precisión FP8, etiquetado con el tag `qwen3_5` y publicado por el equipo Qwen de Alibaba Cloud. No se detallan número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

Tachara AI Lab no ha entrenado ni recuantizado nada: los pesos son byte a byte los de `Qwen/Qwen3.8-27B-FP8` en la revisión citada, y cada fichero copiado tiene su sha256 listado en `SHA256SUMS`. La única capa específica de decisio es `decision_config.json`, que fija los ajustes con los que se sirve este base; el servidor de decisio se niega a arrancar si ese fichero difiere del perfil que espera la versión instalada de decisio. El uso previsto es la inferencia de decisión: una pregunta tipada con opciones, un forward pass y una probabilidad calibrada por opción, sin decodificación de texto.

## Capacidades

- Puntuación de opciones cerradas sobre imágenes y texto: devuelve una probabilidad calibrada por opción en un solo forward pass, sin generar texto.
- Preguntas sobre imágenes: soporta hasta 6 imágenes por petición con el flag `--images on --max-images 6` del servidor de decisio.
- Preguntas en varios idiomas: la evaluación incluye preguntas en alemán, con una mejora de +9,26 puntos frente al Gemma 4 12B ajustado.
- Lectura de números impresos en imagen: mejora de +4,56 puntos en el subconjunto correspondiente (n=592).
- Clasificación de imágenes de satélite: mejora de +20,13 puntos en EuroSAT (n=318).
- Modo determinista de compilación (`--deterministic-compile on`) y calculadora desactivable (`--calculator off`) en el servidor de decisio.
- No soporta generación de texto: está explícitamente fuera de alcance.
- No dispone de cabeza de intención (*intent head*) en este base.

## Casos de uso

- Preguntas de opción múltiple sobre imágenes en producción: el servidor de decisio recibe una imagen y una pregunta tipada y devuelve probabilidades calibradas por opción en un forward pass, lo que permite umbralizar decisiones sin depender de texto generado.
- Clasificación de imágenes de satélite: con una mejora de +20,13 puntos en EuroSAT (n=318) frente al Gemma 4 12B ajustado, es adecuado para tareas de etiquetado de cobertura del suelo donde la calibración importa más que la generación.
- Lectura de números impresos (facturas, formularios, etiquetas): la mejora de +4,56 puntos en el subconjunto de lectura de números impresos (n=592) lo hace útil para extracción verificable con probabilidad asociada.
- Preguntas en alemán: el +9,26 puntos en preguntas en alemán (n=216) lo sitúa como opción para flujos de decisión en ese idioma.
- Sistemas de decisión con umbral de confianza: al devolver una probabilidad calibrada (ECE de 0,0124 en 10 bins frente a 0,0247 del 12B ajustado), permite fijar umbrales de aceptación/rechazo y derivar casos dudosos a revisión humana.
- Evaluación de modelos de decisión: al ser una copia exacta del checkpoint de Qwen, sirve para reproducir las cifras de decisio sobre los mismos tensores y comparar contra el checkpoint de Qwen sin diferencias de pesos.
- No es adecuado para generación de texto ni para decisiones sobre acceso a crédito, trabajo, vivienda, sanidad, educación, estatus legal o prestaciones, que la model card declara fuera de alcance.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 2.584 preguntas de imagen etiquetadas, retenidas del ajuste, frente al Gemma 4 12B ajustado:

| Metrica | Qwen3.8-27B (decisio) | Gemma 4 12B ajustado | Diferencia | Intervalo 95% emparejado |
|---|---|---|---|---|
| Error de calibración esperado (10 bins) | 0,0124 | 0,0247 | -0,0123 | -0,0234 a -0,0004 |
| Exactitud global | 88,7% | 86,5% | +2,13 puntos | +1,01 a +3,25 |
| EuroSAT (satélite, n=318) | no disponible | no disponible | +20,13 puntos | no disponible |
| Preguntas en alemán (n=216) | no disponible | no disponible | +9,26 puntos | no disponible |
| Lectura de números impresos (n=592) | no disponible | no disponible | +4,56 puntos | no disponible |
| Fashion-MNIST (n=321) | 62,3% | 71,3% | -9,03 puntos | no disponible |

Latencia: 100 lecturas en frío de una pregunta a concurrencia 1 dieron una mediana de 757,1 ms, 4,9 veces los 155,9 ms del 12B ajustado, con el tamaño de imagen por defecto.

## Requisitos de hardware

- Repo de 30,9 GB; la primera arrancada del servidor descarga unos 31 GB de pesos.
- GPU NVIDIA obligatoria: la model card indica Linux con GPU NVIDIA y Python 3.12; no hay build para Mac (MLX).
- VRAM estimada: no disponible en la información proporcionada; el checkpoint es FP8 de 27B y el repositorio ocupa 30,9 GB, pero no se publica una cifra de VRAM.
- GPU recomendadas: no disponible (no se nombran modelos concretos como A100, H100 o RTX 4090).
- Despliegue: exclusivamente vLLM a través de `decisio.serve.vllm_engine` (`pip install "decisio[serve]"`). No se mencionan llama.cpp, Ollama ni TGI.
- Comando de servicio: `python -m decisio.serve.vllm_engine --base qwen3.8-27b --images on --max-images 6 --deterministic-compile on --calculator off`.
- Latencia: mediana de 757,1 ms por pregunta en frío a concurrencia 1 (100 mediciones), frente a 155,9 ms del 12B ajustado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluación de decisio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decisio-qwen3.8-27b (este repo) | 27B (no verificado) | no disponible | ECE 0,0124; exactitud 88,7% en 2.584 preguntas de imagen | Apache 2.0 | Hugging Face, solo vLLM |
| Gemma 4 12B ajustado (recomendado para imagen por decisio) | 12B | no disponible | ECE 0,0247; exactitud 86,5%; 155,9 ms por pregunta en frío | no disponible | no disponible |
| Qwen/Qwen3.8-27B-FP8 (checkpoint original) | 27B | no disponible | Mismos tensores; decisio nombra las tareas igual en ambos checkpoints | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: el modelo no genera texto en este uso; el riesgo se traslada a probabilidades mal calibradas en dominios no evaluados.
- Solo vLLM: no existe build para Mac (MLX) de este base.
- Fashion-MNIST: exactitud 9,03 puntos inferior al 12B ajustado (62,3% frente a 71,3%, n=321).
- Latencia: 4,9 veces la del 12B ajustado en lecturas en frío a concurrencia 1 (757,1 ms frente a 155,9 ms).
- Sin cabeza de intención en este base y sin medición de exactitud en modo solo texto.
- Fuera de alcance: cualquier decisión sobre acceso de una persona a crédito, trabajo, vivienda, sanidad, educación, estatus legal o prestaciones, y cualquier generación de texto.
- El servidor de decisio se niega a arrancar si `decision_config.json` no coincide con el perfil de la versión instalada, lo que puede bloquear despliegues tras actualizar decisio.
- Licencia Apache 2.0 sin cambios respecto a Qwen; no se añaden restricciones adicionales, pero el uso debe respetar la licencia original.
- Recuento de parámetros no verificado: el tamaño de 27B procede del nombre del checkpoint base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tachara-ai/decisio-qwen3.8-27b
- Checkpoint base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8 (revisión `c3a462cc3d38cf351f3b26cbd763469eeb74ef81`)
- Framework decisio: https://github.com/aminry/decisio
- Organización Tachara AI Lab: https://huggingface.co/tachara-ai
- Documentación de evaluación citada en la model card: `docs/running.md` (sección "Images on Qwen3.8-27B") y `EVAL_CARD.md` del repositorio de decisio
