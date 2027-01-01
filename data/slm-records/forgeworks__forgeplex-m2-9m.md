# SLM-Records/ForgeWorks__ForgePlex-M2-9M

## Resumen

ForgePlex-M2-9M es un modelo de lenguaje decoder-only de aproximadamente 9,95 millones de parámetros desarrollado por ForgeWorks, entrenado sobre 30.000 millones de tokens y publicado con licencia Apache-2.0. Es la segunda iteración de la familia ForgePlex para modelos por debajo de los 10 millones de parámetros, y sustituye por completo el conjunto de datos respecto a la versión M1.

La arquitectura combina atención con GQA (8 cabeceras de consulta y 2 de clave/valor, head_dim de 32), RoPE estilo NeoX, RMSNorm, SwiGLU y dos innovaciones propias: puertas de salida de atención al estilo Qwen3.5 y puertas de refresco heredadas del framework TX4 de Axiomic Labs en las capas 5 y 10. El modelo tiene 11 capas, anchura de 256, ventana de contexto de 1.024 tokens y un vocabulario BPE personalizado de solo 4.096 tokens.

Su relevancia es acotada pero concreta: sirve como referencia reproducible y de código abierto para investigar el límite de capacidad de modelos de menos de 10 millones de parámetros entrenados con datos de alta calidad (Finephrase, DCLM, Finemath), y como banco de pruebas para técnicas de atención con puertas en modelos muy pequeños. Está orientado únicamente al inglés y publicado el 31 de diciembre de 2026 sin descargas ni valoraciones registradas en el Hub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, RoPE, RMSNorm, SwiGLU, puertas de salida de atención y puertas de refresco |
| Parametros totales | 9.949.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin cuantizaciones publicadas; la guía de uso recomienda float32) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (biblioteca transformers, con custom_code) |

Detalles adicionales de arquitectura declarados en la model card: profundidad de 11 capas y anchura de 256; embedding con weight tying; sin sesgos (bias); capa de alimentación con dimensión intermedia de 707; RoPE con theta=5.000 y disposición NeoX par/impar; RMSNorm con epsilon 1e-6; puertas de refresco en las capas 5 y 10 con kernel 9; XSA desactivado; vocabulario BPE personalizado de 4.096 tokens.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal apilando 11 bloques de atención GQA y feed-forward SwiGLU. La atención usa 8 cabeceras de consulta y 2 de clave/valor con dimensión de cabecera de 32, lo que reduce el coste de memoria de las cachés KV frente a una atención multi-cabecera estándar. Sobre la salida de la atención se aplica una puerta (attention output gate, al estilo de Qwen3.5) que modula el vector de salida antes de la proyección. Además, las capas 5 y 10 incorporan puertas de refresco (refresh gates) del estilo TX4 de Axiomic Labs con kernel 9, pensadas para refrescar representaciones intermedias. Los pesos conservan el layout de claves de entrenamiento, sin remapeo al esquema de Llama.

El entrenamiento se realizó con el framework TrainWork de Axiomic Labs sobre 30.000 millones de tokens, con una mezcla declarada de Finephrase (50%), DCLM-Baseline (30%), un conjunto propietario de Axiomic Labs (10%, anunciado para publicación futura) y Finemath (10%). La model card no indica si hubo RLHF, DPO, SFT ni recompensas de cualquier tipo, ni detalla la longitud media de secuencia durante el entrenamiento. El check-in del repositorio ocupa 0,0 GB y no incluye cuantizaciones GGUF ni pesos en otros formatos.

## Capacidades

- Generación de texto autoregresiva en inglés con un contexto máximo de 1.024 tokens.
- Comprensión y generación básica de código y matemáticas: la mezcla de datos incluye un 10% de Finemath, aunque no se publican resultados específicos de HumanEval o GSM8K.
- Resolución de tareas de sentido común y preguntas de opción múltiple evaluadas en HellaSwag, ARC y PIQA con puntuaciones que oscilan entre el 28% y el 57%.
- Aritmética de múltiples pasos evaluada con ArithMark-3 (34,60%).
- Compatibilidad con el ecosistema `transformers` mediante `trust_remote_code=True` y el código personalizado del modelo.
- No se documenta soporte de tool calling, function calling, uso como agente, modo de razonamiento extendido, visión, audio ni capacidades multimodales.
- Multilingüe: no; la model card restringe el entrenamiento y el uso al inglés.

## Casos de uso

- Investigación académica sobre modelos de menos de 10 millones de parámetros: permite reproducir un modelo entrenado con 30.000 millones de tokens y comparar recetas de datos (Finephrase, DCLM, Finemath) en un régimen donde el coste de entrenamiento es bajo.
- Banco de pruebas de arquitectura de atención: las puertas de salida de atención y las puertas de refresco en las capas 5 y 10 se pueden activar y desactivar para medir su efecto sobre la pérdida y sobre tareas de sentido común, lo que resulta útil para validar ideas antes de escalarlas.
- Prototipado de kernels y herramientas de inferencia: su tamaño reducido (9,95 M de parámetros) permite integrarlo en pipelines de CI/CD de pruebas unitarias para tokenizadores, cachés KV con GQA o kernels RoPE sin consumir recursos de clúster.
- Educación y experimentos de laboratorio: el modelo cabe holgadamente en CPU y en cualquier GPU doméstica, por lo que sirve para explicar el funcionamiento interno de un transformer causal, el weight tying o la cuantización sin necesidad de hardware especial.
- Evaluación de datasets en miniatura: sirve como modelo de control en pipelines de limpieza y filtrado de corpus, donde una variación en la pérdida del modelo tras cambios en el dataset indica cambios distribucionales en la mezcla de preentrenamiento.
- Generación de texto de relleno en demostraciones de software: admite prompts en inglés de hasta 1.024 tokens con `max_new_tokens` limitado, suficiente para mostrar autocompletado en interfaces de usuario de prueba.
- Referencia de línea base para entrenamientos de sustitución: al estar publicado con licencia Apache-2.0 y pesos en safetensors, cualquier grupo puede reentrenarlo con su propia mezcla de datos y comparar directamente contra los resultados declarados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Intelligence Index | 9,14 |
| HellaSwag | 28,02% |
| ARC (combinado) | 30,00% |
| PIQA | 57,18% |
| ArithMark-3 | 34,60% |

La model card no incluye comparaciones numéricas con M1 ni con otros modelos de la misma familia, por lo que no es posible presentar una tabla comparativa con resultados de otros sistemas en la misma información.

## Requisitos de hardware

- VRAM estimada: con los 9,95 millones de parámetros en float32, los pesos ocupan aproximadamente 40 MB; en float16 o bfloat16 bajarían a unos 20 MB. La caché KV para 1.024 tokens con 2 cabeceras de clave/valor y head_dim de 32 es de aproximadamente 64 KB por capa, lo que da del orden de 0,7 MB en total. En la práctica el pico de memoria dominado por el runtime de PyTorch suele ser de varios cientos de MB, no del propio modelo.
- GPU recomendadas: cualquiera. El modelo cabe en CPU y en GPUs integradas; en GPUs económicas como RTX 3050 o superiores el cuello de botella es el despacho de kernels, no la memoria.
- GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre, incluida una GTX 1050 Ti o una RTX 2060.
- Opciones de despliegue: la vía documentada es `transformers` con `trust_remote_code=True`. No se han publicado sockets para vLLM, llama.cpp u Ollama, ni tampoco pesos GGUF. No se ha publicado información de latencia ni throughput.
- En CPU, el modelo puede generar tokens con tokenización BPE de 4.096 entradas a una velocidad inferior a la de un modelo grande, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks publicados |
|---|---|---|---|---|---|
| ForgePlex-M2-9M | 9,95 M | 1.024 | Apache-2.0 | Hugging Face, transformers con custom_code | HellaSwag 28,02%, ARC 30,00%, PIQA 57,18%, ArithMark-3 34,60% |
| ForgePlex-M1 | no disponible | no disponible | no disponible en la informacion | familia del mismo autor | no disponible |
| Alternativas comparables de menos de 10 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay información suficientes sobre modelos comparables de la misma categoría y tamaño para elaborar una tabla con datos verificados; la única referencia próxima es la generación anterior del mismo autor, de la que solo se menciona que fue su primer intento de modelo por debajo de 10 millones de parámetros.

## Limitaciones y advertencias

- Capacidad limitada por el tamaño: con 9,95 millones de parámetros y una anchura de 256, el modelo no tiene capacidad para razonamiento complejo, código de producción ni conversaciones multi-turno largas; sus puntuaciones en HellaSwag (28,02%) y ARC (30,00%) están en el rango de un modelo muy pequeño y están por encima de las líneas base aleatorias solo en tareas simples.
- Contexto muy corto: la ventana de 1.024 tokens impide usarlo en casos con documentos largos o memoria de conversación extensa.
- Vocabulario reducido de 4.096 tokens: obliga a una fragmentación agresiva de palabras y aumenta el coste de inferencia por palabra en idiomas con morfología rica; en inglés, el idioma único declarado, reduce la longitud efectiva de 1.024 tokens disponibles.
- Idiomas: entrenado exclusivamente en inglés; no debe utilizarse para producción en castellano ni en otros idiomas.
- Riesgo de alucinación conocido y no cuantificado: no se publican métricas de fidelidad, verdad factual ni de atribución, y un modelo tan pequeño tiende a repetir patologías de corpus de preentrenamiento.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales siempre que se conserve el aviso de copyright; no hay vocabulario específico del autor ni restricciones de atribución distintas al framework TrainWork de Axiomic Labs más allá de la citada agradecimiento en la model card.
- Código de confianza obligatorio: el uso con `transformers` requiere el flag `trust_remote_code=True`, lo que ejecuta código Python del repositorio local del autor; revisar el código antes de utilizarlo en entornos de confianza cero.
- Riesgo de licencia de datos: el 10% del conjunto de entrenamiento procede de un dataset propietario de Axiomic Labs todavía no publicado; si se redistribuye el modelo no hay información sobre si los datos subyacentes tienen restricciones de licencia.
- Estado del repositorio: el Hub registra 0 descargas y 0 likes en el momento de la consulta y el tamaño del repo aparece como 0,0 GB, por lo que conviene verificar la integridad de los pesos antes de integrarlo en pipelines reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/ForgeWorks__ForgePlex-M2-9M
- Axiomic Labs (framework TrainWork): https://huggingface.co/AxiomicLabs
- Imagen de arquitectura referenciada en la model card: `M2-Complete.jpg` en la raíz del repositorio
- Script de ejemplo referenciado en la model card: `usage.py` en la raíz del repositorio
