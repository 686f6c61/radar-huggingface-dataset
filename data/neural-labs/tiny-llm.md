# Neural-Labs/tiny-llm

## Resumen

Tiny LLM es un modelo de lenguaje de tipo GPT decoder-only, a nivel de caracter, desarrollado por Neural-Labs como proyecto educativo. Con tan solo 824.120 parametros, 4 capas y una anchura de embedding de 128, se entrenó desde cero en aproximadamente 14,5 minutos sobre una CPU de 4 nucleos. No emplea la libreria `transformers`: es una implementacion PyTorch personalizada de unas 60 lineas que se distribuye junto con los pesos.

El modelo resuelve un unico problema muy acotado: generar respuestas de saludo en ingles (hello, how are you, what is your name, thanks, goodbye y similares) dentro de un formato de prompt fijo `User: <mensaje>\nBot:`. Cualquier entrada que no sea un saludo recibe una respuesta con forma de saludo pero sin relacion con la pregunta. Su ventana de contexto es de solo 128 caracteres y su vocabulario de 56 caracteres, limitado al texto de entrenamiento.

Su relevancia es exclusivamente pedagogica: sirve como ejemplo minimo y reproducible de un pipeline completo de entrenamiento de un transformer (tokenizacion a nivel de caracter, dataset sintetico, bucle de entrenamiento con AdamW y decodificacion con temperatura y top-k). No es adecuado como asistente, ni para produccion, ni para tareas de razonamiento, conocimiento factual o instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT, a nivel de caracter |
| Parametros totales | 824.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | no disponible (solo pesos en `model.pt` y `model.safetensors`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Ingles (solo caracteres ASCII presentes en el corpus de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (checkpoint PyTorch con `state_dict`, `chars` y `config`) y `model.safetensors` |

Otros datos tecnicos: 4 capas, 4 cabezas de atencion, embedding de 128 dimensiones, MLP 128 → 512 → 128 con GELU, vocabulario de 56 caracteres, embeddings de token y de posicion aprendidos, pre-layer-norm en cada bloque.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico de estilo GPT, con pre-layer-norm, self-attention causal y un MLP con activacion GELU. La tokenizacion es a nivel de caracter: el vocabulario son los 56 caracteres distintos que aparecen en el texto de entrenamiento, y los caracteres no vistos se descartan en inferencia. Los embeddings de token y de posicion son ambos aprendidos.

El entrenamiento se realizo sobre un dataset sintetico generado por el propio autor: 12.000 intercambios con el formato `User: <mensaje>\nBot: <respuesta>`, construidos a partir de una lista corta de frases de saludo y respuestas escrita a mano. No se uso ningun dataset externo. Se ejecutaron 4.000 pasos con batch de 32, optimizador AdamW, learning rate de 1e-3 con decaimiento coseno, sobre una CPU de 4 nucleos durante 14,5 minutos. La perdida final fue de 0,165 en entrenamiento y 0,170 en validacion, lo que indica que el modelo memoriza practicamente el corpus sin sobreajuste significativo. No se menciona RLHF, DPO ni ninguna tecnica de alineacion o innovacion arquitectonica adicional.

## Capacidades

- Generacion de texto a nivel de caracter, un caracter por paso, en ingles.
- Respuestas a un conjunto cerrado de saludos: hello, how are you, what is your name, thanks, goodbye y variantes similares.
- Decodificacion configurable con temperatura y top-k (el ejemplo de la model card usa temperatura 0,5 y top-k 5).
- Parada de generacion en el primer salto de linea, que marca el final de la linea del bot.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: descarta cualquier caracter fuera de su vocabulario de 56 simbolos.
- No dispone de modo thinking, vision ni audio.
- No mantiene memoria entre mensajes: cada respuesta ve unicamente el ultimo mensaje.

## Casos de uso

- Docencia de transformers desde cero: el modelo y su codigo de 60 lineas permiten recorrer el ciclo completo (dataset, tokenizacion, entrenamiento, decodificacion) en una sola sesion practica de aula.
- Tutorial reproducible en portatil: con 14,5 minutos de entrenamiento en CPU de 4 nucleos, cualquier estudiante puede reentrenarlo y modificar hiperparametros para observar el efecto en la perdida.
- Prueba de concepto de tokenizacion a nivel de caracter: sirve para ilustrar ventajas (vocabulario minimo) y limitaciones (secuencias largas, perdida de caracteres no vistos) frente a tokenizadores BPE.
- Validacion de pipelines de inferencia minimos: util para probar integraciones con `huggingface_hub`, carga de safetensors y scripts de generacion sin depender de `transformers`.
- Demostracion interactiva en navegador: el Space asociado permite mostrar a un publico no tecnico que es un modelo de lenguaje y por que un modelo diminuto falla fuera de su dominio.
- Ejercicio de evaluacion de alucinacion controlada: al responder con saludos a cualquier pregunta, es un caso claro para ensenar a detectar respuestas fuera de distribucion.
- Base para experimentos de ampliacion: punto de partida para escalar capas, contexto o vocabulario y medir el impacto en la perdida de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida: 0,165 en entrenamiento y 0,170 en validacion tras 4.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (824.120 parametros en float32 ocupan unos 3,3 MB, mas el vocabulario y el estado del optimizador no necesario en inferencia).
- GPU recomendadas: no requiere GPU; el autor lo entreno y ejecuta en CPU.
- Cabe en cualquier GPU consumer, e incluso en CPU de 4 nucleos sin problema.
- Opciones de despliegue: script Python propio con PyTorch (unico metodo documentado). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no se carga con `transformers` ni se distribuye en GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo, la generacion de 100 caracteres en CPU es practicamente inmediata.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Carga con transformers | Proposito |
|---|---|---|---|---|---|
| Neural-Labs/tiny-llm | 824.120 | 128 caracteres | MIT | No | Educativo, saludos |
| karpathy/nanoGPT (referencia) | configurable, tipicamente ~10M | configurable | MIT | No | Educativo, from-scratch |
| GPT-2 small | 124M | 1.024 tokens | MIT | Si | Generacion de texto general |
| Modelos de chat actuales (p. ej. familia Llama o Qwen pequenos) | miles de millones | miles de tokens | variable | Si | Asistente general |

La comparacion es solo orientativa: tiny-llm es dos ordenes de magnitud menor que GPT-2 small y no compite en ninguna tarea practica mas alla de la demostracion educativa. No se dispone de datos de benchmarks para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Solo conoce saludos; cualquier otro mensaje recibe una respuesta de saludo sin relacion con la pregunta.
- Trabaja a nivel de caracter y descarta los caracteres no presentes en el entrenamiento (la mayoria de letras no inglesas y emojis).
- No tiene memoria de mensajes anteriores: cada respuesta se genera solo con el ultimo mensaje.
- Es demasiado pequeno para conocer hechos, seguir instrucciones o razonar.
- Contexto de solo 128 caracteres, insuficiente para conversaciones reales.
- Riesgo alto de respuestas irrelevantes o sin sentido fuera del dominio de saludos; no debe desplegarse en produccion ni como atencion al cliente.
- El formato de prompt debe coincidir exactamente con el de entrenamiento (`User: <mensaje>\nBot:`); desviarse degrada aun mas la salida.
- La licencia MIT permite uso comercial, pero el modelo no ofrece ninguna utilidad practica para ello.
- No se han documentado sesgos especificos mas alla de los derivados del corpus sintetico de saludos en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neural-Labs/tiny-llm
- Demo en navegador (Space): https://huggingface.co/spaces/Neural-Labs/Neural-Labs
- Dataset de entrenamiento: https://huggingface.co/datasets/Neural-Labs/tiny-llm-dataset
