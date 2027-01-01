# SLM-Records/edededdy__LittleKedi-moderate-wide-sparse-base

## Resumen
LittleKedi-moderate-wide-sparse-base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de estilo DeepSeek-V3, entrenado desde cero por el autor SLM-Records (seudónimo edededdy) como parte de la familia LittleKedi. Cuenta con 173,36 millones de parámetros totales, de los cuales solo 19,41 millones se activan por token (un 11 %, y 13,12 millones excluyendo la tabla de embeddings), lo que lo convierte en la variante más dispersa y con mayor capacidad total de su tamaño "moderate". No está afiliado a DeepSeek.

El modelo resuelve un problema de investigación y educación: explorar cómo escala la eficiencia y la capacidad de almacenamiento de conocimiento en arquitecturas MoE muy dispersas con presupuestos de cómputo reducidos. Emplea Multi-head Latent Attention (MLA) y DeepSeekMoE con 240 expertos enrutados (top-8) y 2 expertos compartidos, con una ventana de contexto de 1.024 tokens y un vocabulario de 16.384 tokens. Es un modelo base, sin ajuste de instrucciones: continúa texto, no sigue órdenes.

Su relevancia radica en que permite comparar directamente tres niveles de dispersión (standard, sparse y wide-sparse) sobre el mismo tokenizador y conjunto de datos, sirviendo como banco de pruebas para técnicas de enrutamiento sin pérdida auxiliar y balanceo de carga en modelos pequeños entrenados con 12.500 millones de tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE con Multi-head Latent Attention (MLA) y DeepSeekMoE |
| Parámetros totales | 173.357.088 (173,36 M) |
| Parámetros activos | 19,41 M por token (11 %); 13,12 M sin embeddings |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo tiene 8 capas con tamaño oculto de 384. Las dos primeras capas usan una FFN densa SwiGLU de 1.056 unidades y las capas 2 a 7 son MoE. La atención es Multi-head Latent Attention con 8 cabezas, latente KV de 96, latente de query de 192, dimensión RoPE desacoplada de 16 y dimensiones de cabeza de 48+16 (q/k) y 48 (v); la caché KV almacena solo el latente de 96 dimensiones más una clave RoPE de 16 dimensiones por token. El bloque MoE cuenta con 240 expertos enrutados (SwiGLU, 96 ocultas), top-8, más 2 expertos compartidos, con gate sigmoide y enrutamiento limitado por grupos (8 grupos, top-4). El balanceo de carga es sin pérdida auxiliar mediante sesgo (velocidad de actualización 0,001) más una pequeña pérdida por secuencia (α = 0,0001); en la segunda mitad del entrenamiento el lote mediano cargó 1,69 veces la media en el experto más ocupado (1,94 veces en la peor capa) y se descartó el 0,05 % de las asignaciones por capacidad. Los embeddings de entrada y la cabeza de salida están atados.

El entrenamiento utilizó 12.500 millones de tokens (11.152.350 documentos), aproximadamente 72 tokens por parámetro y 644 por parámetro activo, en una sola pasada, con fuentes intercaladas: FineWeb-Edu, cosmo-v2, Wikipedia, FineMath 4+, github-code-clean y SmolTalk. El tokenizador es BPE a nivel de byte con 16.384 tokens (unos 4,03 bytes por token en esta mezcla), con dígitos separados individualmente y tokens especiales de chat integrados. El entrenamiento se realizó en 190.734 pasos de 65.536 tokens (lote 32 × 1024 × 2 de acumulación).

## Capacidades
- Generación de texto en inglés: continuación de texto fluida y temática, propia de un modelo base.
- Capacidad de conocimientos y razonamiento limitada: el propio autor advierte que conoce pocos hechos y fabrica información con seguridad.
- Sin soporte de tool calling ni function calling.
- Sin soporte demostrado de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- Sin capacidades especiales de visión, audio o pensamiento explícito.

## Casos de uso
- Investigación sobre dispersión MoE: comparar el rendimiento de esta variante wide-sparse frente a sus hermanas `moderate` y `moderate-sparse`, que comparten tokenizador y datos, para estudiar cómo afecta el número de expertos al almacenamiento de conocimiento y al uso de cómputo por token.
- Experimentos de enrutamiento y balanceo: el modelo incluye enrutamiento limitado por grupos y balanceo sin pérdida auxiliar, útil para validar estas técnicas en un entorno pequeño y reproducible.
- Educación y estudio de arquitecturas: analizar MLA y DeepSeekMoE en 173 M de parámetros, verificando detalles como la caché KV reducida (96 + 16 dimensiones por token).
- Prototipado de pipelines de inferencia: como modelo pequeño y de bajo cómputo activo, sirve para probar despliegues con atención latente y cuantización antes de escalar a modelos mayores.
- Generación de texto de relleno controlada: tareas de continuación de texto en inglés donde la precisión factual no es crítica, como demostraciones o pruebas de interfaz.
- Punto de partida para fine-tuning experimental: su licencia Apache 2.0 y tamaño reducido permiten entrenar variantes ajustadas a propósitos concretos de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 0,7 GB en safetensors; con 173,36 M de parámetros totales, la inferencia en fp16 requiere aproximadamente 0,35 GB de pesos más la caché y el overhead habitual.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer como RTX 3060, RTX 4090 o Apple Silicon puede ejecutarlo con holgura.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer actuales y en CPU.
- Opciones de despliegue: no se indican formatos ni frameworks compatibles; los pesos están en safetensors, por lo que sería necesario adaptar un runtime con soporte de MLA y DeepSeekMoE. No hay mención de GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Variante | Parámetros totales | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|
| LittleKedi-moderate-wide-sparse-base | wide-sparse | 173,4 M | 19,4 M (11 %) | 1.024 | Apache 2.0 | disponible |
| LittleKedi-moderate-sparse-base | sparse | 93,5 M | 19,1 M (20 %) | no disponible en la ficha | Apache 2.0 | hermano de la familia |
| LittleKedi-moderate-base | standard | 45,5 M | 18,9 M (42 %) | no disponible en la ficha | Apache 2.0 | hermano de la familia |
| DeepSeek-V3 | estándar | no comparable por escala | no comparable | no disponible | no disponible | arquitectura de referencia |

Los tres hermanos `moderate` comparten tokenizador (16K) y conjunto de datos, lo que permite compararlos directamente; la variante wide-sparse tiene el mayor total de parámetros y la menor fracción activa.

## Limitaciones y advertencias
- Modelo base sin ajuste de instrucciones: continúa texto y no obedece órdenes.
- Conocimientos muy limitados: el autor advierte explícitamente que el modelo conoce pocos hechos y los inventa con seguridad; no debe usarse para aplicaciones críticas.
- Ventana de contexto de solo 1.024 tokens, lo que restringe conversaciones multi-turno y documentos largos.
- Entrenado únicamente en inglés.
- Sesgos potenciales derivados de los conjuntos de datos (FineWeb-Edu, Wikipedia, código, etc.), no evaluados en la información disponible.
- Mayor dispersión implica que cada experto ve menos tokens (tokens × top-k ÷ expertos por capa), por lo que los expertos pueden estar menos entrenados y requerir más datos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda mantener la cita y cumplir con sus términos.
- No hay benchmarks publicados que avalen el rendimiento.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/edededdy__LittleKedi-moderate-wide-sparse-base
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
