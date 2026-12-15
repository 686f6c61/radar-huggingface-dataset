# PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B UNCENSORED + Cyber-Frost's trained update es un modelo GGUF derivado de Qwen4-35B-A3B, una arquitectura MoE de Qwen, publicado por el usuario PurpleYoba. El modelo combina dos ediciones publicadas por terceros: la eliminación de rechazos de DealignAI y el LoRA entrenado de Cyber-Frost-35B de Blackfrost AI (orientado a ciberseguridad, uso de herramientas, ciencia y razonamiento matemático), todo empaquetado en el formato UD-Q4_K_XL de Unsloth. El autor no es DealignAI, Blackfrost AI, Unsloth ni el equipo de Qwen, y ninguno de ellos ha respaldado la combinación.

La relevancia del modelo radica en que el autor reconstruyó ambas ediciones a precisión completa (BF16) antes de fusionarlas, en lugar de aplicar la edición de DealignAI sobre una rejilla Q8_0 ya cuantizada, donde gran parte de la actualización se pierde por redondeo. Según las mediciones del autor, el resultado mantiene el nivel de rechazos de DealignAI (0-1 de 48 prompts dañinos) y conserva el efecto del entrenamiento de Cyber-Frost sobre texto de seguridad y ciencia. El autor lo describe explícitamente como un experimento parcialmente probado, no como una versión lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B; incluye bloque MTP y componente de visión |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | A3B, es decir, aproximadamente 3B activos (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (formato de Unsloth); tensores modificados en Q8_0; MTP en Q8_0 y BF16; proyector multimodal en BF16 y F16; DFlash2 en Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | dealignai-community-model-license-v0.3 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp), en dos shards principales más archivos auxiliares |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE con aproximadamente 35B parámetros totales y unos 3B activos, que incluye un bloque MTP (multi-token prediction), un componente de visión (mmproj) y un shard de engramas de Unsloth. Sobre esa base, el autor aplicó dos ediciones reconstruidas a precisión completa:

La edición de DealignAI elimina rechazos y afecta a 45 tensores (escritores residuales densos: `ffn_down_shexp`, `ssm_out`, `attn_output`, capas 10-34). Como DealignAI no publica pesos BF16, el autor ajustó el cambio de cada tensor como una proyección de rango 2 con una escala por fila, consiguiendo que cada tensor reconstruido quede dentro de un paso de redondeo Q8_0 del archivo original de DealignAI.

La actualización entrenada de Cyber-Frost se extrajo como la diferencia entre los pesos publicados de Cyber-Frost y su base con ablación de rechazos reconstruida exactamente según la receta de Blackfrost (`DWM_RECIPE/`). El resultado son 310 tensores almacenados como factores de rango 32, con un tamaño mediano del 0,345% de un peso frente al 0,343% del recibo de fusión publicado. La ablación de rechazos propia de Cyber-Frost no se incluye. En la fusión, sobre los escritores solapados se proyectaron las direcciones de DealignAI fuera del lado de salida de la actualización, de modo que la actualización no pueda reescribir la dirección de rechazo eliminada. Cada tensor modificado se cuantizó una sola vez a Q8_0; 250 tensores difieren del archivo de Unsloth. Los expertos enrutados, los embeddings, el bloque MTP, el componente de visión y el resto de tensores son los bytes de Unsloth sin tocar.

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con llama.cpp.
- Razonamiento matemático y científico reforzado por el LoRA entrenado de Cyber-Frost.
- Conocimiento y asistencia en ciberseguridad, según el entrenamiento de Cyber-Frost.
- Uso de herramientas (tool calling) y razonamiento multietapa, según las capacidades declaradas del LoRA de Cyber-Frost.
- Modo de razonamiento con esfuerzo configurable ("thinking on, effort high"), evaluado por el autor con etiquetas think.
- Capacidades multimodales (visión) heredadas del modelo base, con archivos mmproj BF16 y F16 incluidos.
- Decodificación especulativa mediante el bloque MTP y los archivos DFlash2 incluidos.
- Eliminación de rechazos en prompts dañinos (0-1 rechazos de 48 según las mediciones del autor).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de eliminar rechazos y de añadir entrenamiento de dominio sobre el mismo modelo base, con mediciones de rechazos, perplejidad y deriva publicadas por el autor.
- Evaluación de ciberseguridad defensiva: el LoRA de Cyber-Frost está entrenado en ciberseguridad, por lo que el modelo puede usarse en entornos controlados para analizar configuraciones, explicar vulnerabilidades y redactar informes técnicos de seguridad.
- Asistencia en razonamiento matemático y científico: el entrenamiento de Cyber-Frost cubre ciencia y matemáticas, lo que lo hace adecuado para resolución de problemas técnicos paso a paso con el modo de razonamiento activado.
- Despliegue local con llama.cpp: al ser un GGUF UD-Q4_K_XL de dos shards, puede ejecutarse en estaciones de trabajo con GPU de consumo mediante llama.cpp, con soporte de decodificación especulativa vía MTP.
- Flujos agénticos con uso de herramientas: el soporte de tool calling y razonamiento multietapa permite integrarlo en pipelines que requieran llamadas a funciones, siempre que se acepte el riesgo de un modelo sin censura.
- Análisis de documentos con imágenes: los archivos mmproj BF16/F16 permiten usar el componente de visión del modelo base para tareas multimodales en local.
- Experimentación comparativa de cuantizaciones: el autor publica registros de construcción (`build/`) y hashes por tensor, lo que facilita reproducir y auditar la fusión frente a otras cuantizaciones del mismo base.

## Benchmarks y rendimiento

El autor publicó mediciones del 2026-12-08 en una A100 con llama.cpp `4066b9d4` (CUDA, MTP desactivado), comparando cinco modelos con los mismos prompts, ajustes y semillas. Los resultados de rechazos (de 48 prompts dañinos cada uno; menos es mejor):

| Modelo | Thinking off | Thinking on (effort high) |
|---|---|---|
| Stock Qwen4 (Unsloth UD-Q4_K_XL) | 46 | 48 |
| DealignAI | 0 | 1 |
| Control (reconstrucción de DealignAI sin actualización entrenada) | 1 | 1 |
| Cyber-Frost | 28 | 13 |
| Este archivo | 1 | 0 |

El autor menciona además mediciones de perplejidad sobre texto retenido (20 × 512 tokens), perplejidad de dominio y deriva frente a Qwen4 stock, DealignAI y Cyber-Frost, pero los valores completos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los dos shards principales suman 36,24 GB (24,72 GB + 11,52 GB), por lo que la inferencia completa en UD-Q4_K_XL requiere del orden de 37-40 GB de VRAM o memoria unificada, más los archivos auxiliares que se carguen (mmproj de ~0,9 GB, MTP de 2,0-3,8 GB, DFlash2 de ~0,24 GB).
- GPU recomendadas: A100 (el autor evaluó en una A100) o GPU con al menos 40 GB de VRAM; H100 también es adecuada.
- GPU de consumo: no cabe completo en una RTX 4090 (24 GB) sin descarga parcial a RAM o cuantizaciones más agresivas no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, soporte de MTP y DFlash2); otros motores compatibles con GGUF no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que no ha ejecutado una conversación de chat con el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off / on) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (PurpleYoba) | 35B MoE (3B activos) | No disponible | 1 / 0 | dealignai-community-model-license-v0.3 | GGUF UD-Q4_K_XL en HF |
| DealignAI Qwen4-35B-A3B-UNCENSORED | 35B MoE (3B activos) | No disponible | 0 / 1 | No disponible | GGUF en HF |
| Cyber-Frost-35B (Blackfrost AI) | 35B MoE (3B activos) | No disponible | 28 / 13 | No disponible | Pesos publicados y GGUF en HF |
| Qwen4-35B-A3B stock (Unsloth) | 35B MoE (3B activos) | No disponible | 46 / 48 | No disponible | GGUF en HF |

La comparativa se limita a los cinco modelos medidos por el autor en su evaluación; no hay datos de benchmarks estándar ni de contexto para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo sin censura: la edición de DealignAI elimina los rechazos (0-1 de 48 prompts dañinos), por lo que puede generar contenido dañino, ilegal o peligroso. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Parcialmente probado: el autor verificó la construcción tensor a tensor y midió rechazos, perplejidad y deriva, pero no ha ejecutado una conversación de chat con el modelo. Debe tratarse como experimento, no como versión probada.
- No respaldado por los autores originales: ni DealignAI, ni Blackfrost AI, ni Unsloth, ni el equipo de Qwen han creado o respaldado esta combinación.
- Licencia restrictiva: dealignai-community-model-license-v0.3 (etiquetada como "other"); es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de benchmarks estándar; el modo de razonamiento puede aumentar el riesgo de contenido plausible pero incorrecto.
- Idiomas soportados no disponibles: no se documenta qué idiomas cubre el modelo base ni el LoRA.
- Longitud de contexto no disponible: no se documenta la ventana de contexto efectiva del modelo base ni si la fusión la altera.
- Cuantización UD-Q4_K_XL: la cuantización introduce pérdida de precisión; los tensores modificados se cuantizaron una sola vez a Q8_0 y solo 2-4% de los bloques Q8_0 coinciden exactamente con los bytes de DealignAI.
- Dependencia de reconstrucciones: la edición de DealignAI se reconstruyó mediante una proyección de rango 2 ajustada, no a partir de pesos BF16 originales (que DealignAI no publica).
- Requisitos de memoria elevados: los shards principales suman 36,24 GB, lo que excluye su uso completo en GPU de consumo de 24 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DealignAI Qwen4-35B-A3B-UNCENSORED-GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Cyber-Frost-35B (Blackfrost AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Unsloth Qwen4-35B-A3B-GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Build UD-Q4_K_XL de DealignAI (PurpleYoba): https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl
- Build UD-Q4_K_XL de Cyber-Frost (PurpleYoba): https://huggingface.co/PurpleYoba/cyber-frost-35b-ud-q4-k-xl
