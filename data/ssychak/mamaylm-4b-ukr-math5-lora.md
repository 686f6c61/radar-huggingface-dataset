# ssychak/mamaylm-4b-ukr-math5-lora

## Resumen

El modelo `ssychak/mamaylm-4b-ukr-math5-lora` es un adaptador LoRA (QLoRA, 4 bits) entrenado sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un transformer derivado de Gemma 3 con 4.000 millones de parametros orientado a ucraniano. Lo desarrolla el usuario ssychak y su proposito es muy concreto: ensenar al modelo a resolver problemas de matematicas de quinto curso del sistema educativo ucraniano en un formato denominado `tool_cot`, donde el modelo razona brevemente en ucraniano, emite un bloque de codigo Python que calcula la respuesta exacta y termina con la linea `Відповідь: X`.

La relevancia es acotada pero clara: es un ejemplo de adaptacion de bajo coste (87 minutos en una sola T4) para una tarea de dominio muy especifico, con verificacion automatica de las soluciones generadas por un modelo profesor (Qwen3-4B). El adaptador no modifica el modelo base, sino que se carga por encima mediante PEFT, lo que permite reutilizar la infraestructura de inferencia del modelo original.

No se dispone de informacion sobre la longitud de contexto del modelo base en la informacion proporcionada, aunque el entrenamiento se realizo con una longitud maxima de 1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, heredada del modelo base); adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 4B (modelo base); el adaptador LoRA no se especifica en numero de parametros, r=16, alpha=32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length 1024) |
| Tipos de cuantizacion | base 4 bits durante el entrenamiento (QLoRA); pesos del adaptador en fp16; el autor menciona servir los pesos fusionados en float32 con vLLM |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth QLoRA sobre el modelo base cuantizado a 4 bits, con pesos del adaptador en fp16. Los hiperparametros son: r=16, alpha=32, dropout 0.0, modulos `down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj` y `v_proj`; learning rate 2e-4 con schedule coseno y warmup del 3%; 2 epocas; batch efectivo 4 x 4 de acumulacion de gradiente; longitud maxima 1024; perdida solo sobre las respuestas; semilla 42. El entrenamiento completo duro 87 minutos en una unica GPU T4.

Los datos consisten en 1902 ejemplos de entrenamiento correspondientes a 1020 problemas del split de entrenamiento de una competicion (se excluyen las 400 filas de validacion), con hasta 2 soluciones por problema. Las soluciones fueron generadas por Qwen3-4B como modelo profesor (sin modo thinking) y se conservaron solo si pasaban una verificacion estricta: el programa Python se ejecuta y devuelve la respuesta de referencia, la linea de respuesta coincide, estan presentes todos los valores intermedios del dataset, el texto es ucraniano, tiene menos de 700 tokens y no aplica redondeo salvo que el problema lo pida. Se reservaron 101 ejemplos para la curva de perdida.

## Capacidades

- Resolucion de problemas de matematicas de quinto curso en ucraniano en formato `tool_cot`: explicacion breve, bloque Python de calculo exacto y linea final `Відповідь: X`.
- Generacion de codigo Python para calculo aritmetico exacto con `Decimal` y `Fraction`, con redondeo half-up solo cuando el enunciado lo solicita.
- Razonamiento encadenado (chain of thought) de longitud controlada (menos de 700 tokens en las soluciones de entrenamiento).
- Normalizacion del enunciado del problema como paso previo al calculo.
- Capacidades generales del modelo base (generacion de texto, conversacion, instrucciones) potencialmente preservadas, aunque el adaptador esta especializado en la tarea matematica.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ucraniano segun los metadatos del adaptador.

## Casos de uso

- Evaluacion de modelos matematicos en ucraniano: el adaptador sirve como referencia de especializacion sobre Gemma 3 para medir cuanto mejora un LoRA pequeno en una tarea acotada, comparando la precision cot (0.9175) frente a tool_cot (0.9800) sobre el mismo split.
- Generacion de soluciones verificables en entornos educativos: al emitir un programa Python ejecutable, un sistema de correccion automatica puede ejecutar el codigo en un sandbox y comprobar la respuesta sin depender de la salida textual del modelo.
- Construccion de un tutor de matematicas para primaria en ucraniano: el modelo produce explicaciones breves en ucraniano seguidas de un calculo exacto, adecuado para integrarse en una aplicacion de refuerzo escolar.
- Pipeline de datos sinteticos: el adaptador puede generar soluciones en formato `tool_cot` para ampliar datasets de matematicas en ucraniano, con verificacion automatica de la respuesta calculada.
- Prototipado rapido en hardware modesto: al ser un adaptador LoRA sobre un modelo de 4B cuantizable, se puede desplegar en una GPU consumer o en una T4, lo que permite iterar sobre prompts y formatos sin infraestructura dedicada.
- Investigacion sobre destilacion de modelos profesores: documenta un flujo completo de generacion con Qwen3-4B, filtrado por verificacion de ejecucion y entrenamiento QLoRA, replicable para otras asignaturas o idiomas.
- Servicio de inferencia con vLLM: el autor indica que los pesos fusionados pueden servirse con vLLM en float32 sobre T4, lo que permite exponer el modelo como endpoint HTTP para integraciones educativas.

## Benchmarks y rendimiento

Los unicos datos publicados son la validacion sobre las 400 filas del split de entrenamiento, con decodificacion greedy:

| Prompt | Precision |
|---|---|
| cot (normalizacion del enunciado) | 0.9175 |
| tool_cot (normalizacion del enunciado) | 0.9800 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- El entrenamiento se completo en 87 minutos en una unica GPU T4, lo que da una referencia del coste de ajuste.
- Inferencia con el modelo base de 4B en 4 bits: aproximadamente 3-4 GB de VRAM para los pesos, mas overhead de contexto y cache KV; en fp16, alrededor de 8-9 GB.
- GPU recomendadas: T4 (referencia del autor), RTX 3090, RTX 4090, A100 y H100 para mayor throughput; cualquier GPU consumer con al menos 8 GB de VRAM puede ejecutar el modelo cuantizado.
- Opciones de despliegue: PEFT sobre el modelo base, pesos fusionados servidos con vLLM (float32 en T4 segun el autor), y potencialmente llama.cpp u Ollama si se convierten los pesos fusionados a GGUF (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ssychak/mamaylm-4b-ukr-math5-lora | 4B (base) + LoRA | no disponible | Matematicas de 5º curso en ucraniano | gemma | Hugging Face, 0 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Modelo instructivo general en bulgaro/ucraniano (base de este adaptador) | gemma | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | Modelo general con modo thinking, usado como profesor en este entrenamiento | Apache 2.0 (segun el modelo original, no verificado en la informacion) | Hugging Face |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: el adaptador esta entrenado solo para problemas de matematicas de quinto curso en ucraniano; su rendimiento fuera de ese dominio no esta evaluado.
- Volumen de datos limitado: 1902 ejemplos de entrenamiento procedentes de 1020 problemas, lo que puede provocar sobreajuste al estilo y a los tipos de enunciado de la competicion.
- Dependencia de un modelo profesor: las soluciones se generaron con Qwen3-4B y se filtraron por verificacion, pero los errores sistematicos del profesor que pasen los filtros pueden propagarse.
- Riesgo de alucinacion en la explicacion textual aunque la respuesta calculada sea correcta; la verificacion debe basarse en la ejecucion del codigo, no en el texto.
- La licencia `gemma` impone las condiciones de uso de Gemma; es necesario revisar sus restricciones antes de un uso comercial.
- El modelo solo declara soporte de ucraniano; no se garantiza un comportamiento correcto en otros idiomas.
- El adaptador requiere cargar el modelo base y aplicar PEFT, o fusionar los pesos; no es un modelo autonomo.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni pruebas fuera del split de validacion interno.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por terceros.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/ssychak/mamaylm-4b-ukr-math5-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria de carga del adaptador): https://github.com/huggingface/peft
- vLLM (servido de pesos fusionados): https://github.com/vllm-project/vllm
