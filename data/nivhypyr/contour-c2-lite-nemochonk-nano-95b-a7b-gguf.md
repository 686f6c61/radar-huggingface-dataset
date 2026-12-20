# nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2-Lite-95B-A7B es una cuantización GGUF de precisión mixta, no oficial, del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI (revisión `9cd610c3`), desarrollada por Nived Rajendran (@nivhypyr). Se trata de un modelo MoE de 98,49B parámetros almacenados con 6,76B parámetros activos, comprimido hasta 29,40 GB (2,3878 bits por peso), lo que permite ejecutarlo en un Mac Apple Silicon de 64 GB con menos de 30 GB de RAM residente.

El objetivo del proyecto es reducir el peso del modelo sin degradar su calidad mediante asignación de precisión guiada por sensibilidad, refinamiento de código con descenso por coordenadas consciente de activaciones y un equilibrado de signos de ceros exactos para mitigar el sesgo DC en la cuantización IQ de `ggml`. Incluye además la capa de predicción multi-token (MTP) en el mismo archivo (1,13 GB), de modo que el usuario solo necesita una descarga.

Es relevante porque demuestra que un MoE de casi 100B parámetros puede caber en memoria unificada de consumo con un rendimiento de 76,37 tokens/s en decodificación (Apple M5 Max, 64 GB), y porque publica una divergencia KL en held-out inferior a la de todos los comparadores probados localmente, incluidos cuantizaciones de mayor tamaño como APEX-I-Mini (39,51 GB) o Contour C1 (37,52 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capa MTP embebida; modelo base Mistral/NVIDIA NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 98,49B almacenados (95,192B en el tronco principal) |
| Parametros activos | 6,76B |
| Longitud de contexto | No disponible (la evaluación se realizó a 4K de contexto) |
| Tipos de cuantizacion | Precisión mixta: IQ2_XXS, IQ2_XS, IQ3_XXS, IQ1_S, Q2_K, Q4_K, Q5_K, Q6_K, Q8_0, IQ4_XS, F32 (2,3878 BPW global) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 29,40 GB (29.397.340.000 bytes) |
| Motor compatible | llama.cpp build `b13448` / `3ea58b1` o superior |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) desarrollado por Mistral AI y preentrenado conjuntamente con NVIDIA a través de la Nemotron Coalition. Contour C2-Lite no entrena el modelo: es una requantización MXFP4 independiente realizada directamente desde los pesos de referencia originales, sin redistribuir pesos cuantizados ni volcados de calibración de terceros.

La asignación de precisión sigue un enfoque guiado por sensibilidad: los expertos enrutados de núcleo usan IQ2_XXS (54,76B parámetros, 14,12 GB), los de mayor sensibilidad usan IQ2_XS (17,72B, 5,12 GB) e IQ3_XXS (11,27B, 4,32 GB), mientras que el tronco mantiene mayor precisión (Q8_0 para latentes y k/v de atención, Q6_K/Q5_K para proyecciones de atención y compartidas, F32 para mezclas de hiperconexión e indexador). Se aplica un equilibrado de signos de ceros exactos antes de la cuantización IQ de `ggml` para mitigar el sesgo DC documentado en el issue `ggml-org/llama.cpp#35179`, y un refinamiento de código por descenso de coordenadas consciente de activaciones sobre las up-projections enrutadas y down-projections activas, sin añadir bytes. La capa MTP de 27 tensores (`blk.40`, 1,13 GB) se conserva dentro del mismo archivo GGUF. El informe técnico detallado del pipeline está en preparación y no se ha publicado, por lo que esta versión no es completamente reproducible desde cero.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base NemoChonk-Nano-95B-A7B-Preview, aunque no se documentan evaluaciones específicas en la información disponible.
- Predicción multi-token (MTP) integrada en el archivo para acelerar la decodificación.
- Ejecución local en Apple Silicon con llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en Mac Apple Silicon de 64 GB: el modelo cabe en menos de 30 GB de RAM residente a 4K de contexto con cero crecimiento de swap, lo que permite ejecutar un MoE de ~100B parámetros en un portátil o sobremesa de consumo sin GPU dedicada.
- Asistentes conversacionales privados: al ejecutarse completamente en local con llama.cpp, es adecuado para entornos donde los datos no pueden salir del dispositivo, como despachos legales, sanitarios o desarrollo de software propietario.
- Prototipado de agentes y pipelines de generación de texto: la etiqueta `endpoints_compatible` y el pipeline de text-generation permiten integrarlo en servidores compatibles con la API de endpoints, aunque el soporte de tool calling no está documentado.
- Evaluación de técnicas de compresión: el modelo sirve como referencia práctica para investigadores que estudian cuantización guiada por sensibilidad, precisión mixta en MoE y el impacto de la cuantización IQ en la divergencia KL.
- Decodificación acelerada con MTP: la capa de predicción multi-token incluida en el mismo archivo permite medir ganancias de velocidad en decodificación sin descargas adicionales.
- Despliegue en entornos con memoria unificada limitada: con 29,40 GB de archivo y 2,3878 BPW, es una opción para estaciones de trabajo con 32-64 GB de RAM que no pueden alojar cuantizaciones de 37-40 GB como Contour C1 o APEX-I-Mini.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son:

| Metrica | Valor | Condiciones |
|---|---|---|
| Divergencia KL en held-out | Inferior a todos los comparadores probados localmente (APEX-I-Mini 39,51 GB, DMix-IQ3_XXS 36,28 GB, Contour C1 37,52 GB) | Evaluación local, subconjuntos emparejados |
| Velocidad de decodificación | 76,37 tokens/s | Apple M5 Max, 64 GB |
| RAM residente del proceso | 29,80–29,89 GB (3/3 réplicas) | Contexto 4K, cero crecimiento de swap |
| Tamano del archivo | 29,40 GB (2,3878 BPW) | GGUF único con MTP incluido |

El autor advierte que los resultados son preliminares, provienen de una sola máquina y que las tareas downstream son subconjuntos emparejados, no suites completas de benchmark.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: menos de 30 GB de RAM residente del proceso a 4K de contexto (29,80–29,89 GB medidos en 3 réplicas), con cero crecimiento de swap.
- GPU recomendadas: Apple M5 Max con 64 GB de memoria unificada (única configuración medida). No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí en Apple Silicon de 64 GB; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: llama.cpp (build `b13448` / `3ea58b1` o superior). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 76,37 tokens/s en decodificación sobre Apple M5 Max, 64 GB, a 4K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Contour C2-Lite-95B-A7B-MTP | 98,49B almacenados / 6,76B activos | 29,40 GB (2,3878 BPW) | No disponible (evaluado a 4K) | KL held-out inferior a los comparadores; 76,37 tok/s en M5 Max | mistral-5-ecosystem-open-weight-license | Disponible (Research Preview v0.1) |
| APEX-I-Mini | No disponible | 39,51 GB | No disponible | KL held-out superior a C2-Lite | No disponible | Comparador local |
| DMix-IQ3_XXS (`dfe5881b`) | No disponible | 36,28 GB | No disponible | KL held-out superior a C2-Lite | No disponible | Comparador local |
| Contour C1 | No disponible | 37,52 GB | No disponible | KL held-out superior a C2-Lite | No disponible | Versión anterior del proyecto |

## Limitaciones y advertencias

- Es una versión Research Preview v0.1: los resultados son preliminares, medidos en una sola máquina (Apple M5 Max, 64 GB) y con subconjuntos emparejados en lugar de suites completas de benchmark.
- El informe técnico y el pipeline completo están en preparación; la versión no es reproducible desde cero.
- El proyecto no está afiliado ni respaldado por Mistral AI ni por NVIDIA.
- La cuantización a 2,3878 BPW implica pérdida de precisión frente a los pesos originales; el propio autor la compara con cuantizaciones de mayor tamaño mediante divergencia KL, no con evaluaciones de tareas completas.
- No hay información sobre sesgos conocidos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto más allá de la evaluación a 4K.
- La licencia es `mistral-5-ecosystem-open-weight-license` (etiqueta `other`): es necesario revisar el archivo `LICENSE.md` del repositorio para conocer las restricciones de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- El alcance del recuento de parámetros no está verificado por la plataforma; los datos de tamaño y parámetros provienen de la model card del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/nivhypyr
- Issue de llama.cpp sobre sesgo DC en cuantización IQ: https://github.com/ggml-org/llama.cpp/issues/35179
- Especificaciones detalladas del tensor layout: `LITE_SPECS_MODEL_CARD.md` (en el repositorio)
- Sumas de verificación SHA-256: `SHA256SUMS` (en el repositorio)
