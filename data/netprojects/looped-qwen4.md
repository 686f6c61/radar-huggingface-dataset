# netprojects/Looped-Qwen4

## Resumen

Looped-Qwen4 es un adaptador experimental de profundidad recurrente (recurrent-depth) para el modelo Qwen4-35B-A3B. No es un modelo entrenado desde cero, sino un conjunto de pesos de mezcla que permiten ejecutar las capas centrales del modelo base (capas 12 a 27, 16 de 40) dos o tres veces sobre los mismos pesos, aumentando el cómputo en tiempo de inferencia sin incrementar el número de parámetros. El adaptador de bucle fue diseñado y entrenado por Jason Titus; el repositorio `netprojects/Looped-Qwen4` se limita a empaquetar esos pesos para que funcionen en MLX y en GGUF/llama.cpp con un único flag.

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador ocupa apenas 94 MB en GGUF F32 y entre 24 y 25 MB en MLX, y añade menos de 1 GB de memoria pico durante la inferencia. Su relevancia actual radica en que demuestra una vía barata de escalar cómputo en test-time sobre un modelo ya entrenado, sin reentrenar el modelo base.

El estado declarado por el autor es experimental (7 de diciembre de 2026). En la re-prueba controlada de la versión 2.2, tres pasadas empatan con Qwen4 plano en rendimiento global (82,6 % frente a 82,0 %), pero reducen a la mitad los tokens de razonamiento en planificación y corrección de errores, mientras que en matemáticas abiertas y programación competitiva no ahorran casi nada y tardan aproximadamente 1,8 veces más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad recurrente (recurrent-depth); capas centrales 12-27 (16 de 40) reejecutadas 2 o 3 veces |
| Parametros totales | 35B en el modelo base (23.412.746 en el fichero safetensors del adaptador; pesos de bucle de 24-25 MB en MLX y 94 MB en GGUF F32) |
| Parametros activos | 3B (modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit, 4-bit y 5-bit (builds LayerFit); GGUF Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador implementa profundidad recurrente según el enfoque de Geiping et al. (2025, arXiv:2502.05171): las capas centrales del modelo se ejecutan varias veces seguidas y entre pasadas se intercalan pequeñas capas de mezcla entrenadas específicamente para ello. El modelo base permanece intacto; solo se añaden esos pesos de mezcla, que en el caso de MLX son copias sin modificar y en GGUF una conversión de formato.

El adaptador fue entrenado por Jason Titus y liberado como v2.2 (revisión `bdabe89e`) bajo licencia MIT. No hay información disponible sobre el volumen de tokens, la composición del dataset ni si se emplearon RLHF o DPO en el entrenamiento del adaptador. La innovación técnica principal es el bucle de profundidad con la técnica LoopCD-Hidden descrita en el write-up del autor: permite aumentar el cómputo efectivo en tiempo de inferencia sin cambiar el número de parámetros. A una pasada, la salida coincide exactamente con la del modelo plano (mismos tokens y mismo top-5 verificado en Q4_K_XL con llama.cpp Metal y en LayerFit 4-bit con MLX). Con el bucle activo, el MTP (drafting integrado) queda desactivado, por lo que se pierden sus aceleraciones.

## Capacidades

- Generación de texto y razonamiento multi-paso con cómputo adicional en tiempo de inferencia mediante 2 o 3 pasadas por las capas centrales.
- Planificación y corrección de errores con aproximadamente la mitad de tokens de razonamiento que el modelo plano, según la re-prueba v2.2.
- Razonamiento matemático y programación competitiva, aunque en estos dominios el bucle no aporta ahorro y multiplica el tiempo por 1,8.
- Soporte de tool calling y function calling heredado del modelo base Qwen4-35B-A3B.
- Capacidades de agente y razonamiento multi-paso, para las que el autor recomienda 3 pasadas.
- Capacidades multilingües heredadas del modelo base (idiomas concretos no disponibles).
- Capacidades de visión del modelo base no verificadas con el bucle: solo se ha probado con texto.

## Casos de uso

- Agentes autónomos con tool calling: con 3 pasadas el adaptador reduce a la mitad los tokens de pensamiento en tareas de planificación, lo que abarata las cadenas de llamadas a herramientas en producción manteniendo una calidad global equivalente (82,6 % frente a 82,0 %).
- Corrección de errores y depuración de código: el autor recomienda 3 pasadas para bug fixing, donde el bucle reduce el consumo de tokens de razonamiento sin degradar el resultado.
- Asistentes de planificación de proyectos: la mejora en tokens de pensamiento en tareas de planificación lo hace adecuado para descomponer objetivos en subtareas dentro de pipelines de agentes.
- Despliegue local en Apple Silicon: los builds MLX LayerFit 3/4/5-bit corren en Mac con el tool `looped-qwen4` y permiten alternar entre 1, 2 y 3 pasadas según la carga.
- Despliegue multiplataforma con llama.cpp: el GGUF Q4_K_XL con el `llama-server` parcheado funciona en Mac, Windows y Linux con aceleración Metal, CUDA, Vulkan o CPU.
- Experimentación en investigación sobre test-time compute: sirve como banco de pruebas reproducible para estudiar profundidad recurrente sobre un MoE ya entrenado, con la salida a 1 pasada idéntica al modelo plano.
- Inferencia con presupuesto de latencia ajustable: elegir 1, 2 o 3 pasadas permite intercambiar velocidad (90/68/54 tok/s en M5 Max con MLX 4-bit) por profundidad de razonamiento sin cambiar de modelo.

## Benchmarks y rendimiento

Datos de la re-prueba controlada v2.2 de Jason Titus y de las mediciones del empaquetador en un M5 Max:

| Metrica | Qwen4 plano (1 pasada) | 3 pasadas | Notas |
|---|---|---|---|
| Rendimiento global | 82,0 % | 82,6 % | Re-prueba v2.2, empate técnico |
| Tokens de pensamiento en planificación y bug fixing | Referencia | ~50 % | Ahorro aproximado de la mitad |
| Tokens de pensamiento en matemáticas abiertas y código competitivo | Referencia | ~0 % de ahorro | Tiempo ~1,8x |

| Build | tok/s a 1 / 2 / 3 pasadas | Memoria pico |
|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-4bit (MLX, M5 Max) | 90 / 68 / 54 | 20,8 / 20,9 / 21,0 GB |
| Qwen4-35B-A3B-GGUF Q4_K_XL (llama.cpp Metal, M5 Max) | 88 / 64 / 50 | 23,9 / 24,4 / 24,9 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: unos 21 GB con MLX 4-bit y unos 25 GB con GGUF Q4_K_XL; el bucle añade menos de 1 GB sobre el modelo plano.
- GPU recomendadas: Apple Silicon de gama alta (medido en M5 Max); en el lado NVIDIA, el modelo base de 35B en 4-bit encaja en A100 40 GB, H100 y RTX 4090 24 GB (esta última al límite con el GGUF Q4_K_XL).
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB con cuantización 4-bit y en Mac con memoria unificada de 24 GB o más; las variantes 3-bit reducen aún más el requisito.
- Opciones de despliegue: tool `looped-qwen4` para MLX (`pip install "looped-qwen4-mlx[mlx] @ git+https://github.com/internet-projects/looped-qwen4"`) y `llama-server` parcheado de los zips precompilados (Metal, CUDA, Vulkan, CPU). LM Studio, Ollama y llama.cpp estándar cargan los mismos ficheros pero ejecutan el modelo plano, sin bucle.
- Latencia y throughput: 90/68/54 tok/s en MLX 4-bit y 88/64/50 tok/s en GGUF Q4_K_XL sobre M5 Max; 2 pasadas rinden en torno al 75 % de la velocidad plana y 3 pasadas en torno al 60 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4 (este) | 35B totales / 3B activos + adaptador de bucle | no disponible | MoE con profundidad recurrente (2-3 pasadas) | MIT | Hugging Face, MLX y GGUF |
| Qwen4-35B-A3B (base, 1 pasada) | 35B totales / 3B activos | no disponible | MoE estándar | no disponible en la información | Hugging Face |
| Looped-Qwen4-35B-A3B de Jason Titus | 35B totales / 3B activos + adaptador | no disponible | Adaptador de bucle original (v2.2) | MIT | Hugging Face |

No se dispone de datos de contexto ni de benchmarks estándar de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita a los resultados de la re-prueba v2.2 recogidos arriba.

## Limitaciones y advertencias

- Estado experimental: los resultados de calidad provienen de una re-prueba controlada del autor del bucle, no de una evaluación independiente a gran escala.
- Solo probado con texto; no se ha verificado la entrada de imágenes con el bucle activo.
- El MTP (drafting integrado) queda desactivado mientras el bucle está activo, por lo que se pierden sus aceleraciones.
- Requiere el tool propio (MLX) o el `llama.cpp` parcheado (GGUF); LM Studio, Ollama y llama.cpp estándar ejecutan el modelo plano sin bucle.
- Solo existen ficheros de bucle para 2 y 3 pasadas, las variantes entrenadas por Jason Titus.
- En matemáticas abiertas y programación competitiva el bucle no ahorra tokens y multiplica el tiempo por 1,8; el autor recomienda usar 1 pasada en esos dominios.
- Riesgo de alucinación y sesgos: no hay información específica publicada para este adaptador; hereda los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponible; no se ha documentado el comportamiento multilingüe con el bucle.
- Licencia MIT para el adaptador, pero el uso comercial del modelo base Qwen4-35B-A3B queda sujeto a la licencia de Qwen, no detallada en la información disponible.
- El repositorio no está afiliado a Qwen ni al autor del bucle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Looped-Qwen4
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Scorecard v2.2: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Write-up del autor del bucle: https://blog.tiltastech.com/projects/looped-qwen4-35b-recurrent-depth
- Código del bucle: https://github.com/jasontitus/loopedqwen
- Tool, parche de llama.cpp y releases: https://github.com/internet-projects/looped-qwen4
- Última release con zips precompilados: https://github.com/internet-projects/looped-qwen4/releases/latest
- Paper de referencia (recurrent depth): https://arxiv.org/abs/2502.05171
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
