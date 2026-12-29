# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M es una conversión al formato NInfer v4, realizada por WaveCut, del modelo cuantizado GSQ-RCO Coder de ISTA-DASLab, que a su vez parte de Qwen3.8-Flash-Next de Qwen. Se trata de un modelo MoE multimodal (texto e imagen) orientado a código, uso agéntico de herramientas, visión y razonamiento espacial, con licencia Qwen Community License 1.0.

La conversión aplica un esquema de mezcla de precisión: ISTA-DASLab conservó 256 de los 512 expertos enrutados por capa y los almacenó a unos 3,5 bits por peso, mientras que el archivo publicado por WaveCut empaqueta el modelo de texto, la torre de visión, el drafter DFlash2 de incoai y un bloque MTP de borrador en un único fichero NInfer de 30,75 GiB. La denominación IQ1_M corresponde a 1,89 bits por parámetro del modelo original; ningún tensor se almacena realmente en ese tipo.

Su relevancia práctica es que permite ejecutar un modelo MoE grande con visión y decodificación especulativa en una sola tarjeta NVIDIA de 24 GB, manteniendo los expertos enrutados en memoria del host o en disco. Requiere el runtime NInfer-all 2026-12-17.1 o posterior y una tabla N-gram obligatoria del mismo autor, por lo que no es directamente portable a otros motores como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal texto-imagen, derivada de Qwen3.8-Flash-Next |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base tiene 512 expertos enrutados por capa; la conversion conserva 256) |
| Longitud de contexto | 32768 tokens en los comandos de ejemplo de la model card; maximo nativo no disponible |
| Tipos de cuantizacion | IQ1_M (1,89 bits/parametro efectivos), GSQ-RCO a ~3,5 bits/peso en los expertos, drafter DFlash2 en Q4_0, bloque MTP en Q8_0 compartido |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | .ninfer (NInfer v4), 30,75 GiB; tabla N-gram FP8 aparte de 48,38 GiB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de Qwen3.8-Flash-Next, con 512 expertos enrutados por capa, de los cuales la build de ISTA-DASLab retiene 256 seleccionados para código, uso agéntico de herramientas, visión y razonamiento espacial. La cuantizacion GSQ-RCO mantiene esos expertos a aproximadamente 3,5 bits por peso, lo que da lugar a una huella efectiva de 1,89 bits por parámetro respecto al modelo original. La conversión de WaveCut integra además una torre de visión, un drafter DFlash2 para decodificación especulativa y un bloque MTP (multi-token prediction) como borrador adicional.

Los datos de entrenamiento del modelo base no se detallan en la información disponible: no constan número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card indica únicamente que ISTA-DASLab publicó una segunda build en octubre de 2026 con menos bucles de repetición y mejores puntuaciones en código respecto a la primera, y que el repositorio conserva el fichero `Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-ninfer-v3.ninfer` por compatibilidad con lanzadores antiguos. El runtime recomendado es NInfer-all 2026-12-24.3, o al menos 2026-12-17.1, que es la primera versión capaz de leer ficheros v4.

## Capacidades

- Generación de texto y código orientada a tareas de programación, con mejoras declaradas en la segunda build de ISTA-DASLab.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión incluida en el fichero de pesos.
- Uso agéntico de herramientas (tool calling), según la selección de expertos descrita por ISTA-DASLab.
- Razonamiento espacial y comprensión de imágenes.
- Decodificación especulativa mediante drafter DFlash2 y bloque MTP, con tabla N-gram asociada.
- Ejecución en una única GPU NVIDIA con expertos en host o en disco.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: el modelo puede autocompletar y explicar código con hasta 32K tokens de contexto usando el drafter DFlash2 para acelerar la generación especulativa, todo en una GPU de 24 GB.
- Agentes de código con herramientas: su orientación a tool calling permite integrarlo en flujos que editan ficheros, ejecutan tests o consultan documentación, con los expertos en memoria del host para no saturar la VRAM.
- Análisis de capturas y maquetas: la torre de visión permite describir interfaces, errores en pantalla o diagramas de arquitectura y generar parches o documentación a partir de ellos.
- Automatización de revisión de código en CI: puede residir en un nodo con una RTX 4090 o A6000 y procesar diffs o informes de error en modo servidor mediante `ninfer-serve`.
- Asistencia técnica con imágenes adjuntas: soporta conversaciones de texto e imagen, util en soporte que recibe capturas de fallos o configuraciones.
- Despliegue con presupuesto de RAM limitado: el modo `--expert-residency disk` mantiene los expertos en fichero, adecuado para entornos donde no se pueden reservar los 25,1 GB de memoria de host que pide el modo `host`.
- Investigación sobre cuantización extrema MoE: sirve como referencia reproducida para estudiar el impacto de GSQ-RCO, el pruning de expertos y la decodificación especulativa con MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el modelo está diseñado para ejecutarse en una tarjeta NVIDIA de 24 GB; en modo `--expert-residency host` se reservan además 25,1 GB de memoria del host, con los expertos más usados en caché en la GPU.
- Memoria adicional: la tabla N-gram `Edge0-ngram-table-FP8` es obligatoria y ocupa 48,38 GiB en disco (formato FP8).
- GPU recomendadas: no disponible de forma explícita; la model card solo menciona "una GPU NVIDIA de 24 GB", lo que incluye tarjetas consumer como la RTX 4090 y profesionales como la A6000 o L4 (24 GB), siempre que haya CUDA 13.4 disponible vía Docker.
- Despliegue: exclusivamente con NInfer-all (binarios Linux/Windows desde GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`), mediante el comando `ninfer-serve`. No consta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa con DFlash2 y MTP, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3 | no disponible (base con 512 expertos/layer, 256 conservados) | 32768 en ejemplos | .ninfer (NInfer v4) | qwen-community-license-1.0 | Empaqueta texto, visión, drafter DFlash2 y MTP; requiere tabla N-gram |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF | igual que el anterior | no disponible | GGUF | no disponible en la informacion | Fuente de los pesos de texto y visión; build de octubre de 2026 |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo original sin pruning ni cuantizacion GSQ-RCO |

No hay datos de rendimiento comparativo publicados en la información disponible.

## Limitaciones y advertencias

- Dependencia fuerte del runtime: solo funciona en NInfer-all 2026-12-17.1 o posterior; no es compatible con motores estándar como llama.cpp, Ollama o vLLM.
- Requiere descargar una tabla N-gram FP8 adicional de 48,38 GiB, además del fichero de 30,75 GiB.
- Licencia "qwen-community-license-1.0": conviene revisar sus restricciones antes de usar en producción comercial, ya que el modelo hereda la licencia de Qwen.
- La cuantizacion es agresiva (1,89 bits/parámetro efectivos y expertos a ~3,5 bits), por lo que puede degradar la precisión frente a los pesos originales.
- La primera build presentaba problemas de bucles de repetición; el fichero `ninfer-v3.ninfer` del repositorio sigue siendo la build antigua, por lo que hay riesgo de confusión al descargar.
- No hay datos publicados de benchmarks ni de idiomas soportados.
- El autor solicita patrocinio para mantener las GPU de desarrollo; el proyecto es de un único mantenedor.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3
- Pesos NInfer v4: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all/blob/main/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-ninferall-v4.ninfer
- Tabla N-gram: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Modelo base de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Bloque MTP (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/tree/766911a6b7369840a91dbcd95f9f997acaab6cd6/MTP
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Versión 2026-12-24.3: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.3
- Guía de Qwen3.8-Flash-Next en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/qwen3-8-flash-next.html
- Artículos referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649
