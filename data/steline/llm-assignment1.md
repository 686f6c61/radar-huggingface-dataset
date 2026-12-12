# Steline/llm-assignment1

## Resumen

`Steline/llm-assignment1` es un repositorio de Hugging Face publicado por el usuario Steline que contiene un entregable de curso de modelos de lenguaje. No se trata de un modelo fundacional con model card técnica al uso, sino de un paquete de artefactos de entrenamiento (pesos en formato PyTorch `.pt`, código fuente Python y utilidades de generación/evaluación) correspondiente a una práctica académica. El repositorio incluye dos variantes denominadas `baseline` y `variant`, cada una con su propio código fuente y su propio checkpoint (`best.pt`), además de tests y un `manifest.json` que debe preservarse.

El tamaño del repositorio es de aproximadamente 0,2 GB, lo que sugiere checkpoints de pequeño tamaño, compatibles con ejecución en CPU (el propio README indica `--device cpu` en los comandos de ejemplo). No se declara arquitectura, número de parámetros, ventana de contexto, idiomas ni licencia. La información disponible es, por tanto, muy limitada y de naturaleza educativa, no orientada a producción.

Por su naturaleza (entregable de asignatura con pesos personalizados y código propio), este repositorio resulta relevante únicamente como referencia didáctica o para reproducir la práctica. No debe considerarse un modelo candidato para despliegue, evaluación comparativa seria ni uso comercial, y de hecho no se han publicado métricas de rendimiento ni especificaciones técnicas verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo PyTorch personalizado; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch, sin GGUF ni safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt` para baseline y variant) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de «custom PyTorch models» y que baseline y variant mantienen código fuente Python separado. No se especifica si la arquitectura es un transformer decoder-only, un modelo recurrente o una variante híbrida, ni se detalla el número de capas, dimensiones ocultas, cabezas de atención o vocabulario. Tampoco se publican los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO o instrucciones de alineamiento).

El README menciona un fichero `environment.txt` que registra los paquetes de entrenamiento y recomienda usar el entorno completo del curso, incluyendo PyTorch y las dependencias del tokenizer. Se incluyen utilidades de línea de comandos (`tools.py`) con subcomandos `generate` y `evaluate`, lo que permite generar texto a partir de un prompt y evaluar el modelo sobre un texto de evaluación suministrado externamente. No hay información sobre innovaciones técnicas, técnicas de decodificación, ni sobre el proceso de entrenamiento más allá de la existencia de los checkpoints `best.pt`.

## Capacidades

- Generación de texto autoregresiva mediante el subcomando `generate`, con control del número de tokens a generar y selección de dispositivo (`cpu` en los ejemplos).
- Evaluación sobre texto externo mediante el subcomando `evaluate`, con el texto de evaluación suministrado por separado.
- Ejecución en CPU, según los comandos de ejemplo del README.
- Presencia de dos variantes (baseline y variant) con código fuente independiente, lo que permite comparar dos configuraciones del mismo ejercicio.
- Inclusión de tests de estudiante en `tests/` y de un `manifest.json` cuyo SHA de commit debe preservarse.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo thinking ni capacidades multilingües.

## Casos de uso

- Reproducción de una práctica académica: el paquete permite ejecutar los comandos del README en el entorno del curso para verificar que baseline y variant generan texto y evalúan correctamente, sirviendo como referencia para estudiantes.
- Comparación didáctica baseline vs. variant: al mantener código fuente separado y checkpoints independientes, se puede estudiar qué cambios introduce la variante respecto a la línea base en un contexto controlado de asignatura.
- Docencia de PyTorch aplicado a NLP: el código y los tests sirven como material para ilustrar el ciclo completo de entrenamiento, guardado de checkpoints y evaluación de un modelo de lenguaje pequeño.
- Verificación de integridad de entregables: el `manifest.json` y el SHA de commit permiten comprobar que el paquete no ha sido alterado, útil en flujos de evaluación académica.
- Pruebas de humo en CPU: al ejecutarse con `--device cpu` y ocupar el repositorio unos 0,2 GB, puede lanzarse en portátiles sin GPU para comprobar el pipeline de generación.
- Estudio de empaquetado de modelos: el repositorio ejemplifica cómo empaquetar pesos, código y utilidades CLI en un único artefacto de Hugging Face, útil como plantilla para entregas reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y el subcomando `evaluate` requiere que el texto de evaluación se suministre externamente, por lo que no hay cifras reproducibles en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (0,2 GB) sugiere que los checkpoints son pequeños y pueden cargarse en memoria de sistema sin GPU.
- GPU recomendadas: no se especifican; los ejemplos del README usan explícitamente `--device cpu`.
- Compatibilidad con GPU de consumo: probablemente sí para cualquier GPU con suficiente memoria para un checkpoint de fracción de GB, pero no confirmado por el autor.
- Opciones de despliegue: ejecución mediante los scripts `baseline/source/tools.py` y `variant/source/tools.py` con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y los pesos en `.pt` no son directamente compatibles con esos motores sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque no se han publicado la arquitectura, el tamaño ni las métricas del modelo, y se trata de un entregable de curso sin publicación asociada. Cualquier comparación con modelos de referencia (por ejemplo, GPT-2 small, TinyLlama o Qwen2.5-0.5B) sería especulativa y no estaría respaldada por datos del repositorio.

## Limitaciones y advertencias

- Ausencia total de especificaciones: no se declaran arquitectura, parámetros, contexto, idiomas ni licencia, lo que impide evaluar su idoneidad para cualquier uso real.
- Licencia no disponible: no puede asumirse permiso para uso comercial, redistribución o modificación; debe contactarse con el autor o consultarse el contexto del curso.
- Riesgo de alucinación y calidad desconocidos: al no haber benchmarks ni evaluación publicada, no hay evidencia de calidad de generación.
- Naturaleza académica: es un entregable de asignatura, no un modelo mantenido ni versionado con garantías; el autor advierte de que se ejecute solo código de confianza.
- Dependencia del entorno del curso: requiere PyTorch, tokenizer y paquetes registrados en `environment.txt`; fuera de ese entorno puede no funcionar.
- Integridad del paquete: el README exige preservar `manifest.json` y el SHA del commit de Hub, lo que sugiere que modificaciones invalidan la entrega.
- Sin soporte documentado de tool calling, agentes ni multimodalidad; no debe asumirse ninguna de estas capacidades.
- Fecha de creación indicada como 2026-12-12, posterior a la fecha habitual de consulta, lo que conviene verificar antes de citar el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Steline/llm-assignment1
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
