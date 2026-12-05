# Slavish123/suvidya-600m

## Resumen

Suvidya-600M es un modelo de razonamiento matematico especializado, desarrollado por el usuario Slavish123 dentro del ecosistema Suvidya, que parte del modelo base Qwen3-0.6B. Su proposito es resolver problemas de matematicas de competicion y de nivel escolar mediante generacion y ejecucion de codigo Python, una tecnica conocida como razonamiento integrado con herramientas (TIR, Tool-Integrated Reasoning). Con aproximadamente 596 millones de parametros, se posiciona como una alternativa ligera y desplegable en hardware modesto.

La relevancia del modelo radica en su enfoque: en lugar de depender unicamente de la generacion de texto para llegar a una solucion numerica, produce codigo que se ejecuta para verificar y calcular resultados, lo que reduce errores aritmeticos en problemas encadenados. El modelo se distribuye en formato GGUF y con un Modelfile para Ollama, lo que facilita su ejecucion local sin infraestructura de GPU de gama alta.

La ficha se basa en la informacion publicada en Hugging Face y en la model card del autor. Los datos de arquitectura interna, composicion exacta del dataset de entrenamiento y detalles del proceso de ajuste no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B); detalles no disponibles |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye artefactos GGUF; niveles concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3-0.6B |
| Dataset de entrenamiento | nvidia/OpenMathInstruct-2 |
| Tamano del repositorio | 1,6 GB |
| Descargas | 261 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3-0.6B, con 596 millones de parametros totales. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni la longitud de contexto nativa del modelo base; estos datos no estan disponibles en la informacion proporcionada.

El ajuste se realizo sobre el dataset nvidia/OpenMathInstruct-2, orientado a problemas matematicos con soluciones verificables, y el autor declara el uso de TIR (Tool-Integrated Reasoning) como estrategia central: el modelo genera codigo Python que se ejecuta para obtener la respuesta final. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Razonamiento matematico con ejecucion de codigo: genera programas Python y utiliza su salida para resolver problemas aritmeticos y algebraicos (TIR).
- Resolucion de problemas de matematicas de competicion (nivel MATH-500) y de nivel escolar (GSM8K).
- Generacion de codigo Python basica, evaluada en HumanEval.
- Razonamiento de sentido comun y preguntas de opcion multiple (evaluado en ARC-Challenge).
- Conversacion multi-turno en formato conversacional (tag `conversational` en Hugging Face).
- Soporte de despliegue via Ollama mediante Modelfile incluido en el repositorio.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta soporte de tool calling generico, agentes multi-paso, vision ni audio.

## Casos de uso

- Tutoria de matematicas escolares: el modelo puede resolver problemas de aritmetica y algebra paso a paso, ejecutando el codigo intermedio para verificar resultados y mostrando el procedimiento al estudiante.
- Generacion de ejercicios con solucion verificada: util en plataformas educativas que necesitan problemas con respuesta comprobable, ya que el flujo TIR permite validar la solucion antes de publicarla.
- Asistente de resolucion de problemas en entornos sin GPU: al caber en cuantizaciones GGUF de menos de 1 GB, puede ejecutarse en portatiles y equipos de bajos recursos mediante Ollama.
- Preprocesamiento de datasets matematicos: puede generar soluciones candidatas con codigo ejecutable para filtrar o anotar corpus de entrenamiento de mayor tamano.
- Prototipado rapido de pipelines TIR: sirve como modelo de referencia barato para validar un entorno de ejecucion de codigo (sandbox, parser de salida, verificador) antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de razonamiento: su tamano reducido permite experimentar con prompts, formatos de salida y estrategias de verificacion con bajo coste computacional.
- Chatbot educativo de refuerzo en ingles: conversaciones multi-turno sobre problemas matematicos, con la limitacion de que solo opera en ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Benchmark | Resultado | Nota |
|---|---|---|
| GSM8K | 62,4 % | Pass@1 con TIR |
| MATH-500 | 34,0 % | Pass@1 con TIR |
| HumanEval | 24,39 % | Pass@1 (Python) |
| ARC-Challenge | 42,41 % | 25-shot; supera al Qwen3-0.6B base |

No se han publicado en la informacion disponible resultados comparativos adicionales ni desgloses por categoria de problema. Los datos proceden exclusivamente del autor y no consta verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en FP16; en torno a 0,4-0,7 GB con cuantizaciones GGUF de 4-8 bits (estimacion a partir del numero de parametros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1050 Ti, RTX 3050, RTX 4060 y superiores; tambien en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: Ollama (soporte oficial via Modelfile), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Suvidya-600M | 596 M | no disponible | 62,4 % (TIR) | 34,0 % (TIR) | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-0.6B (base) | 596 M | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B | 1,5 B | 4 K (tipico de la familia; no confirmado) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con Qwen2.5-Math-1.5B se incluye por categoria (modelo matematico de tamano pequeno), pero los datos de rendimiento de ese modelo no estan disponibles en la informacion proporcionada y no se han incluido cifras no verificadas. El unico punto de comparacion directo documentado por el autor es ARC-Challenge, donde Suvidya-600M supera al Qwen3-0.6B base.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Especializado en matematicas: su rendimiento en tareas generales de lenguaje, redaccion o conocimiento factual sera limitado por su tamano y su ajuste narrow.
- La estrategia TIR requiere un entorno de ejecucion de codigo Python; en produccion es imprescindible aislar el sandbox por riesgo de ejecucion de codigo no confiable.
- Riesgo de alucinacion en la generacion de codigo: el modelo puede producir programas con errores silenciosos que devuelvan resultados incorrectos sin excepcion.
- Los benchmarks publicados proceden del autor y no constan verificaciones independientes; deben tomarse con cautela.
- HumanEval del 24,39 % indica capacidad de programacion muy limitada fuera del contexto matematico.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en problemas largos o conversaciones extensas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B impone sus propias condiciones; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- El repositorio tiene pocas descargas (261) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Slavish123/suvidya-600m
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Cuenta de X del proyecto: https://x.com/suvidya_ai
- Modelfile para Ollama: https://huggingface.co/Slavish123/suvidya-600m/resolve/main/Modelfile
