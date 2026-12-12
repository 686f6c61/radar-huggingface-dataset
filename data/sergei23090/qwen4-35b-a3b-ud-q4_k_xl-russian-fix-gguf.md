# sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Russian-Fix-GGUF

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-Russian-Fix-GGUF es una cuantización GGUF de Qwen4-35B-A3B, el modelo MoE de Qwen, publicada por el usuario sergei23090. Sobre la cuantización oficial UD-Q4_K_XL de Unsloth, el autor aplica exactamente dos modificaciones: fusiona una LoRA de rango 1 (Russian-Fix) en la cabeza de salida para eliminar fugas de inglés, caracteres chinos y empalmes entre alfabetos en las respuestas en ruso, y sustituye la tabla n-gram cuantizada a IQ4_NL por la versión BF16 publicada por ISTA-DASLab. El resto de tensores, tipos y metadatos se mantiene idéntico al release oficial.

El modelo base es un transformer con mezcla de expertos (MoE) de 56.376.690.560 parámetros totales según safetensors, del que solo se activa una fracción por token (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parámetros activos, aunque el dato exacto no está confirmado en la información disponible). La tabla n-gram de 20.500 millones de parámetros que acompaña al checkpoint es una tabla de búsqueda por token, no un operando de matmul, por lo que su precisión no afecta a la velocidad de inferencia.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de parcheo quirúrgico de una cuantización GGUF para corregir el comportamiento multilingüe de un modelo; por otro, sirve como referencia de despliegue de un MoE grande en llama.cpp con reparto de expertos entre VRAM y RAM. El paquete se distribuye en dos archivos que suman 61,2 GiB y requiere llama.cpp v1.1.1 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); incluye tabla n-gram de embedding por capa |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | Q4_K_XL (UD, Unsloth Dynamic); cabeza de salida en Q6_K; tabla n-gram en BF16 |
| Idiomas soportados | multilingüe; corrección específica para ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos split) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. Esta publicación no reentrena el modelo: parte de la cuantización UD-Q4_K_XL de Unsloth y aplica dos cambios puntuales. El primero es la fusión de una LoRA de rango 1 (alpha 1, escala nativa del adaptador) sobre el tensor `output.weight`, que en el archivo ocupa el rango de bytes [24.015.863.904, 24.433.041.504) con forma 248.320 x 2.048 en Q6_K. El proceso consiste en desquantizar las filas, aplicar `W += B*A` y requantizar a Q6_K en lotes de 8.192 filas, lo que introduce un redondeo adicional únicamente en la cabeza de salida.

El segundo cambio afecta al tensor `per_layer_token_embd.weight` (128 x 160.003.584), la tabla n-gram de embedding por capa, que pasa de IQ4_NL a BF16 copiando literalmente los bytes del archivo publicado por ISTA-DASLab. El autor verifica que el prefijo y el sufijo del split 1 fuera del rango de la cabeza son byte-idénticos al archivo oficial de Unsloth, que el split 2 es byte-idéntico al de ISTA-DASLab y que ambos archivos reparsean correctamente con 911 + 1 tensores. No se documenta en esta ficha el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos quedan como no disponibles.

## Capacidades

- Generación de texto conversacional multilingüe, con corrección específica de fugas de inglés, caracteres chinos y empalmes entre alfabetos en salida en ruso.
- Preservación de código, LaTeX, acrónimos técnicos y nombres de marca durante la corrección del ruso (18/18 en las pruebas del benchmark citado).
- Soporte de tool calling y controles de llamada a herramientas, que pasan las pruebas del benchmark de fugas (18/18).
- Razonamiento multi-turno y conversacional, según la etiqueta `conversational` del repositorio.
- Entrada de imagen: compatible con el `mmproj-BF16.gguf` de Unsloth (902.822.144 bytes), que no se redistribuye en este repo pero funciona sin cambios.
- Capacidad de traducción verificada en el benchmark de fugas (18/18).
- No se documentan en la información disponible capacidades de audio ni un modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistentes conversacionales en ruso: el parche Russian-Fix reduce las respuestas con fuga de 24/36 (66,7 %) en el modelo original a 1/18 (5,6 %) en el paquete Basalt medido, lo que lo hace adecuado para atención al usuario en producción donde la mezcla de alfabetos es inaceptable.
- Generación de código con documentación en ruso: el merge preserva bloques de código, LaTeX y acrónimos técnicos (18/18 en las pruebas), por lo que sirve para pipelines que generan código y comentarios en ruso sin degradar la sintaxis.
- Traducción automática asistida: el benchmark de fugas incluye pruebas de traducción superadas al 100 %, útil para sistemas de traducción con revisión humana.
- Despliegue local en estaciones de trabajo: al ser GGUF para llama.cpp, permite ejecutar un MoE de 56B totales en hardware de consumo repartiendo expertos entre VRAM y RAM con `-ngl`.
- Integración en servidores de inferencia autoalojados: `llama-server` expone una API compatible con endpoints, útil para prototipos y entornos con requisitos de soberanía de datos.
- Evaluación comparativa de cuantizaciones: la documentación de procedencia y las verificaciones byte a byte lo convierten en una referencia para estudiar el impacto de la precisión de la tabla n-gram en la calidad de salida.
- Procesamiento multimodal básico: con el `mmproj-BF16.gguf` de Unsloth se puede añadir entrada de imagen para tareas de descripción o extracción de información.

## Benchmarks y rendimiento

| Prueba | Modelo original | Merge multilingual-fix v3.2 | Este paquete (Basalt) |
|---|---|---|---|
| Respuestas en ruso con fuga | 24/36 (66,7 %) | 29/36 (80,6 %) | 1/18 (5,6 %; 0,3 ítems por 1000 palabras) |
| Código, traducción, marcas y tool-call | no disponible | no disponible | 18/18 |

Los datos proceden de langleak-bench v0.4.0 ejecutado sobre el paquete Basalt del mismo modelo; el autor advierte que el muestreo de llama.cpp puede diferir en detalle. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Los dos archivos suman 61,2 GiB; ambos son necesarios para ejecutar el modelo.
- En una GPU de 16 GB los expertos se reparten entre VRAM y RAM; en tarjetas mayores caben completos. El autor remite a la model card de la cuantización oficial de Unsloth para el detalle de asignación.
- Las dos tablas de embedding son tablas de búsqueda (una fila por token de entrada), por lo que su tipo no afecta a la velocidad; pueden residir en disco o en RAM.
- Despliegue mediante llama.cpp v1.1.1 o superior (primera versión con soporte de Qwen4-35B-A3B, PR #33626): `llama-cli` o `llama-server` con `-ngl 99 -c 8192`.
- La tabla n-gram se entrega como split 2 de 2, por lo que no requiere flags adicionales; también se acepta como archivo separado con `--ple`.
- VRAM, latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este paquete (Russian-Fix, BF16 n-gram) | 56,4B totales | no disponible | Apache 2.0 | GGUF Q4_K_XL | Corrección de ruso; tabla n-gram en BF16 |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 56,4B totales | no disponible | Apache 2.0 | GGUF Q4_K_XL | Base oficial sin parche; tabla n-gram en IQ4_NL |
| sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt | 56,4B totales | no disponible | Apache 2.0 | `.basalt` | Mismo merge, motor Basalt; origen de las mediciones de fuga |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales | no disponible | Apache 2.0 | GGUF | Fuente de la tabla n-gram BF16 |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El parche Russian-Fix se aplica solo a la cabeza de salida; no corrige sesgos ni comportamiento del modelo base más allá de la fuga léxica en ruso.
- La fusión de la LoRA introduce un redondeo adicional en `output.weight` al requantizar a Q6_K, con posible pérdida menor de precisión en esa capa.
- Las mediciones de fuga se realizaron sobre el motor Basalt; el muestreo de llama.cpp puede variar y no se ejecutó una prueba de humo en esta build (las versiones de llama.cpp del autor eran anteriores a v1.1.1).
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de factualidad.
- Longitud de contexto oficial no documentada; el ejemplo usa 8.192 tokens, pero no se confirma el máximo soportado.
- No se documentan sesgos conocidos del modelo base en esta publicación.
- El `mmproj-BF16.gguf` necesario para entrada de imagen no se incluye en el repositorio y debe descargarse por separado.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y de los adaptadores de terceros deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Russian-Fix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización oficial de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Tabla n-gram BF16 (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paquete Basalt del mismo autor: https://huggingface.co/sergei23090/Qwen4-35B-A3B-UD-Q4_K_XL-Basalt
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Benchmark langleak-bench: https://github.com/baguvics/langleak-bench
