# paboagye/mini-deepseek-v4-control-qwen2.5-math-1.5b

## Resumen

Akontabu es un ajuste fino por aprendizaje por refuerzo del modelo Qwen2.5-Math-1.5B, publicado por el desarrollador independiente paboagye dentro de su serie divulgativa "Mini DeepSeek V4: Building an LLM From Scratch". No se trata de un modelo nuevo entrenado desde cero, sino de la ejecución de control de un pipeline de RL (GSPO sobre Megatron-LM) diseñado originalmente para un modelo MoE propio, aplicado aquí sobre un modelo denso de 1.500 millones de parámetros para validar que la infraestructura reproduce resultados publicados.

El modelo parte de los pesos de Qwen2.5-Math-1.5B y aplica 400 actualizaciones de GSPO (Group Sequence Policy Optimization) con los datos, prompt, grader y batch shape de PocketRL. El objetivo declarado es verificar el pipeline frente a una curva de referencia publicada, no competir como modelo de producción. Los checkpoints intermedios (actualizaciones 50 y 100) también están incluidos en el repositorio.

La relevancia es fundamentalmente metodológica y reproducibilidad: demuestra que un pipeline de RL construido para un MoE desde cero puede replicar la curva de PocketRL sobre un modelo denso pequeño, con mejoras medibles en MATH-500 (de 21,77% a 62,82% en avg@8) y en un conjunto de seis pruebas de matemáticas. Es un artefacto de investigación, no un modelo orientado a despliegue comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), sin cambios respecto al base |
| Parámetros totales | 1.543.714.304 (1,54 B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-Math-1.5B) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el layout Qwen2 estándar permite cuantización con herramientas externas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face), además de checkpoints Megatron-LM en `model_optim_rng.pt` |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-Math-1.5B sin modificar: un transformer decoder-only denso con el `config.json` original intacto. El entrenamiento no altera la topología, solo los pesos mediante RL. El pipeline es GSPO ejecutado sobre Megatron-LM, con su propia tasa de aprendizaje, penalización KL y clipping, y utiliza los datos de entrenamiento, prompt, grader y forma de batch de PocketRL. El prompt de sistema es el de PocketRL para Qwen-Math ("Please reason step by step, and put your final answer within \boxed{}."), y con él la plantilla de chat reproduce el prompt de entrenamiento byte a byte.

La ejecución cubre 400 actualizaciones. La actualización 100 es el objeto de la Parte 14 del blog; a partir de ahí se continuó con el mismo código y ajustes hasta la 400. Una particularidad relevante: la ejecución se reanudó en la actualización 100 sin las medias guardadas de Adam, por lo que las actualizaciones 101 a 105 repitieron el warm-up de tasa de aprendizaje de 5 pasos. Es una sola semilla. El tokenizer es el de Qwen2.5-Math-1.5B con padding configurado a `<|vision_pad|>`.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, con respuesta final en formato `\boxed{}`.
- Resolución de problemas de competición (MATH-500, AIME, AMC, Minerva Math, OlympiadBench).
- Generación de código Python como parte del razonamiento, aunque el modelo no ejecuta ese código: el bloque `output` que escribe es una suposición propia.
- Decodificación tanto con muestreo (temperatura 1,0, sin top-k ni top-p, máximo 3.584 tokens) como greedy (`do_sample=False`).
- Modo conversacional mediante plantilla de chat con rol de sistema.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Validación de pipelines de RL: sirve como referencia reproducible para comprobar que una implementación de GSPO sobre Megatron-LM replica la curva publicada de PocketRL (53,40 en la actualización 100 y 61,56 en la 400 según PocketRL, frente a 53,95 y 62,82 de esta ejecución en MATH-500 avg@8).
- Investigación en aprendizaje por refuerzo para matemáticas: permite estudiar la diferencia entre precisión greedy y precisión con muestreo, ya que de la actualización 100 a la 400 la ganancia se concentra en respuestas muestreadas mientras la greedy apenas se mueve.
- Docencia y divulgación: el modelo y sus checkpoints intermedios acompañan una serie de blog paso a paso sobre construcción de LLM, útiles para explicar RLHF/RL con recompensas verificables.
- Evaluación de robustez ante entradas reales: el conjunto DemoBench (700 entradas mal gestionadas por la demo, como aritmética desnuda, ecuaciones sueltas o problemas en texto plano) permite medir el comportamiento con entradas que los usuarios escriben de verdad; la actualización 400 responde correctamente el 77,7% en modo greedy frente al 68,7% de la 100.
- Análisis de bucles degenerados: la tasa de respuestas en bucle bajó del 4,4% al 0,7% entre las actualizaciones 100 y 400, lo que lo hace útil para estudiar patologías de generación tras RL.
- Reproducción de experimentos con presupuesto reducido: con 3,1 GB en bf16 cabe en una GPU de portátil de 6 GB (RTX 3060), donde una respuesta de 669 tokens tardó 11 segundos, lo que permite experimentar sin infraestructura de datacenter.

## Benchmarks y rendimiento

Datos publicados en la model card. MATH-500 avg@8 es la precisión media de 8 muestras a temperatura 1 por problema.

| Checkpoint | MATH-500 avg@8 | MATH-500 greedy | Media de seis conjuntos |
|---|---|---|---|
| base (Qwen2.5-Math-1.5B) | 21,77% | 33,6% | 9,67% |
| actualización 50 | 41,4% (+19,65 puntos) | 65,4% | no medido |
| actualización 100 | 53,95% (+32,17 puntos; SE 1,41; t pareada 22,9) | 68,8% | 23,21% (+13,54 puntos; t 15,2) |
| actualización 400 | 62,82% (+8,88 puntos sobre la 100; SE 0,86; t pareada 10,4) | 68,4% | 27,16% (+3,94 puntos sobre la 100) |

Los seis conjuntos son MATH-500, AIME 2024, AIME 2025, AMC 2023, Minerva Math y OlympiadBench. La referencia de PocketRL (medias de tres semillas) da 53,40 en la actualización 100 y 61,56 en la 400 en MATH-500, y 23,07 y 27,82 en la media de seis conjuntos. El ruido de evaluación es de 0,33 puntos en avg@8 en la actualización 100 (SE 0,86; p 0,72) y 0,38 en la 400; la precisión greedy varía unos 2 puntos entre dos evaluaciones (una segunda evaluación de los pesos de la 400 dio 70,4%).

## Requisitos de hardware

- VRAM: los pesos ocupan 3,1 GB en bf16; en la práctica se necesita algo más para el contexto y el estado de generación.
- GPU recomendadas: cualquier GPU con al menos 6 GB para bf16; probado en una RTX 3060 de portátil, donde una respuesta de 669 tokens tardó 11 segundos.
- Cabe en GPU de consumo: sí, en RTX 3060 y superiores; la demo pública corre en la GPU de un portátil con vLLM y decodificación greedy.
- Opciones de despliegue: `transformers` (probado con la versión 4.57), vLLM y SGLang, que leen el layout Qwen2 estándar; también es compatible con text-generation-inference y endpoints según los tags del Hub.
- Latencia y throughput: solo se documenta el dato de 11 s para 669 tokens en RTX 3060; no hay cifras de throughput agregado.
- Cuantización: no se publican pesos cuantizados, pero al ser formato Qwen2 estándar puede cuantizarse con herramientas externas (llama.cpp, GPTQ, AWQ); no hay datos de calidad tras cuantizar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akontabu (este modelo) | 1,54 B | no disponible | 62,82% avg@8; 68,4% greedy | Apache 2.0 | Hugging Face y demo web |
| Qwen2.5-Math-1.5B (base) | 1,54 B | no disponible | 21,77% avg@8; 33,6% greedy | Apache 2.0 | Hugging Face |
| PocketRL Dense (referencia publicada) | no disponible | no disponible | 61,56 en la actualización 400 (media de tres semillas) | no disponible | no disponible |

La comparación con el base es directa porque comparten arquitectura y tokenizer; la comparación con PocketRL es de curva de entrenamiento, no de arquitectura. No se dispone de datos de otros modelos matemáticos pequeños en la información proporcionada.

## Limitaciones y advertencias

- Es una sola semilla; no hay evidencia de estabilidad entre ejecuciones más allá de la comparación con PocketRL.
- La ejecución se reanudó en la actualización 100 sin las medias de Adam guardadas, lo que repitió el warm-up de tasa de aprendizaje en las actualizaciones 101 a 105; los resultados de la 400 pueden diferir de una ejecución continua.
- El modelo escribe con frecuencia código Python y un bloque `output` imaginado antes de la respuesta final; ese código nunca se ejecuta y la "salida" es una suposición del modelo, lo que puede inducir a error si se interpreta como resultado verificado.
- La precisión greedy se estancó entre las actualizaciones 100 y 400 (68,8% frente a 68,4%, con variación de unos 2 puntos entre evaluaciones); la mejora se concentra en respuestas muestreadas.
- El ruido de evaluación es apreciable: 0,33 a 0,38 puntos en avg@8 y unos 2 puntos en greedy entre dos evaluaciones de los mismos pesos.
- Solo soporta inglés; no se documentan capacidades multilingües.
- No se documentan tool calling, agentes, visión ni audio.
- Riesgo de alucinación en el razonamiento matemático y en los bloques de código simulados; no hay evaluación de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad en producción; la demo pública solo está activa mientras el portátil del autor esté encendido.
- El repositorio ocupa 15,4 GB por incluir checkpoints intermedios en formato Megatron-LM además de los pesos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paboagye/mini-deepseek-v4-control-qwen2.5-math-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Serie del blog: https://poaboagye.github.io/blog/00-start-here/
- Parte 14 (ejecución de control): https://poaboagye.github.io/blog/14-control-run/
- Demo interactiva: https://poaboagye.github.io/demo/
- Commit con los archivos de la actualización 100: `f3da35eef640` (en el historial del repositorio)
