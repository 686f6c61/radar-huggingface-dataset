# nikolaus714/jev-vision-0.8b-GGUF

## Resumen

Jev-Vision-0.8B es un modelo multimodal compacto de tipo "SystemOne Decision Model", desarrollado por IntelligenceLab y afinado a partir de Qwen3.5-0.8B. Este repositorio, publicado por el usuario nikolaus714, ofrece cuantizaciones GGUF del modelo base junto con un proyector visual BF16 compartido, pensadas para inferencia local con Ollama y llama.cpp. El modelo no genera explicaciones libres: recibe un estado o contexto, una pregunta tipada y un conjunto declarado de opciones de respuesta, y elige entre ellas mediante la puntuación de los logits del siguiente token correspondientes a etiquetas temporales (A, B, C...).

Con 752 millones de parámetros totales, el modelo está orientado a tareas de decisión visual: múltiples opciones, sí/no y puntuaciones ordenadas, aplicadas a estados de interfaz gráfica, preguntas sobre imágenes, robótica, videojuegos y tareas espaciales. Su relevancia actual radica en que permite ejecutar un modelo multimodal de decisión en hardware de consumo, aunque el propio autor del repositorio advierte que no lo recomienda para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.5-0.8B con proyector visual) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen/Qwen3.5-0.8B, con un proyector visual separado que se distribuye en formato BF16 (`mmproj-jev-vision-0.8b-bf16.gguf`, 198 MiB). Las cuantizaciones GGUF cubren únicamente los pesos del modelo de lenguaje: Q4_K_M (505 MiB), Q8_0 (774 MiB) y BF16 (1,41 GiB). El proyector es compartido por las tres variantes y debe combinarse con una sola de ellas.

El modelo base fue entrenado como "SystemOne Decision Model", un paradigma en el que la decisión se obtiene en un único forward pass puntuando los logits de las etiquetas temporales correspondientes a las opciones declaradas, en lugar de generar texto libre. El autor indica que la capacidad de decisión visual se conserva en los pesos cuantizados del modelo de lenguaje. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión visual entre opciones declaradas: selección múltiple, sí/no y puntuaciones ordenadas.
- Puntuación de probabilidades mediante normalización de logits sobre las etiquetas de respuesta (A a Z, hasta 26 opciones).
- Procesamiento de estados de interfaz gráfica (GUI), preguntas visuales, fotogramas de robótica y video, tareas espaciales y juegos.
- Manejo de contexto textual junto con imagen como evidencia.
- Inferencia local en Ollama y llama.cpp con soporte de proyector multimodal.
- No está diseñado para generación conversacional libre ni para explicaciones; un prompt de chat genérico produce respuestas conversacionales que no implementan el contrato de puntuación SystemOne.
- El pensamiento debe mantenerse desactivado para la ruta de decisión prevista.

## Casos de uso

- Automatización de agentes sobre interfaces gráficas: el modelo recibe una captura de pantalla, el contexto del estado actual y un conjunto de acciones candidatas, y devuelve la opción seleccionada que un controlador traduce en una acción concreta.
- Preguntas visuales con respuesta cerrada: en lugar de generar texto libre, se ofrecen opciones y el modelo puntúa la más probable, lo que reduce el riesgo de respuestas ambiguas en pipelines de clasificación.
- Robótica y análisis de fotogramas de vídeo: selección entre estados o categorías predefinidas para cada fotograma, con la salvedad de que el autor reporta un rendimiento inferior al de modelos mayores en tareas visuales.
- Evaluación de videojuegos y tareas espaciales: decisión entre movimientos o posiciones declaradas a partir de la imagen del estado del juego.
- Clasificación de documentos o capturas con opciones tipadas: útil cuando el conjunto de respuestas posibles es conocido y acotado (hasta 26).
- Experimentación e investigación sobre modelos de decisión compactos: el tamaño reducido permite probar el paradigma SystemOne en hardware de consumo.
- Filtrado o enrutado en pipelines: decidir entre categorías declaradas para enrutar solicitudes, siempre que se calibre la temperatura con datos representativos.

## Benchmarks y rendimiento

El modelo base BF16 reporta resultados internos de held-out según la model card upstream:

| Metrica | Valor |
|---|---|
| Exactitud global | 91,31 % |
| Exactitud macro-family | 86,98 % |
| NLL condicional | 0,2251 |
| ECE | 1,96 % |
| Masa de respuesta | 99,996 % sobre 65.989 registros |

No se han publicado resultados de benchmarks para las cuantizaciones GGUF de este repositorio; el autor solo menciona una prueba de humo independiente con Ollama y advierte de que no permite extraer conclusiones generales de precisión o calibración.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para Q4_K_M, 0,8 GB para Q8_0 y 1,4 GB para BF16, más unos 0,2 GB del proyector compartido.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM libre; también es viable en CPU.
- GPU recomendadas: no se especifican; el tamaño permite ejecución en RTX 3060, RTX 4090 o GPUs integradas.
- Opciones de despliegue: Ollama (con Modelfile que incluya el GGUF del modelo y el proyector) y llama.cpp (por ejemplo `llama-mtmd-cli -m ... --mmproj ...`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

El autor del repositorio menciona comparaciones cualitativas con D1, Clef-flash y Clef 27B, indicando que Jev-Vision 0.8B y su versión 2B rinden peor en tareas visuales. No se dispone de datos cuantitativos para construir una tabla comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev-Vision-0.8B | 752 M | no disponible | 91,31 % exactitud global (BF16, held-out interno) | no disponible | GGUF en este repo |
| D1 | no disponible | no disponible | superior según el autor | no disponible | no disponible |
| Clef-flash | no disponible | no disponible | superior según el autor | no disponible | no disponible |
| Clef 27B | no disponible | no disponible | superior según el autor | no disponible | no disponible |

## Limitaciones y advertencias

- El autor del repositorio declara explícitamente que no lo usaría en producción: es un experimento y rinde peor en visión que modelos como D1 o Clef.
- Requiere un contrato de prompt específico (instrucción de sistema, contexto, pregunta y opciones etiquetadas A-Z, prefijo `Answer:`); un chat genérico no implementa la puntuación SystemOne.
- La normalización debe hacerse solo sobre las letras declaradas, no sobre todo el vocabulario; las probabilidades no son confidencias calibradas de forma inherente.
- Sesgo de posición de etiquetas: el autor recomienda barajar las opciones (salvo en puntuaciones ordenadas).
- Las cuantizaciones pueden introducir desplazamientos de calidad y puntuación respecto al BF16 original.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base.
- Idiomas y longitud de contexto no disponibles.
- Riesgo de alucinación en respuestas conversacionales si se usa fuera del contrato de decisión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nikolaus714/jev-vision-0.8b-GGUF
- Modelo base: https://huggingface.co/IntelligenceLab/Jev-Vision-0.8B
- Modelo Qwen subyacente: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ejemplo de inferencia directa del modelo base: https://huggingface.co/IntelligenceLab/Jev-Vision-0.8B#direct-inference
