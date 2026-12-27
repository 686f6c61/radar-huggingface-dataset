# PotatoBatteryPoweredByALemon/Kairo-Code-1.2-4B

## Resumen

Kairo Code 1.2 4B es un ajuste fino (finetune) experimental orientado a la generación de código Python en local, publicado por el usuario PotatoBatteryPoweredByALemon bajo licencia Apache 2.0. Deriva de los pesos de texto de Qwen/Qwen3.5-4B (distribuidos vía la librería de Ollama) y cuenta con aproximadamente 4.205.751.296 parámetros. Se distribuye empaquetado en GGUF (cuantización Q4_K_M, con la proyección modificada almacenada en FP16) y un Modelfile para su uso inmediato en Ollama.

El problema que aborda es disponer de un asistente de programación ligero y totalmente offline, capaz de escribir funciones, explicar errores o proponer pruebas sin depender de servicios alojados. Su relevancia es limitada pero concreta: el autor publica una evaluación propia sobre un conjunto de retención de 50 ejercicios Python, con una tasa de acierto del 80,0 % (10/15 en HumanEval, 30/35 en MBPP), obtenida tras una selección sobre un conjunto distinto de problemas.

La ventana de contexto configurada por el perfil incluido es de 24.576 tokens. El entrenamiento es muy acotado (26 ejercicios originales y 6 de desarrollo), lo que conviene tener presente al evaluar su comportamiento fuera de tareas de Python concisas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (no se detalla en la model card) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 24.576 tokens (perfil incluido en Ollama) |
| Tipos de cuantizacion | Q4_K_M (con proyección modificada en FP16); no se documentan otras |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,7 GB; archivo Kairo-Code-1.2-Q4_K_M.gguf de ~2,68 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de su procedencia (Qwen3.5-4B, aproximadamente 4,2 mil millones de parámetros). El ajuste se realizó mediante supervisión fina (SFT) con un adaptador LoRA de rango 16 que actualizó únicamente la proyección final del feed-forward (down projection), usando activaciones en caché, con 188.416 parámetros entrenables. El resto de capas permaneció congelado. Se usaron 26 ejercicios originales de Python en inglés y 6 ejercicios de desarrollo.

El procedimiento de selección está documentado con cierto detalle: de 8 épocas, la quinta minimizó la pérdida de desarrollo. La actualización completa puntuó 28/50 en la muestra de selección; una mezcla que aplicaba el 20 % de la actualización obtuvo 39/50 en esa misma muestra y fue la versión publicada. La evaluación final de 40/50 se ejecutó después sobre un conjunto de retención de 50 problemas, excluyendo los 50 problemas utilizados para la selección. La card menciona también una ejecución de prueba con la opción de pensar desactivada (`--think=false`), pero no documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés orientada a código Python: escribir funciones, explicar errores y sugerir pruebas.
- Generación de código Python conciso (el entrenamiento favorece respuestas breves).
- Conversación de un solo turno o conversational, según la etiqueta del Hub (`conversational`).
- Compatible con endpoints (`endpoints_compatible`) y ejecutable offline mediante Ollama una vez instalados los archivos y el runtime.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta visión, audio ni proyector multimodal (la card indica explícitamente que el proyector de visión, el buscador, las herramientas de archivo y el revisor quedan fuera de esta publicación).
- Capacidades multilingües: solo se declara inglés.

## Casos de uso

- Asistencia puntual para escribir funciones Python: el modelo genera implementaciones cortas a partir de una descripción, un uso adecuado porque su entrenamiento se centró en ejercicios concisos y probó 80,0 % de aciertos en HumanEval/MBPP.
- Explicación de mensajes de error: dado un traceback, el modelo puede sugerir causas y correcciones; es un caso razonable para un asistente local en desarrollo de scripts pequeños.
- Generación de pruebas unitarias sencillas: el modelo puede proponer tests para casos básicos (listas vacías, duplicados), alineado con el formato de los ejercicios usados en su entrenamiento.
- Entorno de desarrollo sin conexión: al ejecutarse con Ollama y GGUF, permite inferencia totalmente local, útil en entornos con restricciones de red o de privacidad de datos.
- Integración en prototipos de herramientas de edición: con una ventana de 24.576 tokens, se puede pasar un archivo o fragmento de código relativamente grande como contexto, aunque no se garantiza calidad en proyectos extensos.
- Evaluación interna de modelos: el modelo y su conjunto de benchmarks (HumanEval/MBPP en local) sirven como referencia de partida para experimentos de SFT y LoRA de bajo coste.
- Aprendizaje de ajuste fino: sus scripts y métricas de entrenamiento publicados permiten reproducir un flujo de SFT con LoRA sobre un modelo base Qwen.

## Benchmarks y rendimiento

Evaluación propia del autor sobre un conjunto de retención de 50 tareas Python, ejecutado localmente y comprobado de primer intento. La card advierte que los problemas son públicos y pudieron estar en el pretraining del modelo base.

| Conjunto | Aciertos | Tasa |
|---|---:|---:|
| HumanEval | 10 / 15 | 66,7 % |
| MBPP | 30 / 35 | 85,7 % |
| Combinado | 40 / 50 | 80,0 % |

Además se reportan resultados de selección, no comparables directamente: la actualización completa obtuvo 28/50 y la mezcla del 20 % obtuvo 39/50 sobre la muestra de selección.

No se han publicado resultados de benchmarks independientes, ni comparativas contra modelos alojados o de referencia, en la información disponible.

## Requisitos de hardware

- Tamaño de archivo: 2,68 GB (Q4_K_M GGUF); el repo ocupa 2,7 GB.
- VRAM estimada: no disponible de forma explícita. Para un modelo de ~4,2B en Q4, se espera que quepa en GPUs consumer de 6-8 GB de VRAM con contexto moderado, pero el propio perfil advierte que el uso de memoria depende del tamaño de contexto y del hardware (el contexto es de 24.576 tokens).
- GPU recomendadas: no disponible; no se documentan GPU concretas.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de archivo y la cuantización, aunque no se confirma en la documentación.
- Opciones de despliegue: Ollama (vía `Modelfile` incluido); no se documentan vLLM, TGI, llama.cpp directo ni otros runtimes, aunque el formato GGUF es compatible con ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base Qwen3.5-4B podría considerarse comparable en tamaño y contexto, pero no hay resultados de este finetune frente a él ni frente a alternativas como CodeQwen u otros modelos de código de ~4B en los materiales disponibles.

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|
| Kairo Code 1.2 4B | ~4,2B | 24.576 | 40/50 en evaluación propia | Apache 2.0 |
| Qwen3.5-4B (base) | ~4,2B | no disponible | no disponible | no disponible en esta ficha |
| Alternativas de código similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el entrenamiento en inglés y con un volumen muy reducido de ejercicios (32 en total) implica un alcance y una cobertura muy limitados.
- Riesgo de alucinación: la card advierte que el modelo puede producir lógica incorrecta, código inseguro, APIs inventadas y funciones incompletas.
- Conducta no verificable: el modelo no puede comprobar que el código generado se haya ejecutado correctamente en la máquina del usuario; hay que revisar y probar el código antes de usarlo.
- Limitación de idioma: solo se declara inglés.
- Limitación de dominio: el entrenamiento se orients a Python conciso; no hay garantías sobre proyectos grandes, cambios sensibles a seguridad ni otros lenguajes.
- Evaluación frágil: la evaluación se hizo sobre problemas públicos, con posible contaminación del pretraining, y no establece una clasificación frente a modelos alojados.
- Licencia: Apache 2.0 permite uso comercial, pero la card indica que se trata de una derivada independiente de Qwen y remite al archivo NOTICE para atribución y cambios.
- Reputación y adopción: 0 descargas y 0 likes en el Hub en el momento de la ficha; es un proyecto experimental con mantenimiento no garantizado.
- Parámetros reportados: los metadatos del Hub listan ~4,2B, mientras la card habla de "approximately 4.2 billion"; cualquier despliegue debe verificar el tamaño en disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PotatoBatteryPoweredByALemon/Kairo-Code-1.2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Distribución base en Ollama: https://ollama.com/library/qwen3.5:4b
- Descarga de Ollama: https://ollama.com/download
- Otros enlaces referenciados en la card (relativos al repo): `INSTALL.md`, `benchmark/README.md`, `benchmark/tasks.csv`, `training/examples.py`, `training/metrics.json`, `training/verification.json`, `LICENSE` y `NOTICE`.
