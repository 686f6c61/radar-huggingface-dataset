# spizzerp/inkling-2-mini-r9700-sglang

## Resumen

Inkling 2 Mini R9700 SGLang es un repositorio de scripts de compilación, parches y herramientas que permite ejecutar el modelo Thinking Machines Inkling 2 Mini sobre una única GPU AMD Radeon AI PRO R9700 (32 GB, arquitectura gfx1201) mediante SGLang con decodificación especulativa (modo draft, DSpark). No contiene pesos del modelo: los pesos se descargan del repositorio original `thinkingmachines/Inkling-2-Mini`.

El modelo subyacente es un mixture-of-experts de 26B parámetros con entrada de texto e imagen, licencia Apache-2.0 y soporte de tool calling. El repositorio añade a la imagen Docker de SGLang para AMD los paquetes de dispositivo gfx1201, doce parches de código fuente y dos pasos de compilación que reducen el arranque de unos 100 s a unos 47 s.

Es relevante porque SGLang solo soporta oficialmente este modelo en AMD para MI350X/MI355X; este proyecto extiende la ejecución a una GPU de escritorio/workstation, manteniendo los pesos publicados sin recuantizar (capas densas en BF16, capas de expertos en NVFP4 y MXFP8) y ofreciendo un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, texto e imagen |
| Parametros totales | 26B |
| Parametros activos | no disponible |
| Longitud de contexto | 117.888 tokens (235.776 con KV en 8 bits, `KV=fp8`) |
| Tipos de cuantizacion | Pesos originales sin recuantizar: capas densas en BF16, expertos en NVFP4 y MXFP8; KV cache en BF16 por defecto u opcional en FP8 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors del checkpoint original (no GGUF) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un mixture-of-experts de 26B parámetros desarrollado por Thinking Machines, con entrada multimodal de texto e imagen. El checkpoint publicado mantiene las capas de atención, router y salida en BF16, mientras que las capas de expertos se distribuyen en formatos de 4 y 8 bits (NVFP4 y MXFP8). El repositorio no modifica ni recuantiza los pesos: sirve el checkpoint tal cual lo publica el autor, con KV cache en 16 bits por defecto y la opción de activar un KV cache de 8 bits (`KV=fp8`) que duplica la ventana de contexto hasta 235.776 tokens.

La innovación técnica del repositorio reside en la integración con SGLang en AMD gfx1201: doce parches de código fuente (cuatro para hacer funcionar el modelo, tres para corregir errores específicos de la tarjeta, cuatro para mejorar el rendimiento y uno junto con dos pasos de compilación para reducir el tiempo de arranque) y el uso de decodificación especulativa en modo draft (DSpark). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y código en inglés, con modo de razonamiento configurable mediante `reasoning_effort` (por ejemplo, `low`).
- Entrada de imágenes (capacidad multimodal texto-imagen).
- Soporte de tool calling / function calling, con turnos medidos a unos 200 tok/s.
- Razonamiento matemático: 390/400 en las primeras 400 preguntas de test de GSM8K a temperatura 0.
- Procesamiento de contexto largo: hasta 117.888 tokens por defecto y 235.776 tokens con KV en 8 bits.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), con nombre de modelo `inkling-2-mini`.
- Decodificación especulativa activada (draft mode DSpark) para acelerar la generación.
- Soporte de hasta 4 peticiones concurrentes.

## Casos de uso

- Asistente de programación local: el modelo genera código a unos 118 tok/s en prompts fijos de código a temperatura 0, con contexto de hasta 117K tokens, lo que permite cargar repositorios completos y mantener conversaciones largas sobre el código sin salir de la máquina.
- Análisis de documentos largos con contexto de 100K tokens: la lectura en frío de un prompt de 100K tarda unos 33 s y después genera a 88 tok/s en código y 59 tok/s en prosa, adecuado para resumir o consultar documentación extensa en local.
- Agentes con tool calling: los turnos de llamada a herramientas alcanzan unos 200 tok/s, lo que permite integrar el modelo en flujos de agentes que consultan APIs o ejecutan funciones de forma iterativa.
- Atención al cliente o chat multi-turno en inglés: el servidor OpenAI-compatible acepta hasta 4 peticiones simultáneas y la caché de prompt evita releer contextos repetidos, con arranque en menos de un segundo en peticiones de seguimiento.
- Procesamiento multimodal de imágenes: al aceptar entrada de texto e imagen, puede emplearse para tareas de descripción o extracción de información de imágenes en un entorno local sin enviar datos a la nube.
- Evaluación de razonamiento matemático y benchmarks: el rendimiento de 390/400 en GSM8K a temperatura 0 permite usarlo como banco de pruebas local para comparar configuraciones de decodificación especulativa o de KV cache.
- Despliegue en estación de trabajo con GPU AMD: al ejecutarse sobre una Radeon AI PRO R9700 con Docker y ROCm, encaja en entornos que no disponen de GPUs NVIDIA pero necesitan servir un MoE de 26B en local.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| GSM8K (primeras 400 preguntas de test, temperatura 0) | 390/400 (389/400 sin draft mode) |
| Escritura de código (4 prompts fijos, temperatura 0) | ~118 tok/s (104 en 0.1.1) |
| Escritura de prosa (2 prompts fijos, temperatura 0) | ~75 tok/s (64 en 0.1.1) |
| Turnos de tool calling | ~200 tok/s (medido en 0.1.0) |
| Promedio en 91 prompts mixtos (0.1.2) | 99 tok/s en código, 77 tok/s en prosa |
| Lectura de prompt de 29K tokens | 8 s (3.620 tok/s) |
| Contexto de 100K tokens | lectura en frío 33 s; 88 tok/s en código, 59 tok/s en prosa |
| VRAM pico | ~30,7 GB |
| Arranque | ~47 s (primer arranque tras compilar ~3 min) |

Rendimiento por longitud de contexto con caché por defecto (temperatura 0, 400 tokens generados):

| Contexto | Lectura en frío | Tarea de código | Tarea de prosa | Tiempo por pasada, código / prosa |
|---|---|---|---|---|
| 1K | 0,3 s | 89 tok/s | 70 tok/s | 29,6 / 27,0 ms |
| 9K | 2,4 s | 102 | 68 | 30,9 / 27,4 |
| 32K | 8,8 s | 115 | 67 | 34,2 / 29,5 |
| 64K | 19,5 s | 87 | 60 | 34,0 / 30,6 |
| 100K | 33,1 s | 88 | 59 | 37,1 / 33,6 |

Rendimiento con caché en 8 bits (`KV=fp8`, hasta 235K tokens):

| Contexto | Lectura en frío | Tarea de código | Tarea de prosa | Tiempo por pasada, código / prosa |
|---|---|---|---|---|
| 1K | 0,3 s | 88 tok/s | 66 tok/s | 30,6 / 27,5 ms |
| 36K | 11,3 s | 103 | 67 | 33,7 / 29,9 |
| 90K | 35,0 s | 107 | 58 | 37,4 / 32,6 |
| 133K | 59,8 s | 75 | 53 | 37,8 / 34,4 |
| 181K | 94,0 s | 69 | 52 | 40,5 / 37,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- GPU: AMD Radeon AI PRO R9700 (gfx1201); otras tarjetas no están probadas y varios parches solo se activan para `gfx120x`.
- VRAM: unos 30,7 GB de pico; la tarjeta no debe estar conectada a un monitor, o debe reducirse `--mem-fraction-static` en `run.sh` para evitar quedarse sin memoria de vídeo.
- Disco: unos 80 GB (imagen Docker de unos 60 GB y pesos de 19 GB).
- Sistema: Linux con driver `amdgpu` (probado en kernel 7.2) y Docker (funciona en modo rootless) con acceso a `/dev/kfd` y `/dev/dri`.
- No cabe en GPUs de consumo habituales de 24 GB o menos por el pico de VRAM; requiere una tarjeta de 32 GB o superior.
- Despliegue: SGLang dentro de Docker con el Dockerfile del repositorio; servidor compatible con OpenAI en `http://127.0.0.1:18991`.
- Concurrencia: 4 peticiones simultáneas.
- Latencia y throughput: ver tablas de benchmarks (arranque ~47 s, lectura en frío de 29K en 8 s, 88-118 tok/s en generación de código según contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini (Thinking Machines) | 26B MoE | 117.888 (235.776 con KV fp8) | Apache-2.0 | Pesos públicos en Hugging Face |
| Inkling 2 Mini R9700 SGLang (este repo) | 26B MoE (mismos pesos) | 117.888 (235.776 con KV fp8) | Apache-2.0 | Scripts y parches públicos; requiere R9700 |

No se dispone de datos de rendimiento de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado no oficial y experimental: probado en una sola máquina; no está afiliado a Thinking Machines, al proyecto SGLang ni a AMD.
- Solo soporta inglés (`language: en`).
- Únicamente probado en Radeon AI PRO R9700 (gfx1201); otras GPUs AMD o NVIDIA no están verificadas.
- El servidor ocupa unos 30,6 GB de VRAM, por lo que la tarjeta no puede usarse para mostrar el escritorio sin reducir el contexto.
- La caché de 8 bits (`KV=fp8`) es la única configuración con pérdida y está desactivada por defecto.
- En dos ejecuciones de prueba se volvió a leer un prompt de seguimiento completo en lugar de usar la caché (a 100K con caché por defecto y a 133K con caché de 8 bits).
- El rendimiento en tokens por segundo varía según cuántos tokens especulativos acepte cada respuesta y según el tipo de texto (código frente a prosa).
- Licencia Apache-2.0 del modelo base: permite uso comercial, pero el repositorio de scripts no ofrece garantías de soporte ni mantenimiento.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spizzerp/inkling-2-mini-r9700-sglang
- Código fuente e incidencias: https://github.com/Spizzerp/inkling-2-mini-r9700-sglang
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Resultados detallados: `docs/RESULTS.md` dentro del repositorio fuente
