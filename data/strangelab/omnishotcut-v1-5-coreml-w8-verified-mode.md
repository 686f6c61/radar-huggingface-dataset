# strangelab/OmniShotCut-v1.5-coreml-w8-verified-mode

## Resumen

OmniShotCut-v1.5-coreml-w8-verified-mode es una conversión cuantizada a int8 (W8) de un modelo de detección de cortes de plano (shot boundary detection) en vídeo, publicada por el usuario strangelab a partir del modelo base starkdmi/OmniShotCut-v1.5-coreml-fp16. No es un modelo de lenguaje, sino un modelo de visión por computador empaquetado en formato Core ML para ejecutarse en Apple Silicon (con soporte para Neural Engine), derivado del proyecto original OmniShotCut_v1.5 del laboratorio uva-cv-lab.

El modelo resuelve la segmentación automática de vídeo en planos: identifica los puntos de corte y etiquetas de referencia en una película. Su relevancia práctica está en la reducción de tamaño: el modelo primario pasa de 107,7 MB (FP16) a 54,3 MB (W8), manteniendo una coincidencia de 219/219 cortes y etiquetas de referencia cuando se combina con el verificador FP32 original. La conversión es únicamente de pesos, no cambia la arquitectura ni el pipeline de inferencia.

El modelo está pensado para el paquete Swift OmniShotCutCoreML y se ejecuta mediante su CLI, no como un modelo de propósito general. La licencia es MIT y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión para detección de cortes de plano, empaquetado en Core ML) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | int8 (W8), conversión solo de pesos |
| Idiomas soportados | No aplica (modelo de vídeo, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete .mlpackage/.mlmodel) |
| Tamano del modelo primario | 54,3 MB (W8); 107,7 MB en FP16 de referencia |
| Instalacion completa | 261,8 MB (modelo W8 + verificador FP32) |
| Hardware objetivo | Apple Silicon (Neural Engine, compute units ANE) |
| Libreria | coreml |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo (tipo de red, número de parámetros, capas o diseño específico del detector de cortes). La model card únicamente indica que se trata de una conversión de cuantización a int8 (weight-only) del modelo FP16 starkdmi/OmniShotCut-v1.5-coreml-fp16, que a su vez deriva del proyecto original OmniShotCut_v1.5 de uva-cv-lab.

La innovación destacable de esta ficha es el esquema de verificación en dos etapas: el modelo primario W8 detecta candidatos a corte y un verificador FP32 separado (starkdmi/OmniShotCut-v1.5-coreml-fp32, revisión 247a34532cae791e871c8717f90e4e348f7eadaf) valida y refina los resultados. La model card advierte explícitamente que el modelo W8 en modo autónomo (sin verificador) modificó los cortes en la película de referencia; solo el par W8 + verificador reproduce los 219/219 cortes y etiquetas. No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens o frames, ni sobre técnicas de ajuste (RLHF/DPO no aplican a este tipo de modelo).

## Capacidades

- Detección de cortes de plano (shot boundary detection) en vídeo.
- Clasificación/etiquetado de los cortes detectados (la model card menciona "cuts and labels").
- Ejecución en Apple Silicon aprovechando el Neural Engine (opción `--compute-units ane`).
- Integración con el CLI Swift OmniShotCutCoreML para procesar ficheros de vídeo (por ejemplo, `.mov`).
- Funcionamiento en modo verificado: el modelo primario W8 genera candidatos y el verificador FP32 los valida.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Segmentación automática de vídeo en postproducción: el modelo detecta los puntos de corte de una película o clip para generar una lista de planos editable, reduciendo el trabajo manual de etiquetado.
- Indexación y catalogación de archivos audiovisuales: al obtener los límites de plano, se pueden generar capítulos, miniaturas por plano o metadatos para búsqueda en bibliotecas de vídeo.
- Preprocesado para pipelines de análisis de vídeo: los cortes detectados sirven como entrada para modelos posteriores de descripción, subtitulado o detección de objetos que necesitan segmentar el vídeo por planos.
- Aplicaciones de escritorio en macOS con procesamiento local: al ejecutarse en Neural Engine y ocupar 54,3 MB el modelo primario, es viable integrarlo en apps nativas de Apple Silicon sin depender de la nube.
- Herramientas de edición y anotación asistida: el CLI permite procesar ficheros `.mov` y volcar cortes y etiquetas para revisión humana en flujos de edición.
- Detección de cortes en clips de Blender o material de animación: la model card reporta validación sobre tres fixtures de Blender Foundation con 219 cortes de referencia, lo que lo hace adecuado para material sintético o de animación.
- Control de calidad de montajes: comparar los cortes detectados automáticamente con los cortes esperados en un montaje para detectar planos faltantes o duplicados.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index de la model card (ninguno está marcado como verificado):

| Metrica | Valor |
|---|---|
| Modelo primario W8 (MB) | 54,3 |
| Instalacion completa con verificador (MB) | 261,8 |
| Coincidencias de cortes y etiquetas con verificador activado | 219 / 219 |
| Modelo primario FP16 de referencia (MB) | 107,7 |

Contexto de la medición: test de Strange Lab con el CLI Swift en Apple Silicon sobre tres fixtures de Blender. La comparación con la referencia requiere el verificador FP32. La model card indica que los tiempos de película completa se midieron con tres repeticiones locales en Apple Silicon, pero no se publican valores numéricos de latencia o throughput. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo).

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (Mac con chip M-series); la ejecución recomendada usa el Neural Engine (`--compute-units ane`).
- No se especifica VRAM ni memoria unificada mínima; el modelo primario ocupa 54,3 MB y la instalación completa con verificador 261,8 MB en disco.
- No está diseñado para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA; el formato Core ML es específico de Apple.
- Despliegue: paquete Swift OmniShotCutCoreML (CLI `omnishotcut`) con los argumentos `--model`, `--verifier` y `--compute-units`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles (la model card menciona mediciones con tres repeticiones locales, pero no publica cifras).

## Comparativa con modelos similares

| Modelo | Tamano primario | Verificador | Coincidencia referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniShotCut-v1.5-coreml-w8-verified-mode | 54,3 MB (W8) | Requiere FP32 (261,8 MB instalación completa) | 219/219 | MIT | Hugging Face |
| starkdmi/OmniShotCut-v1.5-coreml-fp16 (base) | 107,7 MB (FP16) | No indicado | No disponible | No disponible en la información | Hugging Face |
| uva-cv-lab/OmniShotCut_v1.5 (original) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de información sobre otros modelos comparables de detección de cortes de plano en la búsqueda proporcionada.

## Limitaciones y advertencias

- El modelo W8 en modo autónomo (sin verificador FP32) modificó los cortes en la película de referencia; la model card exige usar el verificador para reproducir los 219/219 resultados.
- La conversión es solo de pesos: no cambia la arquitectura ni el pipeline; cualquier limitación del modelo base FP16 se hereda.
- Los resultados de 219/219 corresponden a tres fixtures de Blender Foundation con checksums coincidentes; no hay evidencia publicada de generalización a vídeo real de otros dominios.
- Los clips de Blender son CC BY 3.0 y no se incluyen en el repositorio; hay que obtenerlos por separado.
- La aplicación de referencia está fijada al commit bda248c03b5daa0deb9310f1d277b8e2eca02a06; versiones distintas del CLI pueden no reproducir los resultados.
- Exclusivo de Apple Silicon: no es ejecutable en Linux/Windows con GPU NVIDIA ni en entornos sin Core ML.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe porque el modelo no procesa texto.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los modelos base (starkdmi/OmniShotCut-v1.5-coreml-fp16 y uva-cv-lab/OmniShotCut_v1.5), cuya licencia no se detalla en la información disponible.
- El repositorio tiene solo 20 descargas y 0 likes; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/OmniShotCut-v1.5-coreml-w8-verified-mode
- Modelo base FP16: https://huggingface.co/starkdmi/OmniShotCut-v1.5-coreml-fp16
- Verificador FP32: https://huggingface.co/starkdmi/OmniShotCut-v1.5-coreml-fp32 (revisión 247a34532cae791e871c8717f90e4e348f7eadaf)
- Modelo original OmniShotCut_v1.5: https://huggingface.co/uva-cv-lab/OmniShotCut_v1.5
- Repositorio Swift CLI OmniShotCutCoreML: https://github.com/starkdmi/OmniShotCutCoreML
- Definición de referencia (commit fijado): https://github.com/starkdmi/OmniShotCutCoreML/tree/bda248c03b5daa0deb9310f1d277b8e2eca02a06
- Model card y mediciones: https://huggingface.co/strangelab/OmniShotCut-v1.5-coreml-w8-verified-mode/blob/d72373e1e1ee68a25b0b4fabe2616df5f9e613c3/README.md
