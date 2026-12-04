# zxcAsD01/NeuroLM

## Resumen

NeuroLM (también referenciado como MiniMind) es un modelo de lenguaje en chino desarrollado por el usuario zxcAsD01, que explora una arquitectura alternativa a los transformers convencionales: un modelo recurrente con "tres estados corticales" y una memoria inspirada en el hipocampo (fast weights). El modelo principal, `chat-hq`, tiene 77.721.665 parámetros, un tokenizador ByteLevel BPE de 16K y una dimensión de bus compartida de 1024, compuesta por 12 unidades corticales de 512 dimensiones y 4 unidades funcionales de hipocampo de 512 dimensiones.

La propuesta técnica central es la ausencia de self-attention y de caché KV histórica: la inferencia incremental conserva los tres estados corticales, la matriz de memoria CA3 y los buffers de convolución causal. El autor es explícito en que los nombres biológicos son solo una inspiración de diseño y no implican una simulación real del cerebro ni cognición autónoma verificada.

El repositorio publica 14 snapshots de fases formales (incluyendo `chat-hq`, `language-base`, `memory-v1-latest`, `memory-v2-best`, `memory-v2-latest` y el experimental `memory-v3.1-best`). Es un proyecto de investigación con métricas de perplejidad y pruebas de retención de memoria, no un asistente listo para producción. La licencia de los pesos de esta línea es MIT, aunque el motor del repositorio principal y el antiguo Cortex-LM tienen un ámbito de licencia distinto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente con tres estados corticales y memoria tipo hipocampo (fast weights); sin self-attention ni caché KV histórica |
| Parametros totales | 77.721.665 (variante `chat-hq`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; estado interno persistente de 616 KiB por muestra; pruebas de retención hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos en Safetensors; `memory-v3.1-best` con tensores mixtos BF16/FP32 y parámetros de hipocampo FP32) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT (pesos de esta línea y código original correspondiente; el motor del repo principal no queda cubierto por esta etiqueta) |
| Formato de pesos | Safetensors (todos los parámetros); no requiere código remoto personalizado |
| Tokenizador | ByteLevel BPE de 16K |
| Dimension del bus | 1024 (12 unidades corticales de 512 + 4 unidades de hipocampo de 512) |
| Tamano del repo | 1,9 GB (14 snapshots); `memory-v3.1-best` ~168,5 MiB por archivo |
| Libreria | PyTorch (carga mediante loader propio del proyecto, no `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

La arquitectura es un modelo recurrente de lenguaje con un bus compartido de 1024 dimensiones que integra 12 unidades corticales de 512 dimensiones y 4 unidades funcionales de hipocampo de 512 dimensiones. No utiliza self-attention ni mantiene una caché KV del historial; en su lugar, la inferencia incremental preserva los tres estados corticales, la matriz de memoria CA3 y los buffers de convolución causal. La variante `memory-v3.1-best` congela las partes corticales, de embedding y de normalización de salida, y entrena únicamente 10.543.168 parámetros de hipocampo partiendo de `chat-hq`.

El entrenamiento combina preentrenamiento y SFT sobre texto relacionado con MiniMind, alineamiento local de chat y respuestas, y tareas de memoria sintéticas. Los datos originales de chat y las cachés no se publican, por lo que no es posible reproducir exactamente las métricas sobre datos privados. El autor documenta defectos históricos: la v1 tuvo un fallo de muestreo en el replay de PT/SFT; las v1/v2 originales tenían un escalado duplicado del learning rate cortical, corregido en los scripts de GitHub pero sin reentrenar los pesos. Los pesos antiguos reiniciaban el estado entre muestras independientes de 1024 tokens; la v3.1 añade continuidad de estado y gradiente entre bloques de una misma muestra larga, aunque sigue reiniciando entre historias independientes. Las coordenadas 3D son metadatos y no alteran la topología del forward; no hay mecanismo de reconexión arbitraria del grafo.

## Capacidades

- Generación de texto en chino con un modelo de ~78M de parámetros.
- Razonamiento y respuesta conversacional en modo chat (variante `chat-hq`).
- Memoria de trabajo persistente entre turnos: el estado interno se conserva hasta ejecutar `/reset`.
- Retención parcial de información en contextos largos mediante la memoria de hipocampo (hasta 32.768 tokens en pruebas, con degradación marcada).
- Diagnóstico de memoria mediante pruebas de checksum y de coincidencia de subcadenas de ítems.
- Inferencia incremental sin recálculo del historial (solo se consume la nueva entrada de cada turno).
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de visión, audio ni modo thinking documentadas.
- No soporta otros idiomas distintos del chino según la model card.

## Casos de uso

- Investigación en arquitecturas alternativas a transformers: sirve como banco de pruebas reproducible para estudiar modelos recurrentes con memoria de tipo fast weights, comparando perplejidad y retención frente a baselines transformer del mismo tamaño.
- Estudio de memoria a largo plazo: las pruebas de checksum a 256, 1.024, 4.096, 8.192, 16.384 y 32.768 tokens permiten analizar la degradación de la retención y el efecto de vaciar el hipocampo antes de la consulta.
- Experimentos de alineamiento con parámetros congelados: `memory-v3.1-best` entrena solo 10,5M de parámetros de hipocampo sobre un modelo base fijo, útil para estudiar adaptación eficiente de memoria sin reentrenar el núcleo.
- Docencia y divulgación: la separación explícita entre unidades corticales y de hipocampo, junto con la documentación en chino, facilita explicar mecanismos de memoria en modelos de lenguaje.
- Evaluación de robustez de estado interno: el estado persistente de 616 KiB por muestra permite medir cómo afecta la continuidad entre turnos a la coherencia y a la fidelidad de la respuesta.
- Prototipado de chat en chino a pequeña escala: con ~78M de parámetros y pesos Safetensors de ~168,5 MiB por variante, es viable ejecutar demostraciones en una sola GPU o incluso en CPU (con menor velocidad).

## Benchmarks y rendimiento

Resultados de perplejidad publicados por el autor (PPL menor es mejor; cada columna usa un protocolo distinto y no es comparable entre columnas):

| Peso | PT256 | QQ512 | PT2048 completo | PPL de respuesta HQ (512 muestras) |
|---|---:|---:|---:|---:|
| chat-hq | 37,90 | 95,56 | 21,44 | 115,85 |
| memory-v1-latest | 44,62 | 13,93 | 27,27 | 174,88 |
| memory-v2-best | 31,53 | 14,06 | 25,17 | 171,28 |
| memory-v2-latest | 30,70 | 14,25 | 25,28 | 172,46 |

Resultados de `memory-v3.1-best` (protocolo fijo distinto, no comparable con la tabla anterior): PT512 PPL de 35,18 frente a 41,28 del `chat-hq` original; PPL de respuesta HQ de 111,39 frente a 112,84 del original (128 muestras).

Prueba de checksum independiente de `memory-v3.1-best` (96 ejemplos por longitud, 48 pares):

| Longitud de prefijo | Coincidencia de subcadena de ítem | Tras vaciar hipocampo | Checksum completo correcto |
|---|---:|---:|---:|
| 256 | 63/96 | 5/96 | 1/96 |
| 1.024 | 62/96 | 7/96 | 1/96 |
| 4.096 | 56/96 | 10/96 | 0/96 |
| 8.192 | 34/96 | 3/96 | 0/96 |
| 16.384 | 9/96 | 4/96 | 0/96 |
| 32.768 | 5/96 | 9/96 | 0/96 |

Diagnóstico previo de 16 muestras token a token: aciertos de checksum completo de 0/16, 1/16 y 0/16 para 256, 1.024 y 4.096 tokens respectivamente; aciertos del cuerpo de 8/16, 9/16 y 9/16, que caen a 1/16 al vaciar el hipocampo antes de la pregunta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño (~78M de parámetros); los archivos de pesos rondan los 168,5 MiB en `memory-v3.1-best`, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU CUDA moderna es suficiente; el autor recomienda Linux/CUDA. En CPU funciona con `--device cpu`, a menor velocidad.
- Cabe en GPU consumer: sí, en todas las gamas actuales (RTX 3060, RTX 4090, etc.), dado el reducido número de parámetros y el estado persistente de 616 KiB por muestra.
- Opciones de despliegue: exclusivamente el loader propio del proyecto (`python -m neurolm.chat`), instalado con `pip install -e './llm/neurolm[cuda]'`. No es compatible con `AutoModelForCausalLM.from_pretrained`, por lo que no se integra directamente con vLLM, TGI, llama.cpp ni Ollama.
- Precisión: CUDA con autocast BF16; CPU con ruta de referencia FP32.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroLM (`chat-hq`) | 77,7M | Estado persistente; pruebas hasta 32.768 tokens | Recurrente con memoria tipo hipocampo | MIT (pesos de esta línea) | Hugging Face + GitHub |
| Alternativas transformer de ~100M | No disponible | No disponible | Transformer estándar | Variable | No disponible |
| Alternativas recurrentes/SSM de escala similar | No disponible | No disponible | Recurrente/SSM | Variable | No disponible |

No se dispone de datos de benchmarks comparables con otros modelos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El propio autor indica que el modelo no debe considerarse un asistente fiable y que no ha superado una auditoría completa de fuga de privacidad; puede memorizar o generar contenido de entrenamiento.
- Riesgo de alucinación y de respuestas incorrectas: los checksum completos aciertan como máximo 1/96 en las pruebas, y no hay ningún par de respuestas completas correctas simultáneamente en ninguna longitud.
- La memoria exacta a 16K y 32K no está resuelta; la retención decae con la longitud (de 63/96 a 5/96 en coincidencia de subcadena entre 256 y 32.768 tokens).
- El estado persistente de 616 KiB por muestra no equivale a capacidad de memoria ilimitada; solo se consume la nueva pregunta y no se reproduce el historial.
- No hay bucle de retroalimentación cerrado entre corteza e hipocampo ni reconexión topológica arbitraria; las coordenadas 3D son solo metadatos.
- Idioma limitado al chino; no se documenta soporte multilingüe.
- Defectos históricos documentados: fallo de muestreo en el replay de PT/SFT de la v1 y escalado duplicado del learning rate cortical en v1/v2 (corregido en scripts, sin reentrenar los pesos).
- Los pesos antiguos reinician el estado entre muestras independientes de 1024 tokens; solo v3.1 soporta continuidad entre bloques de una misma muestra larga.
- La licencia MIT cubre los pesos de esta línea y el código original correspondiente, pero no el motor del repositorio principal ni el antiguo Cortex-LM; el MIT no reautoriza los datos de entrenamiento de terceros.
- No se publican datos de entrenamiento originales ni cachés, por lo que no es posible reproducir las métricas sobre datos privados ni recuperar exactamente la trayectoria de entrenamiento (no se incluyen optimizador ni RNG).
- No es un modelo cargable con `AutoModelForCausalLM`; requiere el loader propio y una versión de código compatible (la v3.1 necesita código actualizado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zxcAsD01/NeuroLM
- Código y documentación en chino: https://github.com/zxcAsD01-d/Neurosim-GPU/tree/main/llm/neurolm
- Documentación de Memory v3: https://github.com/zxcAsD01-d/Neurosim-GPU/blob/main/llm/neurolm/docs/MEMORY_V3.md
- Commit de compatibilidad de precisión: https://github.com/zxcAsD01-d/Neurosim-GPU/commit/4bb147eb4bad73e7d1b1c21db1d5912ca2b4570a
- Datos de investigación completos: `reports/memory_v3_research_20261130.json` (en el repositorio)
- Validación de la release v3.1: `reports/memory_v31_release_validation.json` (en el repositorio)
- Manifiesto de pesos y hashes: `weights.json` (en el repositorio de Hugging Face)
