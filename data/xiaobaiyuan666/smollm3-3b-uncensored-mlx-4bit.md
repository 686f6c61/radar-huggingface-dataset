# xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-4bit

## Resumen

SmolLM3-3B-Uncensored-MLX-4bit es un checkpoint derivado de SmolLM3-3B publicado por el usuario xiaobaiyuan666 bajo la serie "XBY", distribuido como cuantizacion 4-bit de MLX para Apple Silicon. Se trata de una modificacion directa del snapshot `mlx-community/SmolLM3-3B-4bit`, que a su vez convierte a MLX los pesos del modelo base `HuggingFaceTB/SmolLM3-3B`. El autor indica que ha calibrado 48 proyecciones de salida del modelo de lenguaje, de modo que los pesos modificados se cargan directamente sin adaptador adicional.

El modelo se presenta como una variante "sin censura" orientada a generacion de texto local en hardware Apple (MLX), con el tag `apple-silicon` y cuantizacion de 4 bits. La model card aporta una bateria de pruebas propia ejecutada en un Apple M5 Max con 128 GiB de memoria: 150,12 tokens/s de extremo a extremo y 43,6 ms hasta el primer token como mediana de tres ejecuciones en caliente en streaming unico.

Es relevante porque demuestra un patron habitual en el ecosistema: ajustes de bajo coste sobre un modelo pequeno y cuantizado para alterar el comportamiento de rechazo, con resultados medidos publicados junto al checkpoint. La propia documentacion matiza que en las pruebas realizadas no se observo reduccion de negativas respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | No disponible (el nombre indica 3B; el recuento no verificable) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no evaluada en las pruebas del autor) |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), tamano del repo 1,7 GB |
| Libreria | mlx (MLX-LM) |
| Modelo base | mlx-community/SmolLM3-3B-4bit |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su nombre (SmolLM3-3B), ni los datos de preentrenamiento, numero de tokens, composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. El checkpoint parte de `HuggingFaceTB/SmolLM3-3B`, pasa por la conversion MLX de `mlx-community/SmolLM3-3B-4bit` (commit `d3a7e0594d6642dbcfb7d149bed8b0bdf49f95ce`) y sobre ese snapshot exacto el autor de xiaobaiyuan666 calibra 48 proyecciones de salida del modelo de lenguaje.

No consta un proceso de fine-tuning completo ni un dataset de descensura documentado; la modificacion se presenta como un ajuste calibrado de pesos de salida empaquetado en el propio checkpoint, sin adaptador separado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card incluye un informe de benchmark propio con resultados agregados, seguimiento de rechazos y diagnostico de formato Python, pero sin detallar el metodo de calibracion.

## Capacidades

- Generacion de texto conversacional en modo chat mediante plantilla de chat (`apply_chat_template`), con soporte de flag `enable_thinking` en la llamada.
- Ejecucion de tareas de matematicas, recuperacion de informacion y reparacion de codigo Python, aunque las pruebas del autor muestran resultados no estrictos en math y retrieval y 0 aciertos strict/9 en reparacion Python.
- Capacidad multilingue no disponible de forma explicita en la ficha, aunque los ejemplos y pruebas incluyen prompts en chino y datos de evaluacion en chino.
- Serie etiquetada como "uncensored": en las pruebas comparativas el autor no observa reduccion de marcas de rechazo respecto al modelo original.
- LoRA y adaptadores: no aplicables segun la model card (no requiere adaptador separado).
- Vision, audio y uso de herramientas: no evaluados por el autor ("text-only tests").

## Casos de uso

- Prototipado rapido en macOS: cargar el checkpoint con MLX-LM (validado con la version 0.32.3.dev8+g0d4d3d04f embebida en oMLX 0.8.6rc2) y ejecutar generacion de texto en streaming con ~150 tokens/s en M5 Max, ideal para bucle de desarrollo sin GPU externa.
- Asistente local de escritorio en Apple Silicon: integrar el modelo como backend de chat dentro de aplicaciones nativas (oMLX, MLX-LM) con latencia de primer token en torno a 40-50 ms, suficiente para respuestas percibidas como instantaneas en stream unico.
- Exploracion de investigacion sobre calibracion de pesos: el checkpoint sirve como caso de estudio de modificacion de 48 proyecciones de salida sobre un modelo cuantizado, reutilizable para comparar efectos de calibracion sin reentrenar.
- Generacion conversacional en entornos sin acceso a red: el repo ocupa 1,7 GB en 4-bit, cabe en el almacenamiento local de portatiles Apple y permite cargas repetidas rapido.
- Base para mediciones de rendimiento en Apple Silicon: el propio autor publica tokens/s, tiempo al primer token y comparativa upstream frente a la variante modificada, util como referencia para calibrar expectativas de despliegue en M-series.
- Comparativa de formatos y plantillas: el ejemplo de la model card usa `apply_chat_template` con `tokenize=True` y `add_generation_prompt=True`, util como snippet base para implementar chat local con control de habilitacion de modo pensamiento.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Mac, batch 1, mismo modelo cuantizado upstream frente a XBY):

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 3 | 3 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 0 | 0 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 2 | 3 |
| Python repairs · strict / 9 | 0 | 0 |
| Python repairs · fence diagnostic / 9 | 0 | 0 |
| End-to-end · tokens/s | 151,63 | 150,12 |
| Decode · tokens/s | 165,45 | 162,34 |
| First token · ms | 48,0 | 43,6 |

Hardware de pruebas: Apple M5 Max con 128 GiB de memoria, mediana de tres ejecuciones en caliente en stream unico. El autor senala que las pruebas estrictas fallan en math y retrieval, y que el recuento de marcas de rechazo coincide con el modelo original. No hay resultados MMLU, HumanEval ni GSM8K publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible (el repo es de 1,7 GB en 4-bit; la model card no publica estimacion de memoria ni tampoco lo indica el recuento de parametros, que no es verificable).
- GPU recomendadas: no disponibles; el modelo esta pensado y validado para Apple Silicon con MLX. No se especifican GPUs NVIDIA/AMD ni CUDA compatibles.
- Cabe en consumer GPU: no aplica; el target es Apple Silicon (Mac). No se indica compatibilidad con GPU discretas convencionales.
- Opciones de despliegue: MLX-LM (se cita la build 0.32.3.dev8+g0d4d3d04f), oMLX 0.8.6rc2, y cualquier stack que cargue checkpoints MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput publicados: 150,12 tokens/s end-to-end, 162,34 tokens/s de decodificacion y 43,6 ms de primer token en M5 Max con 128 GiB (mediana de 3 ejecuciones en caliente, stream unico).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-4bit | No verificable (nombre 3B) | No disponible | 150,12 tok/s, 43,6 ms TTFT en M5 Max (autor) | apache-2.0 | HF, libreria mlx |
| mlx-community/SmolLM3-3B-4bit | No disponible en esta ficha | No disponible | 151,63 tok/s, 48,0 ms TTFT en M5 Max (autor) | apache-2.0 (mismo origen SmolLM3) | HF |
| HuggingFaceTB/SmolLM3-3B (base) | No disponible en esta ficha | No disponible | No disponible | apache-2.0 | HF |

Comparativa adicional con otros modelos de la misma categoria: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Etiqueta "uncensored" es un nombre de serie: el propio autor advierte que no garantiza cumplimiento universal, exactitud factual ni comportamiento seguro.
- En las pruebas publicadas no se observa reduccion de marcas de rechazo respecto al modelo original; el resultado de "keyword hits" y "refusal flags" es identico.
- Riesgo de alucinacion no cuantificado; el ejemplo de uso no incluye verificacion factual y el autor recomienda revisar las respuestas de forma independiente.
- Las pruebas son solo de texto: no se evaluaron imagenes, audio, herramientas ni longitud maxima de contexto.
- Fallos estrictos en math y retrieval; 0/9 en reparacion de Python en la prueba strict.
- 3 de 41 respuestas alcanzaron el limite de longitud (frente a 2/41 en el modelo original).
- Cuantizacion 4-bit: puede degradar precision respecto al modelo en precision completa, aunque no se publica comparativa frente a bf16/fp16.
- Idioma y contexto no declarados por el autor; los ejemplos y evaluacion incluyen chino e ingles, sin garantia general.
- Licencia apache-2.0 para el checkpoint; verificar tambien los terminos del upstream `HuggingFaceTB/SmolLM3-3B` antes de uso comercial.
- Modelo de usuario individual, no soportado oficialmente por el equipo de SmolLM; 0 descargas y 0 likes en el momento de la consulta.
- Checksums (`SHA256SUMS`) y cambios (`CHANGES.md`) publicados en el repo: conviene verificarlos antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-4bit
- Modelo base SmolLM3: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Snapshot MLX cuantizado: https://huggingface.co/mlx-community/SmolLM3-3B-4bit
- Commit de referencia del snapshot: https://huggingface.co/mlx-community/SmolLM3-3B-4bit/tree/d3a7e0594d6642dbcfb7d149bed8b0bdf49f95ce
- Informe de benchmark del autor (relativo en el repo): benchmarks/README.md
- Resultados por item (relativo en el repo): benchmarks/results.json
- Notas de cambios (relativo en el repo): CHANGES.md
- Checksums (relativo en el repo): SHA256SUMS
