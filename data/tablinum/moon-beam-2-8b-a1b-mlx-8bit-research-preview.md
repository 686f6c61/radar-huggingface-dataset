# tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview

## Resumen

Moon-Beam 2 · 8B-A1B · Research MLX 8-bit es una build experimental en cuantizacion 8-bit para Apple MLX de la primera iteracion de Moon-Beam 2, publicada por el usuario tablinum. Se trata de un modelo de tipo mixture-of-experts (MoE) con unos 8.000 millones de parametros totales y aproximadamente 1.000 millones activos, disenado especificamente para ejecutarse en Macs con Apple silicon mediante MLX y Metal.

El modelo parte de Moon-Beam 1 y le aplica un pequeno adaptador (0,29 % de los parametros) entrenado sobre 14 millones de tokens para que las capas intermedias se ejecuten dos veces. La build pesa 8,87 GB en dos ficheros safetensors y soporta una ventana de contexto de 131.072 tokens. Su interes principal es documental y cientifico: conserva las pesas del primer experimento, que sirvio de base para las etapas posteriores de entrenamiento con el bucle de capas duplicadas.

El autor etiqueta esta pagina como research preview y recomienda no usarla en produccion; la version final (con contexto de 3,1 millones de tokens) se distribuye en una pagina distinta. El modelo esta liberado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (tag `bailing_hybrid`), variante de Moon-Beam 1 con adaptador para duplicar capas intermedias |
| Parametros totales | 8B (unos 8.000 millones) |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 8-bit affine, group size 64 (MLX); tambien existe version MLX 4-bit en otra pagina |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 8,87 GB en dos archivos |
| Libreria | mlx-lm (>= 0.32) |
| Tamano del repositorio | 8,9 GB |
| Modelo base | tablinum/Moon-Beam-2-8B-A1B-Research |

## Arquitectura y entrenamiento

La arquitectura es una variante MoE hibrida identificada con el tag `bailing_hybrid`, derivada de Moon-Beam 1, con un adaptador adicional que permite ejecutar las capas intermedias dos veces. En esta build el bucle de duplicacion se aplica solo una vez: el adaptador se entreno sobre 14 millones de tokens, pero los resultados de evaluacion mostraron que duplicar las capas intermedias apenas alteraba el rendimiento, lo que motivo que las etapas posteriores reentrenaran todos los pesos con el bucle activado.

La cuantizacion aplicada en este repositorio es 8-bit affine con group size 64, generando un peso total de 8,87 GB en dos safetensors. No se detallan en la informacion disponible el numero de tokens totales del preentrenamiento original de Moon-Beam 1, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones especificas mas alla del bucle de capas intermedias (layer looping).

## Capacidades

- Generacion de texto en ingles con soporte conversacional (pipeline `text-generation`).
- Modo de razonamiento activado por defecto mediante etiquetas think, desactivable con `enable_thinking: false` en la plantilla de chat.
- Ventana de contexto larga de hasta 131.072 tokens.
- Tareas de matematicas basicas (el ejemplo de la model card es `17 * 23`), con modo de razonamiento que puede extenderse hasta 32.768 tokens de generacion.
- Aparente capacidad en tareas de razonamiento y preguntas de opcion multiple, inferida por los benchmarks reportados en el adaptador (ARC-Challenge, MMLU, GSM8K), aunque no medidos sobre esta build concreta.
- Soporte de servidor API estilo OpenAI (mlx_lm.server), adecuado para integraciones conversacionales.
- No se declaran capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Experimentacion en Mac con Apple silicon: la build esta pensada para reproducir el primer experimento de Moon-Beam 2 sobre MLX, verificando el efecto de duplicar capas intermedias en una maquina de escritorio.
- Servidor local de inferencia conversacional: `mlx_lm.server` expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1`, util para prototipar clientes sin salir del entorno local.
- Investigacion sobre layer looping en MoE: el adaptador documenta el impacto de ejecutar capas dos veces frente a una, y esta build lo materializa en pesos cuantizados para validar hipotesis de eficiencia.
- Generacion de texto de proposito general en ingles: el modelo mantiene un pipeline `text-generation` funcional, apto para prompts simples de matematicas, definiciones o redaccion corta con el modo think activado.
- Comparacion de cuantizaciones: al existir variantes MLX 4-bit, GGUF, NPU y NVFP4 de la misma etapa experimental, este repositorio permite medir diferencias de calidad y velocidad entre formatos.
- Reproduccion de la trayectoria de Moon-Beam 2: la model card enlaza checkpoint 1 y la release final, de modo que esta build sirve como referencia intermedia para replicar el proceso de entrenamiento con bucle de capas.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al adaptador sobre Moon-Beam 1 (no a esta build), medidos en el repositorio `Moon-Beam-2-8B-A1B-Research`. El autor avisa de que esta build concretamente no ha sido evaluada.

| Modelo / configuracion | ARC-Challenge | MMLU | GSM8K |
|---|---:|---:|---:|
| Moon-Beam 1 | 90,7 % | 66,6 % | 89,0 % |
| Adaptador, una pasada | 90,7 % | 67,8 % | 87,0 % |
| Adaptador, dos pasadas | 91,3 % | 66,6 % | 87,0 % |

No se han publicado resultados de benchmarks sobre la build MLX 8-bit ni cifras de velocidad en Apple silicon.

## Requisitos de hardware

- Peso del modelo: 8,87 GB en 8-bit MLX, segun la model card.
- Requiere Mac con Apple silicon (Metal). No se ha documentado soporte para GPU NVIDIA o AMD en esta build.
- VRAM y memoria unificada: no disponible; el autor no ha publicado cifras. El tamano del repo (8,9 GB) da una referencia del espacio necesario en disco y en memoria para los pesos.
- Latencia y throughput: no disponibles. El autor indica explicitamente que no ha medido velocidad en Apple silicon.
- Software requerido: `mlx-lm>=0.32`.
- Opciones de despliegue soportadas en la informacion: `mlx_lm.generate` (una peticion) y `mlx_lm.server` (servidor OpenAI-compatible). No se mencionan vLLM, TGI ni Ollama para esta build.
- Parametros recomendados de muestreo: `--temp 1.0 --top-p 0.95 --top-k 20 --max-tokens 32768`. Con decoding greedy aparecen bucles de repeticion en respuestas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Estado |
|---|---|---|---|---:|---|
| Moon-Beam 2 · 8B-A1B · MLX 8-bit (Research Preview) | 8B totales / ~1B activos | 131.072 | 8-bit affine MLX, safetensors | MIT | Research preview, no medido |
| Moon-Beam 2 · 8B-A1B · MLX 8-bit | 8B totales / ~1B activos | 3,1M | 8-bit affine MLX | MIT | Release final recomendada |
| Moon-Beam 1 | 8B-A1B | no disponible | GGUF disponible | MIT | Version previa |
| Moon-Beam 2 · 8B-A1B · MLX 4-bit (Research Preview) | 8B totales / ~1B activos | 131K | 4-bit MLX | MIT | Variante experimental |
| Moon-Beam 2 · 8B-A1B · GGUF / NPU / NVFP4 (Research Preview) | 8B totales / ~1B activos | 131.072 | GGUF, NPU, NVFP4 | MIT | Variantes experimentales |

No hay modelos de terceros directamente comparables en la informacion proporcionada; la comparacion se limita a las variantes de la propia familia Moon-Beam.

## Limitaciones y advertencias

- Es una research preview: el autor recomienda usar la build final `Moon-Beam-2-8B-A1B-MLX-8bit` para uso cotidiano.
- Esta build no ha sido evaluada por el autor: no existen cifras de velocidad en Apple silicon ni medidas de fidelidad respecto a los pesos completos.
- No supera a Moon-Beam 1 en rendimiento segun la model card, lo que motivo reentrenar todos los pesos en etapas posteriores.
- Ventana de contexto limitada a 131.072 tokens, frente a 3,1M en la release final; insuficiente para casos que necesiten contexto muy largo.
- Solo ingles: no se declara soporte multilingue, incluido el espanol.
- El decoding greedy provoca bucles de repeticion en respuestas largas; es necesario fijar los parametros de muestreo recomendados.
- La longitud maxima de generacion en `mlx_lm.generate` es 100 tokens por defecto y 512 en `server`, a menos que se sobrescriba con `--max-tokens`.
- Solo compatible con Apple silicon (MLX/Metal); no operable en GPU NVIDIA estandar sin otras variantes.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de sesgos.
- Licencia MIT: permisiva para uso comercial, pero al ser una preview experimental no se recomienda su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- Release final MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit
- Modelo base / adaptador de investigacion: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Moon-Beam 2 GGUF (release final): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Moon-Beam 2 GGUF Research: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Moon-Beam 2 NPU Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Moon-Beam 2 NVFP4 Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Moon-Beam 2 MLX 4-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- Moon-Beam 2 GGUF Preview Checkpoint 1: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 2 pesos completos: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Moon-Beam 1 (GGUF): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
