# WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all

## Resumen

Qwen4-35B-A3B-NVFP4-NInfer-all es un artefacto de inferencia cuantizado en NVFP4 del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario WaveCut en Hugging Face. Se trata de una conversión específica para NInfer-all, el fork de NInfer mantenido por iamwavecut (rama `master`), que no es compatible con el NInfer original. El modelo base es la cuantización Model Optimizer de NVIDIA (`nvidia/Qwen4-35B-A3B-NVFP4`), un mixto de expertos (MoE) de 35B parámetros totales con aproximadamente 3B activos por token.

La relevancia de este repositorio reside en que es el único artefacto de la familia Qwen4-35B-A3B cuyos pesos fueron cuantizados y evaluados por NVIDIA, y que además incorpora cabezales de decodificación especulativa (MTP ajustado por fussraider y DFlash2) para acelerar la generación en GPUs de consumo como la RTX 5090 D. El repositorio incluye dos ficheros `.ninfer`: uno con las matrices de hyper-connection en BF16 (22,27 GiB) y otro con esas matrices redondeadas a Q8_0 mediante ggml (21,96 GiB, un 10% más rápido sin drafts).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet, 10 atención dispersa), 256 expertos enrutados con 8 activos por token más un experto compartido; incluye torre de visión, bloque MTP y embedding de n-gramas con hashing |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (códigos NVFP4 y escalas de bloque con multiplicador FP32 por matriz); atención, Gated DeltaNet y tabla de tokens en Q8; cabeza en Q6; expertos compartidos en Q8_0; hyper-connections en BF16 o Q8_0 según fichero |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); dos ficheros: `Qwen4-35B-A3B-NVFP4-ninfer-v3.ninfer` (22,27 GiB) y `Qwen4-35B-A3B-NVFP4-HC8-ninfer-v3.ninfer` (21,96 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas que combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa. Cada capa MoE dispone de 256 expertos enrutados, de los que se activan 8 por token junto con un experto compartido, lo que resulta en aproximadamente 3B parámetros activos sobre un total de 35B. Adicionalmente incorpora un embedding de n-gramas con hashing, una torre de visión (lo que habilita la modalidad image-text-to-text) y un bloque MTP (multi-token prediction) para decodificación especulativa.

Los pesos del checkpoint fueron cuantizados por NVIDIA con Model Optimizer a NVFP4, manteniendo los códigos NVFP4 y las escalas de bloque tal como los almacena el checkpoint, con el multiplicador FP32 de cada matriz; el motor NInfer-all los multiplica in-place. Esta conversión de WaveCut degrada algunas componentes respecto al checkpoint original: la atención, Gated DeltaNet y la tabla de tokens pasan de BF16 a Q8, la cabeza a Q6, los expertos compartidos a Q8_0, y la tabla de n-gramas usa la del release en lugar de la FP8 del checkpoint. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo "effort xhigh" (según la evaluación de NVIDIA en vLLM).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de visión integrada.
- Razonamiento matemático y científico avanzado, evidenciado por resultados en GPQA Diamond, SciCode y AA-LCR.
- Generación y edición de código, con resultados en Terminal-Bench 2.1 e IFBench.
- Decodificación especulativa mediante MTP (cabezal ajustado por fussraider) y DFlash2, que acelera la inferencia en GPUs de consumo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible explícitamente en la model card.

## Casos de uso

- Inferencia local de alta velocidad en RTX 5090 D: el modelo decodifica a 403,6 tok/s sin drafts y 670,3 tok/s con drafts automáticos (445,8 y 709,9 tok/s con el fichero HC8), lo que lo hace adecuado para asistentes interactivos en estación de trabajo con una única GPU consumer.
- Razonamiento científico y matemático de nivel experto: los resultados de GPQA Diamond (86,70 en NVFP4) y SciCode (46,27) lo sitúan como candidato para asistentes de investigación que requieran resolver problemas de posgrado con justificación paso a paso.
- Automatización de tareas de terminal y agentes de código: Terminal-Bench 2.1 con 85,67 puntos en NVFP4 indica capacidad para operar entornos de línea de comandos y pipelines de CI/CD en modo agente.
- Análisis de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o PDFs escaneados, con MMMU-Pro en 73,36.
- Evaluación comparativa de cuantizaciones: al ser el único artefacto cuantizado y puntuado por NVIDIA, sirve como referencia para medir la degradación de otras conversiones (GGUF UD-IQ4_XS, GSQ-RCO Q4_K_S) en perplejidad y velocidad.
- Despliegue en entornos con presupuesto de VRAM ajustado: con 22,27 GiB (o 21,96 GiB en HC8) cabe en GPUs de 24 GB, permitiendo servir un MoE de 35B en hardware de consumo.
- Investigación sobre decodificación especulativa: los cabezales MTP y DFlash2 incluidos en el fichero permiten estudiar el impacto de drafts automáticos en throughput y calidad de salida.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el checkpoint (vLLM, effort `xhigh`); NInfer no los ha ejecutado:

| Modelo | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

Rendimiento medido en RTX 5090 D (NInfer-all):

| Artefacto | Tamano (GiB) | tok/s sin drafts | tok/s con drafts | Perplejidad (65.304 targets, IQ4_NL) |
|---|---:|---:|---:|---:|
| Este repo (BF16 HC) | 22,27 | 403,6 | 670,3 | 6,629401 |
| Este repo (HC8) | 21,96 | 445,8 | 709,9 | 6,637881 |
| NVFP4 Abliterated | 21,77 | no ejecutado | no ejecutado | no ejecutado |
| UD-IQ4_XS (Unsloth GGUF) | 20,15 | 396,1 | 643,5 | 6,551992 |
| GSQ-RCO Q4_K_S (ISTA-DASLab GGUF) | 20,99 | 371,2 | 620,5 | no ejecutado |

## Requisitos de hardware

- VRAM estimada: 22,27 GiB para el fichero BF16 HC y 21,96 GiB para el HC8, más overhead de contexto y activaciones; encaja en GPUs de 24 GB.
- GPU recomendadas: RTX 5090 D (medida en la model card), RTX 5090, y por capacidad de VRAM cualquier GPU con 24 GB o más (RTX 4090, A100 40/80 GB, H100).
- Cabe en GPU consumer: sí, en RTX 5090/5090 D y RTX 4090 (24 GB), siempre que el contexto y el overhead no superen el margen disponible.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut, rama `master`), disponible en releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no soporta estos artefactos. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato `.ninfer`.
- Latencia y throughput: 403,6 tok/s sin drafts y 670,3 tok/s con drafts automáticos en RTX 5090 D para el fichero BF16 HC; 445,8 y 709,9 tok/s para el HC8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-NInfer-all (este) | 35B totales, ~3B activos | no disponible | 403,6 tok/s sin drafts en RTX 5090 D; perplejidad 6,629 | Apache-2.0 | NInfer-all únicamente |
| Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all | 35B totales, ~3B activos | no disponible | no ejecutado | Apache-2.0 | NInfer-all únicamente |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all (Unsloth GGUF) | 35B totales, ~3B activos | no disponible | 396,1 tok/s sin drafts; perplejidad 6,552 | Apache-2.0 | NInfer-all únicamente |
| Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all (ISTA-DASLab GGUF) | 35B totales, ~3B activos | no disponible | 371,2 tok/s sin drafts | Apache-2.0 | NInfer-all únicamente |

## Limitaciones y advertencias

- Compatibilidad restringida: los artefactos solo funcionan con NInfer-all (fork de iamwavecut); el NInfer upstream no los soporta.
- Calidad inferior a los GGUF en perplejidad: 6,629 frente a 6,552 del UD-IQ4_XS, aunque con mayor velocidad de decodificación.
- La salida depende de la forma de ejecución (drafts, expertos en dispositivo o en host), a diferencia de las conversiones GGUF, que producen los mismos tokens en todas las configuraciones.
- Degradación respecto al checkpoint original: atención, Gated DeltaNet y tabla de tokens pasan de BF16 a Q8; cabeza a Q6; expertos compartidos a Q8_0; la tabla de n-gramas usa la del release en lugar de la FP8 del checkpoint.
- Los benchmarks de NVIDIA (GPQA, SciCode, etc.) evalúan el checkpoint, no estas conversiones concretas.
- El modelo base es un MoE con 35B parámetros totales: aunque solo se activan ~3B, el peso completo (22 GiB) debe residir en memoria.
- Licencia Apache-2.0: permite uso comercial, pero la dependencia de un fork de motor mantenido por un particular introduce riesgo de mantenimiento.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni longitud de contexto.
- La model card del autor menciona la búsqueda de patrocinadores para financiar el alquiler de GPUs, lo que sugiere que el proyecto puede no tener continuidad garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Variante Abliterated: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Variante GSQ-RCO Q4_K_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all
- Contacto del autor: https://selit.ski/#contact
