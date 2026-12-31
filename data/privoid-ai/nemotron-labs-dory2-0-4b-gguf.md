# Privoid-ai/Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Nemotron-Labs-Dory2.0-4B-GGUF es la cuantización en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por Privoid-ai de forma independiente (no es un producto de NVIDIA). El modelo base es un "looped model" de NVIDIA de 4.116.202.816 parámetros (unos 4,12 mil millones) que puede ejecutar sus capas intermedias entre una y cuatro veces, de modo que incrementa el cómputo de razonamiento sin aumentar el tamaño de la descarga.

Esta release aporta archivos GGUF pensados para llama.cpp con cuantizaciones de imatrix, plantilla de chat corregida de NVIDIA (necesaria para que el tool calling emita `true` y `null` en lugar de `True` y `None`), configuración por defecto de dos loops y caché de memoria ahorradora. El repositorio ocupa 18,7 GB en total y ofrece seis variantes que van de IQ3_M (2,31 GB) a Q8_0 (4,39 GB).

Es relevante porque permite ejecutar en local, sin conexión, un modelo de razonamiento con soporte de function calling en tarjetas gráficas de 4 GB, una categoría habitualmente reservada a modelos de chat sin capacidades de herramienta ni modo de pensamiento. La licencia es OpenMDW 1.1 y el único idioma declarado es inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas intermedias ejecutables en bucle (looped model); el número de loops es configurable de 1 a 4 |
| Parametros totales | 4.116.202.816 (aproximadamente 4,12 mil millones) |
| Parametros activos | No aplica (no es MoE); el cómputo efectivo varía con el número de loops |
| Longitud de contexto | 8.192 tokens en la configuración de referencia de esta release |
| Tipos de cuantizacion | IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |
| Parametro adicional | Número de loops configurable mediante `--override-kv dory2.num_loops=int:N` (valor por defecto: 2) |

Tabla de archivos disponibles:

| Archivo | Descarga | VRAM mínima (con 8.192 tokens de chat) | Recomendación |
|---|---:|---:|---|
| `Nemotron-Labs-Dory2.0-4B-IQ3_M.gguf` | 2,31 GB | 4 GB | Solo si no cabe nada más |
| `Nemotron-Labs-Dory2.0-4B-IQ4_XS.gguf` | 2,65 GB | 4 GB | Algo menor que Q4_K_M |
| `Nemotron-Labs-Dory2.0-4B-Q4_K_M.gguf` | 2,69 GB | 4 GB | Opción por defecto recomendada |
| `Nemotron-Labs-Dory2.0-4B-Q5_K_M.gguf` | 3,19 GB | 4 GB | Con margen de memoria |
| `Nemotron-Labs-Dory2.0-4B-Q6_K.gguf` | 3,44 GB | 4 GB | Muy cercano al original |
| `Nemotron-Labs-Dory2.0-4B-Q8_0.gguf` | 4,39 GB | 6 GB | El más próximo al original |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo looped: sus capas intermedias se reutilizan un número configurable de veces (1 a 4 en Dory 2.0). Esto separa capacidad de cómputo: el número de parámetros permanece fijo en 4.116.202.816 mientras que el coste de inferencia y la profundidad efectiva de razonamiento crecen con cada loop adicional. La release fija dos loops como valor por defecto, que es la configuración sugerida por NVIDIA.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La release es una cuantización del checkpoint BF16 `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`; el trabajo de Privoid-ai consiste en la conversión a GGUF con cuantización imatrix, la inclusión de la plantilla de chat corregida de NVIDIA, la caché de memoria ahorradora y las pruebas por archivo. Innovaciones destacables: control del presupuesto de razonamiento vía número de loops y modo de pensamiento con campo `reasoning_content` separado del contenido en la API compatible con OpenAI.

## Capacidades

- Generación de texto conversacional en inglés con modo de pensamiento explícito (el campo `reasoning_content` se devuelve separado de la respuesta).
- Razonamiento de propósito general, incluidos problemas aritméticos de varios pasos.
- Tool calling y function calling correctos: los archivos incorporan la plantilla de chat corregida de NVIDIA, que evita la emisión de `True` y `None` donde el esquema exige `true` y `null`.
- Control del presupuesto de razonamiento: 1 loop para respuestas rápidas, 2 por defecto, 4 para preguntas difíciles.
- Compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`), soporte de `messages` con roles y parámetros de muestreo (`temperature`, `top_p`, `max_tokens`).
- Ejecución local y offline, sin salida de datos a servicios externos (orientación del paquete: privacidad).
- No se documenta soporte de vision, audio ni otras modalidades.

## Casos de uso

- Atención al cliente local en una estación de trabajo: el modelo gestiona conversaciones multi-turno en inglés dentro de una ventana de 8.192 tokens, con tool calling para consultar bases internas o disparar acciones (por ejemplo, `set_reminder`), sin enviar los datos a la nube.
- Asistentes personales offline con ejecución de herramientas: con la plantilla corregida, las llamadas a funciones reciben booleanos y nulos en la representación JSON correcta, lo que reduce errores de validación de esquema en producción.
- Razonamiento matemático y de varios pasos en un portátil con GPU de 4 GB: con Q4_K_M y cuatro loops se incrementa la tasa de acierto en problemas complejos a costa de velocidad, un compromiso ajustable en tiempo de ejecución.
- Enrutamiento y agentes de varios pasos en pipelines de automatización: una vez cargado el modelo en `llama-server`, cualquier cliente puede hablarle por HTTP compatible con OpenAI y encadenar llamadas a herramientas.
- Desarrollo y depuración con presupuesto de cómputo explícito: usar un loop para borradores rápidos y cuatro para verificaciones, sin cambiar de fichero ni de infraestructura.
- Prototipado de evaluaciones de razonamiento en entornos sin conexión, donde no se pueden usar APIs de terceros por requisitos de confidencialidad.
- Integración en aplicaciones de escritorio o distribuciones Linux que necesiten un modelo pequeño que quepa en 2,3-2,7 GB de descarga y consuma 2,5-2,8 GB de VRAM a 8.192 tokens con dos loops.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos datos de rendimiento proporcionados por la release son los de latencia y tasa de resolución en Q4_K_M:

| Configuración (Q4_K_M) | Tasa de resolución | Tokens por segundo |
|---|---:|---:|
| 1 loop | 83 % | 61 tok/s |
| 2 loops (por defecto) | 93 % | 39 tok/s |
| 4 loops | 94 % | 24 tok/s |

Consumo de VRAM a 8.192 tokens y 2 loops, según el gráfico de la release:

| Cuantización | VRAM |
|---|---:|
| IQ3_M | 2,5 GB |
| IQ4_XS | 2,8 GB |
| Q4_K_M | 2,8 GB |
| Q5_K_M | 3,3 GB |
| Q6_K | 3,4 GB |
| Q8_0 | 4,2 GB |

En CPU (máquina Colab con 8 hilos, Q4_K_M, 2 loops): 6,1 tokens por segundo.

## Requisitos de hardware

- VRAM estimada (8.192 tokens, 2 loops): 2,5 GB con IQ3_M; 2,8 GB con IQ4_XS y Q4_K_M; 3,3 GB con Q5_K_M; 3,4 GB con Q6_K; 4,2 GB con Q8_0.
- GPU recomendadas: insuficiente información para modelos concretos (A100, H100, RTX 4090); la release indica únicamente las tarjetas mínimas.
- Cabe en GPU de consumo: sí. Desde 4 GB para IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M y Q6_K; 6 GB para Q8_0 (con un 10 % de memoria libre reservada).
- Despliegue: `llama.cpp` con soporte para Dory. Se necesita una build específica (rama `nemotron-academia` del repositorio de shan18, commit `c7a2009584dce855eb7dece379010e89f1ceb521`), compilando con `-DGGML_CUDA=ON -DGGML_CUDA_GRAPHS=ON`; el soporte está pendiente de integrarse en la rama principal de llama.cpp (PR 32766). El binario recomendado es `llama-server` con `-ngl 999 -c 8192 -np 1 --jinja`. En Apple Silicon se remite a los pasos de NVIDIA; el autor solo probó en Linux.
- Throughput: Q4_K_M, 2 loops, 39 tok/s; 1 loop, 61 tok/s; 4 loops, 24 tok/s. En CPU con 8 hilos: 6,1 tok/s.
- Ajuste del esfuerzo de razonamiento: añadir `--override-kv dory2.num_loops=int:4` (o `int:1`) al comando de `llama-server`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa con alternativas. A modo orientativo de la oferta de la categoría (modelos de 3-4 mil millones de parámetros en GGUF), la alternativa de referencia en el mismo repositorio de NVIDIA es el propio checkpoint BF16 sin cuantizar:

| Modelo | Parámetros | Contexto | Razonamiento | Licencia | Formato | Disponibilidad |
|---|---|---|---|---:|---|---|
| Nemotron-Labs-Dory2.0-4B-GGUF (esta release) | 4,12 mil millones | 8.192 tokens | Looped, 1-4 loops | OpenMDW 1.1 | GGUF (6 cuantizaciones) | Hub: Privoid-ai |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12 mil millones | No disponible en la información proporcionada | Looped, 1-4 loops | OpenMDW 1.1 | BF16 | Hub: nvidia |
| Otros modelos de ~4B en GGUF | No disponible | No disponible | No disponible | No disponible | GGUF | No disponible |

## Limitaciones y advertencias

- Solo inglés: la versión 2.0 declara el inglés como único idioma soportado. Los modelos anteriores son rojo: no se incluyen spans rojos en esta lista porque los modelos italianos no los usan.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación. El modo de pensamiento con `reasoning_content` y `max_tokens: 3000` en los ejemplos sugiere que las respuestas pueden ser largas antes de llegar al contenido final.
- Dependencia de una build no canónica de `llama.cpp`: las builds estándar y las aplicaciones basadas en ellas pueden rechazar los ficheros hasta que se integre el soporte (PR 32766). Solo se ha probado en Linux.
- Contexto limitado a 8.192 tokens en la configuración de referencia; no se documenta extensión de contexto ni variantes con contextos mayores.
- Licencia OpenMDW 1.1: conviene revisar el texto de la licencia antes de uso comercial; el Hub la clasifica como "other", por lo que no debe asumirse una licencia permisiva estándar.
- Release independiente: no es un producto de NVIDIA ni está respaldada por NVIDIA; el mantenimiento y las pruebas dependen de Privoid-ai (0 descargas y 0 likes en el momento de la consulta).
- Parámetros de muestreo de los ejemplos: `temperature: 1.0` y `top_p: 0.95` con `max_tokens: 3000`; valores por defecto más bajos de temperatura pueden alterar el comportamiento del modo de pensamiento.
- El modelo base se publica en BF16 y esta release no documenta pérdidas de calidad por cuantización, aparte de indicar que Q6_K está "muy cerca del original" y Q8_0 "el más próximo".
- El valor de loops afecta directamente al coste: con cuatro loops la tasa de resolución sube del 93 % al 94 % mientras el throughput baja de 39 a 24 tok/s.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/Privoid-ai/Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Release GGUF de NVIDIA (instrucciones para Apple Silicon): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Pull request de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Fork de llama.cpp con soporte Dory: https://github.com/shan18/llama.cpp
- Sitio del autor de la cuantización: https://privoid.ai
- Recursos citados en la model card (banner, gráficas): https://huggingface.co/Privoid-ai/Nemotron-Labs-Dory2.0-4B-GGUF/resolve/main/banner.png, https://huggingface.co/Privoid-ai/Nemotron-Labs-Dory2.0-4B-GGUF/resolve/main/memory.png, https://huggingface.co/Privoid-ai/Nemotron-Labs-Dory2.0-4B-GGUF/resolve/main/loops.png
- No se proporcionan papers, blogs, demos ni repositorios adicionales.
