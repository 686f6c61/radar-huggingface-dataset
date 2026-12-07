# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3

## Resumen

Ternary Bonsai 2.5 27B PTQ1_0 NInfer v3 es un artefacto de inferencia empaquetado por WaveCut para el motor NInfer, derivado del modelo Ternary Bonsai 2.5 27B de PrismML en su forma PTQ1_0 (1,75 bits por peso). No es un modelo nuevo: es una conversión al formato propietario `.ninfer` que permite ejecutar los pesos ternarios del modelo base con un motor específico, NInfer-all, la rama `master` del repositorio iamwavecut/ninfer-all. Las compilaciones estándar de NInfer rechazan este fichero porque el formato `gguf_ptq1_0` y el auxiliar `hadamard_signs` solo existen en esa línea de desarrollo.

El modelo subyacente es un transformer de 27B parámetros con 64 capas, basado en la arquitectura Qwen3.8-27B (según los tags y la torre de visión incluida), que incorpora un cabezal MTP (multi-token prediction) para decodificación especulativa y una torre de visión heredada de Qwen3.8-27B. La ventana de contexto declarada es de 262.144 tokens. La cuantización ternaria extrema (1,75 bits por peso) reduce el fichero completo a 6,17 GiB, lo que permite desplegarlo en GPUs de consumo como RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000.

La relevancia de este artefacto es práctica: demuestra que un modelo de 27B puede servirse en hardware de gama alta de consumo con contexto muy largo, a costa de usar un motor no estándar y un formato de pesos cerrado. Está pensado para desarrolladores que ya trabajan con NInfer y quieren exprimir el modelo ternario con MTP y visión, no para usuarios que busquen un checkpoint portable en safetensors o GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas, basado en Qwen3.8-27B, con cabezal MTP y torre de vision |
| Parametros totales | 27B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos ternarios PTQ1_0 (1,75 bits por peso); controles GDN en BF16/FP32; cabezal MTP en Q4_0; torre de vision en Q4/Q5/Q6/Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); el base está en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas con proyecciones de texto cuantizadas en bloques ternarios PTQ1_0: cada bloque almacena 128 valores ternarios en 28 bytes, con cinco dígitos en base 3 por byte y una escala binary16. Las proyecciones están rotadas con Hadamard tal como las almacena PrismML, y el motor restaura cada fila de token con los signos del ancho oculto. Los controles GDN (A/B, normas, convolución, `A_log`, `dt_bias`) se guardan en BF16 y FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` a partir de `-exp(A_log)`).

El cabezal MTP proviene del bloque 64 del GGUF `-mtp` de PrismML, con matrices en bloques Q4_0 copiadas byte a byte; PrismML lo ajustó a partir del cabezal de Bonsai 2. El cabezal de propuesta usa las filas del cabezal de salida para los 131.072 tokens más frecuentes del ranking de NInfer, copiadas con la rotación del cabezal. La torre de visión es el `mmproj` de Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. La plantilla de chat es la `qwen3_8.jinja` fijada por NInfer (el release original trae la de Qwen3.8-27B). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento sobre una ventana de hasta 262.144 tokens.
- Procesamiento de imagen y vídeo mediante la torre de visión (requiere el flag `--vision`).
- Decodificación especulativa con cabezal MTP (`--spec mtp --draft-tokens 3`), que acelera la generación sin un modelo borrador externo.
- Servidor compatible con las APIs de OpenAI y Anthropic en `http://localhost:8080/v1`.
- Soporte de adaptadores de bucle (`--loop-adapter`) que ejecutan las capas 24-39 tres veces por token, según el adaptador de Jason Titus.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat con contexto muy largo en hardware de consumo: con 262.144 tokens de ventana y 6,17 GiB de pesos, un único RTX 4090 o RTX 5090 puede mantener conversaciones multi-turno con documentos extensos sin offloading.
- Procesamiento de documentos con imágenes: la torre de visión permite pasar capturas, escaneos o fotogramas de vídeo junto con texto para extracción de información o resumen, activando `--vision`.
- Despliegue en entornos con API compatible OpenAI: el servidor de NInfer responde a peticiones OpenAI y Anthropic, lo que permite sustituir un endpoint en aplicaciones existentes sin cambiar el cliente.
- Inferencia de baja latencia con decodificación especulativa: el cabezal MTP con 3 tokens de borrador acelera la generación en tarjetas medidas (RTX 3090, 4090, 5090, Pro 6000) según el autor.
- Experimentación con cuantización ternaria: investigadores que quieran evaluar el impacto de 1,75 bits por peso en tareas de razonamiento o visión pueden usar este artefacto como referencia reproducible.
- Ajuste fino ligero mediante adaptadores de bucle: el adaptador Looped-Qwen3.8-27B permite reutilizar las capas 24-39 tres veces por token, útil para experimentos de profundidad efectiva sin reentrenar.
- Prototipado de agentes con ventanas largas: la combinación de contexto de 262k y API compatible con OpenAI facilita construir pipelines de agentes que mantienen historial extenso en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comparaciones cualitativas entre las variantes PTQ1_0 y PQ2_0: PTQ1_0 decodifica una petición más rápido sin borrador en todas las tarjetas medidas y deja espacio para ventanas más largas, mientras que PQ2_0 es más rápido con MTP, con varias peticiones simultáneas y en prompts. No se incluyen cifras de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 6,17 GiB; con KV cache en `rk8v4`, estado GDN en FP16 y contexto de 262.144 tokens, el consumo total depende del `--kv-capacity` configurado y puede superar ampliamente el tamaño de los pesos.
- GPUs objetivo declaradas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Cabe en GPU de consumo: sí, según los tags del autor, en las tarjetas anteriores.
- Controlador NVIDIA: rama CUDA 13, versión 580 o superior, más NVIDIA Container Toolkit para la imagen Docker.
- Despliegue: imagen Docker `ghcr.io/iamwavecut/ninfer-all` o compilación de `master` con `ninfer-serve`; requiere `--ulimit memlock=-1` en Docker.
- Latencia y throughput: no disponibles en cifras; el autor indica que PTQ1_0 es más rápido que PQ2_0 en decodificación de una petición sin borrador, y que MTP acelera con `--draft-tokens 3`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0 (este) | 27B | 262.144 | Ternaria 1,75 bits | Apache 2.0 | `.ninfer` (NInfer v3) |
| Ternary Bonsai 2.5 27B PQ2_0 | 27B | 262.144 | Ternaria PQ2_0 | Apache 2.0 | `.ninfer` (NInfer v3) |
| Ternary Bonsai 2.5 27B GGUF (base) | 27B | no disponible | Ternaria PTQ1_0 en GGUF | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las notas cualitativas del autor. No se han identificado en la información proporcionada otros modelos ternarios de 27B con contexto de 262k para comparar.

## Limitaciones y advertencias

- Formato propietario: el fichero `.ninfer` solo lo carga NInfer-all (`master`); las compilaciones estándar de NInfer lo rechazan por el formato `gguf_ptq1_0` y el auxiliar `hadamard_signs`.
- Dependencia de una rama no estable: el artefacto se generó desde el commit `312a964da6` de noviembre de 2026; cambios posteriores en `master` pueden alterar el comportamiento o la compatibilidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el motor tienen sus propias condiciones que conviene revisar antes de producción.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe, lo que supone un riesgo para aplicaciones en castellano u otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; la cuantización ternaria extrema puede degradar tareas de razonamiento fino respecto al modelo en precisión completa.
- Sin benchmarks publicados: no hay métricas objetivas que permitan estimar la pérdida de calidad frente al modelo base en BF16.
- La torre de visión y el cabezal MTP son componentes copiados de otros artefactos (Qwen3.8-27B y Bonsai 2), por lo que su comportamiento depende de la fidelidad de esa conversión.
- El autor solicita patrocinio para costear las GPUs de desarrollo; el mantenimiento del motor no está garantizado a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-v3
- Motor NInfer (original): https://github.com/Neroued/ninfer
- NInfer-all (rama usada): https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- Documentación del adaptador de bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Adaptador de bucle: https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
