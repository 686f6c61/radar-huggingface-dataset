# Renesas/MiniCPM-V-2.6-GGUF

## Resumen

Repositorio de artefactos GGUF de MiniCPM-V-2.6 preparados por Renesas para ejecutar el modelo de visión-lenguaje (VLM) en el NPU NPX6 del sistema en chip R-Car X5H. El modelo base, openbmb/MiniCPM-V-2_6, procede de OpenBMB, que es el desarrollador original. Renesas actúa aquí como adaptador: ha validado pesos y definido el procedimiento de cuantización para el backend NPU de su SDK NPX_Toolkit (llama.cpp con soporte NPU) e incluye casi toda la funcionalidad (llama-cli, llama-server con API compatible con OpenAI, llama-bench).

Este repositorio no almacena pesos: enlaza el GGUF FP16 y el codificador visual (mmproj) publicados en openbmb/MiniCPM-V-2_6-gguf, fijados al commit 48fe643, y documenta cómo construir un archivo W8A8 (Q8_0 con escala por fila) mediante llama-quantize. Es relevante para quien despliegue modelos de imagen-texto en hardware automotriz o embebido de Renesas, porque ofrece números medidos de latencia y precisión en un NPU real y verificación SHA-256, no porque aporte nuevas capacidades al modelo.

Los datos de arquitectura, tamaño y longitud de contexto del upstream no aparecen en la información disponible; abajo se marcan como "no disponible" cuando no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (modelo base: openbmb/MiniCPM-V-2_6, pipeline image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en los ejemplos de ejecución se usa `-c 4096`; hay una prueba con 2048 tokens en caché) |
| Tipos de cuantizacion | FP16 GGUF y W8A8 (archivo Q8_0 con escala por fila, construido con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`) |
| Idiomas soportados | no disponible |
| Licencia | MiniCPM Model License (`license: other`, `license_name: minicpm-model-license`) |
| Formato de pesos | GGUF (`ggml-model-f16.gguf` y `mmproj-model-f16.gguf` F16; W8A8 GGUF) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna ni los datos de entrenamiento del modelo base MiniCPM-V-2.6; solo consta que es un modelo de imagen-texto (VLM) con un codificador visual separado, distribuido como `mmproj-model-f16.gguf`, y un modelo de lenguaje en `ggml-model-f16.gguf`. El repositorio de Renesas no modifica los pesos: reutiliza exactamente el GGUF FP16 de OpenBMB y su codificador visual, ambos publicados en openbmb/MiniCPM-V-2_6-gguf en el commit 48fe643.

Como innovación técnica destacable de este repositorio, está la integración con el backend NPU del SDK NPX_Toolkit 1.0-rc5 (probado en R-Car X5H con xOS v4.32) y una variante W8A8 que usa escala por fila en Q8_0 manteniendo `ffn_down` en F16. Esta variante mejora la decodificación de 4,70 a 7,00 tok/s en una instancia NPX6 (12 núcleos, 1066 MHz, batch 1), con una divergencia KL frente a CPU F32 de 0,01 y un 95,3% de coincidencia en el top-1 (frente a 4,7e-05 y 99,6% en FP16).

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline image-text-to-text): descripción de imágenes mediante `llama-mtmd-cli` con `--image`.
- Diálogo multimodal: preguntas sobre una imagen con respuesta en texto, mediante el SDK y la API compatible con OpenAI (`llama-server`).
- Procesamiento en NPU: toda la inferencia del modelo y del codificador visual se ejecuta en una instancia NPX6.
- Soporte de cuantización selectiva: construcción de un archivo W8A8 a partir del FP16 sin reentrenamiento.
- Medición reproducible de rendimiento y divergencia (`llama-bench` y `llama-perplexity --kl-divergence`).
- No se documentan en la información disponible: tool calling, capacidades de agente, soporte multilingüe, razonamiento extendido ("thinking mode"), audio u otras modalidades.

## Casos de uso

- Descripción automática de escenas en embarcados: captura de una imagen y llamada a `llama-mtmd-cli` con el mmproj en el NPU para obtener una descripción en texto; encaja en equipos con presupuesto térmico y de cómputo limitado, como un R-Car X5H, donde un modelo FP16 se decodifica a 4,70 tok/s.
- Asistencia visual en consola de vehículo o panel industrial: el modelo procesa fotografías de la cabina o del entorno y genera informes breves en local, sin depender de la nube, con la API compatible con OpenAI de `llama-server`.
- Validación de hardware y planificación de capacidad: medir con `llama-bench` (pp512, tg64, prefill con 2048 tokens en caché) el throughput real antes de comprometer un producto.
- Cuantización reproducible de modelos VLM: construir el archivo W8A8 con `llama-quantize` y comprobar su SHA-256 (2e40d5b0…) para desplegar la variante más rápida (7,00 tok/s) con una pérdida de divergencia KL de 0,01.
- Punto de partida para desarrolladores de Renesas: el SDK, los comandos y los hashes de verificación sirven como plantilla de integración para cualquier modelo soportado por NPX_Toolkit.
- Control de calidad de modelos embebidos: usar `llama-perplexity --kl-divergence` frente a CPU F32 (6 × 256 tokens) para cuantificar el impacto de la cuantización antes de aceptar una build.
- Prototipado de aplicaciones de imagen-texto en hardware R-Car: la API OpenAI permite enchufar el modelo a un cliente existente sustituyendo la URL base, con la ventaja de ejecución completamente local en el NPU.

## Benchmarks y rendimiento

Rendimiento medido en R-Car X5H, una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con `llama-bench` pp512 y tg64:

| SDK | Precision | Decode (tok/s) | Prefill 512 (tok/s) | KL vs CPU F32 | Same top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,70 | 266 | 4,7e-05 | 99,6% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7,00 | 277 | 0,01 | 95,3% |

Con 2048 tokens ya en la caché:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,16 | 220 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,85 | 232 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU NPX6 del Renesas R-Car X5H; el SDK se probó en esa placa con xOS v4.32 y el driver del NPU cargado.
- VRAM/ memoria del NPU: los ejemplos reservan `NPX_MEMORY_MB=18432` (18 GiB) con `-c 4096` para FP16 y W8A8; no se detalla el mínimo exacto.
- Backend: NPX_Toolkit 1.0-rc5 (llama.cpp con backend NPU). Otros backends (vLLM, TGI, llama.cpp de escritorio) no están cubiertos por la documentación disponible.
- GPU de escritorio (A100, H100, RTX 4090, etc.): no disponible; no se dan requisitos de GPU en la información proporcionada.
- Latencia y throughput: 4,70 tok/s en decodificación FP16 y 7,00 tok/s en W8A8 con prompt corto; 4,16 y 5,85 tok/s respectivamente con 2048 tokens en caché.
- Directorio de trabajo: el SDK, `ggml-model-f16.gguf` y `mmproj-model-f16.gguf` deben copiarse al mismo directorio en la placa y ejecutarse como root (`./start-llama-cli.sh --list-devices` debe listar NPX).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/MiniCPM-V-2.6-GGUF | no disponible | no disponible | 4,70–7,00 tok/s en NPX6 (R-Car X5H) | MiniCPM Model License | HF, sin pesos propios; enlace a openbmb |
| openbmb/MiniCPM-V-2_6 (upstream) | no disponible | no disponible | no disponible | MiniCPM Model License | HF, gated; requiere aceptar términos |
| openbmb/MiniCPM-V-2_6-gguf | no disponible | no disponible | no disponible | MiniCPM Model License | HF, pesos FP16 y mmproj en commit 48fe643 |

No hay datos en la información disponible sobre otros modelos comparables de la misma categoría; esta comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es autosuficiente si no se descargan los archivos desde openbmb/MiniCPM-V-2_6-gguf en el commit 48fe643; usar otra revisión cambia los pesos y el SHA-256 fallará.
- El modelo upstream está gated: es obligatorio aceptar los términos en la página de openbmb/MiniCPM-V-2_6 antes de usarlo, y esos términos se aplican también al archivo enlazado.
- Licencia: MiniCPM Model License, no una licencia abierta tipo Apache o MIT; deben revisarse las condiciones de uso comercial en la página upstream.
- El SDK NPX_Toolkit se obtiene a través del portal seguro de Renesas (myRenesas login), por lo que el acceso está restringido a clientes registrados.
- El rendimiento es muy bajo en términos absolutos (7,00 tok/s máximo en NPX6 con batch 1), lo que limita su uso a respuestas cortas o generación asíncrona.
- La cuantización W8A8 reduce el acuerdo top-1 al 95,3% y multiplica la KL por más de 200 frente al FP16; conviene validar la calidad en cada caso de uso.
- Riesgo de alucinación, sesgos, cobertura de idiomas y calidad del contexto largo del modelo base no están documentados en la información disponible; deben contrastarse con la model card de OpenBMB.
- Los datos de 2026 corresponden a la fecha de publicación del repositorio; no constan actualizaciones posteriores ni soporte de versiones más nuevas del SDK.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Renesas/MiniCPM-V-2.6-GGUF
- Modelo upstream: https://huggingface.co/openbmb/MiniCPM-V-2_6
- Archivos GGUF FP16 y mmproj (commit 48fe643): https://huggingface.co/openbmb/MiniCPM-V-2_6-gguf/blob/48fe6436abf57b3df6ec34f73cdc1fb4b740acb0/ggml-model-f16.gguf y https://huggingface.co/openbmb/MiniCPM-V-2_6-gguf/blob/48fe6436abf57b3df6ec34f73cdc1fb4b740acb0/mmproj-model-f16.gguf
- Portal de descarga del SDK (myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard (comparativa de modelos): https://huggingface.co/spaces/Renesas/AI-Dashboard
- Web de Renesas: https://www.renesas.com/en
- Wikipedia (Renesas Electronics): https://en.wikipedia.org/wiki/Renesas_Electronics
