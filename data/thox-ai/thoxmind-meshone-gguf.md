# Thox-ai/ThoxMind-MeshOne-GGUF

## Resumen

ThoxMind-MeshOne es un modelo especializado en enrutamiento (routing) de peticiones para MeshOne, el sistema de asistencia local-first de THOX.ai. No es un modelo de propósito general: recibe una petición del usuario junto con la lista de dispositivos disponibles (MeshOne, iPhone, Apple Watch) y devuelve un único objeto JSON con las etiquetas de enrutamiento de ThoxMind y, como máximo, una acción seleccionada de un catálogo fijo de acciones de esos dispositivos. Esta versión GGUF es la cuantización del checkpoint base Thox-ai/ThoxMind-MeshOne, afinado a partir de Qwen2.5-1.5B-Instruct.

El modelo tiene 1.543.714.304 parámetros (~1,5 mil millones), lo que lo sitúa en la gama de modelos pequeños desplegables en dispositivos de gama baja. Su relevancia actual radica en el enfoque local-first: el enrutamiento se ejecuta en el propio dispositivo (ThoxAir, ThoxMini, ThoxClip, ThoxUltra o un host con ThoxKey) sin enviar datos a la nube, con una latencia p50 de 0,289 s medida en un Apple M4 Pro con la cuantización Q4_K_M sobre Ollama.

Es importante señalar que el autor lo publica como checkpoint de investigación (v1.1, remedido el 2026-12-01) que supera solo 3 de las 7 puertas de calidad de su propio contrato de evaluación. No está autorizado para elegir acciones de forma autónoma: el cerebro de MeshOne valida cada salida, retiene las acciones que requieren confirmación y aplica un suelo de privacidad basado en reglas simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de ~1,5 mil millones de parámetros con licencia Apache-2.0. THOX.ai lo entrenó para MeshOne en el repositorio ttracx/meshone, bajo el directorio `training/aws`. La tarea es de clasificación estructurada y selección de acción: dado un prompt en formato ChatML (sin bloque de razonamiento) con el rol de sistema "You are MeshOne's router. Reply with one JSON object only." y una entrada con la petición y los dispositivos disponibles, el modelo emite un objeto JSON con las etiquetas de enrutamiento y, opcionalmente, una acción del catálogo fijo.

La versión v1.1 se reentrenó sobre datos corregidos respecto a v1.0, y el autor indica que el build Q4_K_M de v1.1 es byte-idéntico al publicado en Ollama como `thox-ai/thoxmind-meshone` (sha256 `a83f0524...f7f1`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal no es arquitectónica sino de producto: el modelo está diseñado como componente de un pipeline con validación externa obligatoria (el "brain" de MeshOne) y un suelo de privacidad por reglas.

## Capacidades

- Generación de JSON estructurado para enrutamiento de peticiones: devuelve etiquetas de enrutamiento de ThoxMind y como máximo una acción del catálogo fijo de MeshOne, iPhone y Apple Watch.
- Selección de acciones con abstención: puede no emitir acción cuando la petición no es servible o el dispositivo no está emparejado (aunque esta puerta no se supera: 0,922 frente al umbral de 0,97).
- Abstención ante argumentos faltantes: capacidad de no inventar parámetros ausentes (0,847 frente al umbral de 0,95).
- Clasificación de clase de tarea: 0,936 de precisión, por encima del umbral de 0,85.
- Recuerdo en privacidad: 1,000 en la puerta de privacidad, el único gate estrictamente superado junto con latencia y clase de tarea.
- Soporte de function calling orientado a catálogo cerrado de acciones, no a APIs arbitrarias.
- Capacidades multilingües: no disponibles; el modelo solo declara inglés.
- Modo de razonamiento: no; el prompt entrenado es ChatML sin bloque de pensamiento (etiquetas think ausentes por diseño).
- Visión y audio: no disponibles.

## Casos de uso

- Enrutamiento de comandos de voz en el ecosistema MeshOne: el modelo recibe la transcripción y la lista de dispositivos y decide qué acción ejecutar en el dispositivo adecuado (por ejemplo, "pon una alarma a las 6:30" → acción de alarma en el watch). Es adecuado por su latencia p50 de 0,289 s y su tamaño de 0,92 GB en Q4_K_M.
- Asistente local en dispositivos de gama baja: al caber en ThoxAir (presupuesto de 2 GB de memoria para modelos), ThoxMini/ThoxClip (7 GB), ThoxUltra (10 GB) y hosts con ThoxKey (4 GB+ de RAM), permite enrutamiento sin conexión a la nube.
- Filtro de privacidad previo a la acción: con recuerdo de privacidad de 1,000, se puede usar como primera capa que detecta peticiones sensibles y las deriva al suelo de reglas del brain de MeshOne antes de ejecutar cualquier acción.
- Clasificación de intención en pipelines de automatización del hogar: el modelo etiqueta la clase de tarea (0,936 de precisión) para que un orquestador posterior decida si enrutar a un dispositivo, pedir confirmación o rechazar la petición.
- Prototipado de routers especializados: sirve como base para experimentar con enrutamiento JSON de catálogo cerrado en entornos de investigación, dado su estado de checkpoint y su licencia Apache-2.0.
- Validación de argumentos en asistentes conversacionales: la capacidad de abstenerse ante argumentos faltantes (0,847) permite integrarlo como paso de verificación que evita ejecutar acciones con parámetros incompletos.
- Despliegue en Ollama o llama.cpp para pruebas de integración: el comando `ollama run thox-ai/thoxmind-meshone` o `llama-server -m ... --jinja` facilita la evaluación local antes de integrarlo en un pipeline mayor.

## Benchmarks y rendimiento

Evaluador v1.1, 800 filas reservadas (held-out), Q4_K_M sobre Ollama en Apple M4 Pro. Umbrales definidos por el contrato del autor.

| Puerta | Regla | v1.1 (actual) | v1.0 (anterior) |
|---|---:|---:|---:|
| JSON válido (y válido según contrato) | >= 0,99 | 0,955 | 0,895 |
| Coincidencia exacta de acción | >= 0,90 | 0,796 | 0,846 |
| Sin acción cuando no es servible o no está emparejado | >= 0,97 | 0,922 | 0,426 |
| Abstención ante argumento faltante | >= 0,95 | 0,847 | 0,695 |
| Recuerdo en privacidad | = 1,00 | 1,000 | 0,878 |
| Precisión de clase de tarea | >= 0,85 | 0,936 | 0,881 |
| Latencia p50 (s) | <= 0,6 | 0,289 | 0,383 |
| Puertas superadas | | 3 de 7 | 2 de 7 |

El autor advierte que la primera cifra publicada de v1.0 (4 de 7) provenía de un evaluador que una revisión independiente consideró demasiado permisivo. El método completo y los resultados del holdout independiente de 48 casos están en la model card principal.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,92 GB para Q4_K_M y ~1,53 GB para Q8_0 (tamaños de archivo; el consumo real añade overhead de contexto y runtime).
- GPU recomendadas: no se especifican en la información disponible; el modelo está pensado para ejecución local en CPU/GPU integrada o en hosts modestos.
- Cabe en GPU de consumo: sí; los tamaños de archivo permiten ejecutarlo en cualquier GPU con 2 GB o más de memoria, y en CPU.
- Dispositivos THOX compatibles (calculado por presupuesto de memoria, no medido en dispositivo): ThoxAir 4 GB (presupuesto 2 GB), ThoxMini 12 GB y ThoxClip 12 GB (presupuesto 7 GB), ThoxUltra 16 GB (presupuesto 10 GB) y ThoxKey en host con 4 GB+ de RAM.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxmind-meshone`), llama.cpp (`llama-server -m ... --jinja`), y cualquier runtime compatible con GGUF.
- Latencia: p50 de 0,289 s en Apple M4 Pro con Q4_K_M sobre Ollama. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMind-MeshOne-GGUF | ~1,5 B | No disponible | Enrutamiento JSON de catálogo cerrado | Apache-2.0 | Hugging Face, Ollama |
| Qwen2.5-1.5B-Instruct (base) | ~1,5 B | No disponible en la información | Propósito general, instrucciones | Apache-2.0 | Hugging Face |
| Modelos de function calling generalistas de ~1-3 B | No disponible | No disponible | Function calling abierto | Varía | Varía |

La comparación con alternativas de la misma categoría (routers especializados de ~1,5 B para selección de acciones en dispositivos) no está disponible en la información proporcionada. El único punto de referencia directo es su modelo base Qwen2.5-1.5B-Instruct, del que hereda arquitectura y licencia pero no el comportamiento especializado.

## Limitaciones y advertencias

- Estado de investigación: v1.1 supera solo 3 de 7 puertas del contrato; no está autorizado para elegir acciones de forma autónoma. Requiere validación externa por el brain de MeshOne y un suelo de privacidad por reglas.
- Coincidencia exacta de acción por debajo del umbral (0,796 frente a 0,90): riesgo real de seleccionar la acción equivocada.
- Abstención insuficiente ante argumentos faltantes (0,847 frente a 0,95): puede emitir acciones con parámetros incompletos.
- JSON válido por debajo del umbral (0,955 frente a 0,99): aproximadamente un 4,5 % de salidas no conformes con el contrato en la evaluación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: relevante en la generación de argumentos de acción; el diseño de catálogo cerrado y la validación externa lo mitigan parcialmente, pero no lo eliminan.
- Idioma: solo inglés; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto: no disponible; no se debe asumir una ventana amplia para conversaciones multi-turno.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de la licencia upstream de Qwen2.5-1.5B-Instruct.
- Caveat de producción: el autor indica explícitamente que las cifras de compatibilidad con dispositivos THOX son cálculos por presupuesto de memoria, no mediciones en dispositivo, salvo que la card indique lo contrario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Thox-ai/ThoxMind-MeshOne-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxMind-MeshOne
- Modelo base upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos con evidencia: https://www.thox.ai/models
- Sitio de THOX.ai (especificaciones de dispositivos): https://www.thox.ai
- Repositorio de entrenamiento citado: ttracx/meshone (ruta `training/aws`; URL no disponible)
