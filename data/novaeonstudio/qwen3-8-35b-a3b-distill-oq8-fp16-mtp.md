# NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp

## Resumen

Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp es una compilación cuantizada del modelo empero-ai/Qwen3.8-35B-A3B-Distill, publicada por NovaeonStudio y orientada específicamente al ecosistema MLX de Apple Silicon. Se trata de un transformer disperso de tipo MoE con 35.951.822.704 parámetros totales y aproximadamente 3B activos por token, destilado a partir de profesores Qwen3.8 y cuantizado a 8 bits casi uniforme con router en fp16 y cabeza de predicción multi-token (MTP) funcional. El resultado es un modelo de razonamiento y uso de herramientas que cabe en unos 39,5 GB en disco y unos 41,5 GB residentes, lo que permite ejecutarlo en un Mac de 64 GB o más.

El problema que resuelve es concreto: ofrecer un trabajador agéntico local, siempre encendido, con latencia utilizable en hardware de consumo de Apple. El autor reporta 120 tok/s en decodificación con contexto corto, 105 tok/s a 41k y 70 tok/s a 124k, con 2.883 tok/s de prefill a 41k. Mantiene además visión (torre de imagen preservada) y una ventana nativa de 262.144 tokens con recuperación verificada en pruebas de aguja a 130k.

Es relevante ahora porque combina tres piezas poco habituales en un mismo artefacto: decodificación especulativa nativa vía MTP, atención híbrida que limita el crecimiento de la caché KV a unas 10 de 40 capas, y un pipeline image-text-to-text. La licencia Apache 2.0 facilita su adopción comercial, aunque la model card solo declara inglés como idioma soportado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (qwen3_5_moe) con atención híbrida y cabeza MTP |
| Parámetros totales | 35.951.822.704 |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | 8 bits casi uniforme con router en fp16 (build oQ8-fp16-mtp) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos dispersa de 35B parámetros totales con unos 3B activos por token, construida sobre la arquitectura etiquetada como qwen3_5_moe. La atención es híbrida: solo unas 10 de las 40 capas mantienen una caché KV que crece con el contexto, lo que reduce de forma directa el coste de memoria y el tiempo de prefill en ventanas largas. Incluye además una cabeza de predicción multi-token (MTP) que actúa como decodificador especulativo nativo; según el autor, su activación eleva la decodificación en contexto corto alrededor de un 40 % frente a MTP desactivado.

El entrenamiento subyacente corresponde al modelo base empero-ai/Qwen3.8-35B-A3B-Distill, destilado de profesores Qwen3.8. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La aportación de esta compilación es la cuantización a 8 bits con router en fp16, la preservación de la torre de visión y la integración funcional de la cabeza MTP en el motor oMLX (basado en MLX, con soporte de VLM). El autor indica que también carga en mlx-vlm.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y desactivable; las pruebas de IFEval se midieron con thinking off.
- Uso de herramientas y function calling: 6/6 en sondas de tool use y 0 llamadas de herramienta inválidas en las pruebas del autor.
- Razonamiento agéntico multi-paso: 9/9 en la suite A y 13/13 en la suite B, con thinking on y off, incluyendo recuperación de errores de herramienta y restricciones como no borrar ficheros.
- Llamadas paralelas a herramientas, con soporte mantenido en los bucles agénticos evaluados.
- Visión: pipeline image-text-to-text con torre de imagen preservada, por lo que acepta entradas de imagen junto a texto.
- Contexto largo: 262.144 tokens nativos, con recall verificado en prueba de aguja a 130k y una prueba anterior a 320k.
- Decodificación especulativa mediante cabeza MTP nativa.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Agente local siempre encendido en un Mac: el modelo está pensado para ejecutarse 24/7 en un Apple M5 Max de 128 GB; su consumo residente de ~41,5 GB y su decodificación de 96-134 tok/s lo hacen viable como trabajador persistente sin depender de la nube.
- Automatización de tareas de ingeniería en sandbox: las suites agénticas del autor cubren corrección de bugs, escritura de código contra una especificación y análisis de CSV y logs, con recuperación ante errores de herramienta; encaja en pipelines internos que ejecutan código y validan resultados.
- Asistentes con tool calling en producción: las 6/6 sondas de tool use y las cero llamadas inválidas permiten integrarlo en orquestadores de funciones donde un fallo de formato rompe el flujo.
- Análisis de documentos largos: con 262.144 tokens de contexto y recall verificado a 130k, es adecuado para resumir o extraer datos de expedientes, informes y bases de código extensas en una sola pasada.
- Procesamiento de capturas y documentos escaneados: al conservar la torre de visión, puede recibir imágenes junto al texto para tareas de extracción de información o descripción de contenido visual.
- Atención al cliente y asistentes conversacionales multi-turno: el contexto largo permite mantener historiales extensos y el formato conversacional del pipeline facilita integrarlo en interfaces de chat.
- Servicio con concurrencia moderada: el autor reporta ~216 tok/s agregados con 4 peticiones paralelas, suficiente para un pequeño equipo o para tareas batch en local.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo, medidos en esta compilación con thinking desactivado:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | inst-strict | 86,33 |
| IFEval | prompt-strict | 80,22 |
| IFEval | media (según la model card) | 84,86 |

Pruebas internas del autor (no verificadas de forma independiente):

| Prueba | Resultado |
|---|---|
| Agent gate, casos individuales | 39-40 / 43 |
| Agent gate, mitigaciones | 15-16 / 17 |
| Suite agéntica A | 9/9 (thinking on y off) |
| Suite agéntica B | 13/13 (thinking on y off) |
| Sondas de tool use | 6/6, 0 llamadas inválidas |

Rendimiento medido en Apple M5 Max (128 GB), oMLX 0.7.3, MTP activo:

| Contexto | ~300 | ~41k | ~124k |
|---|---|---|---|
| Decodificación (tok/s) | 120 | 105 | 70 |
| Prefill (tok/s) | no disponible | 2.883 | 1.746 |
| Time to first token | 0,24 s | 14,3 s | 70,9 s |

## Requisitos de hardware

- VRAM o memoria unificada estimada: ~41,5 GB residentes y ~39,5 GB en disco para esta compilación de 8 bits.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor lo ejecuta en un M5 Max de 128 GB y afirma que funciona junto a otros modelos en un Mac de 64 GB o más.
- GPU NVIDIA: no hay datos de despliegue en A100, H100 ni RTX 4090 en la información disponible, ya que los pesos están en formato MLX.
- Opciones de despliegue: motor oMLX (MLX, motor VLM) y mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 120 tok/s en contexto corto, 105 tok/s a 41k, 70 tok/s a 124k; prefill de 2.883 tok/s a 41k; ~216 tok/s agregados con 4 peticiones paralelas; carga en frío de aproximadamente 1-6 s con caché de disco caliente.
- Cabe en GPU de consumo: sí, en el sentido de Apple Silicon de gama alta con 64 GB o más de memoria unificada; no hay datos para GPUs de consumo NVIDIA.

## Comparativa con modelos similares

Datos tomados de la comparativa interna del autor, medida en la misma sesión y máquina:

| Modelo | Golden /43 | Mitig. /17 | Agéntico | Decode tok/s | Veredicto |
|---|---|---|---|---|---|
| Este build | 39-40 | 15-16 | 9/9 · 13/13 | 96-134 | pasa |
| Gemma-4-26B-A4B-it heretic (8-bit) | 41 | 17 | 8/9 | 82 | pasa, ~20 % más lento |
| Nemotron-3.5-Lightning | 34 | 16 | 11/13 | 107 | falla el gate |
| Qwen3.8-27B TURBO-Fable-Heretic oQ8 (dense) | no disponible | 17 | 9/9 | 33 | inventó una herramienta |
| Qwen3.8 dense 27B | 38 | 17 | no disponible | ~16 | demasiado lento para agentes |
| Qwen3.8-35B-A3B-Distill APEX Abliterated | 39 | 15 | no disponible | no disponible | sin ganancia |
| Qwen3.8-35B-A3B-Distill Heretic oQ8 | 36 | 14 | no disponible | no disponible | falla el gate |
| Qwen Flash-Next (oQ3e) | 25 | no disponible | no disponible | no disponible | 2 llamadas inválidas |

En parámetros y contexto, este build compite con modelos de 26-35B en hardware local; su ventaja declarada es la combinación de velocidad de decodificación, contexto de 262.144 tokens y licencia Apache 2.0. No hay comparativas independientes disponibles.

## Limitaciones y advertencias

- Todos los benchmarks y métricas de velocidad proceden del autor del modelo y están marcados como no verificados; no se han publicado evaluaciones independientes.
- La model card declara únicamente inglés como idioma soportado, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- El modelo es una destilación y una cuantización de 8 bits: puede degradarse frente al modelo base en tareas de precisión numérica o de razonamiento muy fino.
- Riesgo de alucinación inherente a los modelos generativos; en contextos agénticos, una llamada de herramienta incorrecta puede tener efectos reales, por lo que conviene imponer sandbox y validación de argumentos.
- La comparativa del autor muestra que otros modelos superan a este en la suite de casos individuales (Gemma-4-26B con 41 frente a 39-40) y en mitigaciones, de modo que la elección depende del equilibrio velocidad/calidad.
- El despliegue está atado al ecosistema MLX y Apple Silicon; no hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución al modelo base y respetarse las condiciones de los artefactos derivados.
- El contexto nativo es de 262.144 tokens, pero las pruebas de recall más allá de 130k son escasas y una prueba previa a 320k excede la ventana declarada, por lo que no debe asumirse un rendimiento uniforme en todo el rango.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- Motor oMLX: https://github.com/jundot/omlx
