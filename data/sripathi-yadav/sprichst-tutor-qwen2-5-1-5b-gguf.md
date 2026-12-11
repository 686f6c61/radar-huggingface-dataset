# sripathi-yadav/sprichst-tutor-qwen2.5-1.5b-gguf

## Resumen

Sprichst German tutor es un modelo de 1.500 millones de parametros derivado de Qwen2.5-1.5B-Instruct, desarrollado por el autor independiente sripathi-yadav para la aplicacion de aprendizaje de aleman Sprichst. Se trata de un fine-tune LoRA fusionado en los pesos base y cuantizado a Q4_K_M en formato GGUF para su ejecucion en llama.cpp, pensado para inferencia en dispositivo (on-device) dentro de la propia aplicacion movil.

El modelo resuelve tres tareas concretas de un tutor de idiomas: correccion de frases en aleman escritas por el alumno (articulos, terminaciones verbales, ortografia, mayusculas y orden de palabras), conversacion tutorizada con respuesta breve en aleman sencillo y una pregunta de seguimiento, y traduccion aleman-ingles. Cada respuesta se emite como JSON con el esquema que solicita la aplicacion, lo que facilita su integracion en un pipeline estructurado.

Su relevancia es acotada pero clara: demuestra que un modelo de 1,5B parametros, con un fine-tune LoRA pequeno (unos 5.300 ejemplos) y cuantizacion de 4 bits, puede superar ampliamente al modelo base en una tarea vertical especifica, manteniendo la licencia Apache 2.0 y un coste de inferencia minimo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA fusionado |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE. Sobre esa base se aplico un fine-tune QLoRA con rango r=16, alpha=16 y adaptadores en todas las capas lineales, durante 2 epocas y calculando la perdida unicamente sobre las respuestas (no sobre los prompts). Posteriormente el adaptador se fusiono en los pesos base y el resultado se cuantizo a Q4_K_M para llama.cpp.

El conjunto de entrenamiento consta de aproximadamente 5.300 ejemplos construidos a partir del contenido del curso de Sprichst: frases del curso dejadas intactas o con un error inyectado y su correccion conocida, pares de frases del curso para traduccion y conversaciones de tutor escritas a mano. El objetivo del diseno es ensenar al modelo a no tocar frases correctas y a corregir solo errores reales, algo que el modelo base hacia mal con frecuencia. No se menciona uso de RLHF ni DPO; el ajuste es supervisado.

## Capacidades

- Correccion gramatical de frases en aleman: detecta errores de articulos, terminaciones verbales, ortografia, mayusculas y orden de palabras, y devuelve una explicacion breve en ingles junto con una pregunta de seguimiento.
- Conversacion tutorizada: corrige el mensaje del alumno, responde en aleman sencillo y plantea una nueva pregunta de seguimiento.
- Traduccion bidireccional aleman-ingles.
- Salida estructurada en JSON conforme al esquema que solicita la aplicacion.
- Inferencia en dispositivo mediante llama.cpp con cuantizacion de 4 bits.
- Capacidades multilingues limitadas a aleman e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Correccion de ejercicios de escritura en una app de aleman: el modelo recibe la frase del alumno y devuelve el JSON con la correccion, la explicacion en ingles y una pregunta de seguimiento, integrado en la interfaz de la aplicacion Sprichst.
- Chat de practica conversacional: gestiona turnos de conversacion en aleman sencillo, corrigiendo cada mensaje y manteniendo el hilo con preguntas nuevas, adecuado por su bajo coste y su latencia en dispositivo.
- Traduccion de apoyo aleman-ingles dentro de la app: traduce frases del curso y las producciones del alumno para que el estudiante comprenda el significado sin salir de la aplicacion.
- Funcionamiento sin conexion: al ser un GGUF Q4_K_M de 1,5B, puede ejecutarse en el propio dispositivo movil, lo que permite practicar en modo avion o sin red.
- Prototipado rapido de tutores de idiomas: sirve como referencia de como un LoRA pequeno sobre un modelo de 1,5B puede especializarse en una tarea vertical con pocos datos.
- Evaluacion de pipelines de salida estructurada: util para probar integraciones de JSON schema con llama.cpp y medir la robustez del formateo en modelos pequenos.
- Despliegue de bajo coste en servidores modestos: si se prefiere inferencia en servidor en lugar de en dispositivo, un unico nodo con GPU de consumo puede atender varias sesiones concurrentes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test reservado (frases no vistas en entrenamiento), con salida JSON schema y temperatura 0,2:

| Metrica | Qwen2.5 1.5B Instruct | Sprichst tutor |
|---|---|---|
| Frases correctas modificadas por error (menor es mejor) | 52,0% | 1,3% |
| Errores corregidos exactamente | 50,3% | 83,0% |
| chrF de traduccion | 67,9 | 74,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,1-1,5 GB con cuantizacion Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU. Para servidor, una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4090, etc.) y en dispositivos moviles de gama media-alta.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no son la opcion natural para este artefacto GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de decenas de milisegundos por token en GPU de consumo y de unos pocos cientos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sprichst tutor (este modelo) | 1,5B | No disponible | Tutor de aleman (correccion, chat, traduccion) | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Proposito general, instrucciones | Apache 2.0 | Safetensors y GGUF |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Proposito general, instrucciones | Apache 2.0 (Qwen license para algunos tamanos) | Safetensors y GGUF |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Proposito general, instrucciones | Llama 3.2 Community License | Safetensors y GGUF |

En la tarea concreta de correccion de aleman, el autor reporta que este modelo supera ampliamente a su base (83,0% frente a 50,3% de errores corregidos exactamente y 1,3% frente a 52,0% de frases correctas alteradas). No hay comparaciones publicadas con Llama 3.2 1B ni con Qwen2.5-3B en esta tarea.

## Limitaciones y advertencias

- Un modelo de 1,5B sigue cometiendo errores, especialmente con palabras poco frecuentes y ortografia; el propio autor lo describe como ayuda de practica y no como autoridad en gramatica alemana.
- El entrenamiento se limita al contenido del curso de Sprichst, por lo que el vocabulario y los dominios cubiertos son acotados.
- Solo soporta aleman e ingles; no se ha entrenado para otros idiomas.
- La longitud de contexto efectiva no esta documentada por el autor; conviene no asumir la ventana completa del modelo base.
- Riesgo de alucinacion en explicaciones gramaticales fuera del dominio del curso.
- No hay datos publicados sobre sesgos; al derivar de Qwen2.5, hereda los sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen2.5 (Copyright Alibaba Cloud, equipo Qwen) y citar la autoria correspondiente.
- El modelo esta disenado para emitir JSON con un esquema concreto; fuera de ese formato su comportamiento puede degradarse.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sripathi-yadav/sprichst-tutor-qwen2.5-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Aplicacion Sprichst: https://sprichst.app
