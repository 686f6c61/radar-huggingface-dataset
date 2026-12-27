# paulccg/Nemotron-Dory2.0-4B-Last-Loop-GGUF

## Resumen
Nemotron-Dory2.0-4B-Last-Loop-GGUF es una cuantización en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicado y mantenido por el usuario paulccg. Se trata de un empaquetado orientado a inferencia local con llama.cpp sobre CPU: el archivo principal pesa 2,49 GB en cuantización Q4_K_M y conserva únicamente el último pase de los bucles recurrentes de atención en la caché KV, lo que reduce de forma notable el consumo de memoria frente a un esquema de caché por loop.

El modelo base pertenece a la familia Dory 2.0 de NVIDIA, con 4.116.202.816 parámetros de pesos completos, y emplea una arquitectura multipase (cuatro loops por defecto) que repite los bloques de atención. La ventaja práctica de esta variante radica en el ahorro de memoria: con una ventana de 128K tokens, el plan de CPU necesita 5,65 GiB con la estrategia de "último loop", frente a 10,15 GiB si se mantiene una caché independiente por cada pase.

Su relevancia actual reside en que permite ejecutar un modelo de 4B con contextos largos en máquinas sin GPU dedicada, usando un fork específico de llama.cpp para la arquitectura dory2. El soporte se limita al inglés y la licencia es OpenMDW 1.1, con avisos explícitos del autor sobre diferencias en las respuestas al cambiar los ajustes de caché y sobre las limitaciones del parser de tool calls.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multipase (dory2) con bucles recurrentes de atención, ejecutada en llama.cpp; cuatro loops por defecto |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens segun los planes de memoria publicados; prueba funcional realizada solo a 4K |
| Tipos de cuantizacion | Q4_K_M (archivo GGUF distribucion principal); caches KV en F16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento
El modelo base, NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, presenta una arquitectura dory2 de tipo multipase: en lugar de recorrer las capas una sola vez, el modelo pasa repetidamente por los bloques de atención (por defecto, cuatro loops). Esta repetición aumenta la profundidad efectiva de cálculo sin multiplicar el número de parámetros residentes. La variante GGUF implementa la opción `dory2.recurrent_kv_cache_mode=last_loop`, que guarda en la caché KV únicamente el último recorrido por las capas recurrentes, reduciendo la huella de memoria a cambio de un comportamiento ligeramente distinto al de la configuración `per_loop`.

El empaquetado de paulccg emplea cuantización Q4_K_M y ha sido validado sobre Linux x86-64 con el fork de llama.cpp recomendado por NVIDIA (`shan18/llama.cpp`, rama dory2). Los requisitos del kit precompilado incluyen SSE4.2, AVX, AVX2, BMI2, F16C y FMA. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió etapas de RLHF o DPO. La model card tampoco documenta detalles de decodificación especulativa ni atención lineal.

## Capacidades
- Generación de texto en inglés en modo conversacional (pipeline `text-generation`, plantilla jinja).
- Razonamiento multipaso mediante la repetición en cuatro loops de los bloques recurrentes de atención.
- Soporte de tool calling y function calling a través de la plantilla de chat; en 22 llamadas sintéticas el parser de texto recuperó 16 exactamente y 21 con la plantilla corregida propuesta por mr-andrey-isachenko.
- Gestión de ventanas largas: los planes de memoria cubren hasta 256K tokens, aunque las pruebas funcionales solo alcanzaron 4K.
- Ejecución local en CPU mediante llama-server con `--jinja --reasoning off`.
- No se documenta soporte de visión, audio ni capacidades multimodales.

## Casos de uso
- Asistente conversacional local en CPU: mediante llama-server con `-c 4096` y una plantilla jinja, permite diálogos multiusuario de un solo slot en equipos sin GPU, con un consumo de buffers de 2,62 GiB a contexto de 4K.
- Chat con contexto extenso en memoria reducida: el modo `last_loop` mantiene 128K tokens en 5,65 GiB (F16) o 4,24 GiB (Q8_0), lo que hace viable mantener sesiones largas en estaciones de trabajo sin VRAM dedicada.
- Agent tool calling con historial persistente: la plantilla soporta llamadas a herramientas; conviene aplicar la plantilla corregida para booleans y null si el pipeline depende de la reproducción fiel de tipos JSON.
- Servicio de inferencia embebido en contenedores CPU: el kit precompilado con SHA-256 sirve para reproducir el entorno en imágenes Docker con SSE4.2/AVX2.
- Prototipado y evaluación de arquitecturas recurrentes: investigadores pueden comparar `last_loop` frente a `per_loop` usando `--override-kv` para medir el impacto del esquema de caché en tareas concretas.
- Carga de documentos con ventanas de 64K a 128K en texto inglés: los planes de memoria para Q8_0 last-loop (3,38 GiB a 64K y 4,24 GiB a 128K) permiten procesar documentos largos siempre que no se requiera recall verificado a esa longitud.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una comparación de perplejidad sobre las mismas 510 predicciones de WikiText-2 con cuatro loops, donde se reportan columnas para "F16 per loop", "F16 last loop" y "Q8_0 last loop", pero los valores numéricos están truncados en la información disponible. También se mencionan dos comprobaciones cualitativas a contexto 4K que clientes y servidor superaron (una aritmética que devolvió 42 y una selección entre tres opciones).

| Prueba | Resultado reportado |
|---|---|
| Aritmética 17 + 25 (4K, cuatro loops) | 42 |
| Selección entre tres colores | Correcta |
| Perplejidad WikiText-2 (510 predicciones) | Valores numéricos no disponibles |
| Tool calls sintéticas (22 casos, plantilla actual) | 16 exactas |
| Tool calls sintéticas (22 casos, plantilla propuesta) | 21 exactas |

## Requisitos de hardware
- Consumo de buffers de CPU por slot (incluye pesos, contexto y cálculo), según la tabla publicada:
  - 4K: 2,76 GiB (per-loop F16), 2,62 GiB (last-loop F16), 2,58 GiB (last-loop Q8_0).
  - 32K: 4,43 / 3,30 / 2,95 GiB.
  - 64K: 6,34 / 4,09 / 3,38 GiB.
  - 128K: 10,15 / 5,65 / 4,24 GiB.
 256K: 17,77 / 8,77 / 5,96 GiB.
- GPU recomendadas: no se han probado; el autor indica explícitamente que no ha testeado inferencia en GPU con este GGUF.
- Compatibilidad con GPU de consumo: no disponible (no verificada).
- Despliegue: llama.cpp fork `shan18/llama.cpp` rama dory2; kit CPU Linux x86-64 en `github.com/paul-cch/which-gguf/releases/tag/dory-v1.0`; compilación nativa desde `tools/dory`.
- Parámetros de servidor de referencia: `-ngl 0 -fa on -t 2 -tb 2 -c 4096 -b 512 -ub 512 --parallel 1 --cache-ram 0 -ctk f16 -ctv f16 --jinja --reasoning off`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares
No se han aportado datos internos de modelos alternativos en la información disponible. La tabla siguiente recoge únicamente comparativas implícitas dentro del mismo repositorio (configuraciones del propio modelo).

| Alternativa | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4B | Hasta 256K según planes del GGUF | pesos en BF16 con plantilla original | OpenMDW 1.1 | Hugging Face |
| Este GGUF (Q4_K_M, last_loop) | 4B | Hasta 256K según planes del GGUF | verificada solo a 4K y en 510 predicciones de WikiText-2 | OpenMDW 1.1 | Hugging Face, repo de 2,5 GB |
| Configuración per_loop con el mismo GGUF | 4B | Hasta 256K según planes del GGUF | requiere hasta 10,15 GiB a 128K en F16 | OpenMDW 1.1 | mismo archivo, `--override-kv` |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; las únicas verificaciones son dos preguntas cortas a contexto 4K.
- Cambiar `dory2.num_loops` o `dory2.recurrent_kv_cache_mode` altera las respuestas del modelo según el propio autor; cualquier despliegue en producción debe fijar ambos parámetros y reproducirlos.
- Solo idioma inglés; no se garantiza degradación controlada en castellano.
- Los planes de memoria de 256K no se han validado con relleno real del contexto ni con pruebas de recall a esa longitud.
- La plantilla jinja incluida escribe `True`, `False` y `None` en lugar de `true`, `false` y `null` en llamadas guardadas a herramientas, lo que degrada la recuperación de tool calls (16/22 frente a 21/22 con la plantilla propuesta). La cadena literal `"null"` puede convertirse en JSON null cuando el esquema admite ambos tipos.
- Restricciones de licencia: OpenMDW 1.1; conviene revisar los términos del modelo base NVIDIA antes de uso comercial.
- El servidor de ejemplo se enlaza a 127.0.0.1 sin autenticación; no debe exponerse a red abierta.
- Incompatible con llama.cpp estándar: requiere el fork con soporte dory2; el binario precompilado exige SSE4.2, AVX, AVX2, BMI2, F16C y FMA.
- La inferencia en GPU no está probada con este archivo.

## Enlaces
- Repo Hugging Face: https://huggingface.co/paulccg/Nemotron-Dory2.0-4B-Last-Loop-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Discusión del modelo base sobre la plantilla de tool calls: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/discussions/2
- Comparador de archivos y ajustes: https://huggingface.co/spaces/paulccg/nemotron-dory2-gguf
- Kit CPU Linux: https://github.com/paul-cch/which-gguf/releases/tag/dory-v1.0
- Código fuente del modo last_loop: https://github.com/paul-cch/which-gguf/tree/main/tools/dory/last_loop
- Instrucciones nativas de compilación: https://github.com/paul-cch/which-gguf/tree/main/tools/dory#reproduce-the-grid
- Requisitos de librerías Linux: https://github.com/paul-cch/which-gguf/blob/main/tools/dory/linux.md
- Verificador de tool calls: https://paul-cch.github.io/which-gguf/tool-calls/#model=last&case=null
- Evidencia de la prueba de tool calls: https://paul-cch.github.io/which-gguf/tool-calls/#evidence
- Fork de llama.cpp recomendado por NVIDIA: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
