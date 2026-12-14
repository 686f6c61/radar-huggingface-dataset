# premraaj/devmate-tool-router

## Resumen

DevMate tool router es un adaptador LoRA desarrollado por el usuario premraaj sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su función es clasificar peticiones de un asistente de programación y seleccionar una de ocho herramientas disponibles, actuando como enrutador de tool calling en lugar de generar la respuesta final. Se trata de un proyecto de aprendizaje, entrenado con un conjunto muy reducido de peticiones escritas a mano, y no de un modelo de producción.

El adaptador se publica en formato PEFT (safetensors) y reutiliza toda la arquitectura, tokenizador y capacidades del Qwen2.5-0.5B-Instruct original, un transformer denso de 0,5 mil millones de parámetros con 32.768 tokens de contexto. Al ser un adaptador, no introduce pesos nuevos de gran tamaño: el repositorio ocupa 0,0 GB y las descargas y likes registrados son cero en el momento de la consulta.

Su relevancia es limitada pero ilustrativa: demuestra que un modelo de 0,5B puede especializarse mediante LoRA para una tarea de clasificación cerrada con latencia muy baja (0,16 s por petición en CUDA según el autor) y ejecutarse en hardware propio. No obstante, la ausencia de licencia declarada, de idiomas documentados y de benchmarks estándar limita seriamente su uso fuera de un contexto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite cuantizacion GGUF/AWQ/INT8 via herramientas externas) |
| Idiomas soportados | Ingles unicamente (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atención causal estándar, RoPE y tokenizador BPE multilingüe (aunque el adaptador solo se ha entrenado en inglés). El adaptador LoRA congela los pesos base e introduce matrices de baja dimensión en las capas que el autor haya configurado; la model card no detalla rango, alpha, capas objetivo ni hiperparámetros de entrenamiento.

El entrenamiento se realizó con 96 peticiones escritas a mano, cada una con tres aperturas distintas, lo que arroja un conjunto de aproximadamente 288 ejemplos. La tarea es de clasificación cerrada sobre 8 herramientas de asistente de programación. No se documenta el uso de RLHF, DPO ni datos sintéticos, ni se especifica el número de épocas, la tasa de aprendizaje o la composición exacta del dataset. La innovación técnica es mínima: se trata de un fine-tuning supervisado estándar con LoRA sobre un modelo pequeño, orientado a reducir latencia y a ejecutar en hardware propio frente a alternativas en la nube.

## Capacidades

- Clasificación de peticiones en una de 8 herramientas de asistente de programación (tool routing).
- Generación de una etiqueta de herramienta por petición, sin texto adicional relevante.
- Ejecución local en GPU de consumo gracias al tamaño reducido del modelo base.
- Latencia baja: 0,16 s por petición en CUDA según la model card.
- No soporta tool calling general ni function calling arbitrario: solo el conjunto cerrado de 8 herramientas para el que fue entrenado.
- No soporta agentes multi-paso ni razonamiento encadenado más allá de la clasificación.
- Capacidades multilingües: no, solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento de peticiones en un asistente de programación interno: el adaptador recibe la consulta del usuario y devuelve la herramienta adecuada (por ejemplo, generación de código, explicación, refactorización), reduciendo la carga sobre el modelo generador principal.
- Prototipado de pipelines de agentes con presupuesto mínimo: al ejecutarse en una GPU de consumo y con 0,16 s de latencia, permite iterar sobre la lógica de enrutamiento sin coste de API.
- Filtro previo en sistemas de CI/CD: clasificar solicitudes de desarrolladores para dirigirlas al servicio correcto (linter, generador de tests, documentación) antes de invocar modelos mayores.
- Demostración educativa de fine-tuning con LoRA: sirve como ejemplo reproducible de especialización de un modelo de 0,5B para una tarea cerrada con pocos datos.
- Clasificación offline en entornos sin conectividad: al ejecutarse en hardware propio, puede desplegarse en estaciones de trabajo aisladas para enrutar consultas internas.
- Evaluación comparativa de modelos pequeños frente a APIs en la nube: la model card ofrece una comparación directa con gemini-3.5-flash-lite en precisión y latencia, útil para estudios de coste/rendimiento.
- Base para experimentos de destilación o ampliación del conjunto de herramientas: el adaptador puede reentrenarse con más clases o datos para tareas de routing más amplias.

## Benchmarks y rendimiento

| Metrica | DevMate tool router (Qwen 0.5B + LoRA) | gemini-3.5-flash-lite (sin entrenar) |
|---|---|---|
| Aciertos | 37/40 | 35/40 |
| Segundos por peticion | 0,16 (CUDA) | 0,59 (via internet) |
| Tokens por peticion (entrada / salida) | No aplica (ejecucion local) | 105 / 3 |

Los datos proceden exclusivamente de la model card del autor. El conjunto de prueba es de 40 peticiones y no se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP16 para el modelo base de 0,5B, más el adaptador LoRA (tamaño exacto no disponible); en cuantización de 4 bits puede bajar de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta 0,16 s por petición en CUDA sin especificar el modelo de GPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama tras convertir el modelo fusionado a GGUF, y TGI con adaptadores.
- Latencia y throughput estimados: 0,16 s por petición en CUDA según el autor; el throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en routing | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevMate tool router (Qwen2.5-0.5B + LoRA) | 0,5B | 32.768 | 37/40 en test propio de 40 peticiones | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-0.5B-Instruct (base sin adaptador) | 0,5B | 32.768 | No disponible para esta tarea | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| gemini-3.5-flash-lite | No disponible | No disponible | 35/40 en el mismo test | Propietaria | API de Google |
| Modelos de routing dedicados (p. ej. adaptadores sobre Llama 3.2 1B) | 1B | 128.000 | No disponible | Variable | Hugging Face |

La comparación con gemini-3.5-flash-lite procede de la propia model card y se limita a un test de 40 peticiones. No se dispone de datos comparativos con otros enrutadores publicados.

## Limitaciones y advertencias

- Entrenado solo en inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- El conjunto de entrenamiento es de 96 peticiones (288 ejemplos con aperturas) y el de prueba de 40, lo que hace que las métricas tengan un intervalo de confianza muy amplio.
- El modelo siempre selecciona alguna herramienta, incluso cuando la petición no requiere ninguna; no dispone de clase "ninguna herramienta".
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; el modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero el adaptador no especifica términos.
- No se documentan sesgos, pero al entrenarse con peticiones escritas a mano por una sola persona, es probable que refleje los sesgos y el estilo de su autor.
- Riesgo de alucinación en la etiqueta de herramienta cuando la petición queda fuera de la distribución de entrenamiento.
- Sin benchmarks estándar ni evaluación independiente; los resultados de la model card no han sido verificados externamente.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento.
- El adaptador solo es válido para el conjunto cerrado de 8 herramientas; no es un modelo de tool calling general.

## Enlaces

- Hugging Face: https://huggingface.co/premraaj/devmate-tool-router
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
