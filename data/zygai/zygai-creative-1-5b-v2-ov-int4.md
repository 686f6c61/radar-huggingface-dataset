# ZygAI/ZygAI-Creative-1.5B-v2-ov-int4

## Resumen

ZygAI-Creative-1.5B-v2-ov-int4 es un modelo de generacion de texto especializado en escritura creativa y ficcion literaria, desarrollado por ZygAI en colaboracion con Manikineko.nl y ZygHosting. Se construye a partir de Qwen2.5-1.5B-Instruct mediante un ajuste fino con LoRA sobre proyecciones q/k/v/o (r=16, alpha=32, dropout 0.05), que posteriormente se fusiona en el modelo base y se exporta a formato OpenVINO IR con cuantizacion INT4 simetrica de grupo 128. El resultado es un artefacto de aproximadamente 0.9 GB disenado para ejecutarse en CPU Intel convencional sin GPU ni servicios en la nube.

El modelo aborda un nicho concreto: la generacion rapida de borradores de ficcion en equipos de consumo. Con 1.55 mil millones de parametros (de los cuales solo 4.36 millones fueron entrenables durante el ajuste), hereda la arquitectura transformer decoder-only de Qwen2.5 y su ventana de contexto, aunque el entrenamiento se realizo con una longitud maxima de 1024 tokens. Su interes practico reside en la eficiencia: alcanza unas 24 tok/s en un Intel Core i5-1235U de duodecima generacion con 16 GB de RAM, lo que lo hace util para prototipado local, generacion de ideas y borradores iterativos sin coste de inferencia.

La relevancia actual del modelo es doble. Por un lado, demuestra un flujo completo de ajuste fino y despliegue en CPU con herramientas de Intel (OpenVINO y NNCF). Por otro, la propia model card documenta un caso de contaminacion de datos: un primer intento con un dataset popular de "50k" conversaciones creativas contenia solo 31 conversaciones unicas, provocando memorizacion (loss 0.02). El autor descarto ese entrenamiento y reentreno sobre un conjunto deduplicado, una advertencia metodologica valiosa para la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado |
| Parametros totales | 1.55 mil millones (1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; entrenamiento con max length 1024 tokens |
| Tipos de cuantizacion | INT4 simetrica, group size 128 (OpenVINO IR) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (INT4); repo de 0.9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar y sesgo de consulta (QKV bias) caracteristico de la familia Qwen2. El ajuste se realizo con LoRA de rango 16 y alpha 32 sobre las proyecciones de query, key, value y output, con dropout 0.05, y los adaptadores se fusionaron posteriormente en los pesos base. La exportacion a OpenVINO IR aplica cuantizacion INT4 simetrica con tamano de grupo 128 mediante NNCF, reduciendo el artefacto a unos 0.9 GB.

El entrenamiento utilizo 900 ejemplos muestreados del dataset sintetico Crownelius/Creative-Writing-Gemini3Pro-2700x (licencia MIT), restringidos a respuestas de hasta 2800 caracteres para garantizar que cada historia se entrenara hasta su final. Se empleo un prompt de sistema centrado en el oficio literario mas la instruccion del dataset, calculando la perdida solo sobre la historia generada. Los hiperparametros fueron una epoca, learning rate 2e-4, batch 1 con acumulacion de gradiente 4 y longitud maxima de 1024 tokens, sobre CPU de 12 hilos en float32 durante aproximadamente 9.7 horas. La perdida descendio de 2.8 a 2.3, sin senales de memorizacion. No se documenta RLHF ni DPO adicionales mas alla del alineamiento heredado de Qwen2.5-Instruct.

## Capacidades

- Generacion de ficcion literaria y prosa creativa en ingles: relatos cortos, flash fiction, aperturas de novela y escenas con enfasis en prosa sensorial.
- Generacion de texto conversacional multi-turno, heredada de la base instruct.
- Seguimiento de instrucciones de formato y longitud mediante prompt de sistema (el modelo permite inyectar un system message propio, aunque la plantilla de chat incluida conserva la de Qwen por defecto).
- Escritura con restricciones de estilo: la model card recomienda instrucciones de "show, don't tell", evitacion de cliches y respeto de la longitud solicitada.
- Capacidad limitada de mantener consistencia de nombres, edades y hechos dentro de una misma historia (documentada como debil).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Generacion de borradores de ficcion en local: el modelo produce historias de unas 250 palabras en unos 12 segundos en CPU, lo que permite iterar rapidamente sobre premisas y elegir las mejores para reescritura manual o con un modelo mayor.
- Prototipado de herramientas de escritura creativa: desarrolladores que construyen asistentes de narrativa pueden integrar el modelo via `openvino-genai` en una aplicacion de escritorio sin depender de APIs en la nube ni de GPU.
- Generacion de ideas y semillas narrativas: util para producir aperturas de escena (por ejemplo, "lighthouse keeper opening") que sirvan como punto de partida para un autor humano.
- Educacion y talleres de escritura: como generador de ejemplos rapidos de prosa con los que comparar estilos o practicar critica literaria, dado su bajo coste de ejecucion.
- Pruebas de pipelines de inferencia en CPU: sirve como banco de pruebas para validar despliegues OpenVINO INT4, medir throughput y comparar configuraciones de cuantizacion antes de escalar a modelos mayores.
- Generacion de texto de relleno o contenido ficticio en entornos offline: escenarios sin conectividad donde se necesita prosa en ingles generada localmente, aceptando la menor coherencia a cambio de privacidad y coste cero.
- Demostracion de ajuste fino eficiente: el propio flujo (LoRA + fusion + exportacion INT4) puede replicarse como plantilla para adaptar modelos pequenos a dominios concretos en hardware de consumo.

## Benchmarks y rendimiento

La model card presenta una evaluacion informal sobre cinco prompts en ingles, con muestreo temperature 0.8, top-p 0.92 y repetition penalty 1.08, ejecutada en CPU Intel i5-1235U. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y los propios autores advierten que las metricas automaticas no miden calidad.

| Modelo | tok/s | Tiempo medio por historia | Palabras medias | Repeticion de 3-gramas | Cliches por historia |
|---|---|---|---|---|---|
| ZygAI-Creative-1.5B-v2 | 24.1 | 12 s | 249 | 0.4 % | 0.2 |
| ZygAI-Creative-7B-ov-int4 (con prompt, sin ajuste) | 6.1 | 50 s | 248 | 0.5 % | 0.2 |

En lectura cualitativa, los autores indican que el modelo de 1.5B produce prosa sensorial vivida, pero el de 7B es claramente mas coherente. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo principal; el modelo esta disenado para CPU. En GPU, el artefacto INT4 de 0.9 GB requiere aproximadamente 1-2 GB de memoria incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU Intel integrada o discreta compatible con OpenVINO (el pipeline acepta dispositivo "GPU"); no se documentan requisitos para A100, H100 o RTX 4090, innecesarias para este tamano.
- Cabe en GPU de consumo: si, con amplio margen, aunque el caso de uso declarado es CPU.
- CPU de referencia: Intel Core i5-1235U (12 hilos), 16 GB de RAM, alcanzando unas 24 tok/s.
- Opciones de despliegue: `openvino-genai` (LLMPipeline) es el runtime documentado; el formato OpenVINO IR no es directamente compatible con llama.cpp, Ollama o vLLM sin conversion previa.
- Latencia y throughput: aproximadamente 12 segundos por historia de 249 palabras en el hardware de referencia; el throughput escala con el numero de hilos y la generacion de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| ZygAI-Creative-1.5B-v2-ov-int4 | 1.5B | No especificado (entrenado a 1024) | OpenVINO IR INT4 | Apache-2.0 | Especializado en ficcion, optimizado para CPU Intel |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32 768 tokens (segun Qwen) | Safetensors, GGUF comunitario | Apache-2.0 | Modelo generalista; mejor coherencia fuera de ficcion, sin especializacion literaria |
| ZygAI-Creative-7B-ov-int4 | 7B | No especificado | OpenVINO IR INT4 | No indicada en la informacion disponible | Misma familia, mas coherente pero 4x mas lento en CPU (6.1 tok/s) |

La comparacion con el modelo base Qwen2.5-1.5B-Instruct es la mas directa: el ajuste aporta estilo literario y adherencia a instrucciones de oficio, a costa de coherencia factual y de un contexto de entrenamiento reducido. Frente al 7B de la misma familia, el 1.5B sacrifica coherencia por velocidad en CPU.

## Limitaciones y advertencias

- Coherencia debil: las tramas derivan, los hechos se contradicen (el ejemplo documentado de una historia de "50 aniversario" que lo llama "bodas de plata"), el punto de vista se desliza y los finales suelen ser abstractos.
- Puede producir cliches y, ocasionalmente, inventa atribuciones de "fuente" al final de poemas.
- Solo ingles: otros idiomas, como el lituano, no fueron entrenados y rinden notablemente peor.
- Evaluacion basada en cinco prompts: muestra demasiado pequena para conclusiones firmes; debe tratarse como generador de borradores, no como escritor de prosa final.
- No esta ajustado en seguridad mas alla de lo que aporta Qwen2.5-Instruct; no apto para usos criticos.
- El dataset de entrenamiento es sintetico (generado por otro LLM); conviene revisar los terminos upstream antes de uso comercial, aunque la licencia del modelo es Apache-2.0.
- La plantilla de chat incluida conserva el system prompt por defecto de Qwen; es necesario inyectar uno propio para obtener el comportamiento literario esperado.
- El formato OpenVINO IR limita la portabilidad: no se ejecuta directamente en runtimes como llama.cpp u Ollama sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZygAI/ZygAI-Creative-1.5B-v2-ov-int4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Crownelius/Creative-Writing-Gemini3Pro-2700x
- Modelo hermano de 7B: https://huggingface.co/ZygAI/ZygAI-Creative-7B-ov-int4
- Sitio del autor ZygAI: https://zygai.app
- Manikineko.nl: https://manikineko.nl
- ZygHosting: https://zyghosting.online
