# wallawalla47/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix es un empaquetado de inferencia para el motor Infernix del modelo Swift-1.5-Qwen3.8-Flash-Next-NVFP4, un ajuste fino de Qwen3.8-Flash-Next orientado a reducir el coste de razonamiento (menos tokens de pensamiento para el mismo problema). El trabajo de ajuste corresponde a UkisAI; este repositorio lo publica wallawalla47 y no contiene los pesos en formato estándar (safetensors o GGUF), sino tres particiones propietarias `.infernix` de unos 76,9 GB en total que solo el motor Infernix (C++/CUDA) sabe interpretar.

El modelo conserva la arquitectura del base: transformer con mezcla de expertos (MoE) de 48 capas con 512 expertos enrutados por capa y top-10, un drafter MTP integrado y torre de visión, lo que da un total de 24.576 expertos enrutados (unos 63 GiB). La conversión mantiene los expertos NVFP4 bit-exactos (formato ModelOpt W4A4 de NVIDIA) y guarda en 8 bits las proyecciones densas BF16 y el `lm_head` (de ahí el sufijo "Dense8").

La relevancia de este artefacto es de nicho pero concreta: demuestra que un MoE de este tamaño puede ejecutarse en una única GPU de consumo (RTX 5090, 32 GB) descargando los expertos a RAM del host, cacheando en VRAM los más usados y leyendo una tabla PLE de n-gramas de 52 GB desde NVMe. Requiere, por tanto, hardware y motor muy específicos, y no es un modelo utilizable con vLLM, llama.cpp o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos enrutados por capa, top-10) con drafter MTP y torre de visión |
| Parametros totales | no disponible (24.576 expertos enrutados, ~63 GiB en NVFP4; total no declarado) |
| Parametros activos | no disponible (top-10 de 512 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos NVFP4 (W4A4, bit-exactos respecto al checkpoint de NVIDIA); proyecciones densas y `lm_head` en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (con LICENSE-QWEN: Qwen Community License 1.0 del modelo base) |
| Formato de pesos | `.infernix` propietario, 3 particiones (32 GB + 32 GB + 12,87 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-Flash-Next: un transformer con mezcla de expertos de 48 capas y 512 expertos enrutados por capa con enrutamiento top-10, un cabezal de predicción multi-token (MTP) que actúa como drafter especulativo y una torre de visión que habilita la entrada image-text-to-text. Sobre ese base, UkisAI aplicó un ajuste fino orientado a "efficient thinking": el modelo razona con menos tokens para obtener resultados equivalentes.

Según las afirmaciones de UkisAI (no verificadas en este repositorio), en evaluación BF16 con esfuerzo de razonamiento `xhigh`, Swift 1.5 consume un 55,8 % menos de tokens de pensamiento en media (63,4 % menos en mediana) en GPQA-Diamond, con una puntuación a 0,2 puntos del modelo base; en el resto de benchmarks la variación va de 3,1 puntos por debajo (IFBench) a 2,0 puntos por encima (LiveCodeBench v6, Terminal-Bench 2.1). A esfuerzo medio y bajo el ahorro es menor y se pierden unos 2,5 puntos en GPQA-Diamond. No se detalla la composición del dataset de ajuste ni si se usó RLHF o DPO.

La innovación técnica del empaquetado es la receta de conversión: los expertos NVFP4 se preservan bit-exactos y solo se cuantizan a 8 bits las proyecciones densas BF16 y el `lm_head`, de modo que el artefacto replica el layout del checkpoint NVFP4 de NVIDIA. Además, el motor explota una tabla PLE de n-gramas externa (volumen de 52 GB en FP8, también válidos 109 GB BF16 y 29 GB IQ4_NL) que no se incluye en el repositorio y debe descargarse aparte y colocarse en un NVMe.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento ("efficient thinking"), con etiquetas think en la model card del base.
- Entrada multimodal image-text-to-text gracias a la torre de visión.
- Generación de código y tareas de terminal, con mejora declarada en LiveCodeBench v6 y Terminal-Bench 2.1 respecto al base.
- Razonamiento matemático y científico (GPQA-Diamond, IFBench en la evaluación de UkisAI).
- Decodificación especulativa mediante drafter MTP propio o, alternativamente, el drafter DFlash2 de Inco AI (776 MB).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre decodificación especulativa en MoE: el repositorio permite comparar el drafter MTP integrado con el drafter DFlash2 (8-11 % más rápido con `--draft-tokens auto`, 26 % en código muestreado) sobre el mismo modelo, un escenario ideal para medir el impacto real de la decodificación especulativa.
- Evaluación de ajustes "efficient thinking": útil para reproducir y contrastar las cifras de ahorro de tokens de UkisAI en GPQA-Diamond y otros benchmarks, comparando el modelo base con Swift 1.5 en el mismo motor.
- Despliegue local de un MoE grande en una sola GPU de consumo: con una RTX 5090 (32 GB), 64 GB o más de RAM del host y un NVMe para el volumen PLE, se puede servir el modelo sin clúster multi-GPU, adecuado para laboratorios con presupuesto limitado.
- Prototipado de asistentes multimodales: la pipeline image-text-to-text permite construir demos de descripción de imágenes, extracción de información de capturas o documentos escaneados, siempre dentro del motor Infernix.
- Generación de código asistida en local: con el drafter DFlash2 y `--draft-tokens auto`, el modelo decodifica más rápido en código muestreado, lo que lo hace apto para autocompletado o revisión de parches en un entorno de desarrollo aislado.
- Experimentación con cuantización híbrida: el informe `conversion.json` documenta fuentes, métodos y formatos por objeto, lo que sirve para estudiar el impacto de mantener expertos NVFP4 bit-exactos frente a cuantizar también las capas densas.
- Benchmarking de motores C++/CUDA: útil para comparar el rendimiento de Infernix frente a otras soluciones de inferencia en escenarios de memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita únicamente cifras relativas de UkisAI sobre el modelo BF16 (no medidas en este artefacto): 55,8 % menos de tokens de pensamiento en media y 63,4 % en mediana en GPQA-Diamond, con una diferencia de 0,2 puntos respecto al base, y variaciones de entre -3,1 y +2,0 puntos en el resto de benchmarks. No se incluyen valores absolutos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- GPU: una RTX 5090 (32 GB, arquitectura Blackwell) es el objetivo declarado; el motor está pensado para una sola GPU.
- RAM del host: los 24.576 expertos enrutados (unos 63 GiB) residen en RAM fijada (pinned), por lo que se necesita al menos esa cantidad más margen para el sistema; 64 GB es el mínimo razonable y 96-128 GB es recomendable.
- Almacenamiento: el volumen PLE de n-gramas (52 GB en FP8) debe estar en un NVMe; también son válidos los volúmenes de 109 GB BF16 y 29 GB IQ4_NL.
- Disco: 76,9 GB para las tres particiones del modelo más el volumen PLE.
- Cabe en GPU de consumo: sí, en RTX 5090, con la caché de expertos calientes en VRAM y el resto en RAM del host.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que el drafter DFlash2 decodifica un 8-11 % más rápido que el MTP con `--draft-tokens auto` (26 % en código muestreado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix | MoE, 48 capas, top-10 de 512 expertos | no disponible | Sin benchmarks absolutos publicados; -55,8 % tokens de pensamiento en GPQA-Diamond según UkisAI | swift-open-license-1.0 | Solo motor Infernix, RTX 5090 |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4 (base de NVIDIA) | Mismo MoE | no disponible | Referencia de comparación de UkisAI | Qwen Community License 1.0 | Checkpoint NVFP4 estándar |
| Swift-1.5-Qwen3.8-Flash-Next-NVFP4 (UkisAI) | Mismo MoE | no disponible | Cifras declaradas por UkisAI en BF16 | swift-open-license-1.0 | Pesos originales del ajuste |
| Qwen3.8-Flash-Next-FP8-Infernix | Mismo MoE | no disponible | Bit-exacto en FP8 | Qwen Community License 1.0 | Motor Infernix |

## Limitaciones y advertencias

- El repositorio no contiene pesos en formato estándar: sin el motor Infernix y una GPU Blackwell (RTX 5090) el artefacto es inutilizable.
- Requiere descargar aparte un volumen PLE de n-gramas (52 GB FP8 recomendado) que no está incluido; sin él el modelo no funciona.
- La model card advierte que el artefacto, la receta de conversión, el motor y buena parte de la documentación se generaron con IA y pueden ser incompletos o inexactos.
- Las cifras de ahorro de tokens y de benchmarks proceden de UkisAI y no se han medido en este repositorio; no hay resultados absolutos publicados.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de este ajuste.
- La licencia swift-open-license-1.0 convive con la Qwen Community License 1.0 del base; es necesario revisar ambas antes de cualquier uso comercial.
- El ajuste "efficient thinking" reduce la calidad en algunos benchmarks (hasta 3,1 puntos en IFBench) y a esfuerzos de razonamiento medio y bajo pierde unos 2,5 puntos en GPQA-Diamond.
- El rendimiento depende críticamente de la RAM del host (unos 63 GiB de expertos), de la velocidad del NVMe y de la caché de VRAM; configuraciones por debajo de lo recomendado degradarán la latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-Dense8-Infernix
- Modelo base del ajuste (UkisAI): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-NVFP4
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Volumen PLE de n-gramas (52 GB FP8): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Volumen PLE BF16 (109 GB): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Volumen PLE IQ4_NL (29 GB): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Infernix
- Conversión bit-exacta de referencia: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Conversión sin censura: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-Uncensored-NVFP4-Infernix
- Conversión FP8 bit-exacta: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original de Inco AI: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
