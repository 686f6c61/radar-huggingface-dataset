# nstiurca/Swift-1.5-Qwen3.8-27b-oQ8e-mtp

## Resumen

Swift-1.5-Qwen3.8-27b-oQ8e-mtp es una cuantización de precisión mixta del modelo Qwen3.8-27b, publicada por el usuario nstiurca en Hugging Face. El checkpoint conserva 27.781 millones de parámetros lógicos y se distribuye en formato MLX (safetensors), pensado para su ejecución en hardware Apple Silicon mediante la librería MLX. La cuantización se ha realizado con la herramienta oQ de oMLX v0.8.5, que asigna distintos formatos de almacenamiento según la sensibilidad de cada tensor.

El resultado es un checkpoint de 30,0 GB en disco (27,941 GiB) con una media efectiva de 8,639 bits por peso: el 98,143 % de los pesos (27.266 millones) se almacena en affine 8-bit con grupo de 64, mientras que un 1,857 % (516 millones) se mantiene en BF16. El modelo incorpora además una cabeza MTP (multi-token prediction) de 425 millones de parámetros y un codificador de visión de 461 millones, lo que indica que se trata de un modelo multimodal con decodificación especulativa integrada.

La relevancia de esta ficha es acotada: se trata de una republicación derivada, sin model card propia más allá de los datos de cuantización, sin licencia declarada y sin resultados de evaluación publicados. Es útil para quienes quieran ejecutar un modelo de ~27B multimodal con contexto y MTP en Macs con memoria unificada suficiente, pero no constituye una fuente primaria sobre las capacidades del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), multimodal con cabeza MTP; detalles no disponibles |
| Parámetros totales | 27.781.427.952 (27.781B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Affine 8-bit grupo 64 (98,143 % de pesos) + BF16 (1,857 %); media efectiva 8,639 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

Desglose de almacenamiento por componente:

| Componente | Pesos lógicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 26.896B | 28,579 GB / 26,617 GiB |
| Visión | 0,461B | 0,921 GB / 0,858 GiB |
| Cabeza MTP | 0,425B | 0,500 GB / 0,466 GiB |
| Total | 27,781B | 30,001 GB / 27,941 GiB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de las etiquetas del repositorio: `qwen3_5` (familia Qwen3.5), `mtp` (multi-token prediction) y la presencia de un módulo de visión de 461 millones de parámetros. Esto permite afirmar que el modelo base es un transformer multimodal con una cabeza de predicción multi-token, técnica habitualmente empleada para decodificación especulativa y para acelerar la generación autoregresiva. No se dispone de datos sobre número de capas, dimensión oculta, mecanismo de atención ni tipo de positional encoding.

Tampoco hay información sobre el entrenamiento: ni volumen de tokens, ni composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El único proceso documentado es la cuantización posterior con oMLX v0.8.5, que aplica precisión mixta: mantiene en BF16 un 1,857 % de los pesos (probablemente tensores sensibles como embeddings, normas o capas críticas) y cuantiza el resto en affine 8-bit con grupo de 64. El autor indica que el checkpoint se re-cuantizó el 2026-12-07 y recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5, aunque no se documentan evaluaciones específicas en esta ficha.
- Procesamiento de visión: el checkpoint incluye un codificador visual de 461 millones de parámetros, por lo que cabe esperar entrada de imágenes, si bien no se detalla la resolución, el número de tokens visuales ni las tareas soportadas.
- Predicción multi-token (MTP): cabeza de 425 millones de parámetros que permite generar varios tokens por paso, con el consiguiente aumento de throughput en decodificación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Modo thinking u otras capacidades especiales: no disponible.
- Ejecución en Apple Silicon: capacidad operativa real, ya que el formato MLX está diseñado para memoria unificada de chips M-series.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 27,941 GiB encaja en equipos con 32 GB o más de memoria unificada (M2/M3/M4 Pro con 36 GB, Max con 48-64 GB), permitiendo ejecutar un modelo de ~27B multimodal sin GPU dedicada.
- Prototipado de asistentes multimodales en local: gracias al codificador de visión, se puede construir un pipeline de pregunta-respuesta sobre imágenes en estaciones de trabajo Apple sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Evaluación de cuantización oQ: sirve como referencia práctica para medir la pérdida de calidad de affine 8-bit grupo 64 frente al BF16 original en tareas concretas del equipo.
- Generación de texto asistida por MTP: la cabeza de predicción multi-token permite experimentar con decodificación especulativa para reducir latencia en aplicaciones interactivas (chat, autocompletado) sobre MLX.
- Investigación en eficiencia de inferencia: comparar throughput y calidad entre este checkpoint de 8,639 bits/peso y alternativas de 4 bits o BF16 en el mismo hardware.
- Desarrollo de demos offline: aplicaciones de escritorio para macOS que requieran un modelo grande sin conexión, aprovechando el formato nativo de MLX y su integración con el ecosistema Swift/Python de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta métricas de almacenamiento y bits por peso, no evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 27,941 GiB en disco; en inferencia se necesita al menos esa cantidad más overhead de KV cache y activaciones, por lo que se recomienda un mínimo de 32 GB de memoria unificada y, para contextos largos, 48-64 GB.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 en variantes Pro, Max o Ultra). No es compatible de forma nativa con CUDA; requeriría conversión a otro formato para GPU NVIDIA.
- ¿Cabe en GPU de consumo? En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe en 8 bits; sería necesario cuantizar a 4 bits o usar offloading. En Mac, sí cabe en configuraciones de 32 GB o superiores.
- Opciones de despliegue: `mlx-lm` y el ecosistema MLX (mlx-examples, mlx-lm.server) son las vías naturales. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en el repositorio.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere una mejora de velocidad frente a decodificación token a token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-oQ8e-mtp | 27,781B | no disponible | Affine 8-bit + BF16 (8,639 bits/peso) | no disponible | Hugging Face, formato MLX |
| Modelo base Qwen3.5-27B (referencia) | ~27B | no disponible | BF16 original | no disponible | no confirmado en la información |
| Otras cuantizaciones MLX del mismo base | ~27B | no disponible | 4-bit / 6-bit típicas | no disponible | no disponible |

No se dispone de datos verificados de benchmarks ni de especificaciones del modelo base que permitan una comparación cuantitativa rigurosa. La comparativa se limita a formato y tamaño.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base Qwen3.5 antes de cualquier despliegue en producción.
- Model card mínima: solo documenta la cuantización; no hay información sobre sesgos, alineamiento, idiomas ni evaluación de seguridad.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado para este checkpoint; la cuantización a 8 bits puede introducir degradación adicional no medida.
- Pérdida de calidad por cuantización: aunque 8,639 bits/peso es conservador, el 98,143 % de los pesos en affine 8-bit grupo 64 no equivale al BF16 original; conviene validar en la tarea concreta.
- Dependencia de hardware Apple: el formato MLX limita su uso a Apple Silicon; no es directamente portable a CUDA sin conversión.
- Contexto e idiomas desconocidos: no se puede planificar un despliegue multilingüe o de contexto largo sin verificar el modelo base.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria y el soporte.
- Fecha de creación futura en los metadatos (2026-12-07): conviene verificar la integridad del repositorio y la versión de oMLX utilizada.

## Enlaces

- Hugging Face: https://huggingface.co/nstiurca/Swift-1.5-Qwen3.8-27b-oQ8e-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen3.5: no disponible en la información proporcionada
- Papers, blogs o demos adicionales: no disponible
