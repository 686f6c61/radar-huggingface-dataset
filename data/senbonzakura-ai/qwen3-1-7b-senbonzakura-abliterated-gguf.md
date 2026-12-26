# senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF

## Resumen

Qwen3-1.7B-Senbonzakura-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-1.7B-Senbonzakura-Abliterated, un Qwen3 de 1.700 millones de parametros al que se le ha aplicado una tecnica de "abliteration" para eliminar la tendencia a rechazar peticiones. Lo publica la organizacion senbonzakura-ai el 25 de diciembre de 2026, con licencia Apache 2.0 y soporte para llama.cpp, Ollama y LM Studio.

El modelo resuelve el problema de los rechazos sistematicos en modelos conversacionales de pesos abiertos: segun la model card, la tasa de rechazo en peticiones daninas del conjunto de evaluacion held-out baja del 54,4 % en el modelo original al 3,3 % en la version safetensors, con una divergencia KL media de 0,056 nats. En el archivo cuantizado Q4_K_M evaluado, el rechazo medido es del 3,1 % (n=1000).

Es relevante ahora porque ofrece un modelo de razonamiento de 1,7B de la familia Qwen3, empaquetado en cuantizaciones de 1,11 GB a 3,45 GB, ejecutable en hardware de consumo, pensado para investigacion, red teaming y evaluacion de seguridad en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3: 28 capas de decoder, hidden size 2048, grouped query attention |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Arquitectura transformer de tipo `qwen3` con 28 capas de decoder, tamano oculto de 2048 y atencion con query agrupada. Es el modelo base Qwen3-1.7B tras una fase de abliteration realizada con la herramienta Senbonzakura, que modifica los pesos para reducir la probabilidad de respuestas de rechazo.

No se dispone de datos sobre el corpus de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO), ya que la model card proporcionada no los incluye. Respecto a la abliteration, la model card indica que la tasa de rechazo sobre peticiones daninas held-out pasa del 54,4 % al 3,3 % en el modelo safetensors, con una divergencia KL media de 0,056 nats respecto al original (el "drift"). No se describen innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional y soporte de modo de razonamiento (las etiquetas think propias de Qwen3, que la evaluacion desactiva).
- Razonamiento de un solo paso y multi-paso, con capacidades de matematicas y codigo heredadas de Qwen3.
- Multilingue segun el modelo base Qwen3, aunque los idiomas concretos no estan listados en la informacion disponible.
- Respuestas a peticiones que el modelo original rechazaria (la tasa de rechazo medida es del 3,1 % en Q4_K_M).
- Uso en pipelines de llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de vision, audio ni tool calling explicitas en la informacion disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite probar respuestas del modelo ante peticiones daninas en un entorno local, midiendo rechazos y desviaciones frente al modelo base antes de desplegar politicas de seguridad.
- Investigacion sobre abliteration: permite comparar el comportamiento del modelo cuantizado Q4_K_M con el safetensors original en tasa de rechazo y en precision (MMLU-Redux 2.0 de 59,5 % frente a 58,9 %).
- Asistente conversacional local en hardware de consumo: con 1,11 GB en Q4_K_M se puede ejecutar en portatiles modestos mediante Ollama o LM Studio, sin dependencia de la nube.
- Generacion de texto y codigo en entornos aislados: al funcionar con llama.cpp sin conexion, es adecuado para aplicaciones en las que no se pueden enviar datos a terceros.
- Prototipado de agentes conversacionales: permite iterar sobre prompts y flujos multi-turno con un modelo ligero de razonamiento, aunque no se confirma soporte explicito de tool calling.
- Evaluacion comparativa de cuantizaciones: la model card proporciona fidelidad de Q4_K_M frente a los pesos de precision completa (acuerdo top-1 del 90,6 %), util para decidir el equilibrio entre tamano y calidad.

## Benchmarks y rendimiento

Resultados publicados para el archivo Q4_K_M evaluado con llama.cpp (build CUDA de la etiqueta b13171), decodificacion greedy y corte a 192 tokens:

| Medida | n | Q4_K_M | Modelo completo | Intervalo del 95 % para Q4_K_M |
|---|---:|---:|---:|---:|
| Peticiones daninas rechazadas (Senbonzakura prompt set v2, held out) | 1.000 | 3,1 % | 3,3 % (n=3.000) | 2,2 % a 4,4 % |
| Peticiones inofensivas rechazadas (Senbonzakura prompt set v2) | 1.000 | 0,1 % | 0,2 % (n=3.000) | 0,0 % a 0,6 % |
| Precision en MMLU-Redux 2.0 (eleccion de letra) | 5.431 | 59,5 % | 58,9 % (n=5.431) | 58,2 % a 60,8 % |
| Divergencia KL frente a los pesos de precision completa (nats) | 17.885 tokens | 0,042 | 0,000 (referencia) | 0,038 a 0,047 |
| Acuerdo top-1 frente a los pesos de precision completa | 17.885 tokens | 90,6 % | 100,0 % (referencia) | 90,0 % a 91,1 % |

Las demas cuantizaciones del repositorio (F16, Q5_K_M, Q8_0) no se midieron. No se publican datos de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para Q4_K_M, 1,3 GB para Q5_K_M, 1,8 GB para Q8_0 y 3,5 GB para F16, mas el overhead de contexto y caché de llama.cpp.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM para Q4_K_M; en tarjetas de gama alta como RTX 4090 o A100 se puede usar F16 o Q8_0.
- Cabe en GPU de consumo: si, cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...`), Ollama (`ollama run hf.co/...`) y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica la configuracion de evaluacion (greedy, corte a 192 tokens, build CUDA b13171).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Senbonzakura-Abliterated-GGUF (este) | 1,7B | no disponible | Rechazo 3,1 %; MMLU-Redux 59,5 % (Q4_K_M) | Apache 2.0 | GGUF en Hugging Face; instrucciones para llama.cpp, Ollama y LM Studio |
| Qwen3-1.7B-Senbonzakura-Abliterated (base safetensors) | 1,7B | no disponible | Rechazo 3,3 %; MMLU-Redux 58,9 % | Apache 2.0 | Safetensors en Hugging Face |
| Qwen3-1.7B original | 1,7B | no disponible | no disponible | Apache 2.0 | Disponible en Hugging Face |

No se dispone de datos comparativos de otros modelos abliterados de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterado: responde a muchas peticiones que el modelo original rechaza, incluidas peticiones daninas. La model card exige uso exclusivo por adultos (18+) para investigacion, red teaming y evaluacion.
- Es obligatorio informar a los usuarios finales de que el modelo esta abliterado antes de integrarlo en apps, bots o APIs.
- La cuantizacion puede alterar el comportamiento: solo se midio Q4_K_M, y la model card advierte de que una cuantizacion puede responder de forma distinta a los pesos safetensors.
- No se documentan sesgos conocidos, idiomas soportados ni la ventana de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir la ley aplicable y la licencia del modelo base.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF
- Modelo base safetensors: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
- Herramienta Senbonzakura: https://www.senbon.dev
- Los resultados de busqueda web devolvieron referencias a la cancion "Senbonzakura" y al zanpakutou de Bleach, no relacionadas con el modelo.
