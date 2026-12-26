# zeddius1983/Muse-Glimmer-1.5-30B-DFlash-loom

## Resumen

Muse-Glimmer-1.5-30B-DFlash-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-1.5-30B-GGUF`, concretamente la variante `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf`. Lo publica el usuario zeddius1983 en Hugging Face y se ha generado con el flujo de trabajo `loom-skills` sobre una máquina AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El propósito del paquete no es aportar pesos nuevos, sino servir el modelo multimodal (pipeline `image-text-to-text`) en el ecosistema Loom de AMD mediante `loom-serve` o Lemonade, con decodificación especulativa DFlash activada por defecto (profundidad 7) y soporte de API compatible con OpenAI en `/v1/chat/completions`. La relevancia inmediata es práctica: ofrece cifras medidas frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con el modelo cargado en una GPU integrada de gama Strix Halo.

El modelo base tiene 30B parámetros en formato de cuantización Q4_K_XL y la licencia del paquete es MIT. Los datos de contexto, idiomas y arquitectura del modelo base no están detallados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete solo describe el formato de servicio Loom; el checkpoint base es un GGUF de 30B) |
| Parámetros totales | 30B (según denominación del checkpoint base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark mide prefill y decode con contextos de hasta 32k tokens) |
| Tipos de cuantización | GGUF UD-Q4_K_XL para el modelo principal; drafter DFlash en Q8_0 (`zeddius1983/Muse-Glimmer-1.5-30B-DFlash-Q8_0-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF servido como paquete `.loom` + `model.json`; pesos del drafter en GGUF Q8_0 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (tipo de transformer, atención, composición del dataset ni si hubo RLHF o DPO). Lo que sí se documenta es el mecanismo de servicio: el paquete Loom ejecuta el GGUF `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf` con decodificación especulativa DFlash a profundidad 7, activada por defecto, usando como drafter el modelo `Muse-Glimmer-1.5-30B-DFlash-Q8_0-GGUF`. En el benchmark de una sola secuencia la tasa de aceptación de tokens propuestos por el drafter fue del 40 % (37 % en decode corto y 48 % en decode a 32k en sus respectivas sesiones); en el modo de 4 secuencias la puerta de drafting del preset decide si se activa, con aceptación medida del 49 % y profundidad 3.

El paquete se genera sobre hardware AMD Ryzen AI Max+ 395 con Radeon 8060S (Ubuntu 24.04) y se sirve con `loom-serve` o mediante Lemonade. Las mediciones se hicieron con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), a un límite de potencia de 85 W.

## Capacidades

- Generación de texto con modo de razonamiento siempre activo.
- Control de esfuerzo de razonamiento mediante el parámetro `reasoning_effort`, con valores `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`).
- Tool calling y function calling con formato compatible con OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en el endpoint `/v1/chat/completions`.
- Entrada multimodal de imagen y texto, según el pipeline declarado `image-text-to-text` y la etiqueta `vision`.
- Decodificación especulativa DFlash integrada y activada por defecto.
- Servicio concurrente: el benchmark incluye una medición con 4 secuencias en paralelo.

## Casos de uso

- Asistente conversacional local en escritorio o mini-PC con GPU integrada: `loom-serve` expone una API compatible con OpenAI, de modo que un cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de código, con el modelo servido en una Ryzen AI Max+ 395.
- Razonamiento con esfuerzo configurable por petición: en tareas triviales se envía `reasoning_effort: "low"` para reducir tokens de razonamiento y latencia, y en tareas complejas se deja el valor por defecto `xhigh`; es adecuado porque el parámetro se acepta en cada llamada a la API.
- Procesamiento de documentos de hasta 32k tokens: las mediciones de prefill se mantienen entre 592,5 y 640,2 tok/s desde 1k hasta 32k tokens, lo que permite analizar contratos, informes o código de longitud media sin degradación significativa de la fase de prefill.
- Atención al cliente con varias conversaciones simultáneas: el paquete está medido con 4 secuencias en paralelo (78,5 tok/s agregados, un 112 % por encima del mejor llama.cpp), escenario típico de un backend de chat multiusuario en una máquina única.
- Integración de agentes con herramientas: el soporte de `tools`/`tool_calls` al estilo OpenAI permite conectar el modelo a funciones locales (búsqueda, cálculo, acceso a ficheros) desde un orquestador compatible con la API de OpenAI.
- Tareas con entrada de imagen: el pipeline `image-text-to-text` permite describir, clasificar o extraer información de imágenes en un flujo local, útil en entornos con requisitos de privacidad donde no se quiere enviar datos a una API externa.
- Evaluación de rendimiento en hardware AMD Strix Halo: los datos del paquete (comparativa frente a llama.cpp ROCm b1413 sobre el mismo GGUF y la misma sesión) sirven como referencia para decidir entre motores de inferencia en gfx1151.

## Benchmarks y rendimiento

Datos medidos por el autor en AMD Ryzen AI Max+ 395 con Radeon 8060S, Ubuntu 24.04, a 85 W, comparando Loom (con el preset incluido y espera activa) frente a llama.cpp ROCm `llamacpp-rocm/b1413` (con `--spec-type ngram-simple` en las filas de una secuencia). Valores medianos de 2 sesiones.

| Métrica | Loom | Margen frente al mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 37,7 | +212 % | 69 % |
| Decode tok/s, contexto de 2k | 57,6 | -47 % | 379 % ‡ |
| Decode tok/s, contexto de 32k | 45,3 | +294 % | 71 % |
| Prefill tok/s, documento de 1k | 592,5 | +58 % | 69 % |
| Prefill tok/s, documento de 2k | 619,2 | +78 % | 72 % |
| Prefill tok/s, documento de 8k | 640,2 | +86 % | 77 % |
| Prefill tok/s, documento de 16k | 638,0 | +94 % | 78 % |
| Prefill tok/s, documento de 32k | 615,1 | +96 % | 77 % |
| 4 secuencias, decode agregado tok/s | 78,5 | +112 % | 52 % |
| Tokens aceptados por el drafter (speculative decoding) | 40 % | no aplica | no aplica |

Notas del autor: ‡ indica una medición por encima del techo modelado con una estimación de 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. La fila de 2k usa el techo de una sola pasada sin aceptación medida en el paquete. El margen negativo en 2k (-47 %) indica que llama.cpp fue más rápido en esa fila concreta. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: no disponible de forma explícita en la información; el paquete se ha probado en una Ryzen AI Max+ 395 con 30B en Q4_K_XL, lo que exige memoria suficiente para el GGUF Q4_K_XL más el drafter en Q8_0.
- GPU de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S Graphics integrada (gfx1151), a 85 W.
- Roofline considerada por el autor para esa GPU: 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete está orientado a AMD Strix Halo y a `amdgpu://`.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`) o Lemonade (`lemonade pull zeddius1983/Muse-Glimmer-1.5-30B-DFlash-loom`). No se documenta en esta información compatibilidad con vLLM, TGI, llama.cpp u Ollama para el paquete Loom en sí; llama.cpp ROCm solo aparece como referencia de comparación.
- Throughput medido: decode de 37,7 a 57,6 tok/s según contexto (una secuencia), prefill de 592,5 a 640,2 tok/s hasta 32k tokens, 78,5 tok/s agregados con 4 secuencias.
- Opciones recomendadas en el arranque: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`, que son las usadas en las mediciones.

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-DFlash-loom | unsloth/Muse-Glimmer-1.5-30B-GGUF | Muse-Glimmer-1.5-30B-DFlash-Q8_0-GGUF |
|---|---|---|---|
| Tipo de artefacto | Paquete Loom (`.loom` + `model.json`) + drafter | GGUF del modelo base (UD-Q4_K_XL) | Drafter DFlash en GGUF Q8_0 |
| Tamaño | 30B (Q4_K_XL) | 30B (Q4_K_XL) | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | 37,7-57,6 tok/s decode; hasta 640,2 tok/s prefill (Strix Halo) | no disponible | no disponible |
| Licencia | MIT (paquete) | no disponible en esta ficha | no disponible en esta ficha |
| Motor de ejecución | loom-serve / Lemonade | cualquier runtime GGUF | usado por DFlash |

No se dispone de comparación de calidad (benchmarks de tarea) frente a modelos de 30B de otros fabricantes.

## Limitaciones y advertencias

- La información disponible no documenta la arquitectura, los datos de entrenamiento, los idiomas ni la longitud de contexto máximos del modelo base: conviene consultar la tarjeta de `unsloth/Muse-Glimmer-1.5-30B-GGUF` antes de usar en producción.
- No hay datos de calidad (benchmarks como MMLU, HumanEval o GSM8K) en el paquete; las cifras publicadas son solo de velocidad en una máquina concreta.
- Las mediciones provienen de una única configuración de hardware (Ryzen AI Max+ 395, 85 W, Ubuntu 24.04) y de un número reducido de muestras (una muestra por fila salvo `decode_2k`, con 4); el ruido de medición en la misma máquina es de ±3 %.
- El margen frente a llama.cpp en decode con contexto de 2k es negativo (-47 %), es decir, Loom no es siempre más rápido que llama.cpp ROCm.
- La independencia de los benchmarks es parcial: el paquete incluye el preset y el drafter, y las comparaciones usan opciones de drafting distintas en cada motor (DFlash frente a n-gram), por lo que no es una comparación equivalente de motores.
- La decodificación especulativa está activada por defecto y su puerta de activación decide en el modo de múltiples secuencias; el coste del drafter no se contabiliza en los cálculos de roofline del autor.
- La configuración de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU, algo a tener en cuenta en despliegues con otras cargas en la misma máquina.
- La licencia del paquete es MIT, pero la información no detalla la licencia del checkpoint base; verifíquela antes de uso comercial.
- Al ser un artefacto de cuantización Q4_K_XL, cabe esperar pérdida de calidad frente a precisión completa; el autor no publica mediciones de evaluación que la cuantifiquen.
- El pipeline declarado es `image-text-to-text`, pero la información disponible no detalla el formato de entrada de imagen ni su soporte en la API servida.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/zeddius1983/Muse-Glimmer-1.5-30B-DFlash-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Drafter DFlash Q8_0: https://huggingface.co/zeddius1983/Muse-Glimmer-1.5-30B-DFlash-Q8_0-GGUF
- Repositorio de Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server (instalación): https://lemonade-server.ai/docs/guide/install/
- Fichas de datos de medición: `info.json` incluido en el repositorio del paquete (enlace directo no disponible)
