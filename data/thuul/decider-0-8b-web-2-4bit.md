# Thuul/Decider-0.8B-web-2-4bit

## Resumen

Decider-0.8B-web-2-4bit es una build cuantizada a 2 y 4 bits de Mapika/decider-0.8b, un modelo de decisión de 0,8B parámetros derivado de la familia Qwen3.5. Lo publica el usuario Thuul en Hugging Face y su propósito no es la generación de texto: recibe un estado (texto o JSON), una pregunta y entre 2 y 255 opciones, y devuelve una probabilidad por opción en un único forward pass. Para preguntas de tipo "score" con 2 a 10 niveles se requiere una fila corta sí/no por nivel.

La ficha es relevante porque demuestra un caso extremo de cuantización agresiva (2 y 4 bits en formato ONNX) manteniendo la precisión dentro del ruido estadístico: 84,2 % (404/480) con el loader opcional y 84,4 % (405/480) tal cual se almacena, frente al 84,0 % (403/480) de la build de 16 bits, según el conjunto de prueba privado de 480 decisiones del autor. El tamaño pasa de 2.014,0 MB a 399,4 MB (5,0 veces menor) y puede ejecutarse en navegador con Transformers.js y WebGPU, sin servidor.

El modelo está pensado para despliegue en cliente (edge): selección de opciones, clasificación tipada y decisiones estructuradas en web. Aunque su pipeline declarado es text-classification, sus tags lo etiquetan también como decision-model e image-text-to-text. Idiomas: inglés, alemán, francés e italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5`); detalles específicos de capas y atención no disponibles |
| Parametros totales | 0,8 mil millones (denominación del modelo base `decider-0.8b`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2-bit, 4-bit (formatos ONNX); build 16-bit como referencia (2.014,0 MB) |
| Idiomas soportados | Inglés, alemán, francés, italiano (`en`, `de`, `fr`, `it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,4 GB; 399,4 MB de ONNX + ~20 MB de tokenizer y configs; ~420 MB totales de descarga) |
| Libreria | transformers.js (probado con 4.3.2) |
| Pipeline | text-classification |
| Backend | WebGPU (Chrome/WebGPU; medido en Apple M4 Max con Chrome 159) |
| Dataset de entrenamiento | LocalLLaMA/typed-decisions |
| Modelo base | Mapika/decider-0.8b |
| Relación con base | quantized |

## Arquitectura y entrenamiento

La arquitectura subyacente pertenece a la familia Qwen3.5, según los tags del repositorio, con 0,8B parámetros totales. No se dispone de detalles sobre número de capas, dimensión de atención, mecanismos de atención lineales ni funciones de activación. El modelo ha sido cuantizado a 2 y 4 bits y exportado a ONNX para su ejecución en Transformers.js con WebGPU. El mecanismo de salida es particular: en lugar de decodificación autoregresiva, el modelo evalúa logits de etiquetas de opciones en la última posición del prompt para producir una distribución de probabilidad sobre las opciones (choice y yes/no en un forward pass; tipo score en una fila por nivel).

No hay información pública en la ficha sobre número de tokens de entrenamiento, composición del dataset, aplicación de RLHF/DPO u otras técnicas de alineamiento. El modelo base se entrenó o afinó sobre el dataset `LocalLLaMA/typed-decisions`, pero no se detallan volúmenes ni proporciones. El autor señala que la build se eligió entre 57 variantes propias evaluadas (16 ejecutadas en Chrome, 41 simuladas en PyTorch), lo que introduce sesgo de selección sobre el mismo test de 480 decisiones, y advierte que la puntuación obtenida es optimista. Se menciona además una build de pesos MLX para motores nativos (`Thuul/Decider-0.8B-mlx-2-4bit`).

## Capacidades

- Decisión por clasificación probabilística: devuelve una probabilidad por opción entre 2 y 255 opciones, desde un único forward pass para preguntas choice y yes/no.
- Preguntas tipo score: soporta 2 a 10 niveles evaluados con una fila de decisión sí/no por nivel.
- Entrada mixta: acepta texto o valores JSON como estado de partida de la decisión.
- Multilingüe en cuatro idiomas: inglés, alemán, francés e italiano.
- Ejecución en navegador: inferencia local con Transformers.js y WebGPU, sin servidor.
- No es un modelo de chat ni de generación de texto libre: no produce respuestas conversacionales.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Visión / audio: el tag incluye `image-text-to-text`, pero la model card no describe ninguna capacidad de visión operativa; dato no confirmado.
- Modo de pensamiento: no disponible.

## Casos de uso

- Clasificación tipada en el navegador: el modelo evalúa las opciones (categorías de un formulario, nivel de severidad de una incidencia) directamente en el cliente con WebGPU, evitando enviar datos a un servidor y con una descarga inicial de ~420 MB que se cachea en Cache Storage.
- Selección de acciones en asistentes web: dado un estado JSON y una lista de acciones disponibles, obtener probabilidad por acción para que el front-end decida la siguiente interacción, con hasta 255 opciones por evaluación.
- Enrutamiento de peticiones en aplicaciones ligeras: clasificar el tipo de consulta (facturación, soporte técnico, devolución, etc.) con una sola pasada, útil en entornos con baja latencia y limitación de ancho de banda.
- Puntuación de calidad en pipelines de contenido: preguntas tipo score de 2 a 10 niveles (por ejemplo, calidad de una reseña o prioridad de una tarea) ejecutando una fila sí/no por nivel.
- Filtrado y moderación en cliente: evaluar mensajes de usuario frente a una lista de etiquetas predefinidas en inglés, alemán, francés o italiano, sin infraestructura backend.
- Decisiones estructuradas en aplicaciones offline o de bajo consumo: el tamaño reducido (~400 MB de ONNX) permite empaquetar el modelo en PWA o aplicaciones de escritorio que necesitan decidir sin conexión.
- Herramientas de etiquetado asistido: dar valoraciones probabilísticas por opción a anotadores humanos en un dataset tipado, usando el mismo formato de decisión con el que el modelo fue entrenado.

## Benchmarks y rendimiento

Evaluación del autor sobre un conjunto privado de 480 decisiones (una ejecución por build, Chrome/WebGPU en Apple M4 Max, 20-21 de diciembre de 2026):

| Build / Modelo | Tamaño | Precisión (480 decisiones) | Notas |
|---|---|---|---|
| Decider-0.8B-web-2-4bit (con loader opcional) | 399,4 MB | 84,2 % (404/480) | p = 1,0 frente a 16-bit; 114,5 ms mediana/decisión |
| Decider-0.8B-web-2-4bit (tal cual se almacena) | 399,4 MB | 84,4 % (405/480) | p = 0,84; 191,5 ms sin loader |
| Decider 16-bit | 2.014,0 MB | 84,0 % (403/480) | Referencia interna; 111,3 ms mediana/decisión con loader |
| Laya typed-decisions fp16 | 847 MB (listado; probablemente MiB) | 51,0 % | Modelo de otro equipo; 65,8 % en el cuarto inglés |
| Laya multilingual q4f16 | 190 MB | 47,1 % | Más pequeño que Decider |

Otros datos: error estándar aproximado de 1,7 puntos sobre 480 ítems; el cuarto inglés del test privado puntúa 83,3 % para Decider. No se han publicado resultados comparativos con benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica ~2,0 GiB de memoria de navegador tras la carga en Chrome.
- Descarga inicial: ~420 MB (399,6 MB ONNX + ~20 MB tokenizer y configs); visitas posteriores sin loader se sirven desde Cache Storage (~1,4 s).
- Con loader opcional: los ficheros se descargan en cada visita (~400 MB), aunque el tiempo hasta fin del ejemplo es de ~9-10 s frente a ~12 s sin loader.
- GPU evaluada: Apple M4 Max con Chrome/WebGPU; no se han medido otras GPU.
- GPU recomendadas: no hay datos; cualquier plataforma con WebGPU funcional (Chrome) es candidata, pero no está verificado fuera del entorno probado.
- GPUs consumer: no se especifica; no hay datos de pruebas en RTX, Apple M-series distintas a M4 Max ni otros.
- Opciones de despliegue: Transformers.js 4.3.2 (ES module, servido por http/https, no file://), WebGPU; pesos MLX para motores nativos en Thuul/Decider-0.8B-mlx-2-4bit.
- Latencia: 114,5 ms mediana por decisión con loader; 191,5 ms sin él; 111,3 ms para 16-bit con loader (mismo entorno y entradas).
- Advertencia de compatibilidad: versiones más recientes de Transformers.js no han sido probadas; el código usa internals (`model.sessions`) que podrían cambiar.
- El autor señala que la velocidad sin loader se igualará al 16-bit cuando onnxruntime-web incluya la corrección de kernel de 2 bits.

## Comparativa con modelos similares

| Modelo | Tamaño | Precisión (test de 480) | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Thuul/Decider-0.8B-web-2-4bit | 399,4 MB ONNX | 84,2 % con loader; 84,4 % almacenado | en, de, fr, it | Apache 2.0 | 0,8B; 2/4 bits; WebGPU en navegador |
| Mapika/decider-0.8b (16-bit) | 2.014,0 MB | 84,0 % | no detallado en la ficha | no disponible en el extracto | Modelo base; misma arquitectura; 5x mayor |
| Laya typed-decisions fp16 | 847 MB (listado) | 51,0 % | inglés (afinado sobre benchmark público) | no disponible | Otro equipo; 2,1x-2,2x mayor; 33,1 puntos menos en el test multilingüe |
| Laya multilingual q4f16 | 190 MB | 47,1 % | no disponible | no disponible | Más pequeño, pero mucho menos preciso |

El benchmark propio del autor mide sobre el mismo conjunto de 480 ítems con el que eligió la build (57 variantes evaluadas), lo que significa que la comparación favorece a Decider y no es un test ciego. No hay otros modelos de decisión tipada comparables documentados en la información disponible.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto: cualquier uso que requiera texto libre, tool calling o razonamiento multi-paso no está soportado.
- Sesgo de selección: la build se eligió entre 57 variantes evaluadas sobre el mismo test de 480 decisiones, por lo que su precisión reportada es optimista.
- Ruido de test: 1,7 puntos de error estándar en 480 ítems, lo que limita la pretensión de que 2/4 bits igualan a 16 bits (diferencia dentro de ruido, p = 0,84 y 1,0).
- Cobertura lingüística limitada a cuatro idiomas (en, de, fr, it); tres cuartas partes del test privado son de idiomas distintos al inglés y el autor no ofrece datos por idioma fuera de ese porcentaje.
- Sin datos de número de tokens, composición del dataset ni alineamiento del modelo base; no se puede evaluar riesgo de alucinación ni sesgos más allá de lo reportado.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes conocidas; no se han detectado cláusulas adicionales en la información disponible.
- Dependencia de versiones específicas: Transformers.js 4.3.2 y el uso de `model.sessions` (internals); futuras versiones podrían romper la integración.
- Rendimiento y estabilidad de 2-bit sin el loader opcional: 191,5 ms frente a 114,5 ms por decisión hasta que onnxruntime-web incorpore la corrección del kernel.
- Memoria de navegador ~2,0 GiB: inviable en dispositivos con poca RAM.
- El tag `image-text-to-text` aparece en el repositorio pero no hay capacidad de visión documentada; no asumirla.
- El pipeline declarado (text-classification) no describe completamente el uso real (decisiones probabilísticas por opción); los usuarios deben consultar el formato de entrada/salida de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Thuul/Decider-0.8B-web-2-4bit
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Pesos MLX para motores nativos: https://huggingface.co/Thuul/Decider-0.8B-mlx-2-4bit
- Dataset: LocalLLaMA/typed-decisions (referenciado en la model card)
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js (referencia general; el autor pide `@huggingface/transformers@4.3.2`)
- No se han encontrado en la información disponible papers, blogs, repositorios de código propios ni demos adicionales fuera de los enlaces anteriores.
