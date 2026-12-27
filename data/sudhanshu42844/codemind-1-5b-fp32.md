# sudhanshu42844/codemind-1.5b-fp32

## Resumen

CodeMind 1.5B es un modelo de generación y autocompletado de código desarrollado por Sudhanshu Shukla (Sudhanshu Shukla's AI Lab) a partir del modelo base Qwen/Qwen2.5-Coder-1.5B. Su propósito es el rellenado de código entre dos fragmentos (fill-in-the-middle, FIM) en Python, Java, JavaScript y TypeScript, con un tamaño reducido que permite ejecutarlo en un portátil y mantener el código íntegramente en local, sin enviar contexto a servicios externos.

El modelo se ha obtenido en dos fases: un ajuste supervisado (SFT) sobre 2.000.000 de ejemplos FIM durante 31.250 pasos en Cloud TPU v6e, seguido de un ajuste con DPO (Direct Preference Optimization) sobre 402 pares de preferencia generados automáticamente mediante la ejecución de pruebas unitarias, donde la respuesta preferida es la que pasa los tests y la rechazada la que falla. La arquitectura es Qwen2ForCausalLM con 28 capas, dimensión oculta de 1.536, 12 cabezas de atención (2 cabezas de key-value) y pesos densos en float32.

Es relevante porque combina un modelo pequeño (1,54B parámetros, licencia Apache-2.0) con una técnica de alineamiento basada en retroalimentación de ejecución en lugar de un modelo de recompensa aprendido o etiquetado humano, lo que resulta reproducible y barato para equipos que quieran entrenar asistentes de código locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal con atención híbrida: ventana deslizante de 96 tokens en tres de cada cuatro capas y atención causal completa en la cuarta; 28 capas, hidden size 1.536, 12 cabezas de atención, 2 cabezas KV) |
| Parámetros totales | 1.777.088.000 según metadatos del Hub; 1,54B según la model card (embeddings de entrada y salida atados) |
| Parámetros activos | No aplica (modelo denso; la model card indica que los adaptadores MoE entrenados en la fase SFT no forman parte de este checkpoint) |
| Longitud de contexto | 512 tokens durante el SFT; longitud máxima nativa de Qwen2.5-Coder-1.5B no disponible en la información proporcionada |
| Tipos de cuantización | No se distribuyen versiones cuantizadas en el repositorio; pesos originales en float32. La model card recomienda inferencia en bfloat16 (≈3,5 GB) sin pérdida de calidad relevante |
| Idiomas soportados | Inglés (etiqueta `en`); lenguajes de programación: Python, Java, JavaScript y TypeScript |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` en float32, repositorio de ≈7,1 GB |

## Arquitectura y entrenamiento

CodeMind emplea la arquitectura Qwen2ForCausalLM heredada de Qwen2.5-Coder-1.5B, con atención híbrida que alterna ventana deslizante de 96 tokens en tres de cada cuatro capas con atención causal completa en cada cuarta capa. El vocabulario y los tokens especiales de FIM son los de Qwen2.5-Coder: `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, junto con `<|fim_pad|>`, `<|file_sep|>`, `<|repo_name|>` y `<|im_end|>`. La model card indica que el tamaño real del checkpoint denso es 1,54B parámetros, aunque los metadatos del Hub reportan 1.777.088.000.

El entrenamiento se realizó en dos fases. La primera consistió en un SFT sobre 2.000.000 de ejemplos fill-in-the-middle en los cuatro lenguajes, con contexto de 512 tokens, 31.250 pasos con lotes de 64 ejemplos y una duración de aproximadamente 4,6 horas en Cloud TPU v6e; la model card menciona además que en esta fase se entrenaron adaptadores MoE (top-2 de 4, en las dos últimas capas) que no se incluyen en este checkpoint. La segunda fase aplicó DPO con función de pérdida sigmoide, β = 0,1, política de referencia congelada (el modelo SFT), optimizador Adafactor con tasa de aprendizaje 5e-6, lotes de 16 micro-lotes de un par, longitud de secuencia 768 y una época sobre 381 pares de entrenamiento y 21 de validación, durante 27 minutos en un chip Cloud TPU v6e. Los pares se construyeron muestreando 8 completions por problema (temperatura 0,9, top-p 0,95) y comparando las que pasaban las pruebas unitarias con `python`, `node`, `tsc` + `node` o `javac` + `java` frente a las que fallaban: 34 pares de Python (HumanEval+ / EvalPlus), 154 de JavaScript, 146 de TypeScript y 68 de Java (MultiPL-E HumanEval + MBPP), 402 en total.

## Capacidades

- Generación de código y autocompletado fill-in-the-middle (FIM) mediante los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, con el código previo y posterior al cursor como contexto.
- Soporte de Python, Java, JavaScript y TypeScript como lenguajes principales de entrenamiento.
- Capacidad conversacional declarada en los tags del repositorio (etiqueta `conversational`).
- Generación en inglés como idioma natural etiquetado.
- Razonamiento sobre funciones autocontenidas, orientado a pruebas unitarias que verifican el comportamiento del código.
- Alineamiento hacia código que pasa pruebas unitarias gracias a la fase de DPO basada en retroalimentación de ejecución.

No se declaran capacidades de visión, audio, tool calling, function calling ni modo de razonamiento con etiquetas think en la información proporcionada.

## Casos de uso

- Autocompletado en el editor local: integrado en un IDE o en un plugin que captura el texto previo y posterior al cursor, el modelo rellena la función o bloque intermedio. Es adecuado por su tamaño reducido y su entrenamiento específico en FIM, y permite mantener el código en la máquina del desarrollador.
- Completado de funciones en pipelines de generación de código: el modelo puede recibir un prefijo de función y un sufijo con la llamada, y generar el cuerpo. Sirve para prototipado rápido de scripts de Python o Java en entornos aislados.
- Asistencia para principiantes o ejercicios de programación: al haber sido entrenado con ejemplos de HumanEval+ y MultiPL-E, puede resolver funciones autocontenidas con pruebas unitarias, útil en entornos de formación con restricciones de conectividad.
- Corrección iterativa basada en pruebas: dado un problema con pruebas unitarias y una candidate rechazada, el modelo puede proponer una alternativa; es la capacidad alineada directamente mediante DPO con retroalimentación de ejecución.
- Completado de código con contexto largo moderado en tareas de edición: con un contexto de entrenamiento de 512 tokens, encaja en completar funciones, métodos o clases pequeñas más que ficheros completos.
- Modelo base para investigación sobre DPO con retroalimentación de ejecución: el repositorio documenta la receta completa (datasets, hiperparámetros, curvas de pérdida y precisión de preferencia), lo que lo hace útil como línea base reproducible en experimentos de alineamiento con pruebas unitarias.
- Despliegue en entornos con requisitos de confidencialidad: al ser Apache-2.0 y ejecutarse en portátil, puede incorporarse en equipos que no pueden enviar código a servicios en la nube.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible proceden de muestras locales pequeñas y de la evaluación de preferencias, no de benchmarks completos.

| Fase | Métrica | Resultado |
|---|---|---|
| SFT | Perplejidad de validación en tokens del span faltante (split FIM held-out) | 10,7 (loss 2,571 → 2,370) |
| SFT | Muestra local HumanEval / HumanEval+ (10 tareas) | 4/10 · 4/10 |
| SFT | Muestra local MBPP / MBPP+ (8 tareas) | 2/8 · 1/8 |
| DPO | Precisión de preferencia en pares held-out | 81% (17 de 21 pares; azar = 50%) |
| DPO | DPO loss en held-out | 0,693 → 0,456 |
| DPO | Margen de recompensa en held-out | 0,82 |

La model card advierte explícitamente de que la precisión de preferencia mide cómo ordena el modelo una respuesta que pasa las pruebas frente a una que falla, y no es un pass@1; no se ha ejecutado una comparación completa de pass@1 entre SFT y DPO sobre los benchmarks íntegros.

## Requisitos de hardware

- Inferencia en float32: aproximadamente 7,1 GB de pesos; requiere al menos 8 GB de VRAM o memoria de sistema para cargar el checkpoint completo, y holgura adicional para el contexto.
- Inferencia en bfloat16 (recomendada por la model card): aproximadamente 3,5 GB de pesos, cómodo en GPUs de consumo de 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070, RTX 4080, RTX 4090) y en GPUs de centro de datos (A100, H100).
- Ejecución en CPU: viable según la model card, con latencias mayores no cuantificadas.
- Opciones de despliegue: la model card documenta `transformers` (versión 5.20.2 usada para guardar el checkpoint) con `device_map="auto"` y el paquete `accelerate`, o `model.to("cuda")`/CPU si no se usa `accelerate`. Los tags del repositorio incluyen `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI y con Inference Endpoints de Hugging Face. No se menciona compatibilidad con llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| CodeMind 1.5B FP32 | 1,54B (1.777.088.000 según metadatos) | 512 tokens (SFT) | Apache-2.0 | Hugging Face (`sudhanshu42844/codemind-1.5b-fp32`), 176 descargas |
| Qwen/Qwen2.5-Coder-1.5B (modelo base) | 1,54B | No disponible en la información | Apache-2.0 (según la model card del hijo) | Hugging Face |
| Otros modelos de autocompletado de código de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de benchmarks completos para ninguno de los modelos, por lo que no es posible comparar rendimiento más allá de la relación base-derivado explicitada en la model card.

## Limitaciones y advertencias

- Evaluación reducida: las métricas proceden de 18 tareas y 21 pares de validación, no de benchmarks completos; no hay pass@1 comparativo entre SFT y DPO sobre HumanEval, HumanEval+, MBPP o MultiPL-E.
- Pesos densos únicamente: los adaptadores MoE entrenados durante el SFT (top-2 de 4, en las dos últimas capas) no se incluyen en este checkpoint y DPO solo actualizó los pesos densos, por lo que el comportamiento difiere del modelo completo de la fase SFT.
- Contexto corto de entrenamiento: los ejemplos FIM tenían 512 tokens; la calidad en ficheros largos o en completado a nivel de repositorio no se ha probado.
- Enfoque a funciones autocontenidas: los problemas usados en DPO son funciones autónomas; el completado a nivel de repositorio está sin validar.
- Solo inglés: el modelo tiene etiqueta de idioma `en`; no se declara soporte multilingüe adicional.
- Riesgo de código incorrecto o inseguro: la model card advierte de que, como cualquier modelo de código, puede producir soluciones erróneas, vulnerabilidades o código con restricciones de licencia heredadas del entrenamiento; se recomienda revisión humana y análisis estático.
- Consideraciones de licencia: el modelo se publica bajo Apache-2.0, pero el código generado puede arrastrar obligaciones de licencia del corpus de entrenamiento; la model card menciona este riesgo sin detallar la composición del dataset original de Qwen2.5-Coder.
- Repositorio con escasa tracción: 176 descargas y 0 likes en el momento de la consulta, sin validadación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudhanshu42844/codemind-1.5b-fp32
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Página del laboratorio: https://su394611-del.github.io/codemind/
- Dataset MultiPL-E: nuprl/MultiPL-E (referenciado en los tags del repositorio)
- Dataset HumanEval+: evalplus/humanevalplus (referenciado en los tags del repositorio)
- Paper FIM: arXiv:2207.14255
- Paper DPO: arXiv:2305.18290
