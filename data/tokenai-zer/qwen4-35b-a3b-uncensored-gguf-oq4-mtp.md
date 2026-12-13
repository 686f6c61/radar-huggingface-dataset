# TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp es una cuantización no oficial en formato oMLX oQ4 del modelo Qwen4-35B-A3B Uncensored BF16, publicada por el usuario independiente TokenAI-zer sobre los pesos del repositorio AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. Se distribuye como safetensors MLX y esta pensada especificamente para Apple Silicon, manteniendo intactos tanto el codificador de vision como la cabeza MTP (multi-token prediction) del modelo original para habilitar decodificacion especulativa Lightning MTP en oMLX.

El modelo subyacente es un MoE multimodal de tipo Qwen4MoeForConditionalGeneration con 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1, tamano oculto 2048, 256 expertos enrutados con top-8 mas un experto compartido, y una tabla de embeddings n-gram en la capa 2. La configuracion declara una longitud de contexto de 1.048.576 tokens, aunque el contexto usable depende de la memoria disponible. El checkpoint completo pesa 32,82 GiB (35,24 GB) con 56.823 millones de parametros logicos y una media de 4,958 bits por peso.

Su relevancia practica reside en que permite ejecutar un modelo MoE multimodal de gran contexto en hardware de consumo Apple con velocidades de decodificacion en torno a 129 tok/s en un M5 Max, gracias a la decodificacion especulativa MTP y a una cuantizacion selectiva por componente. La licencia es Apache 2.0, pero el modelo esta marcado como "uncensored" y solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal con Gated DeltaNet y Qwen Sparse Attention 3:1) |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | top-8 de 256 expertos enrutados mas un experto compartido (no se detalla el recuento activo exacto) |
| Longitud de contexto | 1.048.576 tokens en config; usable segun memoria disponible |
| Tipos de cuantizacion | oMLX oQ4 (Affine 4-bit grupo 64/32, con capas residuales en 6 y 8 bits); familia oQ6 y oQ8 disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, 32,80 GiB) |

## Arquitectura y entrenamiento

La arquitectura combina capas de Gated DeltaNet (atencion lineal con estado recurrente) y Qwen Sparse Attention en una proporcion 3:1 sobre un total de 40 capas, con tamano oculto 2048. El componente MoE dispone de 256 expertos enrutados con activacion top-8 mas un experto compartido, lo que mantiene el coste de inferencia acotado pese al elevado numero de parametros totales. Incluye una tabla de embeddings n-gram de 20,480B parametros en la capa 2, un codificador de vision de 0,447B parametros y una cabeza MTP de 1 capa y 0,859B parametros.

La cuantizacion oQ4 se genero a partir de los pesos BF16 fusionados de AtomicChat (revision 95e7771c7eddf10c46201b6f425bf03d353b175c) con grupo por defecto 64. La distribucion por formato es: Affine 4-bit grupo 64 para 33,018B (58,11%), Affine 4-bit grupo 32 para la tabla n-gram de 20,480B (36,04%), y el resto en 8-bit, 6-bit y BF16 (el codificador de vision se mantiene en BF16 a 16 bits por peso). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es la conservacion de la cabeza MTP para decodificacion especulativa, con tasas de aceptacion de borradores entre el 69,9% y el 80,4% en las pruebas del autor.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento configurable (reasoning_effort).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision integrado.
- Capacidades de codigo, incluida generacion de funciones con type hints, docstrings y tests, segun el ejemplo de la model card.
- Decodificacion especulativa mediante cabeza MTP (Lightning MTP en oMLX).
- Contexto largo de hasta 1.048.576 tokens declarados en configuracion.
- Soporte multilingue limitado a ingles y chino.
- Variante "uncensored", sin los filtros de rechazo habituales del modelo base.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio (tokenization_qwen4.py, encoding_qwen4.py) y dependen de tiktoken.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo genera funciones completas con type hints, docstrings y tests, y su velocidad de decodificacion (hasta 154 tok/s en las pruebas) lo hace viable para autocompletado interactivo en un M5 Max.
- Analisis de documentos largos con imagenes: la ventana de 1.048.576 tokens y el codificador de vision permiten procesar expedientes, manuales o informes con figuras en una sola pasada, siempre que la memoria unificada lo permita.
- Procesamiento por lotes en estaciones de trabajo Apple: con 32,82 GiB de directorio de modelo cabe en equipos de 64 GB o mas, lo que permite ejecutar tareas de generacion masiva sin GPU dedicada.
- Prototipado de agentes con razonamiento multi-paso: el modo de razonamiento configurable y la decodificacion especulativa reducen la latencia en cadenas de pasos largas.
- Investigacion sobre alineacion y modelos sin censura: al estar marcado como uncensored, sirve para estudiar comportamientos sin filtros de rechazo en entornos controlados.
- Evaluacion de tecnicas de cuantizacion: la familia oQ4, oQ6 y oQ8 del mismo autor permite comparar calidad y velocidad con el mismo modelo base.
- Despliegue de asistentes en chino e ingles: los dos idiomas declarados cubren casos de atencion al cliente bilingue en esas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo proporciona mediciones de velocidad de decodificacion en un MacBook Pro con Apple M5 Max (18 nucleos de CPU, 40 de GPU, 128 GB de memoria unificada, macOS 27.2.1, oMLX 0.8.6rc1):

| Variante | Directorio | Bits/peso efectivos | Velocidad media (3 ejecuciones) |
|---|---|---|---|
| oQ4-mtp | 32,82 GiB | 4,958 | 129,1 tok/s (106 a 154) |
| oQ6-mtp | 45,40 GiB | 6,859 | 92,1 tok/s (84 a 98) |
| oQ8-mtp | 57,82 GiB | 8,736 | 102,2 tok/s (84 a 127) |

En oQ4, las tasas de aceptacion de borradores MTP oscilaron entre el 72,8% y el 79,9% en las tres ejecuciones registradas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 33 GiB para cargar el checkpoint oQ4 completo; la tabla n-gram puede residir en memoria o mapearse desde SSD.
- Hardware de referencia del autor: Apple M5 Max con 128 GB de memoria unificada; con 64 GB el modelo cabe, pero el contexto usable se reduce.
- No esta pensado para GPU NVIDIA: el formato es MLX safetensors y la libreria es mlx/omlx, no compatible con CUDA.
- Despliegue: exclusivamente oMLX 0.8.6rc1 o superior con Trust Remote Code activado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 129,1 tok/s de media en oQ4 con Lightning MTP activo y reasoning_effort=low, max_tokens=4096.
- La memoria disponible condiciona directamente la longitud de contexto utilizable, muy por debajo del maximo declarado de 1.048.576 tokens en equipos de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored oQ4-mtp (este) | 56,823B totales | 1.048.576 | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 178 descargas |
| Qwen4-35B-A3B-Uncensored oQ6-mtp | 56,823B totales | 1.048.576 | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored oQ8-mtp | 56,823B totales | 1.048.576 | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (BF16) | 56,823B totales | 1.048.576 | BF16/GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas (MMLU, HumanEval, GSM8K) para establecer comparaciones de calidad con modelos de la misma categoria.

## Limitaciones y advertencias

- Cuantizacion con perdida: 4,958 bits por peso efectivos; la calidad puede degradarse frente al BF16 original, especialmente en tareas de razonamiento complejo.
- Modelo marcado como "uncensored": no aplica los filtros de rechazo habituales, lo que supone un riesgo en produccion y requiere moderacion externa.
- Solo declara soporte para ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- Requiere Trust Remote Code: ejecuta codigo Python del repositorio, lo que implica un riesgo de seguridad que debe evaluarse antes de desplegar.
- Dependencia exclusiva de oMLX 0.8.6rc1 o superior y de hardware Apple Silicon; no hay soporte para CUDA ni para otros runtimes.
- El contexto usable real depende de la memoria disponible y es muy inferior al maximo declarado en equipos de consumo.
- TokenAI-zer es independiente de AtomicChat, Qwen y Alibaba Cloud; se trata de una cuantizacion no oficial sin respaldo de los autores originales.
- El repositorio tiene 178 descargas y 1 like, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-GGUF-oQ4-mtp
- Variante oQ6-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Licencia: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
