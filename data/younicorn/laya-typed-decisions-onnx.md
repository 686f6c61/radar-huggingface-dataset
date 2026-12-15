# Younicorn/laya-typed-decisions-ONNX

## Resumen

`laya-typed-decisions-ONNX` es una exportación a formato ONNX del modelo `convaiinnovations/laya-typed-decisions`, publicada por el usuario Younicorn. El repositorio reúne en un único espacio todas las precisiones disponibles (fp16, q8f16 y dos variantes de cuantización dinámica propietaria llamadas Youni Dynamic), con grafos ONNX acompañados de sus pesos externos (`*.onnx_data`), de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base está etiquetado como `modernbert`, lo que indica una arquitectura de tipo encoder basada en ModernBERT. No obstante, la model card no detalla el número de parámetros, la longitud de contexto ni los datos de entrenamiento. La relevancia de esta ficha radica en que ofrece métricas medidas de fidelidad, velocidad y memoria para cada precisión sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K), lo que facilita la elección de la variante adecuada para despliegue.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 3,3 GB en total. El pipeline no está declarado y el modelo cuenta con 38 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, según tag `modernbert`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, yd-q4sf16 (Youni Dynamic, 4,5 bits de media), yd-q4xf16 (Youni Dynamic, 5,3 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `convaiinnovations/laya-typed-decisions` está etiquetado como `modernbert`, una familia de encoders transformer que habitualmente emplea atención con rotación posicional (RoPE), activación GeGLU y atención lineal para contextos largos. La model card de esta exportación no proporciona detalles sobre el número de capas, dimensión oculta, cabezas de atención ni longitud máxima de secuencia.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste como RLHF o DPO. La model card sí describe el proceso de exportación y cuantización: los grafos float32 son la referencia a partir de la cual se construyen las demás precisiones, y las variantes que perdían calidad o no aportaban ventaja fueron eliminadas. Las cuantizaciones `yd-q4sf16` y `yd-q4xf16` emplean un esquema propietario denominado Youni Dynamic con 4,5 y 5,3 bits de media respectivamente, manteniendo el cómputo en float16.

## Capacidades

- El nombre del modelo (`typed-decisions`) sugiere una tarea de clasificación o toma de decisiones estructuradas, aunque la model card no describe explícitamente las capacidades.
- Al estar basado en ModernBERT, es previsible que soporte comprensión de texto y clasificación, pero no se confirma en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documenta modo de razonamiento (thinking) ni capacidades de visión o audio.
- La exportación ONNX permite ejecución en Python, C++, C#, WebGPU y WASM mediante ONNX Runtime.

## Casos de uso

- Clasificación de decisiones tipadas en producción: si el modelo base está diseñado para emitir decisiones con tipos predefinidos, la variante `q8f16` (506 MB, fidelidad 1.000 frente a float32) permitiría desplegarlo en servidores con GPU modesta manteniendo la calidad del modelo original.
- Inferencia en el navegador: las variantes compatibles con WASM y WebGPU (`fp16`, `q8f16`, `yd-q4sf16`, `yd-q4xf16`) permiten ejecutar el modelo en clientes web mediante transformers.js, útil para aplicaciones que requieren privacidad de datos sin enviar texto a un servidor.
- Despliegue en CPU: la model card indica que las precisiones están optimizadas para GPU con CUDA y para CPU en las variantes diseñadas para ello, lo que habilita su uso en entornos sin acelerador gráfico.
- Integración en pipelines C++ o C#: al publicar grafos ONNX con pesos externos, el modelo se puede cargar directamente desde aplicaciones nativas sin depender de Python, útil en sistemas embebidos o servicios de backend escritos en esos lenguajes.
- Prototipado con restricciones de memoria: la variante `yd-q4sf16` ocupa 302 MB y consume 559 MB de memoria en carga ligera, adecuada para entornos con 8 GB de RAM o menos.
- Evaluación comparativa de cuantizaciones: el repositorio publica fidelidad, velocidad y memoria para cada precisión, lo que permite seleccionar la variante óptima según el compromiso calidad/recursos en un caso concreto.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad (similitud coseno frente al grafo float32), velocidad y memoria medidas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.).

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 847 MB | GPU, CPU, WebGPU, WASM | 1.000 | 50,4 runs/s (GPU) | 1.081 MB |
| q8f16 | 506 MB | GPU, CPU, WASM | 1.000 | 49,1 runs/s (GPU) | 791 MB |
| yd-q4sf16 | 302 MB | GPU, CPU, WASM | 0,919 | 48,5 runs/s (GPU) | 559 MB |
| yd-q4xf16 | 343 MB | GPU, CPU, WASM | 0,951 | 49,3 runs/s (GPU) | 629 MB |

Una "run" corresponde a una llamada de todos los componentes del modelo sobre entradas grabadas. La memoria indicada es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 559 MB (yd-q4sf16) y 1.081 MB (fp16) en carga ligera según las mediciones del autor.
- GPU recomendadas: el autor midió sobre una RTX 4070 Ti de 12 GB; cualquier GPU con al menos 2 GB de VRAM debería poder cargar las variantes más pequeñas.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs consumer con 2 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 48,5 a 50,4 runs/s en GPU (RTX 4070 Ti) según la precisión; no se publican cifras para CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `convaiinnovations/laya-typed-decisions` es la única referencia directa, y no se documentan alternativas de la misma categoría ni sus métricas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base.
- No se documenta el riesgo de alucinación, aunque al tratarse presumiblemente de un encoder de clasificación, el riesgo principal sería de clasificación errónea más que de generación inventada.
- No se documenta la longitud máxima de contexto ni los idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `convaiinnovations/laya-typed-decisions`, ya que esta exportación hereda su licencia.
- Las cuantizaciones `yd-q4sf16` y `yd-q4xf16` pierden fidelidad frente a float32 (0,919 y 0,951 respectivamente); para tareas sensibles a la precisión conviene usar `fp16` o `q8f16`, que mantienen fidelidad 1.000.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad desde este repositorio.
- Las velocidades y memorias publicadas se midieron con ONNX Runtime 1.29 y un hardware concreto; otros entornos pueden variar.
- El repositorio tiene un tamaño total de 3,3 GB, lo que puede ser relevante para entornos con poco espacio en disco si se descargan todas las precisiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/laya-typed-decisions-ONNX
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
