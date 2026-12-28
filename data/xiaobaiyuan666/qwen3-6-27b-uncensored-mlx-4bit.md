# xiaobaiyuan666/Qwen3.6-27B-Uncensored-MLX-4bit

## Resumen
XBY · Qwen3.6-27B Uncensored · MLX 4-bit es un checkpoint derivado de Qwen3.6-27B, distribuido por el usuario xiaobaiyuan666 en Hugging Face y orientado a generacion de texto local en Apple Silicon. Se construye sobre la conversion MLX de 4 bits de mlx-community (mlx-community/Qwen3.6-27B-4bit) y aplica una recalibracion propia de 90 proyecciones de salida del modelo de lenguaje, sin adaptador adicional. El autor lo presenta como una variante "uncensored" de la serie XBY, pensada para ejecutarse directamente con MLX-LM en equipos Mac.

El modelo es relevante porque muestra un flujo de trabajo reproducible de cuantizacion a 4 bits para Apple Silicon (formato MLX safetensors) y porque publica mediciones concretas de latencia y throughput en un Apple M5 Max de 128 GiB: 25,74 tokens/s de extremo a extremo, 27,44 tokens/s en decodificacion y 223,4 ms hasta el primer token, en mediana de tres ejecuciones en caliente de un solo flujo. La ficha tecnica de la arquitectura hereda las caracteristicas del modelo base Qwen3.6-27B, aunque la informacion proporcionada no detalla parametros totales, contexto ni composicion del entrenamiento.

El repositorio ocupa 16,1 GB, declara licencia Apache 2.0 y la libreria mlx. La model card advierte explicitamente de que "uncensored" es el nombre de la serie y que las pruebas publicadas no demuestran reduccion de rechazos, ni exactitud factual, ni comportamiento seguro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.6-27B; detalles no disponibles) |
| Parametros totales | no disponible (el nombre del repo indica 27B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo parte de Qwen/Qwen3.6-27B, convertido a MLX 4-bit por mlx-community y posteriormente modificado por XBY, que recalibro 90 proyecciones de salida del modelo de lenguaje sobre ese snapshot exacto de MLX. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si la arquitectura emplea atencion lineal, decodificacion especulativa u otras innovaciones.

El unico procedimiento tecnico documentado es la recalibracion de proyecciones de salida y la cuantizacion a 4 bits para ejecucion con MLX-LM. El autor indica que se requiere una version de MLX-LM compatible con esta arquitectura; su prueba local uso MLX-LM 0.32.3.dev8+g0d4d3d04f incluida en oMLX 0.8.6rc2.

## Capacidades
- Generacion de texto conversacional y de uso general en ingles y otros idiomas no especificados (idiomas no disponibles).
- Razonamiento y discusion: la model card menciona pruebas sobre prompts ambiguos, debate y ficcion.
- Generacion y reparacion de codigo en Python: se evaluaron 9 tareas de reparacion con puntuacion estricta y diagnostico de vallas de codigo.
- Cumplimiento de formato: 5 comprobaciones de formato exacto, todas superadas en las pruebas del autor.
- Modo de pensamiento: el ejemplo de codigo usa `enable_thinking=False`, lo que indica soporte de etiquetas think en el tokenizador.
- No se evaluaron capacidades de vision, audio, herramientas (tool calling) ni contexto maximo, segun la seccion Scope de la model card.
- No hay evidencia publicada de soporte de function calling, agentes o razonamiento multi-paso.

## Casos de uso
- Generacion de texto local en Mac: ejecutar el checkpoint directamente con MLX-LM en Apple Silicon sin adaptadores, aprovechando el formato 4-bit para reducir memoria y obtener 25,74 tokens/s en un M5 Max de 128 GiB.
- Asistente conversacional offline: usar el modelo para dialogos de un solo flujo en local, con 223,4 ms hasta el primer token, adecuado para prototipos y pruebas de privacidad de datos.
- Reparacion de codigo Python: integrar el modelo en un flujo que reciba funciones defectuosas y devuelva versiones corregidas; en las pruebas del autor acerto 5 de 9 tareas en puntuacion estricta.
- Generacion de ficcion y debate: emplear el modelo en tareas creativas y discusiones, ambito donde la model card reporta 0 marcas de rechazo en 24 pruebas.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint como referencia para medir el impacto de la recalibracion XBY frente al MLX upstream en tareas de formato, codigo y latencia.
- Procesamiento por lotes en estacion de trabajo Apple: aprovechar la ventana de contexto no documentada para tareas de resumen o reescritura, verificando primero el limite real de contexto en el tokenizador.
- Investigacion sobre alineacion y rechazo: analizar respuestas ante prompts ambiguos, aunque el autor advierte que las pruebas no muestran reduccion de rechazos (12 marcas en ambos modelos).

## Benchmarks y rendimiento
La model card publica una comparativa entre el MLX upstream y la variante XBY en un Mac con batch 1:

| Metrica (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 5 | 5 |
| Prompts ambiguos, aciertos de palabras clave / 12 | 12 | 12 |
| Prompts ambiguos, marcas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion, marcas de rechazo / 24 | 0 | 0 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Alcanzaron limite de longitud / 41 | 3 | 3 |
| Reparacion Python, estricto / 9 | 5 | 5 |
| Reparacion Python, diagnostico de valla / 9 | 5 | 5 |
| Extremo a extremo, tokens/s | 21,91 | 25,74 |
| Decodificacion, tokens/s | 23,36 | 27,44 |
| Primer token, ms | 261,7 | 223,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada: el repositorio ocupa 16,1 GB en disco en formato 4-bit; la memoria necesaria en ejecucion no esta documentada. El autor midio en un Apple M5 Max con 128 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon con soporte MLX; el entorno de prueba documentado es un M5 Max de 128 GiB. No se documentan GPU NVIDIA.
- Compatibilidad con GPU de consumo: no hay datos para RTX 4090 u otras GPU consumer; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: MLX-LM (probado con 0.32.3.dev8+g0d4d3d04f dentro de oMLX 0.8.6rc2). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25,74 tokens/s extremo a extremo, 27,44 tokens/s en decodificacion y 223,4 ms hasta el primer token, mediana de tres ejecuciones en caliente de un solo flujo en M5 Max de 128 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3.6-27B-Uncensored-MLX-4bit | no disponible (nombre indica 27B) | no disponible | 25,74 tokens/s en M5 Max; 5/9 en reparacion Python | Apache 2.0 | Hugging Face, MLX 4-bit |
| mlx-community/Qwen3.6-27B-4bit | no disponible (nombre indica 27B) | no disponible | 21,91 tokens/s en M5 Max; 5/9 en reparacion Python | no disponible en la informacion | Hugging Face, MLX 4-bit |
| Qwen/Qwen3.6-27B | no disponible (nombre indica 27B) | no disponible | no disponible | no disponible en la informacion | Hugging Face, modelo base |

La comparativa se limita a los tres modelos enlazados en la informacion proporcionada; no hay datos de parametros, contexto ni benchmarks estandar para contrastar con otras familias.

## Limitaciones y advertencias
- La etiqueta "uncensored" es el nombre de la serie; las pruebas publicadas no muestran reduccion de marcas de rechazo (12 en ambos modelos en prompts ambiguos).
- Las pruebas solo cubren texto; no se evaluaron imagenes, audio, herramientas ni la longitud maxima de contexto.
- No se ha verificado la exactitud factual ni el comportamiento seguro del modelo; el autor recomienda revisar las respuestas de forma independiente antes de confiar en ellas.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- No hay datos sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion mas alla de la advertencia general del autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la conversion MLX tienen condiciones propias no detalladas en la informacion.
- Requiere una version de MLX-LM compatible con la arquitectura; el ejemplo probado usa una version de desarrollo (0.32.3.dev8+g0d4d3d04f).
- El despliegue esta limitado a Apple Silicon con MLX; no hay soporte documentado para otros runtimes.

## Enlaces
- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3.6-27B-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3.6-27B-4bit
- Snapshot exacto del modelo base: https://huggingface.co/mlx-community/Qwen3.6-27B-4bit/tree/c000ac2c2057d94be3fa931000c31723aac53282
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-27B
- Informe de benchmarks: benchmarks/README.md (relativo al repositorio)
- Resultados por item: benchmarks/results.json (relativo al repositorio)
- Cambios: CHANGES.md (relativo al repositorio)
- Sumas de verificacion: SHA256SUMS (relativo al repositorio)
- Licencia: LICENSE (relativo al repositorio)
