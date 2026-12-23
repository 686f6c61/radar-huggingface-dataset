# strayaway/Qwen4-35B-A3B-Ukrainian-GGUF

## Resumen

Qwen4-35B-A3B-Ukrainian-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Qwen, con un LoRA de ajuste fino en ucraniano (v1.0) ya fusionado en los pesos. Lo publica el usuario strayaway en Hugging Face y está orientado a equipos que necesitan generación de texto en ucraniano de forma local con llama.cpp, sin la sobrecarga de cargar un adaptador LoRA en tiempo de ejecución.

El problema que resuelve es la degradación del ucraniano en el modelo base: según la model card, Qwen4-35B-A3B produce palabras mixtas latino-ucranianas ("Planuvальник", "еvikції") y caracteres chinos sueltos (重试) en mitad de frases. La fusión del LoRA reduce notablemente estos artefactos, con 43 victorias frente a 6 en una comparación ciega de naturalidad del ucraniano (56 prompts, juez LLM).

El archivo principal (`Qwen4-35B-A3B-Ukrainian-v1.0-UD-Q4_K_XL.gguf`, 37,4 GB) conserva los 912 tensores del base, incluye la cabeza MTP (`blk.40.nextn.*`) para decodificación especulativa y mantiene en F16 los 100 tensores tocados por el LoRA. La arquitectura es de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos, según la nomenclatura del modelo; la ventana de contexto no se detalla en la documentación disponible, aunque el ejemplo de uso de llama-server emplea `-c 32768`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura Qwen4-35B-A3B); incluye cabeza MTP para decodificación especulativa |
| Parametros totales | 35B (56.376.690.560 según metadatos del Hub) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa 32768 tokens) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (37,4 GB); el base ofrece UD-IQ4_XS (32,0 GB) y UD-IQ3_S (29,8 GB) con LoRA separado |
| Idiomas soportados | Ucraniano (uk) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con `llama-export-lora` sobre el GGUF de Unsloth) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos, más una cabeza de predicción multi-token (MTP) que permite decodificación especulativa con `--spec-type draft-mtp`. Sobre el base se aplicó un LoRA de ucraniano v1.0 (adaptador de strayaway) que posteriormente se fusionó en el GGUF mediante `llama-export-lora`: se conservan los 912 tensores del base, los 100 tensores afectados por el LoRA quedan en F16 y no se mantiene ninguna sobrecarga de adaptador en tiempo de ejecución.

En cuanto a los datos de entrenamiento, el número de tokens, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La model card indica que el LoRA no añade conocimiento (el nivel de conocimiento se mantiene en el del modelo base) y que no toca la torre de visión, por lo que para entrada multimodal se debe usar el `mmproj-BF16.gguf` de `unsloth/Qwen4-35B-A3B-GGUF`. Tampoco se detalla qué estrategia de cuantización exacta se aplicó al fichero unido, más allá de que parte de Unsloth `UD-Q4_K_XL`.

## Capacidades

- Generación de texto conversacional en ucraniano e inglés, con menos artefactos de mezcla de alfabetos y menos caracteres chinos espurios que el base.
- Razonamiento matemático: GSM8K del 98,0% sin thinking y 98,0% con thinking en el base; 98,0% / 96,0% con el LoRA.
- Generación de código: HumanEval pass@1 del 95,1% con thinking y 92,7% sin thinking en el base; 93,3% / 84,8% con el LoRA. La card recomienda activar thinking para programación.
- Decodificación especulativa mediante la cabeza MTP incluida (aceptación del borrador: 0,61 base, 0,55 base+LoRA, 0,57 en este fichero fusionado).
- Entrada de imágenes si se acompaña del `mmproj-BF16.gguf` y se pasa `--mmproj` a llama-server (la torre de visión no fue modificada por el LoRA).
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema llama.cpp, incluida plantilla de chat con `--jinja`.
- Reducción de la tendencia a generar tablas y encabezados de forma espontánea; los genera cuando se le piden.

## Casos de uso

- Asistentes locales en ucraniano: despliegue de un chatbot en un servidor con llama.cpp donde el modelo base produce ucraniano degradado; la versión fusionada ofrece naturalidad evaluada como 43 frente a 6 en la comparación ciega.
- Atención al cliente en ucraniano con historiales multilínea: el formato GGUF se integra en llama-server y permite mantener conversaciones conversacionales con plantilla de chat, usando 32K de contexto según el ejemplo de la card.
- Traducción y redacción en inglés-ucraniano: el modelo maneja ambos idiomas y la fusión reduce las palabras mixtas latino-ucranianas, relevante en documentación técnica y administrativa.
- Programación asistida en ucraniano: con thinking activado HumanEval alcanza el 93,3% pass@1; útil en entornos de desarrollo con comentarios y documentación en ucraniano, aunque el propio autor advierte que para código puro es mejor el base.
- Clasificación y resumen de texto de hasta varias decenas de miles de tokens: el ejemplo de llamada usa `-c 32768`, adecuado para resúmenes de informes o extracción de datos de documentos largos.
- Inferencia con decodificación especulativa en hardware de gama alta: la cabeza MTP ya presente en el fichero permite acelerar la generación sin descargar un modelo borrador aparte, con una tasa de aceptación de 0,57 medida en A100.
- Razonamiento matemático local: puntuación GSM8K del 98,0% sin thinking, adecuado para tutoría o automatización de ejercicios siempre que se verifiquen los resultados.

## Benchmarks y rendimiento

Resultados comparando base frente a base+LoRA v1.0, medidos con `UD-IQ3_S` + LoRA en llama.cpp a temperatura 0. El fichero fusionado `UD-Q4_K_XL` de este repositorio fue comprobado por muestreo, no re-benchmarkeado.

| Métrica | Base | v1.0 |
|---|---:|---:|
| A/B ciega, global (56 prompts en ucraniano, juez LLM) | 17 | 38 (1 empate) |
| A/B ciega, ucraniano natural | 6 | 43 (7 empates) |
| A/B ciega, calidad de contenido | 23 | 23 (10 empates) |
| Global-MMLU ucraniano (200 muestras; diferencia dentro del ruido) | 62,5% | 67,0% |
| GSM8K (150), sin thinking / con thinking | 98,0% / 98,0% | 98,0% / 96,0% |
| HumanEval pass@1, con thinking | 95,1% | 93,3% |
| HumanEval pass@1, sin thinking | 92,7% | 84,8% |

Nota del autor: son prompts personalizados, no `lm-evaluation-harness`, por lo que la comparación válida es entre columnas, no frente a leaderboards. La aceptación del borrador MTP en 3 prompts ucranianos (A100, temperatura 0) fue 0,61 en el base, 0,55 en base+LoRA y 0,57 en este fichero fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `UD-Q4_K_XL` ocupa 37,4 GB, por lo que se necesita una GPU de 48 GB o más para cargarlo completo en memoria (A6000, A100 80 GB, H100). Para GPUs de 24-32 GB hay que recurrir al base con cuantizaciones menores (`UD-IQ4_XS` 32,0 GB, `UD-IQ3_S` 29,8 GB) junto con el LoRA GGUF por separado.
- GPU recomendadas: A100 (el autor reporta mediciones en A100), H100, A6000. No se recomienda RTX 4090 para el fichero fusionado completo (24 GB fabricados, insuficiente para 37,4 GB); con cuantizaciones IQ3/IQ4 parcialmente descargadas a CPU puede funcionar, pero no hay datos de rendimiento en esa configuración.
- Despliegue: llama.cpp / llama-server (usado en la card), que soporta cuantizaciones GGUF y `--jinja`. vLLM no procesa GGUF de forma directa y no hay indicación de soporte en la información disponible. Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles de forma nominal. La única medida de rendimiento es la aceptación de borrador MTP (0,57 en A100 con temperatura 0), sin cifras de tokens por segundo. Se menciona que el fichero fusionado decodifica algo más rápido que base+LoRA por la ausencia de sobrecarga del adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | uk, en | Apache 2.0 | Mayor puntuación en HumanEval sin thinking (92,7% vs 84,8%) y en calidad de contenido igual; ucraniano más degradado |
| Qwen4-35B-A3B-Ukrainian-LoRA (adaptador) | LoRA separado | No disponible | uk, en | Apache 2.0 | Misma mejora en ucraniano, pero requiere cargar el adaptador; el fichero fusionado evita la sobrecarga en tiempo de ejecución |
| Unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | No disponible | uk, en | Apache 2.0 | Misma cuantización `UD-Q4_K_XL` sin el LoRA ucraniano; necesario para el fichero `mmproj-BF16.gguf` si se usa visión |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Para programación conviene activar thinking (o usar el modelo base): sin thinking, HumanEval cae 8 puntos porcentuales (92,7% a 84,8%).
- El LoRA no aporta conocimiento: la calidad de contenido es idéntica al base (23 frente a 23 en la A/B ciega); cualquier mejora de la corrección factual depende del base.
- Puede inventar hechos (por ejemplo, normas jurídicas); la card recoja la recomendación explícita de verificar nombres, leyes y cifras.
- Genera menos tablas y encabezados de forma espontánea; es necesario pedirlos.
- El LoRA no toca la torre de visión: para entrada multimodal hay que usar `mmproj-BF16.gguf` del repositorio de Unsloth y pasar `--mmproj` a llama-server.
- Global-MMLU ucraniano pasa de 62,5% a 67,0%, pero la propia card indica que la diferencia está dentro del ruido y la muestra es de 200 preguntas.
- No se han publicado datos sobre sesgos, idiomas distintos de uk/en, ni estabilidad con contextos superiores a 32768 tokens.
- La licencia Apache 2.0 permite uso comercial con atribución, pero el autor no ofrece garantías y la model card es orientativa; el fichero GGUF contiene pesos modificados del base y podría requerir revisión si se redistribuye.

## Enlaces

- Modelo: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-GGUF
- Adaptador LoRA: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
