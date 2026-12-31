# WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all

## Resumen

NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all es una cuantización extrema del modelo multimodal Mistral NemoChonk Nano 95B-A7B Preview (también denominado Mistral 5 Nano), publicada por el usuario WaveCut. Se trata de un modelo de mezcla de expertos (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos, que procesa texto e imágenes mediante un pipeline `image-text-to-text`. La vuelta de tuerca está en la cuantización: los expertos enrutados se comprimen a 2,5 bits por peso de media (rango de 1,5 a 4 bits según importancia) y el resto de matrices del modelo de texto a 5 bits, todo empaquetado en un único fichero de 33,9 GB.

El formato empleado es STQ, la codificación de pesos con trellis del proyecto sushi, generada con el cuantizador OrbitQuant del propio autor. El modelo está pensado exclusivamente para el runtime NInfer-all, una solución propia de WaveCut (versión 2026-12-27.18 o posterior) que permite mantener a los expertos residentes en RAM de sistema (26,4 GiB) y cachear en GPU solo los más utilizados, lo que posibilita ejecutar el modelo en tarjetas de 24 GB. Frente a las alternativas GGUF de ISTA-DASLab, el autor reporta una divergencia KL de 0,035, inferior a la de IQ3_XXS (0,052), IQ2_S (0,072) e IQ2_XS (0,114), lo que da una idea de la fidelidad frente al modelo original. Es relevante ahora porque demuestra que un modelo MoE de 95B puede reducirse a 31,5 GB en disco (un solo fichero) con pérdida medida y controlada, sin sacrificar la torre de visión ni la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con torre de visión, MTP y decodificación especulativa |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | Hasta 65.536 tokens (según el ejemplo de ejecución) |
| Tipos de cuantizacion | OrbitQuant STQ, 2,5 bits de media en expertos enrutados (rango 1,5 a 4 bits) y 5 bits en matrices restantes del modelo de texto |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Fichero único propietario `.ninfer` (33,9 GB), compatible solo con NInfer-all |

## Arquitectura y entrenamiento

El modelo base es Mistral NemoChonk Nano 95B-A7B Preview, una arquitectura MoE de 95B parámetros totales con 7B activos que Mistral publicó en formato MXFP4 para los expertos. La capa multimodal añade una torre de visión que permite entrada de imagen y texto, y el modelo incorpora MTP (multi-token prediction) que habilita decodificación especulativa dentro del runtime NInfer-all. La cuantización STQ es un formato de pesos con codificación trellis desarrollado en el proyecto sushi; OrbitQuant es el cuantizador declarativo del autor. El proceso de calibración parte de los expertos MXFP4 publicados por Mistral y asigna precisión variable a los expertos enrutados: los más importantes mantienen hasta 4 bits y los menos críticos bajan a 1,5 bits, con una media de 2,5 bits. El resto de matrices del modelo de texto se mantiene a 5 bits. La torre de visión y el módulo MTP se incluyen en el fichero único `.ninfer`. No se dispone de información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni otros ajustes del modelo original; el dato disponible es que la cuantización se calibra a partir de los pesos MXFP4 publicados por Mistral.

## Capacidades

- Generación de texto y razonamiento multi-turno, herencia del modelo base Mistral 5 Nano.
- Comprensión de imágenes (pipeline `image-text-to-text`): el fichero incluye torre de visión y el runtime admite el flag `--vision`.
- Decodificación con razonamiento explícito: el ejemplo de la API muestra el parámetro `reasoning_effort`, por lo que existe un modo de razonamiento controlable.
- Decodificación especulativa mediante MTP (multi-token prediction), integrada en el runtime.
- Ventana de contexto de hasta 65.536 tokens configurable en el servidor.
- Capacidad MoE con enrutamiento de expertos optimizado para residencia en RAM o GPU según `--expert-residency`.
- No hay datos sobre tool calling, function calling, uso de agentes ni capacidades multilingües en la información disponible.

## Casos de uso

- Análisis de documentos con imágenes en local: un usuario con una tarjeta de 24 GB y RAM suficiente puede ejecutar el modelo con `--vision --max-context 65536` para extraer información de capturas, diagramas o PDFs renderizados sin salir del entorno local.
- Chat multimodal de alta capacidad con presupuesto de VRAM limitado: gracias a la residencia de expertos en host RAM (26,4 GiB), un equipo de escritorio con 24 GB de GPU puede servir conversaciones mixtas texto+imagen con un modelo de 95B.
- Procesamiento por lotes en servidor con un fichero único: al empaquetarse todo en 31,5 GB, el despliegue se reduce a copiar un archivo y arrancar `ninfer-serve` o el contenedor Docker, ideal para nodos de inferencia privados con una sola imagen CUDA.
- Evaluación de ruido de cuantización: investigadores que quieran medir el impacto de cuantizaciones a 2,5 bits en modelos MoE de 95B pueden usar este fichero (KL 0,035) frente a la versión de 3 bits (KL 0,020) y a los GGUF de ISTA-DASLab (IQ3_XXS 0,052, IQ2_S 0,072, IQ2_XS 0,114) sobre sus propios benchmarks.
- Documentación asistida con razonamiento controlado: el parámetro `reasoning_effort` permite ajustar el esfuerzo de razonamiento del modelo en tareas de resumen o explicación técnica sin cambiar de modelo.
- Inferencia con presupuesto de memoria ajustable: el flag `--expert-residency disk` permite desplegar el modelo incluso cuando la RAM libre es insuficiente para los 26,4 GiB de expertos, a cambio de una mayor latencia por acceso a disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K y similares) en la información disponible. El único dato cuantitativo de calidad es la divergencia KL respecto al modelo de referencia:

| Modelo | Tamano (texto) | Divergencia KL |
|---|---|---|
| Este fichero (STQ 2,5 bits) | 31,5 GB | 0,035 |
| IQ3_XXS (ISTA-DASLab) | ~36,9 GB (+5,4 GB) | 0,052 |
| IQ2_S (ISTA-DASLab) | ~34 GB (+2,5 GB) | 0,072 |
| IQ2_XS (ISTA-DASLab) | ~31 GB (-0,5 GB) | 0,114 |
| Versión STQ 3 bits de WaveCut | ~37,1 GB (+5,6 GB) | 0,020 |

## Requisitos de hardware

- VRAM estimada: con `--expert-residency host`, los expertos ocupan 26,4 GiB en RAM de sistema y solo los más usados se cachean en GPU; el resto de matrices (incluida la torre de visión) debe caber en VRAM junto con el KV cache. El autor indica que una tarjeta de 24 GB puede ejecutarlo con esta configuración.
- GPU recomendadas: el autor no publica lista específica, pero el runtime recomienda CUDA 13.4 para GPUs modernas y CUDA 12.9 para Pascal y Volta; el fichero completo (con todos los expertos en GPU) cabría en tarjetas de 48 GB, extremo que el autor no ha medido.
- Cabe en GPU de consumo: sí, al menos en GPUs de 24 GB (p. ej., RTX 4090/3090) manteniendo expertos en RAM; la RAM del sistema debe ser suficiente para 26,4 GiB adicionales.
- Opciones de despliegue: exclusivamente NInfer-all (binarios para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`, con `cuda12.9` para Pascal y Volta). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Formato | Contexto | Calidad (KL) | Licencia | Runtime |
|---|---|---|---|---|---|---|---|
| Este fichero (STQ 2,5 bits) | 95B-A7B | 31,5 GB | `.ninfer` | 65.536 | 0,035 | Mistral 5 ecosystem | NInfer-all |
| STQ 3 bits (WaveCut) | 95B-A7B | ~37,1 GB | `.ninfer` | 65.536 (previsible) | 0,020 | Mistral 5 ecosystem | NInfer-all |
| GGUF IQ3_XXS (ISTA-DASLab) | 95B-A7B | ~36,9 GB | GGUF | No disponible | 0,052 | Mistral 5 ecosystem | llama.cpp y derivados |
| GGUF IQ2_XS (ISTA-DASLab) | 95B-A7B | ~31,0 GB | GGUF | No disponible | 0,114 | Mistral 5 ecosystem | llama.cpp y derivados |
| Formato original de Mistral (MXFP4) | 95B-A7B | 61,1 GB | MXFP4 | No disponible | Referencia | Mistral 5 ecosystem | Sistemas propios |

## Limitaciones y advertencias

- Ejecución ligada a un runtime propietario: el fichero `.ninfer` solo funciona en NInfer-all 2026-12-27.18 o posterior; no es portable a vLLM, llama.cpp u otros servidores.
- Cuantización agresiva: los expertos promedian 2,5 bits por peso, con expertos individuales a 1,5 bits; aunque la KL medida es baja, puede haber degradación en tareas sensibles no cubiertas por la métrica (por ejemplo, razonamiento matemático estricto o idiomas minoritarios).
- Autoría comunitaria: la cuantización la publica un usuario individual (WaveCut), no Mistral; la confianza recae en la reproducibilidad de los pasos descritos y en los números publicados por el propio autor.
- Licencia restrictiva: la licencia Mistral 5 Ecosystem Open Weight impone condiciones de uso comercial; conviene revisar `LICENSE.md` antes de un despliegue productivo.
- Idiomas no declarados: la tarjeta no especifica el conjunto de idiomas soportados; hay que heredar las limitaciones del modelo base.
- Modo `--expert-residency host` depende de RAM libre: 26,4 GiB de expertos residen en memoria de sistema; con RAM insuficiente se puede usar `disk`, pero la latencia aumenta.
- El autor advierte de que no ha medido la configuración de 48 GB con todos los expertos en GPU; cualquier afirmación de rendimiento en esa configuración es extrapolación.
- Riesgo habitual de alucinación y sesgos propios del modelo base; no se publican evaluaciones específicas de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all
- Fichero de pesos `.ninfer` (31,54 GiB): https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-NInfer-all/blob/main/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-2.5bit-ninferall-v4.ninfer
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión STQ 3 bits: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OrbitQuant-STQ-3bit-NInfer-all
- Formato original MXFP4 de la release: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Versiones de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de ejecución (Mistral 5 Nano en NInfer-all): https://iamwavecut.github.io/ninfer-all/docs/mistral5.html#orbitquant-stq
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Contacto del autor para patrocinios: https://selit.ski/#contact
