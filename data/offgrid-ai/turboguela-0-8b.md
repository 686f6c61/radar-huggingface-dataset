# offgrid-ai/turboguela-0.8b

## Resumen

Turbogüela 0.8B es un modelo de lenguaje de 0,8 mil millones de parámetros desarrollado por Offgrid AI (Asturias, España), obtenido mediante destilación a partir de un profesor de mayor tamaño sobre el modelo base Qwen3.5-0.8B. Está diseñado específicamente para ejecutarse en dispositivos móviles sin conexión, con el objetivo de reducir el "rambling" típico de los modelos pequeños y mejorar el rendimiento en tareas concretas como uso de herramientas (tool calling), flujos de trabajo multi-paso, resumen de documentos y traducción multilingüe.

El modelo se distribuye en formatos GGUF (Q4_K_M) y MLX 4-bit, e incluye adaptadores LoRA separados para tareas específicas (clasificador, resumen, extractor y traductor). Su relevancia actual radica en que demuestra que un modelo de menos de 1.000 millones de parámetros puede ejecutar agentes y responder preguntas sobre documentos locales con una calidad notablemente superior a su base, manteniendo la velocidad de inferencia del modelo original (68 frente a 69 tok/s en Apple M1 con MLX 4-bit, y 310 frente a 309 tok/s en GPU de escritorio con llama.cpp). Soporta diez idiomas: inglés, español, alemán, francés, portugués, italiano, turco, ruso, japonés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de Qwen3.5-0.8B; detalles de capas y atención no disponibles) |
| Parámetros totales | 752.393.024 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M, MLX 4-bit; el repositorio incluye safetensors e imatrix |
| Idiomas soportados | Inglés, español, alemán, francés, portugués, italiano, turco, ruso, japonés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

Turbogüela 0.8B parte de Qwen3.5-0.8B y se obtiene por destilación desde un profesor de mayor tamaño hacia el estudiante de 0,8B, utilizando datos específicos de tarea que cubren agentes, flujos de trabajo, preguntas sobre documentos y resúmenes. Cada ejemplo de entrenamiento pasó controles automáticos antes de ser aceptado, descartando respuestas incorrectas del profesor en lugar de aprender de ellas. El entrenamiento siguió un bucle de "mantener/descartar": cada cambio se evalúa en un examen fijo con dos semillas y un umbral de ruido, de modo que solo sobreviven las mejoras reales.

El modelo se entrenó de forma deliberadamente multilingüe en diez idiomas y se mezclaron datos de conversación general para conservar la capacidad de diálogo. Los adaptadores de tarea (clasificador, resumen, extractor y traductor) son LoRA entrenados sobre el modelo base y se distribuyen por separado; el adaptador traductor se puntuó con una comprobación automática (idioma correcto, conservación de números, nombres y enlaces, saltos de línea y ausencia de notas). La receta exacta, los prompts y los datos de entrenamiento no se han publicado.

## Capacidades

- Generación de texto y conversación general multilingüe en diez idiomas.
- Uso de herramientas (tool calling) y ejecución de agentes con razonamiento multi-paso.
- Construcción de flujos de trabajo a partir de una instrucción en lenguaje natural.
- Resumen de textos reales en diez idiomas.
- Respuesta a preguntas sobre documentos locales (RAG) con extracción de información.
- Traducción entre los diez idiomas soportados mediante el adaptador `traductor`.
- Ejecución offline en dispositivos móviles (iPhone, iPad y Android) mediante la aplicación Offgrid AI.
- Modo conversacional y etiquetas think (según la model card, el modelo base las emplea; no se detalla su comportamiento en la versión destilada).
- Capacidad de visión: no incluida (el modelo es solo de texto).

## Casos de uso

- Asistencia en dispositivo móvil sin conexión: el modelo se ejecuta en un teléfono con GGUF Q4_K_M o MLX 4-bit, permitiendo responder preguntas y resumir documentos en aviones, zonas rurales o entornos sin cobertura, sin enviar datos a la nube.
- Agentes locales con uso de herramientas: con 106 puntos frente a 85 del modelo base en 148 tareas reales de agentes, es adecuado para automatizar flujos de varios pasos (consultar archivos, ejecutar acciones) dentro de una aplicación de escritorio o móvil.
- Resumen de documentos personales: el adaptador `resumen` alcanza 20 puntos frente a 12 del base en 31 tareas de resumen en diez idiomas, lo que lo hace útil para condensar correos, informes o apuntes en el propio dispositivo.
- Preguntas y respuestas sobre PDFs: con 35 puntos frente a 33 del base en 40 tareas de extracción documental, puede integrarse en un asistente que cite fuentes locales sin salida a internet.
- Traducción offline: el adaptador `traductor` logra 97 de 100 en el conjunto reservado (frente a 70 del base) y conserva números, nombres y enlaces, por lo que sirve para traducir mensajes o fragmentos en el móvil sin conexión.
- Automatización de flujos de trabajo desde una frase: con 29 puntos frente a 24 del base en 30 tareas, puede convertir una instrucción sencilla en una secuencia de acciones dentro de una app de productividad.
- Cálculo y razonamiento breve: el ejemplo de la model card (cálculo de un reembolso del 21 % sobre 1.340 €) muestra que responde «1.058,60 €» en 12 tokens frente a 105 tokens y un resultado erróneo del base, lo que lo hace apto para asistentes de cálculo rápido en el dispositivo.

## Benchmarks y rendimiento

Los resultados publicados corresponden a conjuntos reservados que el modelo no vio durante el desarrollo, evaluados una sola vez tras finalizar el ajuste.

| Tarea | Base 0.8B | Turbogüela (GGUF/MLX fusionado) | Adaptador de tarea |
|---|---|---|---|
| Agentes (uso de herramientas, multi-paso), 148 tareas reales | 85 | 106 (+25 %) | 107 (`clasificador`) |
| Construir un flujo de trabajo desde una frase, 30 tareas | 24 | 29 | 28 (`clasificador`) |
| Resúmenes de textos reales, 31 tareas, 10 idiomas | 12 | 15 | 20 (`resumen`) |
| Respuestas desde documentos, 40 tareas | 33 | 35 | 35 (`extractor`) |
| Chat general, 60 tareas | 39 | 40 (sin regresión) | 36–38 (con adaptador) |
| Traducción, 10 idiomas, 100 tareas | 70 | — | 97 (`traductor`) |

Velocidad de inferencia: 68 frente a 69 tok/s en un Apple M1 (MLX 4-bit, con batería) y 310 frente a 309 tok/s en una GPU de escritorio (llama.cpp). Los adaptadores de tarea reducen la velocidad aproximadamente un 30 % mientras están cargados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5–1 GB en cuantización de 4 bits (GGUF Q4_K_M o MLX 4-bit); el repositorio completo ocupa 1,0 GB.
- GPU recomendadas: no se especifican modelos concretos; el modelo está pensado para CPU de móvil y Apple Silicon (MLX), y funciona en GPU de escritorio con llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1–2 GB de VRAM libre, y en Apple Silicon mediante MLX.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M), MLX (`mlx_lm.generate`), y la aplicación Offgrid AI en iOS y Android. No se mencionan vLLM ni TGI.
- Latencia y throughput: 68 tok/s en Apple M1 con MLX 4-bit (batería) y 310 tok/s en GPU de escritorio con llama.cpp; los adaptadores de tarea añaden aproximadamente un 30 % de coste de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Turbogüela 0.8B | 752 M | No disponible | Apache 2.0 | Hugging Face (GGUF, MLX, safetensors) | Destilado de Qwen3.5-0.8B; adaptadores LoRA para tareas |
| Qwen3.5-0.8B (base) | 0,8 B | No disponible | Apache 2.0 | Hugging Face | Modelo base; peor rendimiento en agentes, resumen y traducción según los benchmarks del autor |
| Qwen3.5-2B (mtp-gguf de Offgrid AI) | 2 B | No disponible | No disponible | Hugging Face | Misma familia; mayor tamaño y cabeza de predicción multi-token (hasta 1,7× más rápido en CPU de móvil) |
| Qwen3.5-4B (mtp-gguf de Offgrid AI) | 4 B | No disponible | No disponible | Hugging Face | Misma familia; mayor capacidad para razonamiento abierto |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo el base 0.8B incluido en la tabla de rendimiento.

## Limitaciones y advertencias

- Sigue siendo un modelo de 0,8B: es bueno en tareas acotadas, pero no sustituye a un modelo grande en razonamiento abierto.
- Los benchmarks publicados se obtuvieron en conjuntos de tareas propios del autor; el rendimiento puede variar en tareas muy distintas.
- Solo texto: la parte de visión del modelo base no está incluida.
- El adaptador traductor comete errores de redacción que un modelo grande no cometería y está pensado para cargarse solo mientras se traduce.
- Los adaptadores de tarea reducen la velocidad de inferencia aproximadamente un 30 % mientras están cargados.
- La receta exacta de entrenamiento, los prompts y los datos no se han publicado, lo que dificulta la reproducibilidad.
- La longitud de contexto no está documentada en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/offgrid-ai/turboguela-0.8b
- Versión MLX 4-bit: https://huggingface.co/offgrid-ai/turboguela-0.8b-mlx
- Qwen3.5-4B con cabeza MTP (GGUF): https://huggingface.co/offgrid-ai/qwen3.5-4b-mtp-gguf
- Qwen3.5-2B con cabeza MTP (GGUF): https://huggingface.co/offgrid-ai/qwen3.5-2b-mtp-gguf
- Aplicación Offgrid AI en App Store: https://apps.apple.com/app/id6819405146
- Aplicación Offgrid AI en Google Play: https://play.google.com/store/apps/details?id=es.offgridai.app
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
