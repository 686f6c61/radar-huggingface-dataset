# slavc/Qwen3.5-0.8B-loopfix-prune-quant-GGUF

## Resumen

Qwen3.5-0.8B-loopfix-prune-quant-GGUF es una variante podada y cuantizada del modelo Qwen3.5-0.8B, publicada por el usuario slavc el 24 de diciembre de 2026. Parte de RikiyaT/Qwen3.5-0.8B-weight-space-programming, una reproduccion experimental del Qwen3.5-0.8B obtenida mediante tecnicas de weight-space programming. El autor elimina la torre de vision, conserva la cabeza MTP (multi-token prediction) para decodificacion especulativa opcional y distribuye el modelo en formato GGUF para llama.cpp.

El modelo tiene aproximadamente 773 millones de parametros y un peso de 522-568 MB en cuantizacion Q4_K_M y Q5_K_M respectivamente. Su relevancia radica en la eficiencia: con Q5_K_M logra un incremento de solo el 2,4 % en perplejidad y un 52 % mas de velocidad de generacion respecto al BF16, alcanzando unos 24,8 tokens por segundo en una CPU Intel Core i3-4170 con 16 GB de DDR3. Es un ejemplo practico de como depurar y cuantizar un modelo pequeno para despliegue en hardware muy limitado.

La licencia es Apache 2.0 y esta pensado exclusivamente para generacion de texto, ya que las 153 claves relacionadas con vision fueron eliminadas del config.json y de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con atencion lineal (Gated DeltaNet) y capas nextn (MTP); torre de vision eliminada |
| Parametros totales | 772.845.888 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (GGUF), Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo incluye tambien safetensors/transformers segun metadatos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5, que en esta variante emplea atencion lineal basada en Gated DeltaNet, con tensores de estado en F32 (`A_log` y normas) que el autor mantiene sin cuantizar para preservar la estabilidad numerica. Se conserva la cabeza MTP (15 tensores `mtp.*`) convertida en `nextn_predict_layers=1` dentro del bloque `blk.24.*` de GGUF, lo que habilita decodificacion especulativa opcional en llama.cpp.

El proceso de poda y cuantizacion lo describe el autor como una solicitud a un modelo Qwen4-35B-A3B para reducir tamano y aumentar velocidad. Se eliminaron las 153 claves `model.visual.*` y se limpiaron las claves de vision de `config.json`. Los embeddings y lm_head se mantienen a mayor precision durante la cuantizacion. No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional y no conversacional.
- Razonamiento y generacion de codigo segun las capacidades heredadas de Qwen3.5 (no detalladas en la model card).
- Decodificacion especulativa opcional mediante la cabeza MTP conservada.
- Uso en llama.cpp con soporte GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada (torre de vision eliminada).

## Casos de uso

- Despliegue en equipos de escritorio antiguos: con 522-568 MB en Q4_K_M/Q5_K_M cabe en un Intel Core i3-4170 con 16 GB de RAM y genera a 24-27 tokens por segundo, adecuado para asistentes locales sin GPU.
- Aplicaciones de chat offline en portatiles sin GPU dedicada: el modelo puede ejecutarse integramente en CPU con llama.cpp, manteniendo el consumo de memoria por debajo de 1 GB.
- Generacion de texto en sistemas embebidos con RAM limitada: el formato GGUF Q4_K_M de 522 MB permite integrarlo en dispositivos con pocos recursos.
- Decodificacion especulativa en pipelines de inferencia: la cabeza MTP conservada permite acelerar la generacion en llama.cpp cuando se activa el modo especulativo.
- Prototipado rapido de asistentes conversacionales: por su tamano y velocidad, sirve para validar interfaces y flujos conversacionales antes de pasar a modelos mayores.
- Investigacion en interpretabilidad y weight-space programming: al ser una reproduccion experimental del Qwen3.5-0.8B, es util para estudiar efectos de la poda y la cuantizacion sobre perplejidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de perplejidad y velocidad en CPU:

| Modelo | Perplejidad | Delta PPL | Prompt t/s | Gen t/s | Delta velocidad |
|---|---|---|---|---|---|
| bf16.gguf (1486 MB) | 16,8819 +/- 0,73627 | baseline | 59,5 | 12,4 | baseline |
| Q5_K_M.gguf (568 MB) | 17,2869 +/- 0,75945 | +2,4 % | 62,0 | 24,8 | +52,1 % |
| Q4_K_M.gguf (522 MB) | 18,4856 +/- 0,81797 | +8,7 % | 77,8 | 27,5 | +76,3 % |

Hardware de prueba: Intel Core i3-4170 y 16 GB DDR3 1600 MT/s en doble canal.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; en GPU, el modelo Q4_K_M de 522 MB cabe en cualquier GPU con al menos 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) por el reducido tamano; no se especifican datos de latencia en GPU.
- Cabe en consumer GPU: si, en practicamente todas las GPU modernas, incluida integrada.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); Ollama y vLLM no confirmados en la informacion disponible; transformers para los safetensors del repo.
- Latencia y throughput: en CPU i3-4170, 62,0 t/s de prompt y 24,8 t/s de generacion con Q5_K_M; 77,8 t/s de prompt y 27,5 t/s de generacion con Q4_K_M. En GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-loopfix-prune-quant-GGUF | 772,8 M | no disponible | Apache 2.0 | GGUF | Podado, sin vision, con MTP para especulacion |
| Qwen3.5-0.8B (base, no disponible en la informacion) | ~0,8 B | no disponible | no disponible | no disponible | Modelo original sin poda ni cuantizacion |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | no disponible | no disponible | no disponible | safetensors | Modelo base del que deriva esta variante |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sin vision: las 153 claves `model.visual.*` fueron eliminadas, por lo que no procesa imagenes.
- Perdida de calidad por cuantizacion: Q4_K_M incrementa la perplejidad un 8,7 % y Q5_K_M un 2,4 % respecto al BF16.
- Reproduccion experimental: el modelo base proviene de un experimento de weight-space programming, con posibles sesgos o alucinaciones no documentados.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados ni sesgos conocidos.
- Contexto maximo: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero debe verificarse la licencia del modelo base original.
- La cabeza MTP es opcional y solo tiene utilidad en motores que soporten decodificacion especulativa con GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slavc/Qwen3.5-0.8B-loopfix-prune-quant-GGUF
- Modelo base: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
