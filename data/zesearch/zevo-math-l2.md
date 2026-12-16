# Zesearch/Zevo-Math-L2

## Resumen

Zevo-Math-L2 es un modelo de lenguaje especializado en matematicas desarrollado por Zesearch (Zevo) mediante un proceso de "evolucion autonoma de modelos" en nivel de autonomia L2. El modelo parte del checkpoint Qwen/Qwen2.5-Math-7B y se afina con GRPO (Group Relative Policy Optimization), un metodo de aprendizaje por refuerzo, hasta la iteracion 5 seleccionada por validacion. El resultado es un modelo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) en arquitectura Qwen2, distribuido en formato safetensors bajo licencia Apache 2.0.

La relevancia de este modelo reside tanto en su rendimiento como en su metodologia: segun la model card, alcanza un promedio de suite de test del 54,96 %, frente al 31,05 % de la linea base inicial y al 49,88 % de una referencia humana de entrenamiento. Destaca especialmente en GSM8K (92,34 %) y MATH500 (77,60 %), aunque muestra debilidades en competiciones avanzadas como AIME 2024-2026 (12,22 %). El modelo esta orientado a investigacion sobre evolucion autonoma de modelos y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de su base, Qwen/Qwen2.5-Math-7B, un transformer decoder-only denso de ~7,6 mil millones de parametros. Sobre ese checkpoint se aplica un afinamiento con GRPO, una variante de aprendizaje por refuerzo con optimizacion de politica relativa a un grupo, seleccionada como metodo de entrenamiento en la etapa final. El proceso completo lo gestiona Zevo de forma autonoma en nivel L2: el sistema elige los datos de entrenamiento y los detalles de ejecucion, mientras que el metodo de entrenamiento y el modelo base son especificados por el usuario.

El checkpoint publicado es el seleccionado por validacion de la iteracion 5, no necesariamente la ultima iteracion entrenada. Los resultados de test se evaluaron de forma independiente y no se usaron para la seleccion del checkpoint. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de SFT o DPO. El run publico (ID `1d436226-2d31-446f-beb8-49ef1b458e4d`) expone el diario del experimento y el historial de entrenamiento, aunque la release excluye el estado del optimizador y los logs internos de ejecucion.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos, con enfasis en aritmetica, algebra y problemas de competicion de nivel medio.
- Razonamiento paso a paso en formato conversacional (pipeline `text-generation`, con plantilla de chat incluida en el repositorio).
- Capacidad de seguir instrucciones mediante el chat template de Qwen2.5, con roles system/user/assistant.
- Entrenamiento con GRPO orientado a mejorar la precision en respuestas matematicas verificables.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el modelo puede encadenar pasos dentro de una respuesta, pero no se declara soporte de agentes.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Resolucion de problemas aritmeticos y algebraicos en tutoria educativa: el modelo logra un 92,34 % en GSM8K, lo que lo hace adecuado para asistir a estudiantes en problemas de primaria y secundaria con explicaciones paso a paso mediante su plantilla de chat.
- Generacion de soluciones para problemas de nivel MATH: con un 77,60 % en MATH500, puede emplearse como generador de borradores de solucion en plataformas de practica, dejando la verificacion final a un revisor humano o a un verificador simbolico.
- Evaluacion de modelos y reproducibilidad de investigacion: el run publico y los metadatos de evaluacion permiten reproducir experimentos de evolucion autonoma y comparar checkpoints intermedios en un pipeline de investigacion.
- Filtrado y aumento de datos matematicos: el modelo puede generar soluciones candidatas para un corpus de problemas y descartar las que no superen una comprobacion automatica, aprovechando su entrenamiento con recompensas verificables de GRPO.
- Benchmarking interno de tecnicas de RL: al ser un checkpoint seleccionado por validacion con GRPO, sirve como referencia para comparar variantes de GRPO, DPO u otros metodos sobre la misma base Qwen2.5-Math-7B.
- Asistente de calculo en entornos de desarrollo: integrado via `transformers` o TGI (el modelo es compatible con endpoints), puede resolver consultas matematicas sencillas dentro de una aplicacion de chat o una libreta interactiva.
- Generacion de problemas de practica: el modelo puede producir enunciados y soluciones de ejercicios de nivel AMC/MATH para bancos de preguntas, con revision humana posterior dada su tasa de error en competiciones avanzadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; los promedios de suite ponderan por igual cada benchmark dentro del split):

| Metrica | Resultado (%) |
|---|---:|
| Promedio suite de validacion | 56,73 |
| Promedio suite de test | 54,96 |
| Linea base inicial de test (comparacion del paper) | 31,05 |
| Referencia humana de test (comparacion del paper) | 49,88 |

Benchmarks de validacion:

| Benchmark | Resultado (%) |
|---|---:|
| val-omni | 25,69 |
| val-hendrycks | 87,77 |

Benchmarks de test:

| Benchmark | Resultado (%) |
|---|---:|
| gsm8k | 92,34 |
| math500 | 77,60 |
| minerva | 31,99 |
| olympiad | 45,63 |
| aime2426 | 12,22 |
| amc23 | 70,00 |

Nota: la model card advierte que validacion y test usan conjuntos distintos y no deben compararse como intercambiables. La comparacion con la linea base y la referencia humana sigue las tablas del paper y puede implicar modelos base diferentes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda una GPU de 24 GB o superior.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits: alrededor de 4 GB de pesos, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto corto, o en GPUs de 8-16 GB si se generan cuantizaciones GGUF/AWQ con llama.cpp o vLLM.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo oficial), TGI (el modelo es compatible con endpoints), vLLM y llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Math-L2 | ~7,6 B | No disponible | Matematicas (GRPO sobre Qwen2.5-Math-7B) | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B | ~7,6 B | No disponible en la informacion | Matematicas (base del modelo) | Apache 2.0 | Hugging Face |
| DeepSeek-Math-7B | ~7 B | No disponible en la informacion | Matematicas | No disponible en la informacion | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de benchmarks de los alternativas en la informacion proporcionada para una comparacion numerica directa. El propio autor compara Zevo-Math-L2 con su linea base inicial (31,05 % en test) y con una referencia humana de entrenamiento (49,88 %), lo que sugiere una mejora sustancial respecto al punto de partida.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente que las salidas pueden ser incorrectas o sesgadas; los resultados en AIME 2024-2026 (12,22 %) y Minerva (31,99 %) indican baja fiabilidad en problemas de competicion avanzada.
- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado solo en ingles y sobre datos matematicos, su comportamiento fuera de dominio es incierto.
- Limitaciones de idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso esta sujeto tambien a la licencia y terminos del modelo base Qwen2.5-Math-7B, que deben verificarse.
- Caveat de evaluacion: los promedios de validacion y test no son intercambiables; los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint.
- Uso previsto: la release esta orientada a investigacion sobre evolucion autonoma de modelos; la model card no garantiza fiabilidad en entradas arbitrarias ni en produccion.
- La release excluye el estado del optimizador y los logs internos de ejecucion, por lo que no es posible reproducir el entrenamiento completo solo con los pesos publicados.
- No se publican cuantizaciones oficiales ni datos de longitud de contexto; cualquier despliegue en produccion requiere validar estos aspectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Math-L2
- Paper: https://arxiv.org/pdf/2612.22933
- Run publico: https://console.zevoai.dev/runs/1d436226-2d31-446f-beb8-49ef1b458e4d?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Zevo Math: https://huggingface.co/collections/Zesearch/zevo-math-6b14a9ed5aa894b8be7969f6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B
