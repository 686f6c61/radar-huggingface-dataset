# noMushroom/samrpo-table6_adaptive-gdpo_s45

## Resumen

samrpo-table6_adaptive-gdpo_s45 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (presumiblemente un metodo de optimizacion de politicas con multiples recompensas para razonamiento). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parametros (unos 7,6 mil millones) basado en la arquitectura Qwen2, y se ha afinado mediante aprendizaje por refuerzo con el metodo GDPO sobre el dataset DeepScaleR-Preview.

El objetivo del entrenamiento es el razonamiento matematico con control de longitud: la recompensa combina correccion de la respuesta con una penalizacion cuadratica de longitud en la ventana de 1024 a 2048 tokens, de modo que el modelo aprende a resolver problemas con cadenas de razonamiento mas cortas sin perder acierto. Es relevante para quienes investigan RL aplicado a modelos de razonamiento y quieren reproducir o comparar variantes de entrenamiento con recompensas multiples.

Se trata de un artefacto de investigacion (0 descargas, 0 likes en el momento de la consulta), no de un modelo listo para produccion: no hay model card extendida, ni idiomas declarados, ni documentacion sobre sesgos o limitaciones. Aun asi, publica resultados de evaluacion externa en cuatro benchmarks de matematicas y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), base DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de respuesta en evaluacion: 4096 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base DeepSeek-R1-Distill-Qwen-7B: un transformer decoder-only denso de la familia Qwen2 con unos 7,6 mil millones de parametros. No se trata de un modelo MoE ni hibrido; no hay innovaciones de atencion declaradas en la informacion disponible. Los pesos se publican en float32, lo que explica el tamano del repositorio (30,5 GB) frente a los aproximadamente 15 GB que ocuparian en bfloat16.

El entrenamiento es de aprendizaje por refuerzo (metodo GDPO) con multiples recompensas: correccion de la respuesta y una recompensa cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens. La politica se entreno durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de respuesta de 4096 tokens. La semilla de entrenamiento fue 45. Este checkpoint corresponde a la configuracion `samrpo/configs/table6_adaptive.yaml` del codigo de los autores y aparece en las Tablas 4 y 6 y en las Figuras 2-3 del trabajo. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su nombre.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, heredado del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con cadenas de razonamiento de longitud controlada (media de 392 a 633 tokens segun benchmark).
- Generacion de codigo basica, como capacidad heredada del modelo base; no se ha evaluado en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo produce cadenas de razonamiento largas, pero no hay evidencia de uso agentico.
- Capacidades multilingues: no declaradas; los idiomas soportados figuran como no disponibles.
- Modo thinking: el modelo base emplea etiquetas think para el razonamiento; no se confirma que este checkpoint las mantenga, aunque es de esperar por herencia.

## Casos de uso

- Investigacion en RL con recompensas multiples: reproducir el experimento SA-MRPO con la configuracion `table6_adaptive.yaml` y comparar frente a otras semillas y variantes del mismo estudio.
- Estudio de control de longitud en razonamiento: analizar como la recompensa cuadratica en la ventana 1024-2048 tokens reduce la media de tokens de respuesta (498 de media en la evaluacion) manteniendo precision.
- Evaluacion comparativa de destilados de R1: usar el modelo como punto de referencia en benchmarks de matematicas (AIME24, AMC23, MATH500, Minerva) frente al modelo base sin RL.
- Generacion de soluciones matematicas con presupuesto de tokens ajustado: en entornos donde el coste por token importa, el modelo tiende a respuestas mas cortas que un R1-Distill estandar.
- Fine-tuning posterior o ablaciones: al estar en float32 y con licencia MIT, sirve como punto de partida para experimentos de RL adicionales o destilacion.
- Docencia y demostraciones de razonamiento: ejemplos de cadenas de razonamiento matematico en charlas o cursos sobre RL aplicado a LLM.

## Benchmarks y rendimiento

Resultados publicados en la model card, decodificacion greedy con limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 26,67 | 633 |
| AMC23 | 83 | 50,60 | 550 |
| MATH500 | 500 | 71,20 | 415 |
| Minerva | 272 | 26,47 | 392 |
| Media | | 43,73 | 498 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base ni frente a otras variantes del mismo estudio.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPU de 40 GB o mas (A100 40GB, A100 80GB, H100).
- En bfloat16 (reconvertido por el usuario): unos 15,3 GB de pesos; cabe en una RTX 4090 (24 GB) o L40S con margen limitado.
- En cuantizacion de 8 bits: unos 8 GB; en 4 bits: unos 4 GB, lo que permite ejecucion en GPUs consumer de 8-12 GB (RTX 3060 12GB, RTX 4070). No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ) en el repositorio.
- Opciones de despliegue: transformers (soporte nativo, `device_map="auto"`), text-generation-inference (el tag `endpoints_compatible` esta presente), y previsiblemente vLLM y llama.cpp tras conversion, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia cualitativa, el modelo genera respuestas medias de 392-633 tokens en los benchmarks, lo que reduce el coste de inferencia frente a cadenas de razonamiento mas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media en los 4 benchmarks | Licencia |
|---|---|---|---|---|
| samrpo-table6_adaptive-gdpo_s45 | 7,6 B | no disponible | 43,73 % | MIT |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | no disponible en la informacion | no disponible | MIT |
| Qwen2.5-7B-Instruct | 7,6 B | no disponible en la informacion | no disponible | Apache 2.0 |

No se dispone de resultados de benchmarks del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible. La unica diferencia verificable es que este checkpoint incorpora el ajuste por RL con control de longitud descrito.

## Limitaciones y advertencias

- Artefacto de investigacion sin validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Model card minima: no se documentan sesgos, idiomas, contexto maximo, ni comportamiento fuera de matematicas.
- Riesgo de alucinacion: como todo modelo de razonamiento destilado, puede producir cadenas plausibles con resultados incorrectos; la precision media del 43,73 % en los cuatro benchmarks lo confirma como modelo de gama media en matematicas.
- Rendimiento limitado en problemas dificiles: 26,67 % en AIME24 y 26,47 % en Minerva, insuficiente para uso autonomo en entornos de alta exigencia.
- El entrenamiento con recompensa de longitud puede degradar tareas fuera del dominio matematico; no se ha evaluado en codigo, dialogo general ni instrucciones abiertas.
- Pesos en float32: el repositorio ocupa 30,5 GB, lo que complica el despliegue sin reconversion o cuantizacion manual.
- Licencia MIT: permite uso comercial, pero al derivar de DeepSeek-R1-Distill-Qwen-7B conviene revisar los terminos del modelo base y de Qwen2.
- No hay garantia de soporte ni mantenimiento del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gdpo_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo del estudio (referenciado en la model card como `samrpo/configs/table6_adaptive.yaml`): no disponible como URL en la informacion proporcionada
- Paper del metodo SA-MRPO: no disponible en la informacion proporcionada
- Dataset DeepScaleR-Preview: no disponible como URL en la informacion proporcionada
