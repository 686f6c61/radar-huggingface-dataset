# onicai/Julia-1.5-GGUF

## Resumen

Julia-1.5-GGUF es la conversion a formato GGUF del modelo SupersonicLabs/Julia-1.5, un modelo de decision multilingue de 144 millones de parametros basado en arquitectura ModernBERT. La conversion la ha realizado onicai, no Supersonic Labs, y esta pensada para ejecutarse con llama_cpp_canister, una implementacion de llama.cpp que corre sobre la Internet Computer (ICP). El modelo original esta disenado para tareas de clasificacion y decision: dado un estado textual y un conjunto de preguntas con opciones, devuelve la opcion mas probable.

El modelo resuelve el problema de tomar decisiones estructuradas sobre texto (por ejemplo, clasificar la intencion de un mensaje de cliente o decidir si procede un reembolso) dentro de entornos con recursos muy limitados, como contratos inteligentes en la Internet Computer. Su relevancia radica en que permite inferencia determinista y de bajo coste en un canister, con un modelo de 144M de parametros y ventanas de contexto de 1.024 tokens efectivos.

La ficha cubre la version GGUF, que incluye tres cuantizaciones (f32, f16 y Q8_0) con tamanos de 592 MB, 303 MB y 168 MB respectivamente, y que reproduce con alta fidelidad los logits de referencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 144.192.769 (144M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens efectivos (el metadato GGUF indica 8.192, valor del encoder) |
| Tipos de cuantizacion | f32, f16, Q8_0 |
| Idiomas soportados | en, pt, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es ModernBERT, un encoder transformer de 144M de parametros orientado a clasificacion y extraccion de caracteristicas. La tarea principal es de tipo decision: recibe un estado textual y una o varias preguntas con opciones de respuesta, y devuelve puntuaciones o probabilidades sobre cada opcion. El pipeline declarado en el Hub es text-classification.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La conversion a GGUF se realizo con convert_hf_to_gguf.py de llama.cpp (build b13298) a partir de model.safetensors (sha256 f7e9e3ac...d0a26). El convertidor lee las temperaturas de calibracion y la longitud de cabeza desde julia_config.json; como el modelo no los listaba, se anadieron antes de convertir: temperature (choice 0.9669, score 1.0113, noul 1.0449) extraida del tensor temperature de los pesos, y head_max_len 512 desde models.json. La diferencia maxima frente a los logits de referencia del modelo original es de 0.0001 para f32 y f16, y de 0.17 para Q8_0.

## Capacidades

- Clasificacion de texto y toma de decisiones estructurada sobre un estado textual y preguntas con opciones (tipos choice, score y noul).
- Extraccion de caracteristicas (feature-extraction) al ser un encoder ModernBERT.
- Soporte multilingue declarado: ingles, portugues y etiqueta multilingual generica.
- Ejecucion en llama.cpp mediante el endpoint /v1/systemone, que expone la API de decision del modelo.
- Compatibilidad con llama_cpp_canister para despliegue en la Internet Computer.
- Soporte de cuantizacion f32, f16 y Q8_0 con fidelidad verificada frente a los logits de referencia.
- No dispone de generacion de texto libre, tool calling, agentes ni modo thinking; es un modelo de clasificacion, no un LLM generativo.

## Casos de uso

- Atencion al cliente automatizada en entornos descentralizados: el modelo recibe el mensaje del cliente como estado y preguntas como "Should we refund the duplicate charge?" con opciones, y devuelve la decision. Es adecuado porque la ventana de 1.024 tokens cubre conversaciones cortas y el coste de inferencia en canister es bajo.
- Clasificacion de tickets o correos en un canister de Internet Computer: con llama_cpp_canister y la cuantizacion f32 (0.24 B instrucciones por token, 744 MB de heap) se puede clasificar en cadena sin salir del entorno on-chain.
- Enrutado de solicitudes en pipelines de backend: usar el modelo como clasificador previo para decidir si un mensaje va a reembolso, soporte tecnico o escalado, con Q8_0 (168 MB) en servidores con poca memoria.
- Extraccion de caracteristicas para busqueda semantica o clustering: al ser un encoder ModernBERT, sus embeddings pueden alimentar indices vectoriales para documentos en ingles y portugues.
- Moderacion o filtrado de contenido en aplicaciones multilingues: clasificar mensajes como aptos o no aptos mediante preguntas con opciones binarias.
- Validacion de formularios o encuestas en produccion: decidir la categoria de una respuesta de texto libre con latencia baja en CPU, usando f16 (303 MB) o f32 (592 MB) en llama.cpp.
- Prototipado local de sistemas de decision: ejecutar llama-server con -c 2048 -b 2048 -ub 2048 y probar el endpoint /v1/systemone en un portatil sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si aporta mediciones de fidelidad y coste en llama_cpp_canister v0.25.0rc2 sobre un replica local, con un mensaje de 5 preguntas de 396 tokens:

| Fichero | Diferencia maxima vs referencia | Instrucciones por token | Heap tras carga |
|---|---|---|---|
| f32 | 0.0001 | 0.24 B | 744 MB |
| f16 | 0.0001 | 0.73 B | 456 MB |
| Q8_0 | 0.17 | 0.15 B | 321 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta pensado para CPU y para canister. En GPU, f32 ocupa 592 MB de pesos, f16 303 MB y Q8_0 168 MB, mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre es suficiente; no se han publicado pruebas con A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: llama.cpp (llama-server con la API /v1/systemone), llama_cpp_canister v0.25.0rc2 o superior en Internet Computer. No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no se han publicado valores de latencia; el coste en canister es de 0.24 B instrucciones por token con f32, 0.73 B con f16 y 0.15 B con Q8_0.
- Recomendacion del autor: f32 en Internet Computer (f16 cuesta unas 3 veces mas instrucciones); f32 o f16 en llama.cpp local; Q8_0 solo tras validar en datos propios, porque cambia decisiones ajustadas (2 de 5 respuestas distintas frente a f32 en el mensaje de prueba).

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, el propio modelo base SupersonicLabs/Julia-1.5 es la alternativa directa en formato safetensors, con la misma arquitectura, 144M de parametros, contexto efectivo de 1.024 tokens y licencia Apache 2.0; la version GGUF anade compatibilidad con llama.cpp y llama_cpp_canister a cambio de una ligera perdida de fidelidad en Q8_0.

## Limitaciones y advertencias

- La ventana de contexto efectiva es de 1.024 tokens, aunque el metadato GGUF declare 8.192 (valor del encoder). Pregunta, opciones y estado deben caber juntos en 1.024 tokens; el runtime original trunca estados mas largos.
- Q8_0 altera decisiones ajustadas: en la prueba del canister respondio de forma distinta a f32 en 2 de 5 preguntas. Hay que validarlo con datos propios antes de usarlo en produccion.
- No es una release oficial de Supersonic Labs; la conversion la ha hecho onicai. Para capacidades, benchmarks y limites del modelo hay que consultar la model card original.
- Es un modelo de clasificacion/decision, no un LLM generativo: no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- Idiomas declarados: ingles, portugues y multilingual generico; no hay evaluacion publicada de cobertura en castellano.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas en decisiones ambiguas; la fidelidad frente a los logits de referencia es de 0.0001 en f32/f16 y 0.17 en Q8_0.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el modelo base tambien es Apache 2.0.
- En Internet Computer, f16 consume aproximadamente 3 veces mas instrucciones que f32, lo que afecta al coste de ciclo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/onicai/Julia-1.5-GGUF
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1.5
- llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
- llama.cpp: https://github.com/ggml-org/llama.cpp
