# tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, un modelo MoE multimodal de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones de parametros activos, derivado del Qwen/Qwen4-35B-A3B original. La conversion la firma el usuario tuhoiisa y esta optimizada para inferencia en Apple Silicon mediante la libreria mlx-vlm.

El modelo usa una cuantizacion afina de 6 bits con group_size=64 para el language model, mientras que el encoder y el proyector de vision se mantienen en BF16 dentro del propio checkpoint, de modo que no hace falta un fichero mmproj separado. El repositorio ocupa unos 42,9 GiB distribuidos en nueve shards de safetensors, lo que exige al menos 64 GB de memoria unificada, y recomienda 96 GB o mas para contextos largos.

Su relevancia practica esta en ser una opcion local para desarrolladores que trabajan en Mac con chips Apple y necesitan un modelo multimodal con vision y video, capacidades agenticas y de codigo, y con las restricciones de contenido del modelo base eliminadas o reducidas (variante denominada uncensored/heretic). La licencia Apache 2.0 del model base se mantiene en la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del family Qwen4, con encoder de vision y proyector multimodal |
| Parametros totales | ~35.000 millones (35B) segun el identificador del modelo; no se detalla variante |
| Parametros activos | ~3.000 millones (3B) segun el identificador A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine quantization (group_size=64) para el LM; encoder de vision y proyector en BF16 |
| Idiomas soportados | en; el tag language incluye multilingual y el listado concreto menciona en y ja |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (9 shards, ~42,9 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE: un transformer de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste por token frente a un denso del mismo tamano. Ademas del language model incluye un encoder de vision y un proyector multimodal que permiten entrada de imagen y video (pipeline image-text-to-text). En esta conversion concreta, el language model se cuantiza a 6 bits con group_size=64 y el encoder de vision y el proyector permanecen en BF16 sin cuantizar.

La model card no aporta informacion sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion. Tampoco hay detalles de innovaciones tecnicas concretas como decodificacion especulativa o attention lineal. Lo unico documentado es que la ligerisima variante "Uncensored-Heretic-v3" procede de OS-Software y se presenta como una version con menos restricciones de contenido que el Qwen/Qwen4-35B-A3B original, y que esta conversion MLX 6bit la genera tuhoiisa con mlx-vlm.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Razonamiento y modo thinking del family Qwen4, segun los tags reasoning y agentic.
- Generacion de codigo, segun el tag coding.
- Capacidad multimodal: vision y video, entrada de imagen y texto a texto (image-text-to-text).
- Soporte de agentes y flujos de multiples pasos, segun el tag agentic.
- Capacidades multilingues, con ingles y japones listados y tag multilingual.
- Variante uncensored/heretic: el model card no detalla mecanismos concretos, pero la intencion es ofrecer un modelo con menos rechazos o filtros de contenido que el base.
- No se documenta explicitamente tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistentes personales locales en Mac: el modelo se puede desplegar con mlx-vlm, LM Studio u oMLX en Apple Silicon con memoria unificada de 64 GB o mas, para conversaciones privadas sin salida a la nube y con capacidad de entrada de imagen.
- Analisis de imagenes y documentos visuales: en pipelines de extraccion de informacion, el modelo puede recibir una captura o PDF renderizado y responder en texto gracias a su encoder de vision integrado.
- Procesamiento de video y transcripcion visual: el tag de video indica soporte para entrada de video, util en revisiones de material audiovisual o resumen de clips.
- Generacion de codigo asistida: con el tag coding, el modelo sirve para autocompletado, explicacion de fragmentos y refactorizaciones en un IDE local, funcionalidad relevante cuando no se puede enviar codigo a servicios externos.
- Agentes y automatizacion de multiples pasos: el tag agentic permite construir flujos donde el modelo planifica y ejecuta subtareas locales, encadenando razonamiento y llamadas a herramientas del propio entorno.
- Prototipado de investigacion sobre alineacion y seguridad: al ser una variante uncensored, se usa para estudiar comportamiento de modelos con menor filtrado, hacer red-teaming controlado o comparar respuestas frente al Qwen4 base.
- Tareas en japones y contextos multilingues: el listado de idiomas incluye ja, lo que abre uso en soporte o traduccion para mercados japoneses en inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa ~42,9 GiB en 9 shards. La model card recomienda 64 GB+ de memoria unificada, y sugiere 96 GB+ para contextos largos.
- La model card indica explicitamente que la conversion es para Apple Silicon, usando el framework MLX; no se ofrecen recomendaciones para GPU NVIDIA o AMD.
- Cabe en Mac con chip Apple de gama alta: 64 GB de memoria unificada como minimo, 96 GB o mas de forma recomendada. No cabe en consumer GPU con 24 GB o menos al tamano de pesos indicado.
- Opciones de despliegue: mlx-vlm (CLI y libreria Python), LM Studio en modo MLX, oMLX. No se documenta soporte de vLLM, llama.cpp, TGI ni Ollama en la informacion disponible.
- Otras cuantizaciones del mismo autor: 4-bit (~30,0 GiB) y 8-bit (~55,8 GiB).
- Latencia y throughput estimados: no disponibles. Los parametros de muestreo recomendados son temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0 y repeat_penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit | ~35B totales, ~3B activos | no disponible | MLX 6-bit, safetensors | apache-2.0 | Hugging Face, MLX |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | ~35B totales, ~3B activos | no disponible | pesos originales (no MLX) | apache-2.0 | Hugging Face |
| tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit | ~35B totales, ~3B activos | no disponible | MLX 4-bit (~30,0 GiB) | apache-2.0 | Hugging Face |
| tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit | ~35B totales, ~3B activos | no disponible | MLX 8-bit (~55,8 GiB) | apache-2.0 | Hugging Face |

La comparativa directa de rendimiento con otros modelos MoE multimodales similares no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 6 bits: previsible perdida de calidad frente a BF16, no cuantificada en la informacion disponible.
- La variante uncensored/heretic reduce los filtros de contenido; puede producir respuestas inapropiadas o no alineadas en entornos de produccion, y solo deberia desplegarse con moderacion y politicas claras.
- Riesgo de alucinacion propio de los modelos de lenguaje; no hay datos de evaluacion de fiabilidad publicados.
- Contexto maximo no documentado en la model card, lo que impide planificar despliegues con ventanas grandes sin verificarlo antes.
- Idiomas listados de forma parcial (en, ja y tag multilingual): la calidad real en otros idiomas no se puede asumir.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero debe conservarse el aviso de licencia y cumplir las condiciones de redistribucion.
- La model card no detalla pesos de cuantizacion por capa ni mecanismos de vision: el encoder de vision en BF16 incrementa el peso total frente a un modelo puramente textual.
- No hay datos de soporte de tool calling ni de benchmarks; cualquier uso en produccion debe validarse empiericamente antes.
- Exige hardware Apple con memoria unificada elevada; no es viable en equipos con GPU consumer de VRAM limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit
- Modelo base (uncensored): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion 4-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit
- Cuantizacion 8-bit: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-8bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
