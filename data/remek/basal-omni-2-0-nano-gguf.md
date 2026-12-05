# Remek/basal-omni-2.0-nano-GGUF

## Resumen

basal-omni-2.0-nano-GGUF es la versión cuantizada en formato GGUF del modelo Remek/basal-omni-2.0-nano, desarrollado por Remek (con motor de inferencia basal, del repositorio rkinas/basal). Se trata de un modelo experimental de toma de decisiones tipadas ("typed decisions"), clasificación y calibración, construido sobre una base Gemma 4 E2B con aproximadamente 4.628 millones de parámetros. Su propósito no es la generación de texto libre convencional, sino responder a preguntas de opción múltiple, escalas de puntuación y decisiones estructuradas devolviendo probabilidades calibradas sobre las opciones.

El modelo original lee el estado en dos direcciones (two-way reading) antes de responder, lo que constituye su innovación central. Sin embargo, esta versión GGUF está pensada para llama.cpp y Ollama, que solo leen de izquierda a derecha (one-way reading), por lo que el propio autor la marca explícitamente como "experimental — no recomendada": los mismos pesos, leídos de una sola forma, rinden como un modelo más débil. Los archivos GGUF son solo texto; los codificadores de imagen y audio no están incluidos.

La relevancia de esta ficha es doble: documenta un caso poco habitual de cuantización que degrada el rendimiento por el modo de lectura del runtime (no por la cuantización en sí) y sirve como referencia técnica para quien evalúe desplegar modelos de decisión calibrada en entornos llama.cpp/Ollama. El autor recomienda servir el repositorio principal con el motor basal para obtener el comportamiento completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E2B (modelo de decisión tipada) |
| Parámetros totales | 4.628.569.635 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y Q5_K_M (con imatrix) |
| Idiomas soportados | pl (polaco), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre una base Gemma 4 E2B y se especializa en decisiones tipadas: tipos de pregunta `choice`, `noul`, `score`, `multi`, `act` y `tool`, con soporte de claves de opción ocultas y hasta 255 opciones por decisión. La innovación técnica clave es la lectura bidireccional del estado (two-way reading) en el motor basal, que procesa la información en ambos sentidos antes de emitir la respuesta. Esta lectura bidireccional es la que produce las calibraciones publicadas y los umbrales de automatización del modelo principal.

Los archivos GGUF contienen los mismos pesos, pero llama.cpp y Ollama solo leen en una dirección. Según el autor, esta limitación del runtime, y no la cuantización, es la fuente de la pérdida de rendimiento: los archivos cuantizados siguen de cerca la lectura unidireccional (Q8_0 coincide con la lectura unidireccional en bf16 en el 98,8 % de las decisiones; Q5_K_M en el 97,0 %). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Toma de decisiones tipadas con probabilidades calibradas sobre opciones (tipos `choice`, `noul`, `score`, `multi`, `act`, `tool`).
- Clasificación y calibración de respuestas, con probabilidades por opción.
- Soporte de claves de opción ocultas y hasta 255 opciones por decisión.
- Capacidad de tool calling mediante el tipo de pregunta `tool`.
- Multilingüe limitado a polaco e inglés.
- Solo texto en esta versión GGUF: los codificadores de imagen y audio del modelo base no están incluidos.
- No está orientado a generación de texto libre conversacional pese a la etiqueta `conversational`.

## Casos de uso

- Enrutamiento de decisiones en pipelines: el modelo devuelve probabilidades sobre opciones tipadas, útil para clasificar tickets, intenciones o categorías con umbrales validados sobre datos propios.
- Clasificación con calibración: al exponer probabilidades por opción, permite fijar umbrales de automatización y derivar a revisión humana los casos de baja confianza, siempre validando los umbrales en el propio conjunto de datos.
- Evaluación de respuestas de opción múltiple: adecuado para tareas tipo examen o panel con opciones ocultas y hasta 255 alternativas.
- Extracción de decisiones estructuradas en flujos de agentes: el tipo `tool` permite integrar el modelo como selector de herramienta dentro de un agente multi-paso.
- Procesamiento de documentos en polaco e inglés: con los 300 documentos reales del conjunto PL-Real como referencia, sirve para clasificar documentos reales en esos dos idiomas.
- Prototipado en local con llama.cpp u Ollama: para experimentar con el formato GGUF en hardware de consumo, asumiendo la degradación por lectura unidireccional y sin usar los umbrales del modelo principal.
- Filtrado previo de baja confianza: usar las probabilidades como señal para descartar decisiones dudosas antes de un modelo mayor, validando la calibración en datos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor (motor basal 3.0.2, build 1bd1bba2, una NVIDIA H100, `--mode fast`, bf16, un orden de opciones):

| Benchmark | Dos direcciones (repo principal) | Una dirección (lectura de este port) | Misma respuesta top que dos direcciones |
|---|---|---|---|
| PL decisions (held-out, 7.081 ítems) | 0.922 | 0.811 | 84,4 % |
| PL general (conocimiento, exámenes, lectura; 3.079 ítems) | 0.674 | 0.656 | 82,6 % |
| PL-Real (300 documentos polacos reales) | 0.940 | 0.923 | 93,7 % |
| EN corpus test (1.479 ítems) | 0.667 | 0.644 | 81,1 % |
| EN external panel (10 tareas públicas de decisión, 3.842 ítems) | 0.768 | 0.720 | 81,4 % |

Medición de los propios archivos GGUF sobre 8.560 decisiones held-out (PL decisions + EN corpus):

| Lectura | Precisión | Misma respuesta top que dos direcciones (bf16) | Misma respuesta top que una dirección (bf16) |
|---|---|---|---|
| Dos direcciones, motor basal, bf16 (repo principal) | 0.878 | – | 83,7 % |
| Una dirección, motor basal, bf16 | 0.782 | 83,7 % | – |
| Una dirección, Q8_0 (llama.cpp) | 0.782 | 83,8 % | 98,8 % |
| Una dirección, Q5_K_M (llama.cpp) | 0.778 | 83,1 % | 97,0 % |
| Una dirección, Q8_0 (Ollama) | 0.782 | 83,8 % | 98,8 % |

## Requisitos de hardware

- VRAM estimada: el modelo base en bf16 ocupa aproximadamente 10 GB según el autor; los GGUF Q8_0 y Q5_K_M reducen el peso (el repositorio completo ocupa 9,2 GB, incluyendo ambos archivos).
- GPU recomendadas: NVIDIA H100 para las mediciones publicadas; el motor basal soporta `--mode fast` (CUDA graphs, FlashAttention 3 en Hopper) y `--mode fast-nocompile` o `--mode eager` en PyTorch bf16.
- Apple Silicon: el motor basal soporta `--mode eager --device mps` (PyTorch sobre Metal, bf16, más lento); el modo `mlx` por defecto no sirve el modelo en dos direcciones.
- GPU de consumo: no se especifican requisitos mínimos ni modelos concretos; los GGUF están pensados para llama.cpp y Ollama, lo que en principio permite ejecución en hardware más modesto, pero no hay datos de VRAM mínima publicados.
- Despliegue: llama.cpp y Ollama para esta versión GGUF; el motor basal (instalable vía `uv pip install "basal-engine @ ..."`) para el modelo principal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión tipada calibrada) en la información proporcionada. La única comparación interna disponible es la del propio modelo consigo mismo en sus dos modos de lectura (ver tabla de benchmarks): la versión de dos direcciones supera a la de una dirección en todos los conjuntos (por ejemplo, 0.922 frente a 0.811 en PL decisions).

## Limitaciones y advertencias

- El autor marca esta versión como "experimental — no recomendada": la lectura unidireccional de llama.cpp/Ollama degrada el rendimiento respecto al modelo principal.
- Los umbrales de automatización del modelo principal no son válidos para esta versión: los umbrales de `CALIBRATION.json` (ajustados sobre lecturas bidireccionales) dieron un 3,4 % de error observado en el umbral del 1 % y un 11,4 % en el del 5 %, por encima de los objetivos.
- Los archivos `CALIBRATION.llamacpp.json` y `CALIBRATION.ollama.json` solo contienen temperaturas unidireccionales, por lo que `max_error` deriva todas las decisiones; no hay umbrales de automatización fiables.
- El autor advierte de que los umbrales reajustados sobre este port no se mantuvieron en su conjunto de prueba: el ajuste al 1 % decidió el 9,4 % de las decisiones con un 0,50 % de error observado, pero su cota superior del 95 % (1,13 %) supera el objetivo; el ajuste al 5 % dio un 7,1 % de error en preguntas `choice`; a través de Ollama, el ajuste al 1 % dio un 2,8 % de error. Recomienda usar las probabilidades y validar cualquier umbral sobre datos propios.
- Solo texto: sin codificadores de imagen ni audio en los archivos GGUF.
- Idiomas limitados a polaco e inglés.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero el estado experimental y la degradación de rendimiento desaconsejan su uso en producción sin validación previa.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Remek/basal-omni-2.0-nano-GGUF
- Modelo base: https://huggingface.co/Remek/basal-omni-2.0-nano
- Motor de inferencia basal (GitHub): https://github.com/rkinas/basal
- Sitio web del proyecto: https://basal.si5.pl/
