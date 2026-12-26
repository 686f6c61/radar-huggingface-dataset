# netprojects/Qwen4-35B-A3B-pi-adapted-GGUF

## Resumen

`netprojects/Qwen4-35B-A3B-pi-adapted-GGUF` es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B con el adaptador «pi» de Harness Hub ya fusionado en los pesos. El modelo base es un transformer de arquitectura MoE (expertos mezclados) de Qwen con 35B de parámetros nominales y 3B activos por token, lo que permite inferencia rápida con una huella de memoria muy inferior a la de un modelo denso de tamaño equivalente. El adaptador pi ajusta el modelo para operar como motor del agente de programación `pi` de Earendil Works en los tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`).

La relevancia de esta publicación radica en que elimina la necesidad de cargar un adaptador LoRA por separado: los archivos GGUF funcionan directamente en `llama.cpp` y en las aplicaciones construidas sobre él (llama-server, Ollama, LM Studio, etc.), incluyendo soporte multimodal mediante un archivo `mmproj` separado. El repositorio ofrece cuantizaciones desde Q2_K (25,2 GB) hasta Q8_0 (60,0 GB), además de variantes LayerFit con escalas de bloque ajustadas y cuantizaciones `_XL` basadas en el layout por tensor de Unsloth.

Según el autor del adaptador, el modelo ajustado mantiene la precisión del base dentro del margen de ruido en cada nivel de esfuerzo, con entre un 9 y un 11 % menos de tokens de salida en Terminal-Bench 2.1 y entre un 19 y un 33 % menos en SWE-bench Pro, además de reducir el número de llamadas a herramientas por intento resuelto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (expertos mezclados), con capa MTP |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); 35B nominales según el nombre del modelo |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | No indicada como límite oficial; el autor prueba con 16K y sirve con `-c 32768` |
| Tipos de cuantización | Q2_K, LayerFit-Q2_K_XL, Q3_K_M, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); visión en `mmproj` BF16 separado |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B (revisión `e45bb952`), un transformer con mezcla de expertos que activa aproximadamente 3B de parámetros por token de un total de 35B. Incluye una capa MTP (multi-token prediction) que se conserva en la conversión a GGUF. El adaptador `harness-hub/Qwen4-35B-A3B-pi-adapted` (revisión `a611deb0`) entrena las 40 proyecciones de atención del modelo y se fusiona sobre los pesos BF16 originales mediante la fórmula `W + (alpha/r)·B·A` en float32.

La conversión se realizó con el convertidor de `llama.cpp`, preservando la capa MTP y la tabla de n-gramas. Se utilizó una matriz de importancia propia calibrada con texto general (300 × 512 tokens) para las cuantizaciones con imatrix. Los archivos `_XL` aplican el layout por tensor de Unsloth para Qwen4 sobre los pesos propios con `llama.cpp` estándar; los demás emplean tipos estándar de `llama.cpp`. No se indica información sobre el corpus de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en múltiples turnos.
- Razonamiento configurable por petición en tres niveles de esfuerzo (`low`, `high`, `xhigh`) mediante `chat_template_kwargs`.
- Llamada a herramientas (`tool calling`) verificada por el autor en `llama-server`, incluyendo el retorno del resultado de la herramienta.
- Uso como agente de programación multi-paso (caso principal del adaptador pi).
- Comprensión de imágenes mediante el archivo `mmproj-Qwen4-35B-A3B-BF16.gguf`, que añade aproximadamente 1 GB de memoria.
- Capacidad multimodal texto-imagen (pipeline `image-text-to-text`).
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible`).

## Casos de uso

- Agente de programación autónomo en Terminal: el modelo, al estar ajustado para el harness pi, reduce entre un 9 y un 11 % los tokens de salida en tareas de terminal tipo Terminal-Bench 2.1, lo que abarata y acelera bucles agenticos con muchas iteraciones.
- Resolución automatizada de incidencias (SWE-bench Pro): con un 19-33 % menos de tokens de salida en este benchmark y menos llamadas a herramientas por intento resuelto, es adecuado para pipelines de parcheo automático sobre repositorios.
- Atención al cliente en local: en un Mac de 48 GB se ejecuta Q4_K_XL (38,8 GB de archivo) con 16K de contexto, permitiendo conversaciones multi-turno sin salir al cloud.
- Análisis de capturas y documentos con imagen: añadiendo `--mmproj` se pueden procesar capturas de pantalla o diagramas junto con preguntas de texto, útil para asistentes de soporte técnico que reciben imágenes.
- Orquestación de herramientas en `llama-server`: la verificación del autor cubre el ciclo completo de llamada a herramienta y retorno del resultado, apta para integrar el modelo como backend de un asistente con acceso a APIs internas.
- Despliegue en equipos modestos: con Q2_K (25,2 GB, 15 GB de memoria en pruebas) cabe en un Mac de 24 GB, habilitando prototipado y asistentes de código en portátiles sin GPU dedicada.
- Evaluación de agentes en investigación: los tres niveles de esfuerzo permiten comparar el compromiso entre latencia/tokens y calidad de razonamiento en experimentos reproducibles con una sola descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para los archivos cuantizados. El autor cita cifras medidas por Harness Hub sobre el modelo sin cuantizar bajo el harness pi, que se resumen a continuación:

| Benchmark | Resultado respecto al base | Fuente |
|---|---|---|
| Terminal-Bench 2.1 | Misma precisión dentro del ruido; 9-11 % menos tokens de salida | Harness Hub (no verificado en GGUF) |
| SWE-bench Pro | Misma precisión dentro del ruido; 19-33 % menos tokens de salida | Harness Hub (no verificado en GGUF) |
| Llamadas a herramienta | Menos llamadas por intento resuelto | Harness Hub (no verificado en GGUF) |

## Requisitos de hardware

- Memoria pico indicada por el autor con contexto de 16K y `--lazy-mode on` para Q2_K: 15 GB; para LayerFit-Q2_K_XL y Q3_K_M: 18 GB; Q4_K_XL: 25 GB; Q6_K: 30 GB; Q8_0: 38 GB. La tabla de n-gramas permanece en SSD con `--lazy-mode on`.
- Encaje en Mac: Q2_K en 24 GB; LayerFit-Q2_K_XL, Q3_K_M y LayerFit-Q3_K_XL en 32 GB; Q4_K_XL y Q6_K en 48 GB (Q4_K_XL recomendado); Q8_0 en 64 GB.
- Vision: añadir 1 GB aproximadamente para `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- GPU recomendadas: no disponibles en la información; el autor no publica datos de VRAM para GPU dedicada (H100, RTX 4090, etc.).
- Opciones de despliegue: `llama.cpp` (build con soporte Qwen4, el autor empleó b12974) con `llama-server -hf netprojects/Qwen4-35B-A3B-pi-adapted-GGUF:LayerFit-Q3_K_XL`, y aplicaciones construidas sobre `llama.cpp`. vLLM, TGI y Ollama no se mencionan en la información.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-pi-adapted-GGUF | 56,4B totales / 3B activos | No indicado; probado a 16K, servido a 32K | Reducción de tokens de salida vs. base | Apache 2.0 | GGUF en HF, 15.746 descargas |
| harness-hub/Qwen4-35B-A3B-pi-adapted | No indicado | No indicado | Cifras citadas en benchmarks | No indicada | Peso base del adaptador |
| netprojects/Qwen4-35B-A3B-GGUF | No indicado | No indicado | No indicado | No indicada | GGUF sin adaptador pi |
| unsloth/Qwen4-35B-A3B-GGUF | No indicado | No indicado | No indicado | No indicada | GGUF con layout por tensor |

## Limitaciones y advertencias

- Los benchmarks del adaptador se midieron sobre el modelo sin cuantizar; el autor no verificó el rendimiento de los archivos GGUF.
- El repositorio ocupa 642,0 GB por acumular varias versiones y cuantizaciones; los archivos `_XL` y `LayerFit` se añadieron el 22 de diciembre de 2026 con los mismos nombres, por lo que conviene comprobar la fecha de descarga.
- Se requiere una build de `llama.cpp` con soporte Qwen4 (el autor usó b12974); versiones anteriores no cargarán correctamente el modelo o la capa MTP.
- El archivo de visión no está ajustado por el adaptador; solo se verificó con dos imágenes y una pregunta de texto.
- Los idiomas soportados no se detallan en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de las variantes de terceros (Unsloth, Harness Hub) no se indican explícitamente.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Qwen4 GGUF sin adaptador de netprojects: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Rama con archivos antiguos: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF/tree/older-files
