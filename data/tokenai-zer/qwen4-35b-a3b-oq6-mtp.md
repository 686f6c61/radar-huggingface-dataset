# TokenAI-zer/Qwen4-35B-A3B-oQ6-mtp

## Resumen

Qwen4-35B-A3B-oQ6-mtp es una cuantizacion no oficial en formato oMLX oQ6 del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). La publica el usuario independiente TokenAI-zer, sin afiliacion con Qwen ni Alibaba, y esta pensada especificamente para ejecucion sobre Apple Silicon mediante la libreria MLX. El objetivo es ofrecer una version del modelo base que quepa en memoria unificada de equipos Mac de gama alta conservando tanto el codificador de vision como la cabeza MTP (multi-token prediction) que oMLX emplea para decodificacion especulativa.

El modelo base es un transformer MoE multimodal de tipo Qwen4MoeForConditionalGeneration con 40 capas que combinan Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1, tamano oculto 2048 y 256 expertos enrutados con top-8 mas un experto compartido, ademas de una tabla de embeddings de n-gramas en la capa 2. El checkpoint cuantizado declara 56.823 millones de parametros totales y una ventana de contexto configurada de 1.048.576 tokens, si bien el contexto usable real depende de la memoria disponible en el equipo.

Su relevancia es practica: permite desplegar un modelo MoE multimodal de gran tamano en un solo Mac con memoria unificada, con un peso efectivo de 6,859 bits por peso sobre el checkpoint completo y un directorio de 45,38 GiB. No es un repositorio GGUF ni PyTorch, sino safetensors MLX, y requiere Trust Remote Code por incluir codigo Python propio para el tokenizador y el renderizado de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention en proporcion 3:1, 40 capas, hidden size 2048, 256 expertos enrutados top-8 mas 1 experto compartido, embeddings de n-gramas en capa 2) |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | no disponible en la informacion proporcionada (el nombre A3B sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | 1.048.576 tokens en config; contexto usable segun memoria disponible |
| Tipos de cuantizacion | oMLX oQ6 (Affine 6-bit grupo 64 y grupo 32, Affine 8-bit grupo 64 y 128, BF16 para el codificador de vision); variantes hermanas oQ4 y oQ8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (10 shards, 45,37 GiB); no es GGUF ni PyTorch |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida con 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en una proporcion 3:1. Cada capa MoE dispone de 256 expertos enrutados con activacion top-8 y un experto compartido adicional. El tamano oculto es 2048 y se incorpora una tabla de embeddings de n-gramas en la capa 2, un componente de gran tamano (20.480B de pesos logicos) que el cuantizador trata con un ancho de bits propio por ser una tabla de busqueda menos sensible que el decodificador. El modelo es multimodal: incluye un codificador de vision de 0,447B de parametros y una cabeza MTP de 0,859B que permite decodificacion especulativa.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esa informacion no esta disponible en el material proporcionado. La cuantizacion se genero a partir del release BF16 (revision 849378c) con oMLX oQ6, grupo por defecto 64, y conserva la cabeza MTP mediante la opcion preserve-MTP. La distribucion de bits resultante es: Affine 6-bit grupo 64 para el 58,11% de los pesos logicos, Affine 6-bit grupo 32 para el 36,04% (la tabla de n-gramas), Affine 8-bit grupo 64 para el 4,80%, BF16 para el 0,83% (vision) y Affine 8-bit grupo 128 para el 0,23%. El resultado son 6,859 bits efectivos por peso sobre el checkpoint completo (6,67 en el modelo de lenguaje, 7,00 en la tabla de n-gramas, 16,00 en el codificador de vision).

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable (reasoning_effort, incluido el valor low usado en las pruebas del autor).
- Generacion de codigo: las pruebas del autor generan funciones Python con type hints, docstring y tests de pytest.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text), con codificador de vision en BF16.
- Decodificacion especulativa mediante cabeza MTP integrada, compatible con Lightning MTP de oMLX y profundidad adaptativa por defecto.
- Soporte multilingue limitado a ingles y chino.
- Contexto largo declarado de hasta 1.048.576 tokens, sujeto a memoria disponible.
- No se documenta en la informacion proporcionada soporte explicito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo genera funciones completas con type hints, docstrings y tests, como demuestra la prueba del autor con un prompt de fusion de intervalos; encaja en entornos donde no se quiere enviar codigo a la nube.
- Razonamiento con contexto muy largo en local: la ventana configurada de 1.048.576 tokens permite procesar documentos extensos, aunque el limite practico lo marca la memoria unificada del equipo.
- Analisis de imagenes y documentos escaneados: el codificador de vision en BF16 permite tareas image-text-to-text como descripcion de imagenes o extraccion de informacion de capturas y diagramas.
- Prototipado e investigacion en Apple Silicon: sirve para evaluar arquitecturas MoE hibridas con decodificacion especulativa sin depender de GPUs dedicadas.
- Generacion asistida en chino e ingles: util para equipos que trabajan con contenido bilingue en esos dos idiomas, unico par soportado.
- Inferencia de un solo usuario con baja latencia: con 165-215 tok/s de decodificacion en un M5 Max, es adecuado para uso interactivo individual mas que para servir a muchos usuarios concurrentes.
- Experimentacion con cuantizacion: las tres variantes oQ4, oQ6 y oQ8 permiten comparar el equilibrio entre tamano, velocidad y fidelidad al BF16 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que estas variantes no tienen resultados de benchmarks posteriores a la cuantizacion. Lo unico medido es velocidad de decodificacion en una prueba corta:

| Variante | Directorio | Bits/weight efectivos | Velocidad media (3 ejecuciones) | Rango |
|---|---|---|---|---|
| oQ4-mtp | 32,80 GiB (35,22 GB) | 4,958 | 185,1 tok/s | 177-192 tok/s |
| oQ6-mtp | 45,38 GiB (48,72 GB) | 6,859 | 186,1 tok/s | 165-216 tok/s |
| oQ8-mtp | 57,80 GiB (62,06 GB) | 8,736 | 157,8 tok/s | 136-183 tok/s |

Prueba realizada el 2026-12-04 en un Apple M5 Max (CPU de 18 nucleos, GPU de 40 nucleos, 128 GB de memoria unificada), macOS 27.2.1, oMLX 0.8.5, reasoning_effort low, temperature 1.0, top_p 0.95, top_k 20, max_tokens 4096, una peticion a la vez y Lightning MTP activo. En oQ6 la tasa de borradores MTP aceptados oscilo entre el 76,6% y el 87,8%. Son ejecuciones cortas de una sola peticion, no una suite de benchmarks, y la velocidad cae a medida que crece el contexto.

## Requisitos de hardware

- Memoria: el directorio completo ocupa 45,38 GiB (48,72 GB); se necesita memoria unificada suficiente para cargar los pesos mas el contexto, por lo que en la practica se requieren equipos con 64 GB o mas, y 128 GB para contexto largo comodo.
- Hardware objetivo: Apple Silicon con MLX; la prueba de referencia usa un M5 Max con 128 GB de memoria unificada.
- No esta pensado para GPUs NVIDIA ni para CUDA; es un repositorio MLX safetensors, no GGUF ni PyTorch.
- Despliegue: oMLX 0.8.5 o superior (el soporte de Qwen4 MoE llego en 0.8.5), con Trust Remote Code activado y tiktoken disponible (oMLX lo incluye).
- Latencia y throughput: 165-216 tok/s de decodificacion en oQ6 sobre M5 Max en las condiciones descritas, con una sola peticion concurrente.
- Alternativas de cuantizacion para ajustar memoria: oQ4 (32,80 GiB) para equipos mas justos de memoria y oQ8 (57,80 GiB) para maxima fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6-mtp (este) | 56,823B totales | 1.048.576 tokens | safetensors MLX, 45,38 GiB | apache-2.0 | Cuantizacion oQ6 no oficial para Apple Silicon con vision y MTP |
| Qwen4-35B-A3B-oQ4-mtp | 56,823B totales | 1.048.576 tokens | safetensors MLX, 32,80 GiB | apache-2.0 | Misma familia, 4,958 bits/weight, algo mas rapido en la prueba corta |
| Qwen4-35B-A3B-oQ8-mtp | 56,823B totales | 1.048.576 tokens | safetensors MLX, 57,80 GiB | apache-2.0 | Misma familia, 8,736 bits/weight, el mas cercano al BF16 y el mas lento |
| Qwen/Qwen4-35B-A3B (base) | 56,823B totales | 1.048.576 tokens | BF16 (formato original no detallado) | apache-2.0 | Referencia de fidelidad; mayor requisito de memoria |

No se dispone en la informacion proporcionada de datos de rendimiento del modelo base ni de alternativas de otros fabricantes para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Cuantizacion con perdida: el autor advierte que es lossy y que no hay benchmarks publicados posteriores a la cuantizacion, por lo que la degradacion real de calidad no esta medida.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio (tokenization_qwen4.py, encoding_qwen4.py), lo que implica revisar y confiar en ese codigo antes de cargarlo.
- Solo Apple Silicon y solo MLX: no es utilizable en CUDA, llama.cpp, vLLM ni Ollama; requiere oMLX 0.8.5 o superior.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Contexto usable condicionado por la memoria: aunque la config declara 1.048.576 tokens, el autor indica que el contexto real depende de la memoria disponible.
- Repositorio no oficial con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria ni mantenimiento garantizado por Qwen o Alibaba.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada; como en cualquier modelo generativo, existe riesgo de alucinacion no cuantificado.
- Licencia apache-2.0 heredada del modelo base, que en principio permite uso comercial, pero conviene verificar el LICENSE del repositorio original de Qwen para obligaciones de atribucion.
- Las cifras de velocidad proceden de ejecuciones cortas de una sola peticion y no representan rendimiento sostenido ni concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante oQ4-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ4-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ8-mtp
