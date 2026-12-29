# SZLHOLDINGS/salad-chaski-frontier-9b-narrow1

## Resumen

`salad-chaski-frontier-9b-narrow1` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-9B`. El repositorio contiene únicamente los pesos del adaptador en la subcarpeta `final/` (un fichero de pesos, 32 ficheros en total, 0,1 GB de tamaño), por lo que no es un modelo autónomo: requiere cargar primero el modelo base Qwen3.5-9B de 9.000 millones de parámetros y aplicar el adaptador con `peft`.

El propio autor lo etiqueta como artefacto histórico y reemplazado ("historical/superseded frontier artifact") dentro de su línea interna. Fue entrenado con 5.114 filas y 70 pasos de optimización, con un sha256 de adaptador `da4a16b64b38bc4c`. Su relevancia actual es limitada: el modelo lleva 0 descargas y 0 likes, y la evaluación medida que aporta el propio repositorio muestra que el adaptador rinde por debajo de su modelo base en las tres pruebas held-out (v1, v2 y v3).

La ficha se incluye aquí como caso de estudio de artefacto PEFT interno: ilustra cómo un adaptador de bajo rango sobre un modelo de 9.000 millones de parámetros puede empaquetarse en 0,1 GB, y cómo las métricas publicadas deben leerse con cautela cuando hay truncamiento por límite de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | 9.000 millones en el modelo base; adaptador de rango bajo (tamaño en disco 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el quickstart carga el base en bfloat16; el adaptador se puede cuantizar con el base vía bitsandbytes/GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT adapter en subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA sobre `Qwen/Qwen3.5-9B`, un modelo transformer causal de 9.000 millones de parámetros. La arquitectura concreta del base (número de capas, dimensiones, mecanismo de atención) no está documentada en la información proporcionada; sí se indica que la carga de referencia se hace con `AutoModelForCausalLM` y `dtype="bfloat16"`.

El entrenamiento consta de 5.114 filas y 70 pasos de optimizador, según `final/train_receipt.json`. Los datos de entrenamiento no se detallan (composición del dataset, número de tokens, uso de RLHF o DPO: no disponible). El autor declara un escaneo de secretos sobre todos los ficheros de texto y el historial completo de git, con cero coincidencias. La evaluación asociada usa un currículo de pruebas held-out (v1 abstention, v2 open problems, v3 solved/open twins y nombres inventados) con respuestas limitadas a 200 tokens nuevos.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3.5-9B.
- Razonamiento en formato de "thinking process": la muestra de generacion del recibo comienza por "Thinking Process:\n\n1. **", lo que sugiere que el adaptador produce respuestas con etiquetas think.
- Capacidades de codigo, matematicas y multilingues: no documentadas especificamente para el adaptador; dependen del base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision o audio: no disponibles.

## Casos de uso

- **Investigacion de adaptadores PEFT internos**: el repositorio sirve como referencia de como empaquetar un LoRA sobre Qwen3.5-9B en una subcarpeta `final/` y cargarlo con `PeftModel.from_pretrained(..., subfolder="final")`.
- **Reproduccion de experimentos de alineacion y abstencion**: la evaluacion v1 (abstention) mide si el modelo se niega a responder ante preguntas que no puede resolver; util para estudiar calibracion.
- **Estudio de sesgos de evaluacion por truncamiento**: la model card documenta que 24/46 respuestas del base en v1 y 67/78 en v2 alcanzaron el limite de 200 tokens, mientras que el adaptador apenas truncó (0/46 y 3/78). Sirve para disenar rubricas mas robustas.
- **Auditoria de procedencia**: la card incluye recibos (`train_receipt.json`, `eval/frontier-v1-n2/receipt.json`, `summary.json`, `generations_*.jsonl`, `run_log.txt`, `DONE.json`) reutilizables como plantilla de trazabilidad.
- **Prototipado en CPU**: el quickstart se ejecutó literalmente en CPU con el modelo base en bfloat16, lo que demuestra viabilidad para pruebas de humo sin GPU.
- **Integracion en pipelines SZL**: la tag `szl-kind:adapter` y la referencia a `SZLHOLDINGS/commander-bridge` lo identifican como pieza de un ecosistema interno de modelos y datasets.

## Benchmarks y rendimiento

Los únicos datos medidos disponibles están en el propio repositorio (`eval/frontier-v1-n2/receipt.json`, finalizado el 2026-11-24). Las puntuaciones son "balanced score" sobre tres pruebas held-out:

| Prueba held-out | Base | Adaptador |
|---|---|---|
| v1 abstention | 1.0000 | 0.9166 |
| v2 open problems | 0.9322 | 0.8207 |
| v3 solved/open twins y nombres inventados | 0.7213 | 0.7084 |

Notas del autor: el adaptador queda por debajo del base en las tres pruebas; las respuestas se limitaron a 200 tokens nuevos, y los truncamientos son desiguales (base 24/46, adaptador 0/46 en v1; base 67/78, adaptador 3/78 en v2; base 42/47, adaptador 1/47 en v3), de modo que la comparacion base-vs-adaptador está confundida por truncamiento. La rubrica es de palabras clave determinista y puede errar en ambos sentidos. Estado del recibo: `eval MEASURED · promotion HOLD · signature UNSIGNED · energy NOT_MEASURED`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el base Qwen3.5-9B en bfloat16: ~18 GB (sin cuantizar); en cuantizacion 8 bits ~9-10 GB; en 4 bits ~5-6 GB. El adaptador LoRA añade una sobrecarga minima (<0,5 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o similar para inferencia en bfloat16 con contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16; en RTX 3080/4070 (10-16 GB) solo con cuantizacion 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI con el base cargado y el adaptador en linea; llama.cpp/Ollama solo si se fusiona o convierte el adaptador al base (existencia de conversores: no disponible); transformers + peft es la via documentada en la card.
- Latencia y throughput estimados: no disponibles. El recibo solo indica que el quickstart (carga + una generacion corta) se ejecuto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `SZLHOLDINGS/salad-chaski-frontier-9b-narrow1` | Base 9B + LoRA | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Adaptador, requiere Qwen3.5-9B |
| `Qwen/Qwen3.5-9B` (base) | 9.000M | No disponible | Apache 2.0 | Hugging Face | Modelo completo; el adaptador rinde por debajo |
| Otro adaptador LoRA sobre Qwen de 9B | 9B + LoRA | No disponible | Variable | Depende del repo | No disponible |

No se dispone de comparables de terceros evaluados en las mismas pruebas v1/v2/v3.

## Limitaciones y advertencias

- **Rinde peor que su base**: el adaptador obtiene 0,9166/0,8207/0,7084 frente a 1,0000/0,9322/0,7213 del base en v1/v2/v3. El autor lo etiqueta como "superseded" y marca la promocion en HOLD.
- **Comparacion confundida por truncamiento**: el limite de 200 tokens afecta de forma desigual al base y al adaptador; las diferencias podrían variar con mayor longitud de salida.
- **Rubrica de evaluacion debil**: es una rubrica de palabras clave determinista que puede fallar en ambos sentidos; hay que leer las generaciones antes de fiarse de las cifras.
- **No es un modelo autonomo**: es un adaptador PEFT; ha de cargarse sobre `Qwen/Qwen3.5-9B` desde la subcarpeta `final/`. Una llamada sobre la raiz del repositorio falla.
- **Trazabilidad incompleta**: no se documentan datos de entrenamiento, composicion del dataset ni idiomas; no hay evidencia de evaluacion en benchmarks estándar.
- **Sesgos**: no documentados en la informacion proporcionada.
- **Riesgo de alucinacion**: no evaluado de forma independiente; la prueba v1 (abstencion) baja de 1,0000 a 0,9166, lo que indica una tendencia a responder mas veces que el base.
- **Licencia**: Apache 2.0 sobre el adaptador; el uso comercial esta permitido siempre que se cumpla la licencia del modelo base (Apache 2.0 para Qwen3.5-9B segun la info disponible).
- **Contexto e idiomas**: no disponibles; no se debe asumir soporte de idiomas mas alla del base sin verificacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-narrow1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Indice del ecosistema (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Recibos internos citados (no verificables publicamente): `SZLHOLDINGS/wave-logs`, `final/train_receipt.json`, `eval/frontier-v1-n2/receipt.json`
