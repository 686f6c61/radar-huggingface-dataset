# robrrrrt/flint-oQ6e

## Resumen

flint-oQ6e es una cuantización de precisión mixta del modelo RecursiveSI/flint, publicada por el usuario robrrrrt. Se trata de un checkpoint de 39.785 millones de parámetros (aproximadamente 39,8B) convertido a formato MLX mediante oQ, la herramienta de cuantización de precisión mixta de oMLX, con un promedio efectivo de 6,600 bits por peso. El resultado ocupa 32,8 GB en disco y está pensado para ejecutarse en Apple silicon a través de oMLX, aunque la conversión se realizó en Linux sobre una GPU NVIDIA H200.

El modelo base, RecursiveSI/flint, es un transformer de 39,8B parámetros en bfloat16 con una ventana de contexto declarada de 256K tokens. La cuantización preserva la práctica totalidad de los pesos en 6 bits (95,1% de los pesos lógicos), con una fracción menor en 8 bits y un residuo en BF16, una distribución típica de las estrategias de precisión mixta que buscan proteger capas sensibles. No se ha publicado información sobre la composición del dataset de entrenamiento ni sobre el proceso de alineación del modelo base.

La relevancia de este checkpoint es fundamentalmente práctica: permite ejecutar un modelo de casi 40B parámetros en un Mac con 48 GB de memoria unificada, con un rendimiento medido de unos 115 tokens/s en decodificación sobre un M5 Max. El autor lo marca explícitamente como beta y advierte de que no existen benchmarks de calidad; la única validación publicada es una prueba de carga y generación que produjo un parser de duraciones ISO-8601 funcional con sus cinco tests superados. Es, por tanto, un artefacto para experimentación temprana, no para producción sin evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (límite del modelo); 17K en Mac de 48 GB con guarda equilibrada |
| Tipos de cuantizacion | Affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16; promedio 6,600 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 32,8 GB en repo |

## Arquitectura y entrenamiento

La información disponible describe únicamente el proceso de cuantización, no la arquitectura interna del modelo base. Sabemos que RecursiveSI/flint es un transformer de 39,8B parámetros en bfloat16 con contexto de 256K tokens, y que la model card menciona una "cabeza MTP" (multi-token prediction) que no se incluyó en este checkpoint cuantizado. También se mencionan "torres no textuales" que fueron descartadas, lo que sugiere que el modelo base podría tener componentes multimodales, aunque no se confirma.

El proceso de cuantización sí está documentado con detalle: se usó oQ (oMLX v0.8.6rc1) con el cuantizador oQe afín, ejecutado en Linux con CUDA sobre una NVIDIA H200 de 140 GiB. La calibración empleó 128 muestras de 512 tokens. Se aplicaron 19 parches sobre el upstream de oMLX, incluyendo correcciones para desbordamiento de `segmented_mm` en los Grams de expertos CUDA, reanudación de rangos de expertos tras interrupciones y compilación de refinamiento afín en CUDA. Las matmuls en float32 se ejecutaron a precisión completa (`MLX_ENABLE_TF32=0`), por lo que el resultado no es byte-idéntico a una conversión nativa en Mac, donde las matmuls usan TF32 en GPUs de clase M5. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo, con ventana de hasta 256K tokens en hardware suficiente.
- Generación de código: la única prueba publicada generó un parser de duraciones ISO-8601 funcional con cinco tests superados.
- Razonamiento de un solo turno con sampling recomendado (temperatura 1.0); en modo greedy se observó un bucle de repetición.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la cabeza MTP y las posibles torres no textuales quedaron fuera del checkpoint.

## Casos de uso

- Experimentación con modelos de ~40B en Apple silicon: el checkpoint cabe en un Mac de 64 GB o más con contexto completo, y en uno de 48 GB con unos 17K tokens, lo que permite probar un modelo grande en hardware de consumo sin GPU dedicada.
- Generación de código en local para prototipado: la prueba publicada con un parser ISO-8601 sugiere utilidad para tareas de programación acotadas, siempre con sampling a temperatura 1.0 y validación humana del resultado.
- Procesamiento de documentos largos en local: con 64 GB de RAM se dispone de la ventana completa de 256K tokens, adecuada para resumir o extraer información de contratos, informes o bases de código extensas sin salir del equipo.
- Asistente conversacional de escritorio: el rendimiento de ~115 tokens/s en un M5 Max permite interacción fluida en un chat local, aunque la ausencia de benchmarks de calidad obliga a evaluar las respuestas antes de cualquier uso real.
- Evaluación comparativa de técnicas de cuantización: al estar documentados los parches, la calibración y la distribución de bits, sirve como caso de estudio reproducible para investigadores que comparen oQe con otras estrategias de precisión mixta.
- Base para fine-tuning ligero o adaptación de dominio: al ser Apache 2.0 y estar en safetensors MLX, se puede partir de él para ajustes posteriores, aunque la cuantización de 6 bits limita la calidad del ajuste fino frente al modelo en bfloat16.
- Despliegue en entornos con restricciones de conectividad: la inferencia totalmente local evita enviar datos sensibles a APIs externas, un requisito habitual en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente "No quality benchmarks yet". La única medición publicada es de rendimiento de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Tamano cargado | 30,74 GB | oMLX, M5 Max 48 GB |
| Velocidad de decodificacion | ~115 tokens/s | batch 1, guarda de memoria equilibrada |
| Contexto maximo con 48 GB | 17K tokens | guarda equilibrada por defecto |
| Contexto maximo con 64 GB o mas | 256K tokens (completo) | guarda equilibrada por defecto |
| KV cache | ~3,5 GiB por 128K tokens (fp16) | — |

## Requisitos de hardware

- VRAM/RAM estimada: 30,74 GB cargados en oMLX; el archivo en disco es de 32,8 GB y el presupuesto de memoria cuenta los pesos a 1,05× el tamaño de archivo.
- GPU recomendadas: Apple silicon con memoria unificada de 64 GB o más para contexto completo; 48 GB solo alcanza unos 17K tokens con la guarda por defecto. En 24 GB y 36 GB no cabe.
- Cabe en GPU de consumo: sí, en Macs de gama alta (M5 Max de 48 GB probado); no se documenta soporte en GPUs NVIDIA de consumo para este checkpoint MLX.
- Opciones de despliegue: oMLX (probado con la rama `feat/standalone-cuda-oqh`), mlx 0.32.5, mlx-lm 0.32.3.dev8, mlx-vlm 0.8.1. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~115 tokens/s en decodificación sobre M5 Max de 48 GB con batch 1; no hay datos de prefill ni de throughput agregado.
- Ajuste de memoria: se recomienda elevar `iogpu.wired_limit_mb` (probado con 44694); con el límite por defecto de macOS el contexto disponible se reduce.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos de la misma categoría, por lo que no es posible establecer una comparativa rigurosa de parámetros, contexto, rendimiento o licencia frente a alternativas.

## Limitaciones y advertencias

- Estado beta explícito: el autor advierte de que no hay benchmarks de calidad y de que la herramienta de conversión (oMLX con soporte CUDA independiente) no es una versión oficial de oMLX.
- Riesgo de repetición: en una ejecución greedy (temperatura 0) el modelo entró en un bucle de repetición; se debe usar el sampling de `generation_config.json` (temperatura 1.0).
- Contexto efectivo reducido en hardware modesto: en un Mac de 48 GB solo se alcanzan unos 17K tokens, muy por debajo de los 256K nominales.
- Componentes omitidos: la cabeza MTP y las posibles torres no textuales no están incluidas, por lo que el modelo es solo de texto y puede diferir del base en tareas que dependieran de esas partes.
- Sin datos de sesgos ni de alucinación: no se ha publicado evaluación de sesgos, toxicidad o tasas de alucinación; debe asumirse el riesgo habitual de un modelo sin benchmarks públicos.
- Idiomas no declarados: se desconoce el soporte multilingüe real; no se recomienda asumir cobertura de castellano sin evaluación previa.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de RecursiveSI/flint conviene verificar que el modelo base mantiene la misma licencia y no impone restricciones adicionales.
- Reproducibilidad limitada: la conversión usó 19 parches sobre upstream y precisión float32 completa; no es byte-idéntica a una conversión nativa en Mac, lo que dificulta comparaciones exactas entre entornos.
- Ecosistema restringido: el formato es MLX y no se documenta compatibilidad con vLLM, llama.cpp u Ollama, lo que limita el despliegue fuera de Apple silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/flint-oQ6e
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Commit de la rama de cuantización CUDA: https://github.com/robrrrrt/omlx/commit/84f847b3d3785837fda26c4b6931ecb78d5dbcba
