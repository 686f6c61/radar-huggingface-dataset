# NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8-fp16-mtp es una cuantización comunitaria en 8 bits del modelo Qwen/Qwen4-35B-A3B, publicada por Novaeon.Studio y empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token, desarrollado por el equipo Qwen. Esta build concreta conserva el cabezal MTP (multi-token prediction) nativo y el codificador de visión, y emplea la cuantización oQ8 de oMLX con pesos en float16.

La relevancia de esta ficha radica en que se trata de una cuantización orientada a producción: el autor documenta un proceso de validación con pruebas de tool calling, ajustes de servicio medidos y una lista explícita de limitaciones. No es una release oficial de Qwen, sino una build de la comunidad pensada para desplegar agentes sobre hardware Apple. El modelo acepta texto e imágenes como entrada y genera texto.

El modelo base combina capas híbridas Gated DeltaNet con atención dispersa en una arquitectura de 40 capas, e incorpora una tabla de embeddings n-gram de 20 mil millones de parámetros y un cabezal MTP de 2 mil millones. El contexto nativo declarado es de 1.048.576 tokens, aunque el autor sirve 262.144 y advierte que no ha probado longitudes cercanas a ese límite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Gated DeltaNet + atención dispersa, 40 capas, con cabezal MTP y tabla de embeddings n-gram |
| Parametros totales | 56.823.261.843 (según safetensors); 35B en el modelo base más 20B de tabla n-gram y 2B de cabezal MTP |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 1.048.576 nativo (modelo base); servido a 262.144 |
| Tipos de cuantizacion | oQ8 (afín, 8 bits, group size 64 por defecto, grupos por capa de 32/128), float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 62,95 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, organizado en 40 capas que combinan Gated DeltaNet con atención dispersa. A esta estructura se añaden dos componentes que explican la diferencia entre los 35B del modelo base y los 56,8B totales reportados en safetensors: una tabla de embeddings n-gram de 20B parámetros y un cabezal de predicción multi-token (MTP) de 2B. El cabezal MTP se conserva en esta cuantización y, según el autor, permite escribir código aproximadamente un 23 % más rápido (124 frente a 101 tok/s en una ejecución limpia con MTP desactivado).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La cuantización oQ8 aplica precisión afín de 8 bits con tamaños de grupo variables por capa (32, 64 y 128) y mantiene los pesos en float16. El autor indica que la tabla n-gram puede mantenerse mapeada desde SSD (`qwen4_ple_ssd_offload`), lo que reduce el uso de memoria en 22,5 GB a cambio de un prefill entre un 9 % y un 12 % más lento.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (valores high, low, minimal, none/off).
- Tool calling y function calling: el autor reporta 247 de 255 episodios correctos en una prueba interna de 51 casos con 26 herramientas reales.
- Llamadas paralelas a herramientas: 120 de 120 ejecuciones correctas con thinking en low en el conjunto de casos límite.
- Razonamiento multi-paso y uso como modelo de agente, con soporte de llamadas anidadas y detección de bucles.
- Entrada de imágenes (image-text-to-text) con codificador de visión conservado; el autor reporta dos pruebas de imagen superadas.
- Predicción multi-token (MTP) con profundidad adaptativa, que acelera la decodificación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Contexto largo de hasta 1.048.576 tokens nativos, aunque el autor solo ha servido 262.144.

## Casos de uso

- Agentes de automatización sobre Apple Silicon: el modelo está cuantizado en MLX y validado con un conjunto de 26 herramientas reales (ficheros, shell, web, memoria, mensajes, calendario, CRM), lo que lo hace adecuado para orquestar tareas multi-paso en un Mac con chip M-series.
- Asistencia de código en local: con MTP activo el autor mide 124 tok/s en una petición de código, suficiente para autocompletado y generación en un flujo de desarrollo sin depender de la nube.
- Automatización de atención al cliente con contexto largo: los 262.144 tokens servidos permiten mantener historiales de conversación extensos y documentación de referencia en el mismo contexto.
- Procesamiento de documentos con imágenes: al conservar el codificador de visión, puede extraer información de capturas, formularios escaneados o diagramas junto con texto.
- Pipelines de tool calling en producción: los ajustes medidos (temperatura 1.0, top_p 0.95, top_k 20, thinking low para herramientas) ofrecen una configuración de partida reproducible para despliegues con requisitos de fiabilidad en la invocación de funciones.
- Servicio concurrente en un solo equipo: con MTP desactivado el autor mide 251 tok/s agregados para 8 peticiones paralelas, útil para servir a un equipo pequeño desde una única máquina.
- Investigación y evaluación de cuantizaciones: al documentar el proceso de release gate y las diferencias frente a la build oQ8e de mlx-community, sirve como referencia para comparar estrategias de cuantización en MLX.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son pruebas internas de tool calling y medidas de velocidad.

| Prueba | Este build, thinking low | Este build, thinking high | Este build, thinking off | mlx-community oQ8e, thinking low | mlx-community oQ8e, thinking off |
|---|---|---|---|---|---|
| Tool-call test (255 episodios) | 96,9 % (247/255) | 96,9 % (247/255) | 95,3 % (243/255) | 96,1 % (245/255) | 94,5 % (241/255) |
| Llamadas paralelas | 69/70 | 70/70 | 66/70 | 68/70 | 64/70 |
| Llamadas anidadas | 60/60 | 58/60 | 58/60 | 60/60 | 59/60 |
| Detección de bucles | 40/40 | 39/40 | 40/40 | 38/40 | 39/40 |
| Sin herramienta necesaria | 28/30 | 30/30 | 29/30 | 29/30 | 29/30 |

| Medida de velocidad | Valor |
|---|---|
| Código, MTP activo | 124 tok/s |
| Código, MTP desactivado | 101 tok/s |
| 8 peticiones paralelas, MTP activo | 215 tok/s totales |
| 8 peticiones paralelas, MTP desactivado | 251 tok/s totales |
| Llamadas paralelas con thinking low | 120/120 |
| Llamadas paralelas con thinking off | 98–102/120 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 37,55 GB cargados por oMLX con la tabla n-gram mapeada desde SSD; en RAM la tabla añade 22,5 GB adicionales.
- Tamaño en disco: 62,95 GB en 13 shards de safetensors.
- Hardware probado: Apple M5 Max con 128 GB de memoria unificada, oMLX 0.8.5.
- No cabe en GPUs de consumo con menos de 38 GB de memoria; requiere equipos Apple Silicon de gama alta o GPUs con al menos 48 GB para la carga completa.
- Opciones de despliegue: oMLX (probado), con requisito de `trust_remote_code` activado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 124 tok/s en generación de código con MTP activo; 215 tok/s agregados con 8 peticiones paralelas y MTP activo; 251 tok/s agregados con MTP desactivado.
- Configuración de servidor recomendada: `max_concurrent_requests` 8, `concurrent_priority` balanced, `chunked_prefill` activado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (prueba interna) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (oQ8, fp16, MTP) | 56,8B totales / 3B activos | 262.144 servidos (1.048.576 nativo) | 96,9 % (247/255) | Apache 2.0 | Hugging Face, MLX |
| mlx-community oQ8e | 35B base (cuantizado 8 bits) | no disponible | 96,1 % (245/255) con thinking low | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | no disponible | Apache 2.0 | Hugging Face |

Las diferencias entre este build y la oQ8e de mlx-community están dentro de la variación entre ejecuciones, según el propio autor. La build de mlx-community fue más rápida en la prueba de velocidad y mejor en llamadas paralelas con thinking desactivado (112/120 frente a 98–102/120).

## Limitaciones y advertencias

- No es una release oficial de Qwen; el equipo Qwen no ha revisado esta cuantización.
- Solo se ha probado con oMLX 0.8.5 y Apple M5 Max de 128 GB; el comportamiento en otras configuraciones no está validado.
- Requiere `trust_remote_code` activado, lo que implica ejecutar código del repositorio.
- El autor no ha probado longitudes de contexto cercanas a los 262.144 tokens servidos ni al millón nativo.
- El contexto nativo de 1.048.576 tokens no debe asumirse utilizable en producción sin validación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- En llamadas paralelas con thinking desactivado, este build rinde peor que la oQ8e de mlx-community (98–102/120 frente a 112/120).
- Añadir un aviso extra de "llamar herramientas en paralelo" al system prompt empeora el resultado (82/120).
- El presupuesto de pensamiento (thinking budget) no aporta mejora en tool calling y duplica el tiempo de ejecución.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantización comunitaria conviene verificar la procedencia de los pesos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Blog del autor sobre el release gate: https://novaeon.studio/blog/qwen4-release-gate/
