# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all

## Resumen

DeepSeek-V4.1-Flash-1214 es la actualización del 14 de diciembre de 2026 del modelo DeepSeek-V4.1-Flash de DeepSeek, un modelo de mezcla de expertos (MoE) multimodal de tipo imagen-texto a texto. Esta ficha documenta el artefacto cuantizado publicado por WaveCut, un GGUF de precisión mixta (IQ2_XXS, IQ1_M, IQ2_XS) preparado específicamente para NInfer-all, el fork de NInfer mantenido por iamwavecut, orientado a ejecutar el modelo en GPUs de consumo como RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.

El artefacto pesa 137,34 GiB (147,5 GB de repositorio) e incluye el modelo de texto cuantizado, el drafter DSpark para decodificación especulativa en Q8_0 con expertos enrutados MXFP4, la torre de visión y una tabla Engram propia de la release 1214. No es un modelo autónomo: depende del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y solo funciona con builds concretos de NInfer-all (commit `8b736a7a8` en adelante), ya que el NInfer estándar rechaza el archivo.

Su relevancia radica en que permite ejecutar un MoE multimodal de gran tamaño en hardware de consumo mediante cuantización agresiva de los expertos enrutados, con métricas publicadas por Atomic Chat (perplejidad 2,854 frente a 2,515 del release en texto neutro; 85,2 % de acuerdo top-1).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con torre de visión, drafter DSpark para decodificación especulativa y tabla Engram |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS, IQ1_M, IQ2_XS en expertos enrutados; Q8_0 con expertos MXFP4 en el drafter DSpark; tabla Engram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (artefacto NInfer v3; seis shards de texto) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades de visión (pipeline `image-text-to-text`). Según la model card del artefacto, los expertos enrutados se organizan en 40 bloques de 384 expertos cada uno, con 120 bancos repartidos en tres precisiones: 60 bancos en IQ1_M, 42 en IQ2_XXS y 18 en IQ2_XS, sumando 123,0 GiB. Cada experto almacena sus filas de gate seguidas de sus filas de up, de modo que un experto ocupa un rango contiguo de bytes. La cuantización de Atomic Chat adapta las asignaciones RCO de ISTA-DASLab de la release 1017 a la 1214, con una matriz de importancia medida sobre 1214 y una cabeza de salida seleccionada por GSQ.

El artefacto incorpora además el drafter DSpark de la release (Q8_0 con expertos enrutados MXFP4) para decodificación especulativa, la torre de visión y la tabla Engram específica de 1214 (con sus propias filas y digest). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Como innovación destacable, la release 1214 cambió el encoder para conservar tokens de control solo donde la plantilla los escribe; el frontend DeepSeek de NInfer todavía renderiza los prompts del encoder 1017 y no aplica esa distinción.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala.
- Capacidades multimodales de imagen a texto mediante la torre de visión incluida.
- Decodificación especulativa con el drafter DSpark, orientada a acelerar la inferencia.
- Tabla Engram para recuperación de conocimiento memorizado asociada a la release 1214.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con una RTX 5090 o RTX Pro 6000 y NInfer-all, el modelo puede procesar imágenes y texto en un flujo de trabajo de escritorio sin depender de la nube, gracias a la torre de visión y a la cuantización IQ2_XXS de los expertos.
- Análisis de documentos con imágenes: descripción de capturas, diagramas o documentos escaneados combinada con generación de texto, usando el pipeline `image-text-to-text` del artefacto.
- Inferencia acelerada con decodificación especulativa: el drafter DSpark en Q8_0 permite reducir la latencia en generación autoregresiva, adecuado para aplicaciones interactivas donde la latencia percibida importa.
- Evaluación de cuantizaciones en investigación: el artefacto sirve para comparar el impacto de IQ1_M/IQ2_XXS/IQ2_XS frente al release en BF16/MXFP4, con métricas de perplejidad y acuerdo top-1 ya publicadas (2,854 frente a 2,515 en texto neutro; 85,2 % de acuerdo).
- Experimentación con arquitecturas MoE y tablas Engram: útil para investigadores que estudian el comportamiento de expertos enrutados a baja precisión y la recuperación mediante Engram en un modelo de DeepSeek.
- Despliegue en entornos con VRAM limitada: el tamaño de 137,34 GiB permite ejecutar el modelo en configuraciones de una o varias GPUs de consumo (RTX 3090/4090/5090) con NInfer-all, algo inviable con los pesos originales.
- Integración en pipelines de chat multimodal: el frontend DeepSeek de NInfer renderiza los prompts del encoder 1017, por lo que es adecuado para mensajes ordinarios en una interfaz de chat, con la caveat de los tokens de control descrita en limitaciones.

## Benchmarks y rendimiento

Atomic Chat midió el GGUF con llama.cpp frente al release (expertos MXFP4 nativos, pesos densos BF16), con 12 ventanas de 4.096 tokens cada una:

| Métrica | GGUF cuantizado | Release (MXFP4/BF16) |
|---|---|---|
| Perplejidad en texto neutro | 2,854 | 2,515 |
| Acuerdo top-1 en texto neutro | 85,2 % | referencia |
| Perplejidad en código | 2,093 | 1,896 |
| Acuerdo top-1 en código | 90,3 % | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 137,34 GiB en disco; la inferencia requiere cargar los seis shards de texto, el drafter DSpark, la torre de visión y la tabla Engram, por lo que se necesita un total de VRAM del orden de 140 GiB o más, o descarga parcial con offloading.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, según las etiquetas del autor; para el conjunto completo se requiere una configuración multi-GPU o una GPU profesional de gran memoria.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU de consumo (varias RTX 3090/4090/5090) o en una RTX Pro 6000; no cabe en una única GPU de consumo de 24 GB.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), build `master` desde el commit `8b736a7a8` o release nativa posterior; también la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer estándar rechaza el archivo y llama.cpp no es compatible con este artefacto NInfer v3.
- Latencia y throughput: no disponibles; el drafter DSpark está pensado para decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Pesos | Cuantización | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (1214 GSQ-RCO IQ2_XXS) | DeepSeek-V4.1-Flash-1214 | IQ1_M/IQ2_XXS/IQ2_XS + DSpark Q8_0 | 137,34 GiB | MIT | NInfer-all únicamente |
| WaveCut 1017 GSQ-RCO IQ1_M | DeepSeek-V4.1-Flash-1017 | IQ1_S a IQ2_S + STQ drafter | 117,18 GiB | MIT | NInfer-all |
| Atomic Chat GSQ-RCO GGUF | DeepSeek-V4.1-Flash-1214 | GSQ-RCO IQ2_XXS | no disponible | MIT (según base) | llama.cpp y otros |
| Release original DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1214 | MXFP4 expertos, BF16 densos | no disponible | MIT | ecosistema estándar |

El artefacto de 1214 es el único de esa release en el catálogo de WaveCut; el más cercano es el de 1017 en IQ1_M, con menor tamaño (117,18 GiB) pero pesos de una release anterior y drafter STQ en lugar de DSpark.

## Limitaciones y advertencias

- Dependencia de un fork: solo funciona con NInfer-all; el NInfer upstream no lo soporta y los builds estándar rechazan el archivo.
- Degradación por cuantización: la perplejidad sube de 2,515 a 2,854 en texto neutro y de 1,896 a 2,093 en código, con acuerdo top-1 del 85,2 % y 90,3 % respectivamente; puede afectar a tareas sensibles a la precisión.
- Incompatibilidad de encoder: NInfer renderiza los prompts del encoder 1017 y no aplica el cambio de 1214 sobre tokens de control, por lo que un token especial escrito dentro de un mensaje se trata como texto plano en el release pero no en este frontend.
- Tabla Engram acoplada: cada release lee solo su propia tabla; mezclar tablas de 1017 y 1214 produce resultados incorrectos.
- Licencia MIT: permite uso comercial, pero el modelo base y las dependencias de NInfer-all deben verificarse por separado.
- Sesgos y alucinaciones: no disponibles en la información proporcionada; al ser un modelo de lenguaje de gran escala, cabe esperar alucinación y sesgos heredados del base.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana de contexto.
- Soporte comunitario limitado: 1 like y 6.227 descargas en el momento de la consulta; el autor solicita patrocinio para costear las GPUs de prueba, lo que indica mantenimiento dependiente de financiación externa.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Métricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Artefacto 1017 IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Contacto del autor: https://selit.ski/#contact
