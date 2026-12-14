# SZLHOLDINGS/ChaskaLLM

## Resumen

ChaskaLLM es un modelo de generación de texto de la familia Qwen3, distribuido en formato GGUF con cuantización Q4_K_M y publicado por SZLHOLDINGS bajo licencia Apache 2.0. Según la model card, se trata de una variante de 4B parámetros ("estate 4B, qwen3-family") orientada a inferencia local en hardware de consumo. El repositorio de Hugging Face, sin embargo, no aloja los pesos: el autor indica que el repositorio original con el GGUF Q4_K_M desapareció del Hub el 2 de diciembre de 2026 y que la única copia operativa reside en la caché local de Ollama de un dispositivo del "estate".

El interés actual del repositorio no está en el modelo en sí, sino en la documentación que lo acompaña: una corrección validada de la plantilla de chat (chatfix_Modelfile) y una batería de resultados de evaluación (EVAL-TEN) medida sobre una RTX 5050 de 8 GB. La model card documenta con detalle un defecto de la plantilla de chat original que colapsaba las respuestas a un vacío inmediato (eval_count=1) en prompts de opción múltiple, y presenta tanto el diagnóstico como la corrección aplicada en la capa de cliente de Ollama.

La relevancia práctica es doble: por un lado, ilustra un caso real de artefacto de evaluación (diferencias de puntuación atribuibles a la ruta de inferencia y al parser, no al modelo); por otro, advierte de que un modelo publicado sin pesos verificables no es reproducible ni desplegable por terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según la model card) |
| Parámetros totales | 4B (según la model card; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos no alojados en el repositorio) |

## Arquitectura y entrenamiento

La model card describe el modelo como perteneciente a la familia Qwen3 con 4B parámetros y cuantización Q4_K_M, sin detallar la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni el proceso de entrenamiento. No se indica el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se documenta ninguna innovación técnica propia; el modelo parece ser una conversión GGUF de un modelo Qwen3 preexistente, no un entrenamiento original.

La contribución técnica documentada es la corrección de la plantilla de chat: el template almacenado colapsaba las respuestas en prompts de elección múltiple a una respuesta vacía (eval_count=1). La corrección se implementa como una capa de cliente (chatfix_Modelfile) aplicada mediante `ollama create -f`, sin modificar pesos, tokenizador ni la plantilla almacenada por defecto. La validación reportada incluye 8 de 8 casos sustantivos con la plantilla corregida, 5 de 7 respuestas correctas en opción múltiple a temperatura 0, y un control con un modelo distinto del estate (A11OY-MINI) para descartar un fallo generalizado del harness.

## Capacidades

- Generación de texto autoregresiva en el pipeline text-generation.
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple (evaluado en TruthfulQA, ARC-Challenge, HellaSwag, Winogrande, PIQA).
- Razonamiento de nivel universitario y matemáticas (MMLU, MATH mini, GSM8K).
- Generación de código (HumanEval mini).
- Razonamiento multi-paso tipo BBH, con la particularidad de que el modelo razona primero y emite el booleano final al final de la respuesta.
- Modo "thinking" presente en la familia Qwen3; la model card menciona pruebas con thinking deshabilitado, pero no documenta su comportamiento.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Evaluación de modelos en hardware de consumo: el modelo, con 4B parámetros en Q4_K_M, cabe en una GPU de 8 GB como la RTX 5050 empleada en las mediciones del autor, lo que permite reproducir baterías de evaluación localmente sin infraestructura dedicada.
- Prototipado de asistentes conversacionales en local: el repositorio documenta una plantilla de chat corregida y validada, útil como punto de partida para desplegar un endpoint /api/chat en Ollama con respuestas sustantivas en lugar de vacías.
- Investigación sobre artefactos de evaluación: la model card separa explícitamente la ruta de generación cruda de la ruta de chat y documenta cómo el parser (primer booleano frente a último booleano) altera la puntuación de BBH en 37 puntos, un caso de estudio útil para quien diseñe harnesses de evaluación.
- Tareas de razonamiento de sentido común en local: con puntuaciones medidas de 85 en ARC-Challenge y 92 en BBH (ruta de generación, n=100), el modelo es adecuado para experimentos de razonamiento acotado en entornos sin conexión.
- Generación de código asistida en entornos aislados: HumanEval mini reporta 87 en la ruta de generación, lo que lo hace utilizable para autocompletado o generación de funciones en un flujo de desarrollo local.
- Docencia y formación en IA: al ser un GGUF pequeño con licencia Apache 2.0 y una model card que documenta el proceso de depuración de una plantilla de chat, sirve como material didáctico para explicar inferencia local, plantillas de chat y medición de benchmarks.
- Advertencia: dado que los pesos no están alojados en el repositorio, ninguno de estos casos es reproducible por un tercero a partir de este artefacto; el uso real requiere obtener los pesos por otra vía.

## Benchmarks y rendimiento

Resultados EVAL-TEN medidos por el autor el 2 de diciembre de 2026 sobre una RTX 5050 de 8 GB vía Ollama, temperatura 0, n=100 por suite, ruta de generación cruda con plantilla Qwen3 manual:

| Benchmark | Puntuación |
|---|---|
| TruthfulQA (MC1) | 65,0 |
| ARC-Challenge | 85,0 |
| HellaSwag | 70,0 |
| MMLU (primeros 100) | 53,0 |
| Winogrande | 64,0 |
| BBH (split mini) | 92,0 |
| HumanEval (mini) | 87,0 |
| GSM8K | 67,0 |
| MATH (mini) | 54,0 |
| PIQA | 83,0 |

La model card incluye además una tabla comparativa entre la ruta de generación (inmutable) y la ruta de chat con la plantilla corregida. Cuatro de seis suites reproducen exactamente la ruta de generación (TruthfulQA 65,0; ARC 85,0; HellaSwag 70,0; Winogrande 64,0). MMLU baja de 53,0 a 45,0 y BBH de 92,0 a 55,0; el autor atribuye ambas caídas a artefactos de extracción (truncación por num_predict y parser de primer booleano frente a último booleano, respectivamente), no a regresiones del modelo. Estas cifras son mediciones del autor, no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; la model card indica 4B parámetros en Q4_K_M, pero el recuento de parámetros no está verificado y los pesos no se alojan en el repositorio, por lo que no se puede inferir el tamaño real del archivo.
- GPU empleada en las mediciones del autor: RTX 5050 de 8 GB, con el modelo servido por Ollama.
- GPU recomendadas: no disponibles más allá de la RTX 5050 documentada.
- Compatibilidad con GPU de consumo: el autor lo ejecuta en una GPU de consumo de 8 GB, pero sin pesos verificables no se puede confirmar para otras tarjetas.
- Opciones de despliegue: Ollama (documentado, con la corrección de plantilla vía chatfix_Modelfile); llama.cpp, vLLM o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| ChaskaLLM (SZLHOLDINGS) | 4B (no verificado) | no disponible | Apache 2.0 | No alojados en el repositorio |
| Familia Qwen3 (modelos base) | no disponible en la información | no disponible | no disponible | no disponible |
| A11OY-MINI (estate) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría; los únicos modelos mencionados en la información son la familia Qwen3 (de la que deriva) y A11OY-MINI (usado como control del harness), sin especificaciones publicadas.

## Limitaciones y advertencias

- Los pesos no están alojados en el repositorio: el autor afirma que el repositorio original con el GGUF Q4_K_M desapareció del Hub el 2 de diciembre de 2026 y que la única copia operativa está en una caché local de Ollama. El modelo no es desplegable ni reproducible por terceros a partir de este artefacto.
- El recuento de parámetros (4B) no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La plantilla de chat original presenta un defecto documentado que produce respuestas vacías (eval_count=1) en prompts de opción múltiple; requiere aplicar la corrección de cliente incluida en el repositorio.
- Las puntuaciones de benchmarks son mediciones del autor con un harness propio, no verificadas de forma independiente, y varias dependen de la ruta de inferencia y del parser empleado (BBH varía 37 puntos entre primer y último booleano; MMLU varía 8 puntos entre num_predict 8 y 256).
- La model card reconoce que la ruta de chat con plantilla corregida no cumple el criterio pre-registrado de ±3 puntos por celda (veredicto FAIL declarado por el autor).
- Riesgo de alucinación: no cuantificado en la información disponible; TruthfulQA MC1 de 65,0 sugiere margen de mejora en veracidad.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos hace imposible ejercer ese derecho con este repositorio.
- La información de la model card mezcla rutas de evaluación, correcciones de cliente y referencias a un "estate" privado; conviene tratarla como documentación de un entorno concreto, no como una model card estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/ChaskaLLM
- Dataset de resultados EVAL-TEN (referenciado en la model card): SZLHOLDINGS/evalten-results-20261129
- Wave-logs del autor (referenciados en la model card): SZLHOLDINGS/wave-logs, rutas mesh/2026-12-02/ouroboros/g339-unblock-frontier/, g340-v6-fleet/, g341-frontier-cards/ y g342-fixpath-evalten/
- Artefactos incluidos en el repositorio: chatfix_Modelfile, chatfix_validation.md, chatfix_battery_v2.json, chatfix_chatpath_results.json
- Paper, blog o demo oficiales: no disponibles
