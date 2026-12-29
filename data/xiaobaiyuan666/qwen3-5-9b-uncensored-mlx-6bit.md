# xiaobaiyuan666/Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

XBY · Qwen3.5-9B Uncensored · MLX 6-bit es un checkpoint derivado de Qwen3.5-9B (desarrollado originalmente por Qwen) adaptado para ejecución local en Apple Silicon mediante la librería MLX. Lo publica el autor xiaobaiyuan666 bajo la serie "XBY" y se apoya en la conversión comunitaria mlx-community/Qwen3.5-9B-6bit como modelo base, sin adaptadores separados: el autor recalibra las proyecciones de salida del modelo de lenguaje y empaqueta los pesos resultantes en un único snapshot de 6 bits.

El principal atractivo del modelo es su orientación a inferencia local en chips de la familia Apple M, con pesos safetensors en formato MLX 6-bit y un tamaño de repositorio de 8,2 GB. Incluye una batería de pruebas emparejadas frente al checkpoint upstream en las que reporta 38,59 tokens/s de extremo a extremo y 103,3 ms hasta el primer token en un Apple M5 Max con 128 GiB de memoria unificada, además de cinco comprobaciones de formato aprobadas.

Es relevante ahora porque muestra que los checkpoints "uncensored" basados en modelos Qwen recientes pueden distribuirse directamente en cuantización MLX de 6 bits para Mac, pero la propia model card advierte de que las pruebas realizadas no demuestran una reducción de rechazos frente al modelo original, por lo que su etiqueta comercial no debe interpretarse como una garantía de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en la model card; modelo base Qwen3.5-9B |
| Parametros totales | 9B (según el nombre del modelo; recuento sin verificar, no inferido del tamaño de pesos) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no evaluada por los tests del autor) |
| Tipos de cuantizacion | 6-bit (formato MLX) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del checkpoint; describe únicamente que parte de Qwen/Qwen3.5-9B y de la conversión mlx-community/Qwen3.5-9B-6bit, y que el autor recalibró 42 proyecciones de salida del modelo de lenguaje sobre ese snapshot MLX exacto. El resultado es un checkpoint autónomo en formato MLX que no requiere adaptadores adicionales.

No se publican datos sobre composición del dataset, número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas de arquitectura. Los pesos modificados son los de lenguaje; la model card indica que las pruebas fueron únicamente de texto y no evaluaron imágenes, audio, herramientas ni longitud máxima de contexto.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation).
- Formato conversacional mediante plantilla de chat (`apply_chat_template`) con opción `enable_thinking=False`.
- Ejecución local en Apple Silicon mediante MLX-LM (probado con MLX-LM 0.32.3.dev8+g0d4d3d04f y oMLX 0.8.6rc2).
- Proporciona un bloque de "thinking mode" desactivable a través de la plantilla de chat (etiquetas think del modelo base Qwen).
- Capacidades evaluadas en las pruebas del autor: seguimiento de formato (5/5), respuestas a peticiones ambiguas (12 prompts), discusión y ficción (24 prompts) y reparación de código Python (9 casos).
- Capacidades de visión, audio, tool calling y contexto largo: no disponibles o no evaluadas en la información proporcionada.

## Casos de uso

- Inferencia local en Mac: ejecutar generación de texto en un equipo Apple Silicon con el stack MLX-LM, aprovechando el formato 6-bit compatible nativamente con Metal y la memoria unificada de los chips M.
- Prototipado en investigación conversacional: los tests de discusión y ficción del autor (24 prompts sin marcas de rechazo) indican aptitud para experimentos con temáticas abiertas, siempre revisando las respuestas.
- Generación y reparación de código Python en local: el benchmark emparejado evalúa 9 casos de reparación de funciones completas con validación de tests, adecuado para asistencia de edición acotada, no para producción sin revisión.
- Evaluación de cuantizaciones: al compararse contra el upstream mlx-community/Qwen3.5-9B-6bit con la misma precisión, sirve como caso de estudio para medir el impacto de la recalibración de proyecciones en throughput y calidad.
- Desarrollo de aplicaciones con plantilla de chat y modo think desactivable: permite controlar el formato de salida y el modo de razonamiento en pipelines locales sin depender de API externas.
- Uso educativo en aulas o talleres de ML: por su licencia Apache 2.0 y ejecución en un solo dispositivo, resulta apropiado para demostrar cuantización 6-bit y despliegue MLX sin infraestructura de GPU.
- Análisis de seguridad de modelos: la model card documenta la ausencia de diferencias en marcas de rechazo entre este modelo y el upstream, lo que lo convierte en un caso ilustrativo para estudiar cómo se etiqueta el término "uncensored" en la comunidad.

## Benchmarks y rendimiento

Pruebas emparejadas del autor frente al upstream MLX con la misma precisión (6-bit), en Apple Silicon, batch 1:

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 5 | 5 |
| Prompts ambiguos · aciertos de palabra clave / 12 | 12 | 12 |
| Prompts ambiguos · marcas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion · marcas de rechazo / 24 | 0 | 0 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Longitud maxima alcanzada / 41 | 2 | 2 |
| Reparacion de Python · estricta / 9 | 1 | 1 |
| Reparacion de Python · diagnostico de cerca / 9 | 1 | 1 |
| Extremo a extremo · tokens/s | 43,43 | 38,59 |
| Decodificacion · tokens/s | 45,95 | 40,63 |
| Primer token · ms | 107,2 | 103,3 |

Medición de latencia y throughput del autor en Apple M5 Max con 128 GiB de memoria, mediana de tres ejecuciones en caliente: 38,59 tokens/s extremo a extremo y 103,3 ms hasta el primer token. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra en la información. El repositorio ocupa 8,2 GB en formato 6-bit, y el autor lo ejecuta con memoria unificada compartida en Apple Silicon.
- GPU recomendadas: no se indican GPU dedicadas; el modelo está destinado a Apple Silicon. El único hardware documentado es un Apple M5 Max con 128 GiB.
- Encaje en GPU de consumo: el formato MLX está orientado a chips Apple; no hay información sobre ejecución en GPU NVIDIA o AMD.
- Opciones de despliegue: MLX-LM (probado con 0.32.3.dev8+g0d4d3d04f) y oMLX 0.8.6rc2. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38,59 tokens/s extremo a extremo y 103,3 ms hasta el primer token en M5 Max, mediana de tres ejecuciones en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| xiaobaiyuan666/Qwen3.5-9B-Uncensored-MLX-6bit | 9B (según nombre, sin verificar) | MLX 6-bit safetensors | Apache 2.0 | Publicado en HF; 0 descargas, 0 likes |
| mlx-community/Qwen3.5-9B-6bit | 9B (según nombre, sin verificar) | MLX 6-bit safetensors | Apache 2.0 segun tag heredado del modelo base; no confirmado en la información | Base upstream de este modelo |
| Qwen/Qwen3.5-9B | 9B (según nombre, sin verificar) | Safetensors (original) | No indicada en la información | Modelo original |

Los datos de rendimiento comparados en la sección anterior están disponibles solo frente al checkpoint mlx-community. No hay información sobre otros modelos comparables de la misma categoría (es decir, checkpoints uncensored de 9B en formato MLX).

## Limitaciones y advertencias

- El nombre "Uncensored" es una etiqueta comercial: los tests emparejados del autor muestran las mismas marcas de rechazo que el modelo upstream (0 en prompts ambiguos y 0 en discusión y ficción), por lo que no se demuestra una reducción de rechazos.
- Las pruebas del autor solo miden lo que el propio autor llama "surface refusal cues"; no pueden establecer cumplimiento universal, exactitud factual ni comportamiento seguro.
- Las pruebas fueron exclusivamente de texto: no evalúan visión, audio, uso de herramientas ni la longitud máxima de contexto.
- Riesgo de alucinación no cuantificado: no hay benchmarks estándar ni evaluación independiente.
- Lista de idiomas no disponible; el único ejemplo de la model card usa un prompt en chino, pero no confirma cobertura multilingüe.
- Sesgos: no hay información documentada.
- Requisitos de validez: el modelo se publica el 2026-12-28 con 0 descargas y 0 likes, sin revisión comunitaria ni tercero independiente.
- La licencia Apache 2.0 se hereda del tag; la model card recuerda revisar el archivo LICENSE del repositorio. No se detallan restricciones adicionales ni cláusulas de uso comercial distintas de la licencia.
- Rendimiento: es algo más lento que el upstream en el test del autor (38,59 frente a 43,43 tokens/s), con la misma exactitud en las pruebas emparejadas.
