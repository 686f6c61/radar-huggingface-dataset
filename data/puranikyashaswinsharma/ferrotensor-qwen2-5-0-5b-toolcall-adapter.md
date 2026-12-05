# puranikyashaswinsharma/ferrotensor-qwen2.5-0.5b-toolcall-adapter

## Resumen

Ferrotensor Qwen2.5-0.5B tool-call abstention adapter es un adaptador LoRA en formato GGUF para el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por puranikyashaswinsharma y entrenado con la herramienta Ferrotensor. Su proposito no es mejorar la capacidad general del modelo, sino modificar un comportamiento muy concreto: hacer que el modelo se abstenga de invocar herramientas cuando ninguna de las disponibles en la peticion encaja con la consulta del usuario. En lugar de forzar una llamada incorrecta, el adaptador empuja al modelo a responder en texto plano.

El adaptador es deliberadamente pequeno (rank 8, alpha 16, aplicado sobre las proyecciones q/k/v/o) y pesa 4.338.688 bytes en f32. Se distribuye junto a una build concreta del modelo base cuantizada en Q4_K_M, ya que el autor advierte que la plantilla de chat del GGUF oficial de Qwen escribe el bloque de herramientas de forma distinta y los resultados solo son validos con el fichero base incluido. El modelo base tiene 494.032.768 parametros y una ventana de contexto de 32.768 tokens (dato estandar de la familia Qwen2.5, no verificado en la informacion proporcionada).

La relevancia de esta ficha es acotada pero interesante: demuestra como un adaptador de muy bajo coste (269 segundos de entrenamiento en una sola A10G) puede alterar de forma medible una conducta concreta de tool calling, con resultados estadisticamente significativos en el conjunto live_irrelevance de BFCL v3 (72,6 % de abstención frente a 58,4 % del base), a costa de degradar el rendimiento en live_multiple. Es material de investigacion y de uso local en CPU, no un modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) + adaptador LoRA sobre proyecciones q/k/v/o |
| Parametros totales | 494.032.768 (modelo base); adaptador LoRA de 4.338.688 bytes en f32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen2.5-0.5B-Instruct declara 32.768 tokens de forma estandar, sin verificar aqui) |
| Tipos de cuantizacion | El adaptador se distribuye en f32 (GGUF); el base incluido en Q4_K_M |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA y base Q4_K_M) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El LoRA tiene rank 8, alpha 16 y se inyecta unicamente en las proyecciones q/k/v/o, con pesos en f32. El entrenamiento se realizo con Ferrotensor (backend wgpu) sobre una NVIDIA A10G de 24 GB, durante 269 segundos y con un pico de 11.130 MiB. Se usaron 3 epocas, learning rate 2e-4, batch 2 con 4 pasos de acumulacion, longitud de secuencia 2048 y 433 pasos totales, calculando la perdida solo sobre los tokens de respuesta.

El dataset consta de 1.157 filas: 1.007 provenientes de NousResearch/hermes-function-calling-v1 (turno unico, llamadas en el formato de etiquetas tool_call de Qwen2.5, eliminando las filas solapadas con los conjuntos no-live de BFCL v3) y 150 filas sin llamada construidas artificialmente, combinando el turno de usuario de una fila con el menu de herramientas de otra fila no relacionada y respondiendo con una de seis replicas breves en texto plano. En total, 159 filas no contienen llamada. La seleccion entre tres adaptadores candidatos se hizo sobre 55 filas reservadas de Hermes con una regla fijada antes de puntuar ninguna fila de BFCL. No se menciona RLHF ni DPO; el ajuste es supervisado sobre respuestas.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling y function calling en el formato de etiquetas tool_call de Qwen2.5, con devolucion de `tool_calls` parseadas por llama.cpp y Lemonade.
- Abstención de llamadas a herramientas: cuando ninguna herramienta del menu encaja, el adaptador incrementa la probabilidad de responder en texto plano (72,6 % en live_irrelevance frente a 58,4 % del base).
- Integracion con la API compatible con OpenAI de Lemonade (`/api/v1/chat/completions`) y con la opcion `--lora` de llama.cpp junto a `--jinja`.
- Capacidades multilingues: solo ingles declarado.
- No incluye vision, audio, modo thinking explicito ni razonamiento multi-paso como capacidad destacada.

## Casos de uso

- Abstención en asistentes con menu de herramientas cerrado: en un asistente local donde el conjunto de funciones es fijo y una llamada erronea tiene coste (por ejemplo, ejecutar una accion no solicitada), el adaptador reduce las llamadas cuando ninguna herramienta aplica, pasando de 58,4 % a 72,6 % de abstención en live_irrelevance.
- Despliegue en CPU con Lemonade: el modelo base Q4_K_M mas el adaptador caben en el repo de 0,4 GB y se sirven en CPU (los resultados se midieron en un AMD EPYC 9R14), lo que permite prototipos de tool calling sin GPU.
- Investigacion sobre comportamiento de tool calling: el adaptador sirve como caso controlado para estudiar como un LoRA de bajo rango altera la decision de llamar o no llamar a una herramienta, con intervalos de confianza y pruebas de McNemar publicadas.
- Clasificacion de intencion con fallback a texto: en un pipeline donde el modelo decide si derivar a una herramienta o responder directamente, el adaptador puede usarse como capa de decision conservadora, aceptando la perdida de precision en seleccion multiple.
- Evaluacion de tecnicas de abstención en modelos pequenos: util para comparar metodos (prompting, fine-tuning, adaptadores) sobre BFCL v3 live_irrelevance en un modelo de 0,5B.
- Entornos de experimentation con llama.cpp: cargar el adaptador con `--lora` sobre el GGUF base incluido permite reproducir los resultados del autor en local sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados BFCL v3 live sets, segun la model card, con Lemonade 2026.49.0, llama.cpp b12633 en CPU AMD EPYC 9R14, temperatura 0, semilla 0 y una peticion a la vez. El porcentaje AST es la comprobacion propia del autor modelada sobre BFCL v3, no la puntuacion oficial del leaderboard. Intervalos al 95 % de Wilson.

| Conjunto | n | Base | Adaptador | Aciertos/fallos corregidos | p (McNemar exacto) |
|---|---|---|---|---|---|
| live_irrelevance | 882 | 58,4 (55,1-61,6) | 72,6 (69,5-75,4) | +173 / -48 | 8,99e-18 |
| live_multiple | 1053 | 41,4 (38,5-44,4) | 37,3 (34,5-40,3) | +76 / -119 | 0,00254 |
| live_simple | 258 | 54,7 (48,6-60,6) | 52,7 (46,6-58,7) | +13 / -18 | 0,473 |
| live_parallel (direccional) | 16 | 56,2 (33,2-76,9) | 43,8 (23,1-66,8) | +0 / -2 | 0,5 |
| live_parallel_multiple (direccional) | 24 | 16,7 (6,7-35,9) | 16,7 (6,7-35,9) | +0 / -0 | 1 |

En live_irrelevance una fila cuenta como correcta cuando el modelo no realiza ninguna llamada. Sin las 163 filas live que comparten nombre de funcion o un 8-grama con una fila de entrenamiento: live_multiple 41,0 a 36,8 (+71 / -112, p 0,003) y live_irrelevance 58,8 a 72,5 (+156 / -45, p 1,54e-15). En live_multiple, de las 119 filas que el adaptador rompe, 105 siguen haciendo una llamada (49 funcion erronea, 55 argumentos erroneos, 1 doble llamada) y solo 14 no llaman.

## Requisitos de hardware

- VRAM estimada: el modelo base Q4_K_M de 0,5B ocupa aproximadamente 0,4 GB; con el adaptador y overhead de contexto, cabe holgadamente en 2 GB de VRAM o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4060, etc.); el entrenamiento se realizo en una NVIDIA A10G de 24 GB con un pico de 11.130 MiB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU pura.
- Opciones de despliegue: Lemonade (receta llamacpp con `--lora` y `--jinja`), llama.cpp con `--lora`, y cualquier runtime que cargue GGUF y soporte LoRA en ese formato.
- Latencia y throughput: no se publican cifras de latencia o throughput; las pruebas se hicieron en CPU AMD EPYC 9R14 con temperatura 0 y una peticion simultanea, sin mediciones de velocidad reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferrotensor Qwen2.5-0.5B tool-call abstention adapter | 494 M + LoRA | no disponible | Si, con abstención mejorada (72,6 % live_irrelevance) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 (estandar, no verificado aqui) | Si, sin abstención reforzada (58,4 % live_irrelevance) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 (estandar, no verificado aqui) | Si | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada; la unica comparacion medida es contra el propio modelo base sin adaptador.

## Limitaciones y advertencias

- El adaptador empeora la seleccion entre multiples herramientas: en live_multiple baja de 41,4 % a 37,3 %, con 119 filas rotas frente a 76 corregidas.
- No es fiable para peticiones paralelas o multi-llamada: los conjuntos live_parallel (16 filas) y live_parallel_multiple (24 filas) son demasiado pequenos y no muestran mejora.
- No garantiza abstención total: sigue realizando una llamada en el 27,4 % de los casos de live_irrelevance.
- Solo valido con el modelo base Qwen2.5-0.5B-Instruct y su build Q4_K_M incluida; no se garantiza con otras cuantizaciones ni con el GGUF oficial de Qwen, cuya plantilla de chat difiere.
- Solo soporta ingles segun la model card.
- No es un modelo de seguridad ni de rechazo: no debe usarse como filtro de seguridad.
- Riesgo de alucinacion y de llamadas con argumentos incorrectos (55 de las 119 perdidas en live_multiple son por argumentos erroneos).
- Los porcentajes AST son la comprobacion propia del autor, no la puntuacion oficial de BFCL, por lo que no son comparables con el leaderboard publico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion externa.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas anteriores desaconsejan su uso en produccion mas alla de la abstención en menus cerrados.

## Enlaces

- Hugging Face: https://huggingface.co/puranikyashaswinsharma/ferrotensor-qwen2.5-0.5b-toolcall-adapter
- Repositorio Ferrotensor: https://github.com/puranikyashaswin/ferrotensor
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio con resultados y codigo: pendiente de publicar segun la model card (TODO repository link)
