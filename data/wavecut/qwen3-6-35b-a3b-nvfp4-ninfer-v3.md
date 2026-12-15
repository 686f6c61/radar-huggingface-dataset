# WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3

## Resumen

Qwen3.6-35B-A3B-NVFP4-NInfer-v3 es un artefacto cuantizado en formato `.ninfer` del modelo Qwen3.6-35B-A3B de Qwen, preparado por el usuario WaveCut para su fork NInfer-all. No es un modelo nuevo: es una conversión de precisión mixta que combina los pesos NVFP4 de RedHatAI para los expertos enrutados y compartidos, cuantizaciones Q8/Q6/BF16 para el resto de componentes y un drafter DFlash2 de incoai para decodificación especulativa. El resultado es un único fichero de 22.586.296.580 bytes (21,04 GiB), con unos 19,13 GiB de pesos de texto residentes sin visión ni drafters.

El modelo base es un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones activos por token, con 40 capas (10 de atención y 30 de GDN), 256 expertos enrutados por capa y una ventana de contexto de 262.144 tokens. La relevancia de este artefacto es que permite ejecutar el modelo completo, incluyendo visión y MTP, en GPUs Blackwell de consumo y profesional (RTX 50 series, RTX PRO 6000) aprovechando los tensor cores FP4 mediante prefill W4A4. Su principal restricción es que solo funciona con NInfer-all, el fork de iamwavecut, y requiere compilaciones `sm_120a`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 10 capas de atención y 30 capas GDN, con 256 expertos enrutados por capa y experto compartido |
| Parámetros totales | 35.000 millones (base Qwen3.6-35B-A3B) |
| Parámetros activos | 3.000 millones (MoE, A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4 (expertos), Q8/Q6/BF16 (resto de componentes), Q4/Q5 (torre de visión), Q4 (proposal head) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3), fichero único de 21,04 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura MoE con 40 capas: 10 capas de atención estándar y 30 capas GDN (gated delta network), una variante de atención lineal que reduce el coste de contexto largo. Cada capa contiene 256 expertos enrutados más un experto compartido, con 3.000 millones de parámetros activos por token sobre un total de 35.000 millones. El artefacto incluye además una torre de visión, una cabeza MTP (multi-token prediction) y un drafter DFlash2 de seis capas de ventana deslizante de 2.048 tokens que genera borradores a partir de los estados ocultos del modelo.

La conversión no reentrena el modelo: los expertos enrutados y compartidos se copian código a código desde el checkpoint NVFP4 de RedHatAI, con códigos FP4, una escala FP8 cada 16 pesos y un divisor FP32 por matriz apilada. Las proyecciones de atención y GDN se cuantizan a Q8 en grupos de 32 desde la base BF16; el router, la puntuación del experto compartido, los controles A/B de GDN, las normas y la convolución permanecen en BF16, con `A_log` y `dt_bias` en FP32. La tabla de tokens y la cabeza de salida usan Q8 (grupos de 32) y Q6 (grupos de 64). El proposal head reutiliza las filas de la cabeza de salida para los 131.072 tokens más frecuentes en Q4. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión incluida en el artefacto.
- Decodificación especulativa con el drafter DFlash2, que acelera la generación usando borradores de seis capas de ventana deslizante de 2.048 tokens.
- Predicción multi-token (MTP) para acelerar la inferencia.
- Capacidades de código, matemáticas y agentes heredadas del modelo base Qwen3.6-35B-A3B (no detalladas en la información disponible).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en RTX 5090 o RTX PRO 6000 Blackwell: el artefacto está diseñado para ejecutarse en GPUs `sm_120a` con el fork NInfer-all, permitiendo desplegar un MoE de 35B con contexto de 262.144 tokens en hardware de consumo o profesional de gama alta.
- Procesamiento de documentos largos con visión: la combinación de ventana de 262.144 tokens y torre de visión permite analizar documentos escaneados, informes extensos o capturas de pantalla junto con texto en una sola pasada.
- Aceleración de generación mediante decodificación especulativa: el drafter DFlash2 integrado reduce la latencia en tareas de generación larga, útil en asistentes interactivos donde el tiempo por token es crítico.
- Investigación sobre cuantización NVFP4 en MoE: el artefacto sirve como referencia reproducible para evaluar el rendimiento de expertos en FP4 con prefill W4A4 en tensor cores Blackwell.
- Despliegue en entornos con memoria limitada: los 19,13 GiB de pesos de texto residentes permiten ejecutar el modelo en GPUs de 24 GB o 32 GB, algo inviable con la versión BF16 del modelo base.
- Evaluación de pipelines de visión-lenguaje en local: la torre de visión cuantizada a Q4/Q5 permite probar tareas de image-text-to-text sin depender de APIs externas.
- Benchmarking de MTP y drafters especulativos: el artefacto incluye cabeza MTP y drafter DFlash2, lo que facilita medir ganancias de throughput en comparación con decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21,04 GiB para el fichero completo; 19,13 GiB de pesos de texto residentes sin visión ni drafters. Con visión y drafters cargados, el consumo se acerca al tamaño total del fichero.
- GPU recomendadas: RTX 50 series (RTX 5090) y RTX PRO 6000 Blackwell, por ser las únicas con soporte `sm_120a` para los tensor cores FP4.
- GPUs no soportadas: las compilaciones `sm_80`, `sm_86` y `sm_89` rechazan los bancos NVFP4; no es ejecutable en A100, RTX 30 series ni RTX 40 series con este artefacto.
- Cabe en consumer GPU: sí, en RTX 5090 (32 GB) y en RTX PRO 6000 Blackwell.
- Opciones de despliegue: exclusivamente NInfer-all, el fork de iamwavecut, desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Se requiere una compilación `120a` de la rama `master` a partir del commit `a00d1636` (commits anteriores solo ejecutan los bancos con `-DNINFER_SM120_NATIVE=ON`). El NInfer upstream no soporta este artefacto.
- Requisitos de entorno: driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3 | 35B totales / 3B activos | 262.144 | NVFP4 + Q8/Q6/BF16 | Apache 2.0 | Solo NInfer-all, GPU `sm_120a` |
| RedHatAI/Qwen3.6-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Checkpoint NVFP4 estándar, compatible con vLLM y otros runners |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 | BF16 | Apache 2.0 | Formato estándar, amplio soporte de frameworks |
| incoai/Qwen3.6-35B-A3B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Drafter especulativo para el modelo base |

El artefacto de WaveCut se diferencia de los demás por empaquetar en un único fichero `.ninfer` los pesos NVFP4, la torre de visión, la cabeza MTP y el drafter DFlash2, a cambio de atarse a NInfer-all y a GPUs Blackwell. El checkpoint de RedHatAI ofrece los mismos pesos NVFP4 pero sin el empaquetado ni los componentes adicionales, y con mayor compatibilidad de runners. La versión base BF16 es la más portable pero requiere mucha más memoria.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona con NInfer-all (fork de iamwavecut); el NInfer upstream no lo soporta.
- Hardware restringido: requiere GPU `sm_120a` (RTX 50 series o RTX PRO 6000 Blackwell) y una compilación `120a` de la rama `master` desde el commit `a00d1636` o posterior.
- Entorno: necesita driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para la imagen Docker.
- Idiomas soportados no documentados en la información disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modelo base Qwen3.6-35B-A3B no incluye documentación al respecto en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del drafter DFlash2 de incoai y de los pesos NVFP4 de RedHatAI debe verificarse por separado.
- El autor solicita patrocinio para costear el alquiler de GPUs de NInfer-all; no es una garantía de soporte a largo plazo.
- La cuantización NVFP4 de los expertos puede degradar la precisión respecto al modelo base BF16; no se han publicado benchmarks que cuantifiquen la pérdida.
- El proposal head Q4 cubre solo los 131.072 tokens más frecuentes de la tabla de NInfer, lo que puede afectar a tokens poco frecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint NVFP4 de RedHatAI: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/a00d1636
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
