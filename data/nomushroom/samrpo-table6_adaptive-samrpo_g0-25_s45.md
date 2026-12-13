# noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s45

## Resumen

samrpo-table6_adaptive-samrpo_g0.25_s45 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B mediante aprendizaje por refuerzo con la metodologia SA-MRPO (multi-reward con un parametro gamma de 0,25). El modelo resuelve el problema de afinar el razonamiento matematico de un modelo destilado de 7.000 millones de parametros controlando simultaneamente la correccion de la respuesta y la longitud del razonamiento, mediante una recompensa cuadratica de longitud con cotas (L_min, L_max) de 1024 y 2048 tokens. Es relevante ahora como artefacto reproducible de un experimento academico sobre razonamiento adaptativo, no como modelo de produccion.

La arquitectura subyacente es la del Qwen2 de 7B que sirve de base al destilado de DeepSeek-R1, un transformer decoder-only denso con 7.615.616.512 parametros totales en pesos safetensors. El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de 4096 tokens por respuesta. El checkpoint final se distribuye en float32.

El interes tecnico reside en la combinacion de recompensas: penaliza respuestas excesivamente largas o cortas respecto al rango objetivo, lo que produce un modelo que razona con una media de 586 tokens por respuesta en lugar de las cadenas de pensamiento extensas habituales en los destilados de R1. La licencia MIT facilita su reutilizacion, aunque el autor advierte que estos pesos provienen de una segunda ejecucion cuyo muestreo no determinista difiere de la reportada en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con limite de respuesta de 4096 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en float32 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only denso de la familia Qwen2 con atencion por causalidad estandar, 7.615 millones de parametros y pesos iniciales obtenidos por destilacion de trazas de razonamiento de DeepSeek-R1. Sobre esa base se aplica un ajuste por refuerzo con SA-MRPO, una variante de optimizacion de politica con multiples recompensas. La configuracion concreta de este checkpoint usa gamma = 0,25 y una recompensa compuesta por la correccion de la respuesta final mas una penalizacion cuadratica de longitud que empuja las respuestas hacia el intervalo de 1024 a 2048 tokens.

El entrenamiento consistio en una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 rollouts por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de generacion de 4096 tokens. No se documentan en la informacion disponible ni la composicion exacta del dataset, ni el numero total de tokens de entrenamiento, ni si se aplicaron fases adicionales de RLHF o DPO. La innovacion destacable es el esquema de recompensa adaptativa de longitud: en lugar de premiar cadenas de pensamiento mas largas de forma monotona, el modelo aprende a razonar dentro de una ventana objetivo, lo que reduce el coste de inferencia a costa de cierta precision. El autor advierte que estos pesos corresponden a una segunda ejecucion del mismo experimento, cuyo muestreo no determinista produce resultados distintos a los del paper.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el estilo de los destilados de DeepSeek-R1, con etiquetas think para delimitar el razonamiento interno.
- Resolucion de problemas matematicos de competicion (AIME, AMC, MATH, Minerva) como dominio principal de entrenamiento.
- Razonamiento adaptativo: el modelo tiende a producir cadenas de pensamiento mas cortas que el modelo base, con una media de 586 tokens por respuesta en evaluacion.
- Generacion conversacional (tag conversational en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el razonamiento multi-paso interno si esta presente por herencia del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: modo de razonamiento con etiquetas think; sin vision ni audio.

## Casos de uso

- Evaluacion de investigacion en RL para LLM: el checkpoint sirve como referencia reproducible para comparar variantes de SA-MRPO con distintos valores de gamma y semillas, usando el codigo de evaluacion publicado (`python -m samrpo.evaluate`).
- Generacion de soluciones matematicas con coste controlado: adecuado para pipelines que necesitan respuestas razonadas de longitud acotada (en torno a 500-700 tokens) en problemas de nivel MATH500 o AMC23, donde el modelo alcanza precisiones del 71,60 % y 56,63 % respectivamente.
- Tutorizacion matematica automatizada: el modelo puede generar explicaciones paso a paso de problemas de nivel secundaria y competicion, con un razonamiento mas conciso que el del destilado original, lo que abarata el coste por consulta en entornos educativos.
- Baseline en estudios de eficiencia de razonamiento: util para comparar la relacion precision-longitud frente a otros metodos de control de longitud (por ejemplo, presupuestos de tokens o penalizaciones lineales).
- Prototipado de asistentes conversacionales tecnicos: su naturaleza conversacional y su licencia MIT permiten integrarlo en demos internas de atencion tecnica con preguntas cuantitativas.
- Reproduccion de experimentos academicos: investigadores pueden cargar los pesos en float32 con transformers y verificar las cifras de la tabla externa del autor en su propio hardware.
- Fine-tuning posterior: al ser un checkpoint MIT de 7B, sirve como punto de partida para ajustes supervisados en dominios cientificos o financieros con requisitos de razonamiento acotado.

## Benchmarks y rendimiento

Evaluacion externa reportada por el autor, con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios por respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 710 |
| AMC23 | 83 | 56,63 | 672 |
| MATH500 | 500 | 71,60 | 504 |
| Minerva | 272 | 26,47 | 460 |
| Media | | 44,51 | 586 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos de control de longitud ni frente al modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 32-40 GB.
- VRAM estimada en bfloat16: unos 15,3 GB de pesos; cabe en GPUs de 24 GB como la RTX 4090 con margen limitado para contexto largo.
- VRAM estimada en cuantizacion de 8 bits: unos 8 GB; en 4 bits, unos 4-5 GB, aunque el autor no publica versiones cuantizadas y habria que generarlas.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para float32 y evaluacion fiel; RTX 4090 o A6000 para bfloat16; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (bfloat16), RTX 3090 y RTX 4070 Ti Super (cuantizado a 8 bits), y en GPUs de 8-12 GB con cuantizacion a 4 bits.
- Opciones de despliegue: transformers (soporte nativo, tag text-generation-inference y endpoints_compatible), vLLM y TGI para servido; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la longitud media de respuesta de 586 tokens sugiere una latencia menor que la del destilado base con cadenas de pensamiento largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.25_s45 | 7,6B | No disponible | 44,51 % (media AIME24/AMC23/MATH500/Minerva) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | No disponible en esta ficha | No disponible en la informacion proporcionada | MIT | Hugging Face |
| Qwen2.5-Math-7B | 7,6B | No disponible en esta ficha | No disponible en la informacion proporcionada | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparacion cuantitativa con alternativas no puede completarse porque la informacion proporcionada solo incluye los resultados del checkpoint evaluado.

## Limitaciones y advertencias

- Los pesos corresponden a una segunda ejecucion del experimento; el muestreo no determinista hace que las cifras difieran de las reportadas en el paper para la misma configuracion y semilla.
- Precisiones modestas en benchmarks de competicion: 23,33 % en AIME24 y 26,47 % en Minerva, insuficientes para uso autonomo en dominios de alta exigencia.
- El ajuste con recompensa de longitud puede degradar la precision frente al modelo base en problemas que requieren cadenas de razonamiento muy largas; no se documenta el delta exacto.
- Riesgo de alucinacion en razonamientos matematicos: el modelo puede producir pasos plausibles pero incorrectos, especialmente fuera de los dominios de entrenamiento.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y no ha sido evaluado por el autor.
- Longitud de contexto no especificada; el entrenamiento limita las respuestas a 4096 tokens, por lo que no hay garantias de calidad mas alla de esa ventana.
- Sin datos de sesgos, evaluaciones de seguridad ni red-teaming publicados.
- Licencia MIT permite uso comercial, pero al derivar de DeepSeek-R1-Distill-Qwen-7B conviene verificar las condiciones del modelo base y de los datos de destilacion originales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que obliga a generarlas para despliegues con VRAM limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion del experimento en el codigo: `samrpo/configs/table6_adaptive.yaml` (referenciada en la model card; no se proporciona URL del repositorio de codigo)
- Paper de SA-MRPO: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
