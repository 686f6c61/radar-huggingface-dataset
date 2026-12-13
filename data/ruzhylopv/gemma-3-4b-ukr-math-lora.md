# ruzhylopv/gemma-3-4b-ukr-math-lora

## Resumen

Gemma-3-4B-ukr-math-lora es un adaptador LoRA publicado por el usuario ruzhylopv sobre el modelo base google/gemma-3-4b-it. Su proposito es resolver problemas de matematicas de quinto curso del sistema educativo ucraniano mediante la generacion de un plan breve seguido de codigo Python que almacena el resultado en una variable llamada `answer`. El adaptador se desarrollo como entrega para la tarea 4 del curso UCU AI 2026.

El modelo base, Gemma 3 4B IT, es un transformer decoder-only de Google con 4.000 millones de parametros y ventana de contexto de 128.000 tokens, publicado bajo licencia Gemma. El adaptador no modifica la arquitectura: anade matrices de bajo rango (rango 64, alpha 128) sobre las proyecciones de atencion y MLP del modelo de lenguaje, con un peso total de repositorio de aproximadamente 0,5 GB.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, entrenado sobre un conjunto de datos pequeno (1.220 problemas) y evaluado en una particion de validacion que, segun el propio autor, comparte enunciados con el conjunto de entrenamiento en 282 de 306 casos. Es util como referencia metodologica de fine-tuning LoRA para tareas de razonamiento matematico con ejecucion de codigo, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B IT) |
| Parametros totales | No disponible para el adaptador; modelo base con 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion; el modelo base Gemma 3 4B IT soporta 128.000 tokens |
| Tipos de cuantizacion | El adaptador se entrena y publica en bfloat16 sin cuantizacion; no se documentan variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 64, alpha 128 y dropout 0,05 sobre las proyecciones de atencion y MLP del modelo de lenguaje de Gemma 3 4B IT. El entrenamiento se realizo en bfloat16 sin cuantizacion, con AdamW, learning rate 2e-4, schedule coseno con 3 % de warmup, batch de 16 y dos epocas sobre 4 GPUs GH200 usando PyTorch Lightning. La perdida es entropia cruzada calculada unicamente sobre los tokens de la solucion, y se selecciono el checkpoint con menor perdida de holdout (0,150).

Los datos de entrenamiento proceden de 1.220 problemas del `train.csv` de la competicion. Las soluciones se generaron de forma sintetica con Qwen3-4B en modo no-thinking: cuatro programas Python por problema con temperatura 0,7, top-p 0,8 y top-k 20. Tras ejecutar el codigo y conservar solo las soluciones que coincidian con la respuesta de referencia, quedaron 4.606 de 4.880 programas; tras eliminar duplicados y limitar a dos soluciones por problema, el conjunto final consta de 2.209 ejemplos de entrenamiento (1.144 problemas) y 118 ejemplos de holdout (60 problemas). La innovacion metodologica principal es el filtrado por ejecucion: solo se entrena con codigo que produce la respuesta correcta al ejecutarse.

## Capacidades

- Generacion de texto en ucraniano orientada a la resolucion de problemas matematicos de nivel de quinto curso.
- Razonamiento estructurado en dos fases: plan breve en lenguaje natural y codigo Python ejecutable.
- Generacion de codigo Python que almacena el resultado final en la variable `answer`.
- Ejecucion verificable: la respuesta se obtiene ejecutando el codigo generado, lo que permite comprobacion automatica.
- No se documenta soporte de tool calling ni function calling nativo mas alla de la generacion de codigo.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del patron plan-codigo.
- Capacidades multilingues limitadas al ucraniano segun la model card; el modelo base soporta mas idiomas, pero el adaptador no fue entrenado para ellos.
- No se documenta modo thinking, vision ni audio en el adaptador (aunque Gemma 3 4B IT base es multimodal, el adaptador se aplica al modelo de lenguaje).

## Casos de uso

- Evaluacion de metodos de fine-tuning LoRA: el adaptador sirve como referencia reproducible de un pipeline completo (generacion sintetica de soluciones, filtrado por ejecucion, entrenamiento PEFT) para investigadores que quieran replicar la metodologia en otros dominios.
- Generacion de soluciones verificables en entornos educativos: el patron plan-codigo-`answer` permite corregir automaticamente ejercicios de matematicas ejecutando el codigo en un sandbox, sin necesidad de un juez humano.
- Prototipado de tutores de matematicas en ucraniano: con 4.000 millones de parametros el modelo base cabe en GPUs de consumo, lo que facilita desplegar un prototipo de asistente educativo local para problemas de primaria.
- Investigacion sobre sesgo de contaminacion de datos: el propio autor documenta que 282 de 306 problemas de validacion comparten enunciado con el entrenamiento, lo que convierte este adaptador en un caso de estudio util sobre como evaluar (y no evaluar) modelos de razonamiento.
- Generacion de datos sinteticos de matematicas: el pipeline de Qwen3-4B con filtrado por ejecucion puede reutilizarse para crear corpus de problemas resueltos en otros idiomas o niveles educativos.
- Benchmark interno de adaptadores LoRA: comparar este adaptador frente a otros fine-tunings sobre Gemma 3 4B IT en tareas de codigo y matematicas permite medir el coste/beneficio de PEFT frente a full fine-tuning.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una particion fija de validacion de 306 problemas, decodificacion greedy y ejecucion del codigo generado:

| Modelo | Precision |
|---|---|
| Gemma-3-4B-it, mejor prompt | 90,2 % |
| Este adaptador | 100,0 % (306/306) |

Advertencia del propio autor: en 282 de los 306 problemas de validacion existe un problema con el mismo enunciado pero numeros distintos en el conjunto de entrenamiento, por lo que la metrica mide principalmente precision sobre tipos de problema ya vistos. No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B IT en bfloat16 requiere aproximadamente 8-9 GB de VRAM; el adaptador anade un peso de repositorio de 0,5 GB que se fusiona o se carga en memoria adicional.
- GPU recomendadas: A100, H100 o GH200 para entrenamiento (el autor uso 4 GH200); para inferencia basta una RTX 4090 (24 GB) o incluso una RTX 3090/4080 con margen.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM en bfloat16; con cuantizacion 8 bits o 4 bits del modelo base cabria en GPUs de 8 GB, aunque no se documentan adaptadores cuantizados.
- Opciones de despliegue: transformers + PEFT (documentado en la model card), vLLM y TGI tras fusionar el adaptador con el modelo base; llama.cpp/Ollama requeririan convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruzhylopv/gemma-3-4b-ukr-math-lora | 4B (base) + LoRA r64 | No disponible (base 128k) | LoRA para matematicas en ucraniano | Gemma | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | 4B | 128.000 tokens | Modelo base multimodal instruct | Gemma | Hugging Face (ampliamente usado) |
| Qwen3-4B | 4B | No disponible en la informacion | Modelo instruct generalista, usado para generar las soluciones sinteticas | Apache 2.0 (segun informacion publica de Qwen) | Hugging Face |

La comparativa con modelos especializados en matematicas en ucraniano no esta disponible: no se han identificado alternativas publicas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Contaminacion de datos: 282 de los 306 problemas de validacion comparten enunciado con el entrenamiento, por lo que la precision del 100 % no es representativa de generalizacion a problemas nuevos.
- Tamano de datos reducido: 1.144 problemas unicos de entrenamiento, lo que limita la cobertura de tipos de problema y aumenta el riesgo de sobreajuste.
- Riesgo de alucinacion: el modelo puede generar codigo Python sintacticamente valido pero incorrecto; es imprescindible ejecutarlo en un sandbox y validar la salida.
- Ambito idiomatico restringido: entrenado solo en ucraniano; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Nivel educativo acotado: disenado para matematicas de quinto curso; no se ha evaluado en niveles superiores ni en otras materias.
- Restricciones de licencia: hereda la licencia Gemma del modelo base, que impone condiciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de un uso en produccion.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin soporte de la comunidad ni mantenimiento documentado.
- Sin benchmarks estandar: no hay resultados en MMLU, GSM8K ni HumanEval que permitan comparar con otros adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruzhylopv/gemma-3-4b-ukr-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio del curso (referenciado en la model card como `src/common.py`): no disponible como URL directa en la informacion proporcionada
- Paper o blog del adaptador: no disponible
- Demo: no disponible
