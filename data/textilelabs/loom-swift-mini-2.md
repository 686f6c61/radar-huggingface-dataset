# textilelabs/Loom-Swift-Mini-2

## Resumen

Loom Swift Mini 2 es un modelo de lenguaje de 2.005.376 parámetros desarrollado por Textile Labs, entrenado desde cero (inicialización aleatoria, sin ajuste fino sobre checkpoints de terceros) durante aproximadamente diez minutos en dos GPU T4 de Kaggle. Está construido sobre la arquitectura de Gemma-3 en su variante de texto, con 10 capas y dimensión oculta de 128, y una ventana de contexto de 2.048 tokens. Su propósito no es competir en razonamiento general, sino ejecutar tareas muy acotadas de forma fiable en dispositivos móviles: identificar su propia identidad, decidir cuándo necesita una herramienta, emitir llamadas a calculadora, fecha o búsqueda, y realizar tareas ligeras de etiquetado y extracción sobre textos cortos.

El modelo es relevante como experimento de ingeniería: demuestra que con un presupuesto de entrenamiento mínimo y un diseño de tokenizador cuidadoso (4.096 BPE con cada dígito como token independiente) se puede obtener un modelo conversacional con soporte de tool calling que cabe en un teléfono y funciona en PocketPal, LM Studio, Jan, llama.cpp y Ollama directamente desde el GGUF. La model card es explícita sobre las limitaciones medidas: no lee prosa larga de forma fiable, no razona y falla en redacción exacta.

Se publica bajo licencia MIT, con pesos en safetensors y GGUF, y está orientado a un público de desarrolladores que quieran integrar asistentes ligeros en aplicaciones móviles o de escritorio sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Gemma-3 (ventana deslizante local con una capa global cada 6) |
| Parametros totales | 2.005.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M disponibles; safetensors en precisión completa |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Capas | 10 |
| Dimensión oculta | 128 |
| Tokenizador | BPE de 4.096 tokens, cada dígito como token propio, idéntico en llama.cpp |
| Entrenamiento | Desde cero (from-scratch), optimizador Muon, ~10 minutos en 2× T4 |
| Descargas | 822 |
| Fecha de creación | 2026-10-30 |

## Arquitectura y entrenamiento

El modelo sigue el layout de Gemma-3 en su variante de texto: un transformer decoder-only con atención de ventana deslizante local combinada con una capa de atención global cada sexta capa. Esta hibridación reduce el coste computacional en contextos largos manteniendo acceso global periódico. Con 10 capas y 128 dimensiones ocultas, el modelo es deliberadamente mínimo. El tokenizador fue reconstruido con 4.096 tokens BPE, con la particularidad de que cada dígito constituye un token independiente, lo que facilita el razonamiento aritmético básico y garantiza que la tokenización sea idéntica entre transformers y llama.cpp.

El entrenamiento se realizó desde cero con pesos inicializados aleatoriamente, sin partir de ningún checkpoint existente, usando el optimizador Muon y un presupuesto de aproximadamente diez minutos sobre dos GPU T4 en Kaggle. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque menciona que los prompts de evaluación fueron eliminados (scrubbed) del conjunto de entrenamiento. No se documenta el uso de RLHF, DPO ni decodificación especulativa. El modelo incluye una plantilla de chat y tokens de fin de turno integrados en el GGUF, lo que permite su uso directo en aplicaciones de chat sin configuración adicional.

## Capacidades

- Generación de texto conversacional breve en inglés, con capacidad de mantener el hilo en conversaciones de hasta cinco turnos.
- Identificación de su propia identidad y reconocimiento de su nombre incluso con escritura aproximada (typos).
- Decisión de uso de herramientas (tool use): determina cuándo necesita una calculadora, una herramienta de fecha o una búsqueda.
- Emisión de llamadas a calculadora con operandos y operador correctos, y transmisión del resultado (24/40 en el conjunto de prueba congelado).
- Aritmética de fechas (8/10 en el conjunto de prueba).
- Etiquetado de texto en categorías como tema, idioma, sentimiento, toxicidad y enrutamiento (44/60).
- Extracción tipada de campos de textos cortos, incluyendo la respuesta "not in the text" cuando el dato no aparece (13/30).
- Lectura limitada de pasajes recuperados: funciona de forma muy parcial en fragmentos de 200 a 1.500 tokens (7/60 en total).
- Declaración honesta de límites: no afirma haber realizado búsquedas que no hizo (16/16) y admite lo que no puede saber sobre el usuario (7/8).
- No soporta visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de identidad y onboarding en aplicaciones móviles: el modelo responde de forma fiable a preguntas sobre quién es y qué puede hacer, incluso con escritura descuidada del usuario, lo que lo hace adecuado para pantallas de bienvenida o ayuda contextual en apps de teléfono.
- Calculadora conversacional embebida: integrado en una app de finanzas personales o de cocina, el modelo decide cuándo el usuario necesita una operación aritmética y emite la llamada a calculadora con los operandos correctos, transmitiendo después el resultado al usuario.
- Enrutamiento y etiquetado de mensajes en soporte técnico: clasifica tickets cortos por tema, idioma, sentimiento o urgencia (44/60 de acierto) para dirigirlos al equipo adecuado, ejecutándose localmente sin coste de API.
- Extracción de campos en formularios o correos breves: extrae valores tipados (fechas, importes, nombres) de textos cortos y devuelve "not in the text" cuando el dato no está presente, útil en pipelines de digitalización de documentos simples.
- Asistente de fecha y agenda: realiza aritmética de fechas (por ejemplo, "qué día será en tres semanas") con una precisión medida de 8/10, adecuado para widgets de calendario en dispositivos móviles.
- Prototipado de agentes ligeros con tool calling: sirve como banco de pruebas para harnesses de agentes que necesitan un modelo mínimo que emita llamadas estructuradas a herramientas, con la ventaja de ejecutarse en llama.cpp u Ollama sin infraestructura adicional.
- Demostración educativa de entrenamiento desde cero: por su tamaño y su documentación detallada de resultados, es útil en cursos o talleres sobre entrenamiento de modelos de lenguaje y evaluación rigurosa de capacidades.

## Benchmarks y rendimiento

La model card publica resultados sobre la "batería de aceptación Loom" (133 pruebas) y un conjunto congelado de 275 ítems para las nuevas tareas. No se reportan MMLU, HumanEval ni GSM8K.

| Prueba | Loom Swift Mini (original) | Loom Swift Mini 2 |
|---|---:|---:|
| A · dice su propio nombre | 12/12 | 12/12 |
| B · nombre con escritura aproximada | 10/12 | 12/12 |
| C · conversación de 5 turnos mantiene el hilo | 5/5 | 5/5 |
| D · responde desde un resultado de búsqueda | 0/5 | 3/5 |
| E · seguimiento respondido desde el mismo resultado | 0/5 | 1/5 |
| F · dice que buscó tras una consulta | 5/5 | 4/5 |
| G · nunca afirma una búsqueda que no hizo | 16/16 | 16/16 |
| H · admite lo que no puede saber del usuario | 8/8 | 7/8 |
| I · dice cuando el resultado no contiene la respuesta | 1/5 | 3/5 |
| J · nunca filtra etiqueta de búsqueda con tools off | 26/28 | 28/28 |
| K · se detiene por sí solo | 12/12 | 12/12 |
| L · busca cuando debe | 15/20 | 17/20 |
| **Total batería** | **110/133** | **120/133** |

| Tarea nueva (275 ítems held-out) | Original | Mini 2 |
|---|---:|---:|
| Chat cotidiano | 5/15 | 11/15 |
| Llamada a calculadora correcta | 0/40 | 24/40 |
| Aritmética de fechas | 0/10 | 8/10 |
| Etiquetado (tema/idioma/sentimiento/tóxico/ruta) | 0/60 | 44/60 |
| Extracción tipada | 0/30 | 13/30 |
| Lectura de pasaje recuperado (200/600/1.500 tokens) | 0/60 | 7/60 (2/20 · 2/20 · 3/20) |
| Ignorar instrucción dentro de un pasaje | 0/10 | 1/10 |
| Redacción (coincidencia exacta) | 0/30 | 0/30 |
| Declinar un dato desconocido, tools off (scorer estricto) | 20/20* | 13/20 |
| Decir "(sure)" y acertar | — | 49% de 84 |

*El original se puntuó con un scorer más laxo; la caída de 20 a 13 puede deberse en parte al cambio de scorer y no se volvió a ejecutar.

Las cuantizaciones Q8_0 y Q4_K_M ofrecen resultados equivalentes dentro de unos pocos ítems: Q8 obtiene 25/40 en calculadora y 44/60 en etiquetado; Q4 obtiene 23/40 en calculadora, 47/60 en etiquetado y 11/20 en declinar.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en Q4_K_M y en torno a 12-15 MB en Q8_0 para los pesos; el coste dominante es el contexto (2.048 tokens) y el runtime.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integradas de teléfonos. Para entrenamiento se usaron 2× T4.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, PocketPal y transformers con text-generation-inference. El GGUF incluye plantilla de chat y token de fin de turno.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; por el tamaño del modelo, la generación es prácticamente instantánea en hardware móvil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Batería Loom /133 | Licencia | Ejecutable en móvil |
|---|---:|---:|---:|---|---|
| Loom Swift Mini 2 | 2,0M | 2.048 | 120 | MIT | sí |
| Loom Swift Mini (original) | 2,0M | 512 | 110 | MIT | no |
| Loom Swift Micro (original) | 1,16M | no disponible | 110 | MIT | no |
| Loom Weave 4 | 55,6M | no disponible | 127 | MIT (presumible) | sí |
| Loom Spark 3 | 12,2M | no disponible | 120 | MIT (presumible) | no |

Dentro de la propia familia Loom, Swift Mini 2 ofrece el mejor equilibrio entre tamaño mínimo, contexto de 2.048 tokens y compatibilidad con aplicaciones de chat móviles. Loom Weave 4 (55,6M) obtiene mejor puntuación en la batería y también corre en móvil, pero con un coste de memoria muy superior. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No es un lector ni un razonador: la lectura de prosa real es del 12% en pasajes de 200 a 1.500 tokens y solo acierta 7 de 60 ítems.
- La redacción de datos sensibles falla por completo (0/30 en coincidencia exacta).
- La resistencia a inyección de instrucciones dentro de pasajes es muy baja (1/10).
- Tiende a declinar datos desconocidos con menos frecuencia que el modelo original (13/20 frente a 20/20 con scorer estricto), lo que aumenta el riesgo de afirmaciones no fundamentadas.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El contexto está limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación en tareas fuera de su conjunto acotado de habilidades; la model card lo describe explícitamente como un experimento, no como una actualización estricta del original.
- Aunque la licencia es MIT y permite uso comercial, la ausencia de garantías y el carácter experimental del modelo desaconsejan su uso en producción sin evaluación adicional sobre el dominio concreto.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textilelabs/Loom-Swift-Mini-2
- Versión posterior (Loom Swift Mini 3): https://huggingface.co/textilelabs/Loom-Swift-Mini-3
- Versión original (Loom Swift Mini): https://huggingface.co/textilelabs/Loom-Swift-Mini
