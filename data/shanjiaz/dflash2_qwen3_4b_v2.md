# shanjiaz/dflash2_qwen3_4b_v2

## Resumen

`shanjiaz/dflash2_qwen3_4b_v2` es un modelo drafter (speculator) de decodificación especulativa entrenado sobre el modelo base `Qwen/Qwen3-4B`. No es un modelo generativo autonomo: su funcion es proponer borradores de tokens que el modelo verificador (Qwen3-4B) valida en paralelo, acelerando la inferencia sin alterar la distribucion de salida del modelo objetivo. Lo publica el usuario `shanjiaz` en Hugging Face, con codigo y metodologia heredados de `RedHatAI/Qwen3-4B-speculator.dflash2` y de la libreria `Speculators` del proyecto vLLM.

La arquitectura es DFlash2, una variante de DFlash que incorpora convoluciones dinamicas locales y un selector de candidatos para mejorar la precision de la prediccion multi-token. El checkpoint ocupa 5,4 GB en el repositorio y declara 1.410.272.512 parametros en los metadatos del Hub. Se distribuye en formato safetensors con licencia Apache 2.0 y requiere `custom_code` para cargarse.

Su relevancia es practica: permite reducir la latencia de Qwen3-4B en despliegues vLLM mediante decodificacion especulativa con hasta 8 tokens candidatos por paso, con tasas de aceptacion publicadas que oscilan entre el 80% y el 92% en la primera posicion segun el tipo de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (drafter de decodificacion especulativa; convoluciones dinamicas locales + selector de candidatos) |
| Parametros totales | 1.410.272.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens durante el entrenamiento; 8194 en el ejemplo de despliegue vLLM |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-4B, no declarados en la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B (relacion: drafter) |
| Libreria | speculators |
| Tamano del repositorio | 5.4 GB |
| Hardware de validacion | Nvidia H100 |
| Descargas | 320 |
| Creado / actualizado | 2026-08-22 / 2026-12-18 |

## Arquitectura y entrenamiento

El modelo es un drafter de tipo DFlash2, disenado para integrarse en el motor de inferencia vLLM como componente de decodificacion especulativa. DFlash2 extiende DFlash anadiendo convoluciones dinamicas locales (`conv-kernel-size` 2, `conv-group-size` 16) y un selector de candidatos con rango 256 y top-k 16. La configuracion de entrenamiento indica 5 capas (`num-layers` 5), `block-size` 9, hasta 512 anclas (`max-anchors`), y toma caracteristicas de las capas 1, 9, 17, 25 y 33 del modelo verificador Qwen3-4B (`target-layer-ids`). La funcion de perdida combina entropia cruzada (peso 0,1) y distancia de variacion total (peso 0,9), con ponderacion de perdida por posicion de tipo decaimiento exponencial fijo y un factor de decaimiento DFlash (`dflash-decay-gamma`) de 4,0.

El entrenamiento se realizo con la libreria `Speculators` sobre el dataset `inference-optimization/Qwen3-8B-Regenerated-Collection`, compuesto por mezclas regeneradas de AutoIF, Evol CodeAlpaca, LMSYS Arena, Magpie, MetaMathQA, Nemotron Chat/Math/STEM, Orca Math, Tulu3, UltraChat, UltraFeedback SFT y UltraInteract. Se uso optimizador AdamW con learning rate 6e-4, weight decay 0,0, scheduler coseno con warmup del 4%, una epoca, longitud total de secuencia 8192, semilla 42 y sharding FSDP en 4 procesos. El entrenamiento consume las salidas del servidor vLLM del modelo verificador en ejecucion, generando datos cuando faltan (`--on-missing generate`) y eliminando las muestras generadas tras su uso.

## Capacidades

- Prediccion multi-token especulativa: propone hasta 8 tokens candidatos por paso de verificacion (`num_speculative_tokens: 8`).
- Aceleracion de inferencia de Qwen3-4B sin modificar la distribucion de salida del modelo objetivo.
- Mejora de la prediccion en tareas de codigo, matematicas, QA, RAG, resumen, tool calling, traduccion y escritura, segun las tasas de aceptacion publicadas.
- Integracion nativa con vLLM mediante `--speculative-config` y el metodo `dflash2`.
- Uso de la plantilla de chat de Qwen3-4B a traves del endpoint `/chat/completions`.
- No es un modelo autonomo: no genera respuestas por si mismo, no soporta tool calling propio ni razonamiento independiente. Todas esas capacidades pertenecen al modelo verificador Qwen3-4B.

## Casos de uso

- Aceleracion de servidores de chat con Qwen3-4B: desplegar el drafter junto al verificador en vLLM con `--speculative-config` para reducir la latencia por token en produccion, aprovechando tasas de aceptacion del 80-92% en la primera posicion.
- Generacion de codigo asistida: en tareas tipo HumanEval la tasa de aceptacion media alcanza 5,14 tokens por paso, lo que reduce el coste de autocompletado en IDE y pipelines de revision.
- Razonamiento matematico de multiples pasos: con una tasa de aceptacion media de 5,85 tokens en `math_reasoning`, es adecuado para servir consultas de tipo GSM8K o problemas STEM donde las secuencias son largas.
- Sistemas RAG con contexto largo: el drafter mantiene tasas de aceptacion del 82,3% en la primera posicion en tareas de recuperacion, lo que ayuda a amortizar la latencia en consultas con prompts extensos.
- Agentes con tool calling: la tasa de aceptacion del 81% en la primera posicion y 4,07 tokens de media en `tool_call` permiten acelerar bucles de agente donde se intercalan llamadas a funciones y texto.
- Traduccion automatica de baja latencia: con 4,42 tokens de aceptacion media en `translation`, es util en servicios de traduccion en tiempo real con Qwen3-4B como verificador.
- Resumen de documentos: aunque es el dominio con menor tasa de aceptacion (3,18 tokens de media), sigue aportando ganancias en cargas de resumen por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica tasas de aceptacion por posicion del drafter, que miden la calidad de la prediccion especulativa y no el rendimiento del modelo base:

| Dataset | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Longitud media aceptada |
|---|---|---|---|---|---|---|---|---|
| HumanEval | 89,3% | 77,9% | 67,0% | 56,9% | 48,2% | 40,6% | 33,9% | 5,14 |
| math_reasoning | 92,5% | 84,4% | 76,2% | 68,4% | 61,0% | 54,3% | 47,8% | 5,85 |
| qa | 80,1% | 63,7% | 50,7% | 41,4% | 33,9% | 28,1% | 23,5% | 4,21 |
| question | 81,7% | 64,8% | 51,7% | 41,8% | 34,0% | 27,9% | 23,3% | 4,25 |
| rag | 82,3% | 65,8% | 52,6% | 42,0% | 33,6% | 27,1% | 22,1% | 4,25 |
| summarization | 74,5% | 52,2% | 35,5% | 23,3% | 15,7% | 10,3% | 6,6% | 3,18 |
| tool_call | 81,0% | 63,6% | 49,9% | 38,7% | 30,5% | 24,1% | 19,5% | 4,07 |
| translation | 84,6% | 69,6% | 56,5% | 44,9% | 35,4% | 28,3% | 22,6% | 4,42 |
| writing | 81,6% | 64,8% | 51,6% | 41,6% | 33,9% | 27,8% | 23,2% | 4,24 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint pesa 5,4 GB en safetensors; en precision bf16 los 1.410 millones de parametros ocupan aproximadamente 2,8 GB, mas el modelo verificador Qwen3-4B (unos 8 GB en bf16) y las estructuras KV cache.
- GPU recomendadas: Nvidia H100 es el hardware de validacion declarado por el autor. Al tratarse de un modelo de 1,41B en bf16, cabe en GPUs de gama alta con al menos 16 GB de VRAM, siempre que se sume el espacio del verificador Qwen3-4B.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090 (24 GB) o RTX 3090 (24 GB) ejecutando verificador y drafter en bf16, aunque el margen es ajustado. En GPUs de 16 GB seria necesario cuantizar el verificador.
- Opciones de despliegue: vLLM con soporte para `--speculative-config` y el metodo `dflash2` (requiere instalar una rama concreta de vLLM: `vllm @ git+https://github.com/vllm-project/vllm.git@refs/pull/52816/head`). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles como cifras absolutas. La longitud media aceptada por paso va de 3,18 a 5,85 tokens segun el dominio, lo que se traduce en una reduccion de pasos de verificacion proporcional a esa cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shanjiaz/dflash2_qwen3_4b_v2 | 1,41B | 8192 (entrenamiento) | Drafter DFlash2 para Qwen3-4B | Apache 2.0 | Hugging Face, 320 descargas |
| RedHatAI/Qwen3-4B-speculator.dflash2 | no disponible | no disponible | Drafter DFlash2 de referencia para Qwen3-4B | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen3-4B | ~4B | no disponible en esta ficha | Modelo verificador base | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de otros drafters (EAGLE, Medusa, ngram) en la informacion proporcionada; las alternativas mas directas son el checkpoint de referencia de RedHatAI y el propio Qwen3-4B sin decodificacion especulativa.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con Qwen3-4B como verificador; no puede usarse para generacion directa.
- Requiere una version concreta de vLLM (rama del PR 52816) y la libreria `speculators`; la compatibilidad con versiones estables de vLLM no esta garantizada.
- El checkpoint usa `custom_code`, por lo que la carga requiere confiar en el codigo remoto del repositorio (`trust_remote_code`).
- La longitud de contexto de entrenamiento es 8192 tokens; secuencias mas largas pueden degradar la tasa de aceptacion.
- Las tasas de aceptacion varian notablemente por dominio: en `summarization` la longitud media aceptada cae a 3,18 frente a 5,85 en `math_reasoning`, por lo que la ganancia de rendimiento no es uniforme.
- El autor no publica datos sobre sesgos, riesgos de alucinacion ni idiomas soportados; estos dependen del verificador Qwen3-4B.
- La ficha del modelo en Hugging Face mezcla referencias a `RedHatAI/Qwen3-4B-speculator.dflash2` en el README, lo que puede indicar que el checkpoint deriva de ese trabajo; conviene verificar la procedencia antes de usarlo en produccion.
- El numero de descargas (320) y de likes (0) es bajo, por lo que el modelo tiene poca validacion comunitaria.
- Aunque la licencia es Apache 2.0, el uso comercial esta sujeto tambien a la licencia de Qwen3-4B y a la del codigo de vLLM y `speculators`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanjiaz/dflash2_qwen3_4b_v2
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Libreria Speculators: https://github.com/vllm-project/speculators
- Dataset de entrenamiento: https://huggingface.co/datasets/inference-optimization/Qwen3-8B-Regenerated-Collection
- Repositorio vLLM: https://github.com/vllm-project/vllm
- PR de vLLM para dflash2: https://github.com/vllm-project/vllm/pull/52816
- Checkpoint de referencia RedHatAI (mencionado en la model card): https://huggingface.co/RedHatAI/Qwen3-4B-speculator.dflash2
