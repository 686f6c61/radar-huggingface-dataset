# oneiron-dev/Qwen3-8B-DFlash2-EXL3

## Resumen

Qwen3-8B-DFlash2-EXL3 es un modelo borrador (drafter) para decodificacion especulativa, publicado por oneiron-dev y disenado para acelerar la inferencia de Qwen/Qwen3-8B en ExLlamaV3. No es un modelo generativo autonomo: actua como proponente de tokens que el modelo objetivo (target) verifica en una sola pasada, de modo que solo se conservan las propuestas aceptadas. El repositorio ocupa 0,8 GB y se distribuye en formato EXL3 (exllamav3) con pesos safetensors.

El modelo emplea la tecnica DFlash-2 con tasas mixtas de cuantizacion EXL3, derivada de un drafter BF16 previo del mismo autor. Segun las mediciones declaradas, eleva la decodificacion greedy de Qwen3-8B en una NVIDIA GeForce RTX 5090 de 212,75 a 357,70 tokens por segundo (factor 1,68x) sobre 80 prompts de IFEval, con un pico de 5340 MiB de GPU frente a 6876 MiB del drafter BF16.

Su relevancia es practica: reduce la latencia de generacion en despliegues de un solo usuario sin cambiar el modelo objetivo ni su calidad de forma sustancial, a costa de 720 MiB adicionales sobre el target EXL3 aislado (4620 MiB). Esta pensado para inferencia interactiva, no para servir en lote.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash-2 sobre base Qwen3 (transformer) |
| Parametros totales | 388.787.456 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del target; el ejemplo usa 4096) |
| Tipos de cuantizacion | EXL3 (tasas mixtas) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de tipo drafter: genera hasta 7 tokens candidatos por paso (profundidad de borrador 7) que Qwen3-8B valida en una unica pasada de verificacion. La variante DFlash-2 introducida por el autor aplica cuantizacion EXL3 con tasas mixtas para comprimir el borrador respecto al drafter BF16 del que fue convertido, reduciendo el pico de memoria en 1536 MiB.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni el uso de tecnicas de RLHF o DPO. El punto de partida es un drafter BF16 ya entrenado; esta publicacion es una conversion y ajuste de cuantizacion, no un entrenamiento desde cero. La innovacion tecnica documentada es la combinacion de DFlash-2 con EXL3 de tasas mixtas y su integracion nativa en ExLlamaV3 1.7.6 o superior.

## Capacidades

- Generacion de texto acelerada: no genera por si mismo, propone tokens que el target verifica.
- Decodificacion especulativa con profundidad de borrador configurable (7 en el ejemplo publicado).
- Compatibilidad con decodificacion greedy y top-k 1 (el caso medido).
- Integracion con ExLlamaV3 mediante `-dm` (draft model) y `-ndt` (draft depth).
- Longitud de aceptacion media de 2,510 tokens por paso de verificacion.
- Idiomas: solo ingles, segun los metadatos del repositorio.
- Capacidades de razonamiento, codigo, matematicas o vision: heredadas del target Qwen3-8B, no propias del drafter.
- Tool calling, agentes y modo thinking: no disponible como capacidad especifica del drafter.

## Casos de uso

- Inferencia interactiva de un solo usuario en ExLlamaV3: con un unico prompt activo, el borrador reduce la latencia de generacion de 212,75 a 357,70 tok/s en RTX 5090, ideal para entornos de desarrollo local y asistentes personales.
- Generacion de codigo asistida en tiempo real: el ejemplo publicado usa un prompt sobre coalescencia de memoria GPU y conflictos de banco; la aceleracion reduce el tiempo de espera en tareas de explicacion tecnica.
- Evaluacion de modelos Qwen3-8B en pipelines de investigación: al mantener el target sin cambios, permite medir efectos de la decodificacion especulativa sobre conjuntos como IFEval sin reentrenar nada.
- Chat local en una RTX 5090: el pico combinado de 5340 MiB deja margen razonable en tarjetas de 24 GB o mas para contexto adicional.
- Experimentacion con profundidad de borrador: permite ajustar `-ndt` (por ejemplo, 7) y comparar aceptacion y velocidad en distintas cargas de trabajo.
- Despliegue en entornos de baja concurrencia: aplicaciones de escritorio, notebooks o servidores de un solo usuario donde la velocidad por token es critica.
- No es adecuado para servir en lote ni para alta concurrencia: el propio autor recomienda no usarlo en ese escenario.

## Benchmarks y rendimientos

Datos declarados por el autor (`verified: false`), medicion con decodificacion greedy en una NVIDIA GeForce RTX 5090, ExLlamaV3 1.7.6, un usuario, 80 prompts de IFEval, profundidad de borrador 7, hasta 128 tokens nuevos, tasas agrupadas sin prefill.

| Metrica | Valor |
|---|---|
| Tokens por segundo (borrador EXL3 de tasas mixtas) | 357,70 tok/s |
| Velocidad base (EXL3 Qwen3-8B plano) | 212,75 tok/s |
| Aceleracion frente a EXL3 plano | 1,6813x (IC 95% emparejado: [1,6055, 1,7663]) |
| Aceleracion frente a borrador BF16 | 1,1806x |
| Pico de memoria GPU (target + borrador + caches) | 5340 MiB |
| Pico de memoria GPU con borrador BF16 | 6876 MiB (1536 MiB menos con EXL3) |
| Pico de memoria GPU del target EXL3 solo | 4620 MiB |
| Longitud de aceptacion (tau) | 2,510 tokens por paso (2,517 con BF16) |
| Coincidencia de IDs de token vs decodificacion plana (greedy) | 137/160 filas (borrador BF16: 136/160) |
| Coincidencia frente al brazo con borrador BF16 | 144/160 filas |

## Requisitos de hardware

- VRAM estimada: 5340 MiB de GPU asignados en pico con target EXL3 (turboderp/Qwen3-8B-exl3, rama 4.0bpw), borrador y caches, a contexto 4096 y hasta 128 tokens nuevos. Son 720 MiB por encima del target solo (4620 MiB).
- GPU recomendada para la medicion publicada: NVIDIA GeForce RTX 5090.
- Cabe en GPU de consumo: si, en tarjetas con al menos 5340 MiB libres para ese contexto, es decir, cualquier GPU de 8 GB o mas, siempre que se deje espacio adicional para contexto y proceso.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior, con `examples/chat.py` del checkout v1.7.6 y `requirements_examples.txt`. Requiere clonar la rama 4.0bpw de turboderp/Qwen3-8B-exl3 como target. Otros pesos (GGUF, llama.cpp, Ollama, vLLM) no estan soportados para este drafter.
- Latencia y throughput: 357,70 tok/s en el escenario medido. Para concurrencia multiple, el autor indica que la decodificacion en lote sin borrador puede ser mas rapida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Contexto | Licencia | Aceleracion en RTX 5090 |
|---|---|---|---|---|---|---|
| Qwen3-8B-DFlash2-EXL3 | Drafter EXL3 tasas mixtas | 388,8 M (metadatos) | EXL3 (safetensors) | Depende del target | Apache 2.0 | 1,68x sobre EXL3 plano; 1,18x sobre BF16 drafter |
| Drafter BF16 original (origen de la conversion) | Drafter BF16 | no disponible | BF16 | Depende del target | no disponible | 1,42x implicito frente a EXL3 plano; 6876 MiB de pico |
| turboderp/Qwen3-8B-exl3 (rama 4.0bpw) | Target EXL3 (sin borrador) | Qwen3-8B (8B) | EXL3 | Contexto de Qwen3-8B | Apache 2.0 | Referencia: 212,75 tok/s |
| Qwen/Qwen3-8B | Modelo base completo | 8B | safetensors | Contexto de Qwen3-8B | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Acelera unicamente la inferencia de un usuario a la vez. En servicio con batching concurrente la decodificacion plana puede ser mas rapida.
- La salida puede diferir de la decodificacion plana del mismo target: 23 de 160 filas greedy difirieron en el test del autor. La publicacion se acepto bajo criterio relativo, no con prueba de exactitud.
- Depende de una version concreta de ExLlamaV3 (1.7.6 o superior con soporte nativo de DFlash-2) y de una rama concreta del target (4.0bpw). Otros builds de Qwen3-8B no estan probados.
- Contexto adicional, caches y prompt consumen VRAM extra sobre los 5340 MiB medidos; hay que comprobar espacio libre en la tarjeta.
- Solo figura el idioma ingles en los metadatos; el comportamiento en otros idiomas no esta documentado.
- El repositorio no tiene descargas ni likes al momento de la ficha, y las metricas no estan verificadas (`verified: false`).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del target Qwen3-8B y de turboderp/Qwen3-8B-exl3 por separado.
- No existe informacion sobre sesgos, datos de entrenamiento ni calidad del drafter fuera del conjunto IFEval de 80 prompts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Target EXL3 emparejado: https://huggingface.co/turboderp/Qwen3-8B-exl3/tree/4.0bpw
- Metadatos de publicacion: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-EXL3/resolve/main/oneiron-release.json
- Conjunto de evaluacion: Google IFEval (google/IFEval, 80 prompts)
