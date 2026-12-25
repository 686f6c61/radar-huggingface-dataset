# ryugyosoft/llm-jp-4.2-8b-onwx

## Resumen

`ryugyosoft/llm-jp-4.2-8b-onwx` es una conversión del modelo de razonamiento japonés `llm-jp/llm-jp-4.2-8b-thinking`, desarrollado por el Centro de Investigación y Desarrollo de Grandes Modelos de Lenguaje del Instituto Nacional de Informática de Japón (NII), empaquetada para ejecutarse exclusivamente en la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. El repositorio incluye tanto los pesos cuantizados a int4 como los programas NPU precompilados (xclbin e instrucciones), de modo que el usuario no necesita compilar nada en local.

El modelo base es un transformer tipo Llama de 8.000 millones de parámetros con 32 capas, atención completa en todas ellas, 32 cabezas de consulta, 8 cabezas de clave/valor, dimensión de cabeza 128 y un vocabulario de 197.000 tokens. Su entrenamiento está orientado a japonés e inglés y sigue un esquema de "pensar antes de responder": onwx separa el canal de análisis (etiquetas think) del canal de respuesta final. El modelo está cuantizado a int4 con escalas y mínimos bf16 cada 128 elementos, rotación Hadamard con signos aleatorios previa a la cuantización y GPTQ para reducir el error de redondeo.

Su relevancia radica en que demuestra inferencia LLM completamente sobre NPU en hardware de consumo: todas las operaciones de un token (multiplicaciones matriciales, atención y LM head) se ejecutan en los 32 motores de IA de la NPU, con aceleración especulativa EAGLE-3 en CPU mediante un modelo borrador dedicado. En una Ryzen AI Max+ 395 bajo Windows alcanza unos 12 tok/s sin especulación y entre 12 y 23 tok/s con EAGLE-3 activado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 32 capas, 32 cabezas de consulta (query) y 8 de clave/valor (KV), dimensión de cabeza 128 |
| Parámetros totales | 8.000 millones (aproximado, según la nomenclatura 8B del modelo base) |
| Parámetros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 65.536 tokens (límite del modelo) |
| Tipos de cuantización | int4 con escalas y mínimos bf16 cada 128 elementos, más GPTQ; activaciones int8 en el procesado de prompts; caché KV int8; embeddings en bf16 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario de onwx: `blobs/L*.wgt` (int4, disposición para NPU), `blobs/head.wgt` (LM head int4), `embed.bf16` (embeddings sin cuantizar), programas NPU en `plans/` y `eagle/` (xclbin + instrucciones), configuración en `xdna.json` y `engine.json` |
| Cuantización del modelo borrador (EAGLE-3) | int4, aproximadamente 260 MB |
| Tamaño del repositorio | 6,1 GB |
| Memoria en ejecución | Aproximadamente 4,8 GB más unos 65 MB por cada 1.000 tokens de contexto; EAGLE-3 añade unos 0,4 GB; 64.000 tokens de contexto requieren unos 9 GB |

## Arquitectura y entrenamiento

El modelo base `llm-jp-4.2-8b-thinking` fue entrenado desde cero por el NII. La preentrenación es la misma que la de la versión 4.1 y se rehízo el entrenamiento posterior (post-training). La model card indica que en el promedio de cinco áreas (conocimiento, razonamiento, código, seguimiento de instrucciones y agentes) la puntuación pasa de 55,45 en la versión 4.1 a 67,14, comparable a Qwen3.5-9B (67,02). Los mayores incrementos se observan en agentes (+19,89) y razonamiento (+15,85). Frente a Qwen3.5-9B, el modelo es mejor en seguimiento de instrucciones y peor en razonamiento. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni el método de alineación (RLHF o DPO) en la información disponible.

La conversión a onwx introduce varias optimizaciones técnicas. Antes de cuantizar, las matrices de peso se rotan en el eje de entrada con una matriz de Hadamard y signos aleatorios cada 1.024 elementos (W·D·H/32), lo que dispersa valores atípicos y reduce el error tanto en los pesos int4 como en las activaciones int8. En generación token a token, 16 motores de IA calculan productos matriz-vector leyendo los pesos (desde int4 a bf16) y 4 motores se encargan de la atención. En la lectura de prompts, los lotes de 1.024 o 2.048 tokens recorren las 32 capas usando los 32 motores con aritmética de bloque en punto flotante bfp16, con flash attention sobre caché int8; la diferencia en distribución de salida frente al procesado token a token es de KL ≈ 0,002. La caché KV se rota por cabeza con Hadamard y se almacena en int8, con impacto de KL ≈ 0,0003. La cuantización GPTQ produce una KL media de 0,026 (mediana 0,011) frente al bf16 original en 300 puntos de evaluación, con un 96 % de coincidencia en el token de mayor probabilidad. El thumbnail especulativo EAGLE-3 usa un borrador de 1 capa ejecutado en CPU con AVX-512 VNNI que lee las salidas de las capas 1, 15 y 28 del modelo principal.

## Capacidades

- Generación de texto en japonés e inglés con modo de razonamiento explícito: el modelo piensa antes de responder y onwx separa el análisis (etiquetas think) de la respuesta final.
- Razonamiento multi-paso y resolución de problemas de cálculo, con incremento reportado de +15,85 puntos en el área de razonamiento frente a la versión 4.1.
- Generación de código y tareas de desarrollo de software.
- Seguimiento de instrucciones, con rendimiento superior a Qwen3.5-9B en el área de instrucciones según la model card del modelo base.
- Comportamiento de agente, con incremento reportado de +19,89 puntos en el área de agentes frente a la versión 4.1.
- Servicio mediante API compatible con OpenAI en `http://127.0.0.1:8100/v1`, accesible con el SDK oficial de OpenAI desde Python u otras aplicaciones.
- Decodificación especulativa EAGLE-3 activada por defecto (desactivable con `ONWX_EAGLE=0`), que en temperatura 0 conserva la salida bit a bit idéntica respecto a la generación token a token.
- No se dispone de información sobre soporte de tool calling/function calling nativo, capacidades de visión o audio, ni contextos multimodales.

## Casos de uso

- Atención al cliente en japonés dentro de aplicaciones nativas de escritorio: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 65.536 tokens y una caché KV en int8 que consume unos 65 MB por cada 1.000 tokens, lo que permite historiales largos en equipos con 16 GB o más de RAM.
- Asistente local integrado en herramientas ofimáticas mediante la API compatible con OpenAI: cualquier aplicación que use el SDK de OpenAI puede apuntar a `http://127.0.0.1:8100/v1` y delegar redacción, resumen o reescritura en japonés e inglés sin salir del equipo del usuario.
- Resumen y análisis de documentos extensos (por ejemplo, 1.900 tokens o más) con latencia aceptable gracias al procesado de prompts en lotes de 1.024/2.048 tokens sobre los 32 motores NPU (unos 690 tok/s de lectura de prompt).
- Asistentes de programación en estaciones de trabajo con Ryzen AI: el repositorio reporta hasta 23,3 tok/s con EAGLE-3 en tareas de código, suficiente para autocompletado interactivo y generación de fragmentos pequeños en local.
- Entornos con requisitos de privacidad o sin conexión: la inferencia se ejecuta enteramente en la NPU local, sin envío de datos a servicios externos, con licencia Apache-2.0 que permite uso comercial.
- Prototipado y evaluación de agentes con razonamiento explícito en japonés: el canal de análisis separado permite auditar la cadena de pensamiento del modelo en tareas de planificación y cálculo antes de emitir la respuesta.
- Despliegue en flotas de portátiles corporativos con Ryzen AI 300 o Ryzen AI Max, donde la inferencia sobre NPU libera la GPU y reduce consumo energético respecto a ejecuciones en CPU o GPU dedicada.

## Benchmarks y rendimiento

La model card del repositorio reporta únicamente las puntuaciones agregadas del modelo base en cinco áreas, no desglosadas por benchmark estándar.

| Área o métrica | llm-jp-4.2-8b-thinking | llm-jp 4.1 | Qwen3.5-9B |
|---|---|---|---|
| Media de 5 áreas (conocimiento, razonamiento, código, instrucciones, agentes) | 67,14 | 55,45 | 67,02 |
| Área de agentes | +19,89 respecto a 4.1 | — | — |
| Área de razonamiento | +15,85 respecto a 4.1 | — | — |
| Área de seguimiento de instrucciones | Superior a Qwen3.5-9B | — | — |
| Área de razonamiento frente a Qwen3.5-9B | Inferior | — | — |

Rendimiento medido en Ryzen AI Max+ 395 bajo Windows con onwx 2.4.1 y modo de energía de la NPU en "performance":

| Métrica | Valor |
|---|---|
| Lectura de prompt | 1.000 tokens en ~1,5 s; 4.000 tokens en ~5,8 s (≈ 690 tok/s) |
| Generación sin EAGLE-3 | 12,2 tok/s (temperatura 0, hasta 256 tokens) |
| Generación con EAGLE-3 | 12,2 → 18,2 tok/s en explicación en japonés (Windows), 12,2 → 18,7 (Ubuntu) |
| Generación con EAGLE-3 | 12,2 → 16,9 tok/s en explicación en inglés (Windows), 12,2 → 17,4 (Ubuntu) |
| Generación con EAGLE-3 | 12,2 → 23,1 tok/s en código (Windows), 12,2 → 23,3 (Ubuntu) |
| Generación con EAGLE-3 | 12,2 → 20,6 tok/s en problemas de cálculo (Windows), 12,2 → 21,2 (Ubuntu) |
| Generación con EAGLE-3 | 11,3 → 12,3 tok/s en resumen de texto de 1.900 tokens (Windows), 11,3 → 12,4 (Ubuntu) |
| Impacto del modo de energía estándar | Aproximadamente un 20 % más lento por relojes de NPU reducidos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 4,8 GB de memoria para el modelo más unos 65 MB por cada 1.000 tokens de contexto; EAGLE-3 añade unos 0,4 GB. Con 65.536 tokens de contexto se requieren unos 9 GB. Se recomienda 16 GB o más de memoria del sistema.
- Hardware NPU obligatorio: AMD Ryzen AI con NPU XDNA2, series Ryzen AI 300 (Strix Point, por ejemplo Ryzen AI 9 HX 370) y Ryzen AI Max (Strix Halo). No funciona en GPU NVIDIA ni en CPU sin NPU compatible.
- No cabe en GPU de consumo porque la inferencia está compilada para NPU: no se ofrece ruta CUDA ni Metal.
- Sistema operativo: Windows 11 con controlador NPU de AMD 32.0.203 o posterior (comprobado). Ubuntu es experimental y requiere el controlador amdxdna y XRT.
- Despliegue: aplicación onwx 2.4.1 o posterior (instalación mediante `irm https://huggingface.co/ryugyosoft/onwx/resolve/main/install.ps1 | iex` en Windows o mediante `curl ... | bash` en Ubuntu), que expone una API OpenAI-compatible en `http://127.0.0.1:8100/v1`.
- Latencia: lectura de prompt de 1.000 tokens en ~1,5 s y 4.000 tokens en ~5,8 s; generación de 12 a 23 tok/s según la tarea con EAGLE-3 activo.
- Rendimiento energético: activar el modo "performance" requiere permisos de administrador (`C:\Windows\System32\AMD\xrt-smi.exe configure --pmode performance`); el modo estándar ralentiza aproximadamente un 20 %. Las funciones IA de Copilot+ de Windows pueden competir por la NPU y degradar las cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.2-8b-thinking (base) | 8B | 65.536 tokens | Media de 5 áreas: 67,14 | Apache-2.0 | Pesos bf16; HF `llm-jp/llm-jp-4.2-8b-thinking` |
| llm-jp-4.2-8b-onwx (este modelo) | 8B | 65.536 tokens | Igual al base en calidad (KL media 0,026; 96 % de coincidencia en top-1); 12–23 tok/s en Ryzen AI Max+ 395 | Apache-2.0 | Pesos int4 y programas NPU; HF `ryugyosoft/llm-jp-4.2-8b-onwx` |
| llm-jp 4.1 | 8B | No disponible en la información | Media de 5 áreas: 55,45 | Apache-2.0 | Pesos bf16 |
| Qwen3.5-9B | 9B | No disponible en la información | Media de 5 áreas: 67,02 (mejor en razonamiento, peor en instrucciones) | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- Solo se ejecuta en NPU XDNA2 de AMD Ryzen AI: no es compatible con GPU NVIDIA, AMD RDNA, Apple Silicon ni CPU sin NPU. La ruta Ubuntu es experimental y requiere controlador amdxdna y XRT.
- La cuantización int4, aunque compensada con GPTQ y rotación Hadamard, introduce una pérdida de calidad medible (KL media 0,026 frente al bf16), no despreciable en aplicaciones muy sensibles.
- Los idiomas soportados son únicamente japonés e inglés; el rendimiento en castellano u otros idiomas no está reportado y no debe asumirse.
- Riesgo de alucinación: el modelo tiene un canal de razonamiento explícito, pero no se ha verificado su comportamiento en dominios sensibles (medicina, derecho, finanzas) y las cifras agregadas reportadas no incluyen evaluaciones de fidelidad.
- El rendimiento con EAGLE-3 depende de la predecibilidad del texto: en tareas como el resumen de documentos largos la aceleración es mínima (de 11,3 a 12,3 tok/s) y el borrador consume núcleos de CPU que podrían ser necesarios para otras tareas.
- Las funciones IA de Windows Copilot+ pueden usar la NPU simultáneamente y reducir el rendimiento; no hay garantía de latencia en entornos con otras cargas sobre XDNA2.
- No hay información sobre soporte de tool calling nativo ni capacidades multimodales; quien necesite función de llamadas a herramientas debe implementarlas a nivel de orquestación.
- El estado de mantenimiento del proyecto onwx (versión 2.4.1 en la documentación) y del propio modelo base (publicado en 2026) es reciente; los enlaces y versiones deben revisarse antes de desplegar en producción.
- Aunque la licencia Apache-2.0 permite uso comercial y redistribución, las attribution notices del modelo base y del modelo borrador EAGLE-3 deben preservarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-onwx
- Modelo base `llm-jp/llm-jp-4.2-8b-thinking`: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Modelo borrador EAGLE-3 `llm-jp/llm-jp-4.2-8b-thinking-eagle3`: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking-eagle3
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Script de instalación de onwx (Windows): https://huggingface.co/ryugyosoft/onwx/resolve/main/install.ps1
- Documentación de onwx (README con instrucciones para Ubuntu): https://huggingface.co/ryugyosoft/onwx
