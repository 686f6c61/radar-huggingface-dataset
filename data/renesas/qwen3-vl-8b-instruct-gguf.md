# Renesas/Qwen3-VL-8B-Instruct-GGUF

## Resumen
Repositorio de referencia publicado por Renesas que documenta la ejecución de Qwen3-VL-8B-Instruct, un modelo de vision-language (image-text-to-text) de 8.000 millones de parámetros de Qwen, sobre la NPU NPX6 (12 núcleos a 1066 MHz) del SoC Renesas R-Car X5H. El repositorio no contiene pesos propios: enlaza el GGUF FP16 oficial de Qwen y el proyector multimodal mmproj en una revisión concreta del repositorio upstream, con sus SHA-256, y aporta los procedimientos de cuantización W8A8 (Q8_0 con escalado por filas) y los comandos de ejecución, por ejemplo `llama-cli`, `llama-server` con API compatible con OpenAI y `llama-bench` del SDK NPX_Toolkit.

El interés actual es práctico: ofrece cifras reproducibles de rendimiento en hardware embebido automotriz (4,22 tok/s de decodificación en FP16 y 6,13 tok/s en W8A8 con batch 1; 250 y 269 tok/s de prefill para prompt de 512 tokens) y una métrica de fidelidad numérica frente a CPU en F32 (divergencia KL de 6,5e-05 en FP16 y 0,031 en W8A8). También publica el SHA-256 del SDK `npx-llm-b001-1.0-rc5.tgz`, distribuido mediante el portal seguro de Renesas con login de myRenesas, no mediante Hugging Face.

La licencia del modelo base es Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las habituales. El repositorio no especifica idiomas, longitud de contexto oficial, arquitectura ni datos de entrenamiento del modelo upstream.

## Especificaciones tecnicas

| Parametros | |
|---|---|
| Arquitectura | no disponible en la tarjeta (modelo multimodal de tipo vision-language del upstream Qwen3-VL) |
| Parametros totales | 8B (según el nombre del modelo base; no se detalla en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la tarjeta; los ejemplos de ejecución usan `-c 4096` y se miden pruebas con 2048 tokens en caché |
| Tipos de cuantizacion | FP16 (GGUF F16), W8A8 con Q8_0 y escalado por filas (`--q8-0-row-scale`), mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la del modelo upstream Qwen/Qwen3-VL-8B-Instruct) |
| Formato de pesos | GGUF (F16 y Q8_0 row-scale generado localmente); proyector multimodal mmproj GGUF F16 |

## Arquitectura y entrenamiento
El modelo evaluado es Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal de texto e imagen de Qwen. La tarjeta de Renesas no describe la arquitectura del transformer, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; todo ello se remite al repositorio upstream. La parte multimodal se distribuye como un proyector mmproj separado (`mmproj-Qwen3VL-8B-Instruct-F16.gguf`) que se carga junto con el GGUF de texto mediante `llama-mtmd-cli.sh` o el servidor.

La aportación técnica del repositorio no es el entrenamiento, sino la ruta de despliegue en NPU: NPX_Toolkit es una variante de llama.cpp con backend NPU para NPX6. Se documenta una cuantización W8A8 específica (Q8_0 con escalado por filas) construida a partir del FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, con SHA-256 verificable (`ae29b873…`). El script de arranque exige `NPX_MEMORY_MB=18432`, aplica `-at f16 -fa on -t 4` y, en W8A8, la variable `NPX_W8A8=1`. El FP16 usado tiene SHA-256 `2715c1a0…` y el mmproj `ca524100…`, ambos en la revisión `f982a07` del repo de Qwen.

## Capacidades
- Generación de texto e imagen: pipeline `image-text-to-text`; permite describir imágenes con `llama-mtmd-cli.sh` o el servidor compatible con OpenAI.
- Comprensión visual básica: la tarjeta demuestra la petición "Describe the image in one sentence" sobre una imagen JPEG.
- Decodificación de texto autoregresiva con soporte de longitud de contexto configurable mediante `-c` (4096 en los ejemplos).
- Exposición de API compatible con OpenAI mediante `llama-server` del SDK, lo que facilita integración con clientes existentes.
- Ejecución en hardware embebido con NPU (unidad NPX6 de 12 núcleos a 1066 MHz).
- Búsqueda de contexto mediante KV cache gestionada por llama.cpp (prefill y decode medidos con y sin 2048 tokens ya en caché).
- No se documentan en la tarjeta tool calling, agentes, modo thinking, audio, matemáticas ni capacidades multilingües.

## Casos de uso
- Inspección visual en vehículo: ejecutar el modelo en el R-Car X5H para describir imágenes de cámaras de entorno o cabina, con una ventana de 4K tokens y un prefill de 250-269 tok/s adecuado para prompts con imagen.
- Asistente de cabina con API OpenAI: desplegar `llama-server` en la NPU y consumir la API desde un cliente de la unidad de infoentretenimiento, aprovechando la compatibilidad para reutilizar código existente.
- Validación de cuantización en producción: comprobar con `llama-perplexity --kl-divergence` que la variante W8A8 frente a CPU F32 mantiene una divergencia KL de 0,031 y un 94,9 % de coincidencia del token top antes de adoptarla.
- Integración de visión en sistemas embebidos con licencia permisiva: el modelo base Apache 2.0 permite uso comercial en firmware y servicios sin obligaciones de copyleft.
- Evaluación comparativa de precisión y rendimiento: ejecutar `llama-bench` con `-p 512 -n 64` y `-d 2048` para medir impacto de la caché KV y comparar configuraciones FP16 frente a W8A8 en la plataforma.
- Pipeline de revisión de documentos escaneados: usar el mmproj con `llama-mtmd-cli.sh` para procesar lotes de imágenes JPEG en local, sin conexión a la nube, aunque con la limitación de 4-6 tok/s de decodificación.
- Pruebas de regresión de cuantización: automatizar la verificación de SHA-256 de los GGUF y del SDK para garantizar reproducibilidad de las mediciones descritas.

## Benchmarks y rendimiento
Rendimiento en R-Car X5H, una instancia NPX6 (12 núcleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill, prompt 512 (tok/s) | KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,22 | 250 | 6,5e-05 | 99,6 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,13 | 269 | 0,031 | 94,9 % |

Con 2048 tokens ya en caché:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 3,24 | 188 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 4,29 | 204 |

Metodología: `llama-bench` pp512 y tg64; la fidelidad se midió con `llama-perplexity --kl-divergence` frente a CPU en F32 con 6 × 256 tokens. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM/RAM NPU: los scripts de la tarjeta usan `NPX_MEMORY_MB=18432` (18 GB) tanto en FP16 como en W8A8, con `--no-mmap`; no se detalla la memoria real ocupada en cada precisión.
- GPU recomendadas: no disponibles en la tarjeta; el objetivo exclusivo es la NPU NPX6 del R-Car X5H (12 núcleos, 1066 MHz).
- Consumer GPU: no se documenta; el SDK distribuido por Renesas está compilado y probado para el R-Car X5H con xOS v4.32.
- Opciones de despliegue: NPX_Toolkit (llama.cpp con backend NPU): `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench`, `llama-quantize` y `llama-mtmd-cli` para multimodal. Requiere el SDK `npx-llm-b001-1.0-rc5.tgz` descargado del portal seguro de Renesas, con controlador NPU cargado.
- Latencia y throughput: 4,22 tok/s FP16 y 6,13 tok/s W8A8 en decodificación (batch 1); 250/269 tok/s de prefill a 512 tokens; con 2048 tokens en caché, 188/204 tok/s de prefill y 3,24/4,29 tok/s de decode.

## Comparativa con modelos similares
No se dispone de datos de otros modelos VLM en hardware comparable en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Renesas/Qwen3-VL-8B-Instruct-GGUF | 8B (el mismo) | no disponible | 4,22-6,13 tok/s decode en NPX6 | Apache 2.0 | Estado del arte: repositorio de documentación |
| Alternativas de 8B VLM cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La decodificación a 4-6 tok/s limita aplicaciones interactivas; el prefill es 40-60 veces más rápido que el decode, por lo que la latencia dominante está en la generación.
- W8A8 degrada la coincidencia del token top de 99,6 % a 94,9 % y aumenta la divergencia KL de 6,5e-05 a 0,031; no es una ruta equivalente sin verificación previa.
- El SDK no está en Hugging Face: se descarga del portal seguro de Renesas con login myRenesas, lo que añade una dependencia de acceso para reproducir las mediciones.
- La tarjeta no documenta idiomas, sesgos, riesgos de alucinación ni límites de contexto; estas cuestiones deben consultarse en la tarjeta del modelo upstream.
- El repositorio no contiene pesos: no funciona como artefacto desplegable por sí solo y depende de un archivo externo fijado a una revisión concreta (`f982a07`); cualquier cambio de upstream invalidaría las vías de descarga indicadas.
- La cuantización W8A8 exige construir localmente el archivo Q8_0 con `llama-quantize` del SDK y verificar su SHA-256.
- Licencia Apache 2.0: uso comercial permitido, pero las condiciones del SDK de Renesas y del firmware xOS v4.32 no están cubiertas por esa licencia y no se detallan en la tarjeta.

## Enlaces
- Repositorio: https://huggingface.co/Renesas/Qwen3-VL-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Archivo FP16 GGUF (revisión `f982a07`): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF/blob/f982a07559d4a2f6c8744d840bf6fccab30eea96/Qwen3VL-8B-Instruct-F16.gguf
- Proyector mmproj F16 (revisión `f982a07`): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF/blob/f982a07559d4a2f6c8744d840bf6fccab30eea96/mmproj-Qwen3VL-8B-Instruct-F16.gguf
- SDK NPX_Toolkit (portal seguro, requiere login): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Panel comparativo de Renesas: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio upstream GGUF: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
