# TiGa-RCE/orpheus-3b-0.1-ft-oQ6e

## Resumen

Orpheus-3b-0.1-ft-oQ6e es una cuantización mixta de precisión del modelo Orpheus de 3B de parámetros, publicada por el usuario TiGa-RCE en Hugging Face. Se trata de un checkpoint derivado (no de un entrenamiento original) generado con la herramienta oQ de oMLX v0.8.6rc1, que aplica cuantización afín por grupos con precisión mixta: la mayor parte de los pesos se almacena a 6 bits con grupo de 64 y una fracción menor a 8 bits, resultando en una media efectiva de 6,683 bits por peso.

El modelo base pertenece a la familia Orpheus, asociada a la arquitectura Llama según los tags del repositorio, con 3.300.867.072 parámetros totales. El propósito de esta publicación es ofrecer una versión compacta (2,8 GB de repositorio) optimizada para inferencia en Apple Silicon mediante la librería MLX, reduciendo el espacio de almacenamiento y los requisitos de memoria frente al checkpoint original en BF16.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de cuantización para despliegue local en hardware Apple, no de un modelo nuevo. No se dispone de información sobre el modelo base original, sus datos de entrenamiento, su licencia ni sus capacidades declaradas más allá de lo que indican los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (según tag del repositorio; detalles del modelo base no disponibles) |
| Parametros totales | 3.300.867.072 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 6 bits grupo 64 (90,846 % de los pesos), afín 8 bits grupo 64 (9,149 %), BF16 (0,005 %); media efectiva 6,683 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuantización MLX, librería mlx) |
| Tamano del repositorio | 2,8 GB (2,568 GiB de pesos) |
| Herramienta de cuantizacion | oQ / oMLX v0.8.6rc1 |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Orpheus más allá del tag `llama`, que sugiere una familia de transformers decoder-only. Tampoco se conocen el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Esta publicación no entrena el modelo: únicamente lo cuantiza.

La innovación técnica de este checkpoint es el esquema de cuantización mixta de oQ (oMLX). En lugar de aplicar una precisión uniforme, distribuye los pesos en tres niveles: la gran mayoría (2,999B parámetros lógicos) a 6 bits afín con grupo de 64, una fracción (0,302B) a 8 bits para preservar capas presumiblemente más sensibles, y un residuo mínimo en BF16. El resultado ocupa 2,568 GiB con una media de 6,683 bits/peso, un compromiso entre calidad y tamaño orientado a memoria unificada de Apple Silicon.

## Capacidades

- No se han declarado capacidades específicas en la información disponible.
- Por la arquitectura Llama del modelo base, cabe esperar generación de texto autoregresiva, aunque no está confirmado por el autor.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización a ~6,7 bits permiten ejecutar el modelo en Macs con memoria unificada, aprovechando los kernels optimizados de MLX para Metal.
- Prototipado rápido en portátiles: con 2,8 GB de pesos, el modelo cabe holgadamente en equipos con 16 GB de RAM unificada, lo que facilita experimentar sin GPU dedicada.
- Evaluación de pipelines de cuantización: sirve como referencia para comparar la calidad de oQ frente a otras herramientas (llama.cpp, GPTQ) sobre el mismo modelo base.
- Despliegue en entornos con restricciones de almacenamiento: el reducido tamaño del repositorio lo hace adecuado para distribución en dispositivos con disco limitado.
- Pruebas de integración con la librería MLX: útil para validar flujos de carga de safetensors cuantizados en aplicaciones macOS/iOS.
- Benchmarking de latencia en hardware Apple: permite medir throughput de un modelo de 3B a 6 bits en chips M-series como paso previo a decisiones de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,6-3 GB solo para pesos; con overhead de contexto y activaciones, se recomienda un mínimo de 6-8 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada; no aplicable a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: MLX (librería `mlx` / `mlx-lm`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato de cuantización oQ es específico de oMLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orpheus-3b-0.1-ft-oQ6e (este) | 3,3B | no disponible | MLX safetensors 6,683 bits | no disponible | Hugging Face |
| Modelo base Orpheus 3B (BF16) | 3,3B | no disponible | safetensors BF16 | no disponible | no confirmado en la información |
| Otras cuantizaciones del mismo base (GGUF/GPTQ) | 3,3B | no disponible | GGUF / GPTQ | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría más allá de las variantes de cuantización del propio modelo base.

## Limitaciones y advertencias

- La cuantización a 6,683 bits/peso puede degradar la calidad respecto al checkpoint original en BF16; no se aportan métricas de pérdida de rendimiento.
- No se especifica la licencia, por lo que el uso comercial es incierto y requiere contactar con el autor o consultar el modelo base.
- El formato MLX limita el despliegue a hardware Apple; no es portable a CUDA ni a servidores x86 convencionales.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de funcionamiento en producción.
- El autor advierte de que se re-cuantizó el 2026-12-09 con oMLX v0.8.6rc1; copias anteriores deben descartarse.
- La fecha de creación (2026) y la ausencia de pipeline declarado aconsejan verificar la integridad del artefacto antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TiGa-RCE/orpheus-3b-0.1-ft-oQ6e
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
