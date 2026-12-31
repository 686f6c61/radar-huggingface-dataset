# netprojects/Inkling-2-Mini-MLX-2bit-mixed

## Resumen
Inkling-2-Mini-MLX-2bit-mixed es una cuantización de precisión mixta (receta LayerFit, orientada a unos 2 bits efectivos) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por netprojects para su ejecución en Apple Silicon mediante MLX. El modelo base es un mixture-of-experts (MoE) en bucle de 26,4B parámetros totales y unos 3,4B activos por token, con 24 capas (las doce centrales se ejecutan tres veces, hasta 48 pasadas de capa por token), entrada de texto e imagen y hasta 1M de tokens de contexto. Esta build reduce los pesos a 9,5 GB más 0,64 GB del borrador de decodificación especulativa DSpark (mtp.safetensors), de modo que el modelo cabe en Macs de 16 GB de memoria unificada. La relevancia es práctica: permite ejecutar localmente un modelo MoE multimodal de 26,4B en un portátil con GPU integrada, manteniendo una coincidencia del 90,2 % de siguiente token respecto a la implementación de referencia y 47/50 en GSM8K (50 preguntas). Se distribuye bajo licencia Apache 2.0 y funciona con MLX-VLM 0.8.1+ estándar, con soporte de tool calls.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE en bucle (inkling2_loop), 24 capas con las 12 centrales repetidas 3 veces (48 pasadas por token), multimodal texto+imagen |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens (modelo base) |
| Tipos de cuantizacion | Precisión mixta LayerFit: 2/3 bits (grupo 128) en expertos enrutados; atención 4/5/6 bits (grupos 64 y 128); embeddings 4 bits (grupo 128); capa de salida 4 bits (grupo 64); vision encoder 2 bits (grupo 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más borrador DSpark mtp.safetensors de 0,64 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura MoE en bucle: 24 capas en las que las doce capas intermedias se aplican tres veces consecutivas, lo que da 48 pasadas de capa por token y 26,4B de parámetros totales con ~3,4B activos por token. Incorpora codificador de visión para entrada image-text-to-text, admite hasta 1M de tokens de contexto e incluye un borrador MTP (mtp.safetensors) para decodificación especulativa DSpark. Los expertos enrutados del modelo original se publicaron en NVFP4 / MXFP8.

Esta build aplica cuantización afín estándar de MLX con la receta LayerFit de NetProjects: cada grupo de capas recibe su propia profundidad de bits y tamaño de grupo, elegidos midiendo cuánto cambia la salida del modelo con cada opción. En concreto, los expertos enrutados son de 2 bits (grupo 128) en las capas 0–5, 14 y 19, y de 3 bits (grupo 128) en las capas 20–23. En las capas 6–13 y 15–17, las proyecciones gate y down son de 3 bits y la proyección up de 2 bits, salvo en la capa 9 (las tres a 3 bits); la capa 18 es de 2 bits con proyecciones down de 3 bits. La atención es de 6 bits (grupo 64) en las capas 6–8 y 12, de 5 bits (grupo 64) en las capas 9–11 y 13–17 y de 4 bits (grupo 128) en las capas 0–5 y 18–23. La receta completa por capa está en quant-recipe.json. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de texto multimodal: acepta texto e imágenes y responde sobre ellas (pipeline image-text-to-text).
- Razonamiento y matemáticas de nivel medio: 47/50 en GSM8K (50 preguntas) en esta build.
- Soporte de tool calling / function calling: funcionamiento con MLX-VLM 0.8.1+ estándar, con tool calls incluidos.
- Decodificación especulativa con el borrador DSpark incluido (mtp.safetensors) para acelerar la descodificación.
- Contexto largo de hasta 1M tokens en el modelo base.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión aproximada: el vision encoder a 2 bits reduce la exactitud; en la comprobación de visión el modelo acertó colores y posiciones pero llamó óvalo a un círculo.

## Casos de uso
- Asistente local en Mac de 16 GB: ejecutar un MoE de 26,4B en memoria unificada sin GPU discreta, cerrando otras aplicaciones y limitando los prompts a unos miles de tokens; adecuado porque los pesos ocupan 9,5 GB y dejan espacio a macOS.
- Atención al cliente o chat multi-turno largo: aprovechar la ventana de hasta 1M tokens del modelo base para mantener historiales extensos; en esta build conviene moderar la longitud del prompt por el pico de memoria de 17,05 GB con 8K tokens.
- Autocompletado y generación de código en local: el modelo incluye tool calls nativos con MLX-VLM estándar, lo que permite integrarlo en flujos de edición asistida en LM Studio o scripts propios.
- Procesamiento de documentos con imágenes en local: transcripción y preguntas sobre capturas o diagramas; adecuado para uso offline, con la advertencia de que respuestas visuales finas pueden ser imprecisas por el vision encoder a 2 bits.
- Evaluación rápida de modelos en investigación: comparar la salida de esta cuantización frente a la implementación Transformers de Thinking Machines (coincidencia de siguiente token del 90,2 %, KL 0,1066) para estudiar el impacto de la cuantización agresiva.
- Descarga acelerada con decodificación especulativa: usar el borrador mtp.safetensors incluido para reducir la latencia por token en generación interactiva en Apple Silicon.
- Razonamiento matemático básico en el dispositivo: resolución de problemas aritméticos tipo GSM8K sin conexión, con 47/50 aciertos en la batería de 50 preguntas.

## Benchmarks y rendimiento

| Build | Tamaño | Mismo siguiente token que el código de Thinking Machines | KL frente a su código | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| MLX-4-8bit (64 GB+) | 19,5 GB + 0,64 GB borrador | 98,4 % | 0,0018 | 47/50 | 27,8 GB |
| LayerFit-MLX-3bit | 14,1 GB + 0,64 GB borrador | 95,9 % | 0,0157 | 48/50 | 21,4 GB |
| LayerFit-MLX-2.5bit | 10,8 GB + 0,64 GB borrador | 91,0 % | 0,0656 | 46/50 | 18,25 GB |
| LayerFit-MLX-2bit (esta build) | 9,5 GB + 0,64 GB borrador | 90,2 % | 0,1066 | 47/50 | 17,05 GB |
| LayerFit-MLX-4bit (recomendada) | 16,5 GB + 0,64 GB borrador | 98,6 % | 0,0023 | 48/50 | 23,6 GB |

En la comparación con la build de 2,5 bits, esta versión acierta el mismo siguiente token en el 90,2 % de posiciones (frente al 91,0 %), con KL medio de 0,1066 frente a 0,0656, y respuestas greedy que siguen a las de referencia durante los primeros 6, 10 y 5 de 24 tokens (frente a 6, 14 y 24). El tamaño del repositorio es de 10,2 GB. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada: 9,5 GB de pesos (2-bit mixed) más 0,64 GB del borrador; pico de 17,05 GB con un prompt de 8K tokens.
- Equipo objetivo: Macs con 16 GB de memoria unificada (Apple Silicon). Con más memoria, el autor recomienda la build de 2,5 bits (24 GB), la de 3 bits (32 GB), la de 4 bits (32/48 GB) o la de 4/8 bits (64 GB+).
- En Mac de 16 GB se recomienda cerrar otras aplicaciones, mantener prompts de unos miles de tokens y ampliar la memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (hasta reiniciar).
- Despliegue: MLX-VLM 0.8.1+ estándar desde PyPI; también compatible con LM Studio; runtime opcional inkling2-mlx v0.2.9 para decodificación más rápida.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-2bit-mixed (esta build) | 26,4B totales / ~3,4B activos | Hasta 1M tokens (base) | 47/50 | Apache 2.0 | Hugging Face, MLX-VLM, LM Studio |
| Inkling-2-Mini-LayerFit-MLX-2.5bit | 26,4B totales / ~3,4B activos | Hasta 1M tokens | 46/50 | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-LayerFit-MLX-4bit | 26,4B totales / ~3,4B activos | Hasta 1M tokens | 48/50 | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / ~3,4B activos | Hasta 1M tokens | No disponible | No disponible en la información | Hugging Face |

No se dispone de comparación con modelos de otros fabricantes o tamaños en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de degradación por cuantización: coincidencia de siguiente token del 90,2 % y KL medio de 0,1066 frente al original; la distancia es mayor que en la build de 2,5 bits.
- Exactitud visual reducida: el vision encoder está cuantizado a 2 bits y las respuestas sobre imágenes son menos precisas (confundió un círculo con un óvalo en la comprobación del autor).
- Restricción de memoria en 16 GB: con prompts de 8K tokens el pico alcanza 17,05 GB, por lo que se requiere cerrar aplicaciones y, opcionalmente, ampliar el límite de memoria cableada; los prompts largos pueden provocar problemas de memoria.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y el aviso de licencia.
- El alcance del recuento de parámetros no está verificado; el tamaño del repo (10,2 GB) incluye pesos y borrador.
- Para producción se recomienda validar con la implementación de referencia de Thinking Machines antes de confiar en la cuantización para tareas sensibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-2bit-mixed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Runtime MLX opcional: https://github.com/internet-projects/inkling2-mlx
- Listado de builds de NetProjects: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
