# radix16/csharp-300m-rft

## Resumen

csharp-300m-rft es un modelo de lenguaje especializado en generación de código C#, desarrollado por el usuario radix16 como proyecto personal de aprendizaje. Se trata de un modelo pequeño de 304 millones de parámetros entrenado desde cero, incluyendo su propio tokenizador, con el objetivo específico de completar cuerpos de métodos a partir de una firma y un comentario de documentación. No es un asistente conversacional ni sigue instrucciones generales: su único propósito es escribir el interior de métodos C#.

La relevancia del modelo es acotada pero clara dentro del ecosistema open source: demuestra que un modelo de escala reducida (300M) puede especializarse en una tarea concreta de generación de código mediante un pipeline de preentrenamiento sobre datos permisivos, ajuste fino supervisado con tareas sintéticas verificadas por tests unitarios y una fase de auto-mejora (self-improvement) en la que las soluciones que pasan los tests se reintegran al conjunto de entrenamiento. Es un caso de estudio útil para quienes investigan modelos pequeños especializados y pipelines de datos sintéticos con verificación automática.

Arquitectura de tipo transformer (familia llama según los tags), contexto no especificado en la información disponible, licencia Apache-2.0 y pesos en formato safetensors. El modelo se publicó en diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, según tags) |
| Parametros totales | 304.137.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Código (C#); no se declaran lenguajes naturales |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Tokenizador | Propio, entrenado desde cero (no derivado de otro modelo) |
| Dataset de entrenamiento | bigcode/the-stack-dedup (solo C# con licencias permisivas) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 304M parámetros entrenado desde cero, con tokenizador propio. No se dispone de detalles sobre número de capas, dimensión oculta, número de cabezas de atención ni longitud de contexto en la información proporcionada. Los tags indican la familia llama, lo que sugiere una arquitectura estándar de atención causal con normalización RMSNorm y activaciones SwiGLU, aunque estos detalles no se confirman en la model card.

El entrenamiento se estructuró en tres fases. Primero, un preentrenamiento sobre 7.600 millones de tokens de código C# extraídos de The Stack (dedup), filtrando únicamente archivos con licencias permisivas (MIT, Apache-2.0, BSD, etc.). Segundo, un ajuste fino supervisado sobre aproximadamente 5.600 tareas sintéticas de escritura de métodos, donde cada solución de referencia fue validada mediante tests unitarios. Tercero, una fase de auto-mejora: el modelo generó soluciones a las tareas de entrenamiento, las que pasaron los tests se añadieron al conjunto de datos y el modelo se reajustó. Este ciclo de filtrado por verificación automática es la innovación técnica destacable del proyecto.

## Capacidades

- Generación de cuerpos de métodos C# a partir de una firma de método y, opcionalmente, un comentario `/// <summary>`.
- Completado de código dentro de un contexto de clase C# existente (propiedades, constructores, miembros previos).
- Generación determinista mediante decodificación greedy (`do_sample=False`), lo que favorece respuestas reproducibles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe en sentido estricto: solo genera C# y no mantiene conversación.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad de muestreo múltiple: la model card reporta evaluaciones con 16 intentos por tarea, lo que indica que el modelo se presta a generar varias candidatas y filtrar por tests.

## Casos de uso

- Autocompletado de métodos en editores: integrar el modelo como backend de sugerencia en un IDE o plugin, enviando la firma del método y el comentario de documentación para obtener un borrador del cuerpo que el desarrollador revisa y corrige.
- Generación de borradores en pipelines de migración de código: al portar lógica entre lenguajes o refactorizar clases C#, el modelo puede proponer cuerpos de método a partir de firmas ya traducidas, acelerando el trabajo mecánico.
- Generación de candidatas con filtrado por tests: dado que la model card reporta un 61,5 % de acierto con al menos uno de 16 intentos, el modelo encaja en un bucle de muestreo múltiple más ejecución de tests unitarios para seleccionar la solución válida, por ejemplo en generación automática de tests o en reparación de métodos.
- Docencia y estudio de pipelines de datos sintéticos: sirve como ejemplo reproducible de preentrenamiento, SFT y self-improvement con verificación por tests, útil para investigadores que diseñan modelos pequeños especializados.
- Prototipado rápido de utilidades C#: para métodos pequeños y bien delimitados (conversión de unidades, cálculos sencillos, formateo), el modelo puede generar un primer borrador que el desarrollador valida manualmente.
- Experimentación en entornos con recursos limitados: al tratarse de un modelo de 304M parámetros y 0,6 GB de pesos, puede ejecutarse en hardware modesto para pruebas de concepto de generación de código especializada, sin depender de APIs externas.

## Benchmarks y rendimiento

La model card reporta resultados sobre 52 tareas privadas de C# con tests unitarios:

| Metrica | Resultado |
|---|---|
| Primera respuesta correcta | 18 / 52 |
| Correctas de media (16 intentos) | 29,7 % |
| Al menos una de 16 intentos correcta | 61,5 % |

El propio autor advierte que el conjunto de test es pequeño y que las cifras deben tratarse como aproximadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp32): aproximadamente 1,2 GB para los pesos, más overhead de activaciones y KV cache; en fp16/bf16, alrededor de 0,6 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs integradas con suficiente memoria compartida o incluso en CPU.
- GPU recomendadas para producción: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Opciones de despliegue: transformers (soporte nativo, según tags), text-generation-inference (TGI, según tags) y endpoints compatibles. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no están disponibles de forma directa sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera baja latencia en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radix16/csharp-300m-rft | 304M | no disponible | Cuerpos de métodos C# | Apache-2.0 | Hugging Face |
| CodeGemma-2B | 2B | 8K (aprox.) | Código multilingüe | Gemma license | Hugging Face |
| StarCoder2-3B | 3B | 16K | Código multilingüe | BigCode OpenRAIL-M | Hugging Face |
| Qwen2.5-Coder-1.5B | 1,5B | 32K | Código multilingüe | Apache-2.0 | Hugging Face |

La comparación es orientativa: los tres modelos alternativos son mucho mayores, multilingües y con contexto documentado, mientras que csharp-300m-rft es un modelo de nicho, monolingüe en C# y sin contexto publicado. No se dispone de benchmarks comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el código generado es a menudo incorrecto y debe probarse siempre antes de usarse.
- El modelo no conversa ni sigue instrucciones: solo completa cuerpos de método a partir de una firma; cualquier otro uso producirá resultados pobres.
- Riesgo de reproducción literal de fragmentos de código de The Stack, ya que el preentrenamiento se realizó sobre ese corpus; aunque solo se usaron archivos con licencias permisivas, conviene revisar la procedencia del código generado.
- Sesgos potenciales derivados de la distribución de código C# de The Stack, que puede sobrerrepresentar ciertos estilos, frameworks y convenciones.
- Conjunto de evaluación muy pequeño (52 tareas), por lo que las métricas reportadas tienen alta incertidumbre.
- Longitud de contexto no documentada: no se recomienda enviar prompts largos sin verificar el comportamiento.
- Aunque la licencia es Apache-2.0, el uso comercial del código generado puede estar sujeto a las licencias de los archivos originales de The Stack; se recomienda auditoría en entornos de producción.
- No hay soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su integración en pipelines complejos.
- Sin descargas ni validación comunitaria en el momento de la consulta: no hay evidencia externa de robustez más allá de la reportada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radix16/csharp-300m-rft
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/the-stack-dedup
- Herramienta de opt-out de The Stack: https://huggingface.co/spaces/bigcode/in-the-stack
