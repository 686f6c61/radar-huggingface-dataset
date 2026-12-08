# sifujohn/kilegpt-124m

## Resumen

KileGPT-124M es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por el autor independiente sifujohn en el marco de la serie educativa "Build a Model: From Pretraining to RL" de Kile Research. Se trata de un checkpoint exclusivamente preentrenado (modelo base), sin ajuste por instrucciones ni alineamiento posterior, concebido como material didactico para ilustrar el pipeline completo de entrenamiento de un transformer decoder. Su tamano real en safetensors es de 111.008.256 parametros, con 12 capas, 12 cabezas de atencion y una anchura oculta de 768.

El modelo se entrena sobre aproximadamente 1.000 millones de tokens extraidos del subconjunto `sample-10BT` de FineWeb-Edu, filtrados y deduplicados, con un tokenizador BPE a nivel de byte propio de 32.768 tokens. El preentrenamiento se completo en unos 34 minutos sobre una unica GPU H100 80GB SXM en RunPod, lo que lo situa como un ejercicio de bajo coste y reproducibilidad mas que como un modelo de proposito general.

Su relevancia es fundamentalmente pedagogica: permite estudiar de principio a fin el diseno de arquitectura, tokenizacion, curacion de datos y bucle de entrenamiento de un LLM pequeno, con resultados publicados (perplexity 31,1 en validacion y 26,7% en HellaSwag) que sirven como linea base honesta para comparar con modelos mas capaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (12 capas, 12 cabezas, d_model 768, embeddings atados, sin sesgos lineales) |
| Parametros totales | 111.008.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder denso de estilo GPT-2 con 12 capas, 12 cabezas de atencion, dimension de modelo 768 y embeddings de entrada/salida atados. Una particularidad de implementacion es que se eliminan los sesgos lineales, pero el checkpoint se almacena como un GPT-2 convencional con sesgos a cero para que cargue directamente con `transformers` sin codigo personalizado. El tokenizador es un BPE a nivel de byte propio de 32.768 tokens, entrenado sobre el mismo corpus que el modelo.

El preentrenamiento usa aproximadamente 1.000 millones de tokens de FineWeb-Edu `sample-10BT` (licencia ODC-By), tras filtrado y deduplicacion. No se documenta ninguna fase de RLHF, DPO o ajuste supervisado; el checkpoint es puramente base. El entrenamiento completo se ejecuto en una sola H100 80GB SXM durante unos 34 minutos. No se especifican en la informacion disponible detalles sobre learning rate, schedule, batch size ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva en ingles con sintaxis y fluidez superficial plausibles.
- Modelo base sin alineamiento: no sigue instrucciones ni mantiene formatos conversacionales de forma fiable.
- Capacidad limitada de completar patrones linguisticos comunes (continuaciones de frases, parrafos descriptivos).
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no, unicamente ingles.
- El autor advierte explicitamente que produce errores factuales y matematicos, por lo que no debe usarse para tareas que requieran exactitud.

## Casos de uso

- Docencia y formacion en LLM: sirve como ejemplo reproducible de un pipeline completo de preentrenamiento (tokenizador, datos, bucle de entrenamiento) para cursos y talleres.
- Investigacion de tokenizadores: permite estudiar el comportamiento de un BPE a nivel de byte de 32.768 tokens entrenado sobre FineWeb-Edu en un modelo de escala pequena.
- Experimentos de ablacion: al ser un modelo base de bajo coste, es util para probar cambios de hiperparametros, schedules o tecnicas de regularizacion antes de escalar a modelos mayores.
- Generacion de texto de relleno para pruebas de infraestructura: util para validar pipelines de despliegue con `transformers`, TGI o endpoints compatibles sin consumir recursos significativos.
- Linea base de evaluacion: su perplexity (31,1) y HellaSwag (26,7%) sirven como referencia inferior frente a la que medir mejoras en modelos pequenos.
- Reproduccion de articulos: el codigo y los articulos de Kile Research permiten replicar el entrenamiento paso a paso en hardware modesto, comparando resultados con los publicados por el autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Perdida de validacion (FineWeb-Edu held-out) | 3,436 | Perplexity 31,1 |
| HellaSwag (10.042 ejemplos de validacion) | 26,7% | Azar = 25% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los 111M de parametros ocupan aproximadamente 0,45 GB; en fp16/bf16 unos 0,22 GB; en cuantizacion de 8 bits unos 0,11 GB. El repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GPU integrada con suficiente memoria compartida pueden ejecutarlo.
- Cabe holgadamente en GPU consumer (RTX 4090, RTX 3090, RTX 3060, etc.) e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: `transformers` (soporte nativo documentado), text-generation-inference (tag `text-generation-inference` presente) y endpoints compatibles. No se documentan variantes GGUF para llama.cpp u Ollama, aunque al ser un GPT-2 estandar seria convertible.
- Latencia y throughput: no disponible en la informacion proporcionada; por tamano se espera muy baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KileGPT-124M | 111M | 1.024 | MIT | Base preentrenado, HellaSwag 26,7%, perplexity 31,1 |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Referencia de arquitectura; ampliamente usado como base de comparacion |
| GPT-2 medium (OpenAI) | 355M | 1.024 | MIT | Mayor capacidad, mismo diseno arquitectonico |
| Modelos tipo SmolLM-135M | ~135M | 2.048 | Apache 2.0 | Entrenados sobre corpus mucho mayores y con ajuste por instrucciones |

No se dispone de datos comparativos de rendimiento entre KileGPT-124M y estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones y puede producir continuaciones incoherentes o fuera de tono.
- Alto riesgo de alucinacion factual y errores matematicos, segun advierte el propio autor.
- Ventana de contexto muy limitada (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no se ha entrenado ni evaluado en castellano ni otros idiomas.
- Entrenado sobre aproximadamente 1.000 millones de tokens, muy por debajo de los corpus usados por modelos pequenos modernos, lo que limita su calidad.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explicitamente su uso en produccion para tareas que importen.
- No hay datos publicados sobre sesgos, filtrado de contenido toxico ni evaluaciones de seguridad.
- Resultados de HellaSwag apenas por encima del azar (26,7% frente a 25%), lo que indica capacidad de comprension muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sifujohn/kilegpt-124m
- Repositorio de codigo y articulos (Kile Research): https://github.com/SIFU-john/KileResearch
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
