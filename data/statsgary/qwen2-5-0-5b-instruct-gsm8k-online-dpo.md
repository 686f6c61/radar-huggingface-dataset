# StatsGary/qwen2.5-0.5b-instruct-gsm8k-online-dpo

## Resumen

`StatsGary/qwen2.5-0.5b-instruct-gsm8k-online-dpo` es un ajuste fino de Qwen2.5-0.5B-Instruct desarrollado por StatsGary como material didáctico de la quinta parte de su serie de post-entrenamiento (repositorio `hug-and-tune`). El modelo parte de `qwen2.5-0.5b-instruct-gsm8k-think-sft` y aplica dos rondas de DPO en línea (online DPO) sobre sus propios intentos de resolver problemas de matemáticas de GSM8K, con pares correcto-incorrecto verificados de forma exacta y beta = 0,1 frente al modelo de referencia de cada ronda.

Se trata de un modelo pequeño (494 millones de parámetros) con ventana de contexto heredada de Qwen2.5-0.5B-Instruct y licencia Apache 2.0. Su interés no es el rendimiento bruto, sino demostrar de forma reproducible el flujo completo de un pipeline de mejora iterativa con preferencias generadas por el propio modelo, distinguiéndolo de alternativas como STaR o DPO offline con el mismo presupuesto de cómputo.

El resultado publicado indica que la precisión en 400 problemas de test de GSM8K tras dos rondas de online DPO es de 0,393, frente a 0,360 del punto de partida SFT; el intervalo de confianza bootstrap al 95 % solapa, por lo que el autor concluye que la mejora no es concluyente. Es, por tanto, un ejemplo pedagógico más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct sin cambios estructurales. El entrenamiento se realizó en dos fases: primero un SFT sobre GSM8K con formato de razonamiento explícito (las etiquetas think y answer descritas en la model card), y después dos rondas de online DPO. En cada ronda, el modelo vigente respondió cuatro veces a 600 problemas nuevos del conjunto de entrenamiento de GSM8K; se emparejaron las respuestas correctas e incorrectas (verificadas exactamente) y se ejecutó una ronda de DPO con beta = 0,1 usando como referencia el modelo de la ronda anterior.

La model card incluye una comparación con otros métodos bajo el mismo presupuesto: expert iteration (dos rondas), STaR (dos rondas) y DPO offline. El formato esperado exige un prompt de sistema concreto: «You solve maths word problems. Think step by step inside <think> </think>, then give only the final number inside <answer> </answer>.»

## Capacidades

- Generacion de texto en ingles con formato de razonamiento paso a paso delimitado por las etiquetas think.
- Resolucion de problemas aritmeticos de enunciado verbal (GSM8K) con respuesta final aislada entre etiquetas answer.
- El prompt de sistema de la model card indica la etiqueta think; el modelo debe seguir ese formato durante la generacion.
- Capacidades heredadas de Qwen2.5-0.5B-Instruct: generacion conversacional y multilingue basica, aunque el autor solo documenta ingles para este ajuste.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- **Estudio y reproduccion de pipelines de post-entrenamiento**: es un caso de uso directo dado el proposito pedagogico declarado; permite reproducir online DPO, expert iteration y STaR con el notebook incluido en el repositorio `hug-and-tune`.
- **Analisis comparativo de metodos de preferencias**: sirve como referencia experimental para comparar online DPO frente a DPO offline y STaR con el mismo presupuesto de cómputo, usando los 400 problemas de test documentados.
- **Prototipado rápido de formatos de razonamiento**: permite probar prompts de sistema que fuerzan etiquetas think y answer en un modelo de 0,5B con requisitos de hardware minimos.
- **Evaluacion acadêmica de calibracion en modelos pequenos**: su precisión de 0,393 con intervalos amplios es util como base para estudiar varianza en evaluaciones con muestras pequenas.
- **Tests de integracion en entornos `transformers`**: el modelo es compatible con la libreria `transformers` y el pipeline `text-generation`, lo que facilita pruebas de carga y despliegue en servidores de inferencia basicos.
- **Investigacion docente sobre verificacion exacta de respuestas**: el pipeline de generacion de pares correcto/incorrecto con verificacion exacta es directamente reutilizable como ejemplo didactico de construccion de datasets de preferencias.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy sobre 400 de los 1.319 problemas de test de GSM8K, con intervalos bootstrap al 95 %:

| Modelo o metodo | Precisión | IC 95 % |
|---|---|---|
| SFT (punto de partida) | 0,360 | 0,315 – 0,407 |
| Expert iteration, ronda 1 | 0,395 | 0,347 – 0,443 |
| Expert iteration, ronda 2 | 0,398 | 0,352 – 0,445 |
| STaR, ronda 1 | 0,360 | 0,315 – 0,407 |
| STaR, ronda 2 | 0,345 | 0,300 – 0,390 |
| Online DPO, ronda 1 | 0,375 | 0,330 – 0,422 |
| Online DPO, ronda 2 | 0,393 | 0,347 – 0,443 |
| DPO offline (mismo presupuesto) | 0,370 | 0,325 – 0,417 |
| Online DPO (guardado, bfloat16) | 0,372 | 0,328 – 0,418 |

Segun la model card, la diferencia frente al punto de partida SFT es +0,013 (IC 95 % -0,020 a +0,045) y frente a DPO offline es +0,003 (IC 95 % -0,037 a +0,040); ninguna de las dos es clara. No hay resultados de MMLU, HumanEval ni otros benchmarks en la informacion proporcionada.

## Requisitos de hardware

- Con 494 millones de parametros, la inferencia en bfloat16 exige aproximadamente 1 GB de pesos; en cuantizacion de 4 bits quedaria por debajo de 500 MB.
- Cabe sin dificultad en cualquier GPU consumer: RTX 3060, RTX 4090 o incluso GPUs con 6 GB de VRAM; tambien puede ejecutarse en CPU con cuantizacion.
- Despliegue mediante la libreria `transformers` (el tag `endpoints_compatible` y `text-generation-inference` sugiere compatibilidad con TGI); no se documentan conversiones a GGUF ni disponibilidad en Ollama o llama.cpp en la informacion proporcionada.
- Latencia y throughput no disponibles.
- El modelo base Qwen2.5-0.5B-Instruct es apto para ejecucion en movil o dispositivos de borde, aunque este ajuste solo se ha probado, segun la documentacion, con el pipeline estandar de `transformers`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (400 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/qwen2.5-0.5b-instruct-gsm8k-online-dpo | 494 M | Heredado de Qwen2.5-0.5B | 0,393 (IC 0,347 – 0,443) | Apache 2.0 | Hugging Face, 0 descargas |
| StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft | 494 M | Heredado de Qwen2.5-0.5B | 0,360 (IC 0,315 – 0,407) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| Expert iteration, ronda 2 (mismo repo) | 494 M | Heredado de Qwen2.5-0.5B | 0,398 (IC 0,352 – 0,445) | Apache 2.0 | Repositorio hug-and-tune |

La comparacion directa con Qwen2.5-0.5B-Instruct en GSM8K no se publica en la informacion disponible, por lo que no es posible cuantificar el aporte del SFT ni del online DPO frente al modelo original.

## Limitaciones y advertencias

- Modelo pequeno (0,5B) y entrenamiento corto: el propio autor lo describe como modelo didactico que comete errores.
- La evaluacion se limita a 400 de los 1.319 problemas de test de GSM8K; los intervalos de confianza al 95 % se solapan con el punto de partida, por lo que la mejora sobre SFT no es concluyente.
- No se documentan sesgos especificos, pero al heredar de Qwen2.5-0.5B-Instruct y ser ajustado solo en ingles sobre GSM8K, su uso fuera de ese dominio es limitado.
- Solo se documenta soporte de ingles; no hay validacion multilingue.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero se recomienda verificar que las condiciones del modelo base (Qwen2.5-0.5B-Instruct, tambien Apache 2.0) no impongan restricciones adicionales.
- Requiere el prompt de sistema exacto de la model card para el formato de razonamiento; sin el, el modelo puede no seguir el esquema de etiquetas think y answer.
- Riesgo de alucinacion inherente a modelos de muy pequeno tamano, agravado por el formato de respuesta unica (solo el numero final).
- 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-online-dpo
- Repositorio del proyecto: https://github.com/StatsGary/hug-and-tune
- Notebook: `PT05_star_expert_iteration_online_dpo.ipynb` dentro de `hug-and-tune`
- Modelo base intermedio: https://huggingface.co/StatsGary/qwen2.5-0.5b-instruct-gsm8k-think-sft
- Dataset: https://huggingface.co/datasets/openai/gsm8k
