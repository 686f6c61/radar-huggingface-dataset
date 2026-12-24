# Xylolabs/Hy4.1-flash-EXL3-4.0bpw

## Resumen

Hy4.1-flash-EXL3-4.0bpw es una cuantización de precisión mixta en formato EXL3 (ExLlamaV3) del modelo Hy4.1-flash de Tencent, un modelo multimodal de tipo texto-imagen-a-texto con arquitectura MoE (mezcla de expertos). El modelo base cuenta con 220.000 millones de parámetros totales, de los cuales solo se activan 12.000 millones por token, y está orientado a tareas de razonamiento, codificación y uso de ordenador (computer use).

La versión distribuida por Xylolabs reduce el tamaño de los pesos BF16 originales hasta un formato de 4,0 bits por peso (bpw), con un tamaño de repositorio de 114,8 GB y pesos almacenados en safetensors dentro del formato EXL3, que requiere ExLlamaV3 v1.7.5 o superior y el servidor TabbyAPI. El modelo admite entrada de texto e imagen, contextos de hasta 1 millón de tokens en el modelo base (limitado por la configuración utilizada) y un modo de razonamiento activado por defecto que puede desactivarse mediante el parámetro `reasoning_effort` con valor `no_think`.

Esta cuantización es relevante para desarrolladores que necesitan desplegar un modelo multimodal de 220B en GPU NVIDIA con memoria limitada, ya que reduce drásticamente el espacio de memoria ocupado a cambio de una divergencia KL muy baja respecto al original BF16 (0,0150 en las respuestas propias del modelo y 0,0287 en WikiText-2), con una tasa de coincidencia Top-1 del 97,4 %. El modelo base está publicado por Tencent bajo la licencia Tencent Hy License, versión 1.0.

## Especificaciones tecnicas

| Paramelro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje de 42 capas: 1 capa densa feed-forward y 41 capas MoE (mezcla de expertos), con Hyper-Connections de identidad (iHC) para el flujo de información entre capas; codificador visual adaptado de SigLIP2-So400m-Patch16-Res512 conectado mediante MLP |
| Parametros totales | 40.844.172.365 en los metadatos del Hub (el modelo base Hy4.1-flash tiene 220B, incluyendo 64B de parámetros Engram) |
| Parametros activos | 12B por token (modelo base) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; la configuración sugerida en TabbyAPI usa `--max-seq-len 32768` y admite hasta 131.072 tokens con 86 GB de VRAM |
| Tipos de cuantizacion | EXL3 4,0 bpw (safetensors cuantizado con ExLlamaV3); no se proporcionan otros formatos en la información disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, versión 1.0 (licencia "other", `tencent-hy-license`) |
| Formato de pesos | Safetensors en formato EXL3 (requiere ExLlamaV3 v1.7.5 o superior) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash presenta un backbone de lenguaje de 42 capas compuesto por una capa densa feed-forward y 41 capas de mezcla de expertos (MoE), con Hyper-Connections de identidad (iHC) que gestionan el flujo de información entre capas. Dispone de 220.000 millones de parámetros totales —de los cuales 64.000 millones corresponden a parámetros Engram— y activa 12.000 millones por token. La modalidad visual se añade mediante un codificador visual adaptado de SigLIP2-So400m-Patch16-Res512 conectado al backbone a través de una capa MLP.

La cuantización EXL3 a 4,0 bpw ha sido producida por Xylolabs a partir de los pesos BF16 del modelo base (revisión `0db369642c`). Como innovaciones técnicas destacables del original, la model card menciona la decodificación especulativa mediante un drafter (DFly2.1), aunque la versión de ExLlamaV3 v1.7.5 no lo carga y la cuantización lo excluye. También existe una tabla n-gram (`ngram_embedding.safetensors`, 33 GB) que permanece en disco y se lee fila a fila, con la opción `--ngram-ram true` para cargarla en memoria principal. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto e imágenes como entrada (pipeline image-text-to-text), con respuesta textual.
- Razonamiento multi-paso y modo de "pensamiento" activado por defecto; se desactiva con `reasoning_effort: no_think`.
- Soporte de conversación multi-turno con contexto extenso (hasta 1M tokens en el modelo base, configurable a 32K o 131K en TabbyAPI).
- Capacidades multilingües en inglés y chino.
- Orientación declarada a desarrollo frontend y uso de ordenador (computer use), según las mejoras destacadas por el autor.
- No se menciona soporte explícito de tool calling o function calling en la información proporcionada.

## Casos de uso

- **Asistencia en desarrollo frontend**: el modelo base está orientado a tareas de desarrollo frontend según la model card; puede utilizarse para generar y revisar código de interfaz en conversaciones multi-turno con hasta 32K tokens de contexto en la configuración recomendada.
- **Automatización de uso de ordenador (computer use)**: el modelo está diseñado para tareas de control de ordenador, por lo que puede integrarse en agentes que interpreten capturas de pantalla y generen acciones sobre interfaces.
- **Análisis de documentos con imágenes**: al aceptar entradas de texto e imagen, es adecuado para extraer información de capturas, diagramas o documentación visual combinada con texto.
- **Atención al cliente bilingüe en inglés y chino**: soporta ambos idiomas y conversaciones multi-turno con contexto amplio, lo que permite gestionar hilos largos sin perder el hilo.
- **Razonamiento complejo con modo de pensamiento**: el modelo razona antes de responder, útil para tareas que requieren pasos intermedios (análisis, planificación), con la opción de desactivar el razonamiento para respuestas rápidas.
- **Exploración de código y documentación extensa**: la ventana de contexto configurable hasta 131K tokens en la cuantización permite procesar repositorios o documentación larga en una sola pasada.
- **Despliegue en servidor con API compatible con OpenAI**: TabbyAPI expone el modelo en `http://127.0.0.1:5000/v1`, lo que facilita integrarlo en pipelines existentes sin cambios de cliente.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización respecto al modelo BF16 original (divergencia KL y coincidencia Top-1):

| Cuantización | Tamaño | KL, respuestas propias | KL, WikiText-2 | KL, datos reservados | Top-1 | Comprobaciones |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4.0 bpw | 114,7 GB | 0,0150 | 0,0287 | 0,0319 | 97,4 % | 9/9 |

Las comprobaciones consisten en nueve tareas cortas en TabbyAPI, dos de ellas con imágenes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 84 GB de memoria de GPU con la configuración de 32.768 tokens de contexto; 86 GB con 131.072 tokens de contexto. La tabla n-gram (33 GB) no está incluida en esa cifra y permanece en disco, por lo que se recomienda SSD; con `--ngram-ram true` se carga en memoria principal.
- **GPU recomendadas**: no se especifican modelos concretos en la información disponible; por el requisito de 84-86 GB de VRAM se necesita hardware de gama alta (varias GPU o GPU con esa memoria). No cabe en GPU de consumo habituales.
- **Opciones de despliegue**: ExLlamaV3 (v1.7.5 o superior) como motor y TabbyAPI como servidor con API compatible con OpenAI, con opción `--vision true` para habilitar la entrada de imagen.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Software necesario**: git, Python 3.10 a 3.14 y GPU NVIDIA; la primera ejecución instala ExLlamaV3 y PyTorch.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, la cuantización EXL3 4.0 bpw de 114,7 GB mantiene una divergencia KL de 0,0150 frente al modelo BF16 original de Tencent (220B totales, 12B activos) y una coincidencia Top-1 del 97,4 %.

## Limitaciones y advertencias

- **Idiomas**: solo se declaran inglés y chino; no hay soporte garantizado de castellano.
- **Licencia**: Tencent Hy License, versión 1.0; es una licencia "other" con posibles restricciones para uso comercial que deben revisarse en el archivo LICENSE antes de producción.
- **Dependencia de versión**: los archivos requieren ExLlamaV3 v1.7.5 o superior; versiones anteriores no cargarán la cuantización correctamente.
- **Decodificación especulativa**: el drafter de Hy4.1-flash (DFly2.1) no se carga en ExLlamaV3 v1.7.5 y queda excluido de esta cuantización.
- **Memoria de la tabla n-gram**: la tabla n-gram de 33 GB queda en disco y se lee fila a fila; conviene alojarla en SSD, o bien cargarla en RAM con `--ngram-ram true`.
- **Riesgo de alucinación**: no se documenta explícitamente; como en cualquier modelo de lenguaje, es una consideración en producción.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Metadatos**: los metadatos del Hub indican 40.844.172.365 parámetros de peso completo, en discrepancia con los 220B declarados del modelo base; conviene tenerlo en cuenta al estimar recursos.

## Enlaces

- [Hugging Face - Xylolabs/Hy4.1-flash-EXL3-4.0bpw](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw)
- [Modelo base - tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [README en chino del modelo base](https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md)
- [ExLlamaV3](https://github.com/turboderp-org/exllamav3)
- [TabbyAPI](https://github.com/theroyallab/tabbyAPI)
- [Web oficial de Tencent Hy](https://hy.tencent.ai/research/hy4-flash)
- [GitHub de Tencent-Hunyuan/Hy4.1-flash](https://github.com/Tencent-Hunyuan/Hy4.1-flash)
- [ModelScope - Tencent-Hunyuan/Hy4.1-flash](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)
- [AtomGit - tencent_hunyuan/Hy4.1-flash](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/accuracy-by-size.csv)
- [LICENSE de la cuantización](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/LICENSE)
- [NOTICE de la cuantización](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/NOTICE)
