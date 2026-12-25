# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 es un artefacto GGUF de cuantización mixta publicado por WaveCut sobre el modelo Coder de ISTA-DASLab, que a su vez deriva de DeepSeek-V4.1-Flash-1017. Se trata de un modelo MoE con poda de expertos (se eliminan 192 de los 384 expertos enrutados de cada uno de los 40 bloques, quedando 192 por bloque con 6 activos por token) orientado a código, uso agéntico con herramientas, contexto largo y visión.

El artefacto está empaquetado específicamente para NInfer-all, el fork de NInfer mantenido por iamwavecut; las builds upstream de NInfer rechazan el archivo porque la familia del modelo y los formatos `gguf_*` solo existen en NInfer-all. El motor permite ejecutarlo en una única GPU de 24 GB manteniendo los expertos enrutados en memoria host fijada (61,5 GiB) o transmitiéndolos en streaming desde el propio archivo.

Su relevancia práctica reside en que combina poda agresiva de expertos, cuantización mixta por tensor (IQ1_M, IQ2_XXS, IQ2_XS, Q5_K, Q8_0) y decodificación especulativa (DSpark) para hacer viable un modelo MoE de gran tamaño en hardware consumer, aunque con pérdida de capacidad fuera de los dominios usados para calibrar la búsqueda de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención latente y expertos compartidos; poda de expertos por bloque (192 de 384 expertos enrutados por bloque, 40 bloques) |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos enrutados por token (parámetros activos numéricos no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta por tensor: expertos enrutados en IQ1_M (44 de 80 bancos), IQ2_XXS (25) e IQ2_XS (11); expertos compartidos en Q5_K; atención latente con proyecciones de query y down Q8_0 y proyección up y salidas agrupadas Q5_K; tabla Engram en IQ4_NL (descarga separada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (librería `ninfer`, formato v3 de NInfer-all) |
| Tamano del repo | 77,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF |
| Descargas / likes | 2942 / 3 |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de DeepSeek-V4.1-Flash-1017. ISTA-DASLab aplicó poda de expertos con el método RCO, eliminando 192 de los 384 expertos enrutados de cada uno de los 40 bloques y conservando los 192 restantes con la cuantización por tensor de su build IQ2_XXS. La selección de expertos se calibró para preservar código, uso agéntico de herramientas, contexto largo y visión. Cada token activa 6 expertos, igual que en la versión original, y el modelo mantiene expertos compartidos y atención latente con proyecciones cuantizadas en Q8_0 y Q5_K.

El artefacto de WaveCut no recuantiza: conserva byte a byte los bloques ggml de cada tensor del GGUF de origen y el motor multiplica dichos bloques in situ. La decodificación especulativa se apoya en borradores DSpark (`--spec dspark`) y en drafting por búsqueda en contexto. El modelo incluye además una tabla Engram externa que se descarga por separado y que se identifica por digest; se lee desde disco y no consume memoria de GPU. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con soporte de modo de razonamiento (etiquetas think) en el motor NInfer-all.
- Generación y asistencia de código, dominio para el que se calibró la selección de expertos.
- Llamada a herramientas: las llamadas DSML se devuelven como tool calls en formato OpenAI.
- Uso agéntico multi-paso con salidas estructuradas.
- Capacidades de visión: entrada de imágenes mediante `--vision` (pipeline image-text-to-text).
- Contexto largo, preservado explícitamente durante la poda de expertos.
- Decodificación especulativa con borradores DSpark y drafting por búsqueda en contexto.
- Servidor con hasta 64 peticiones concurrentes y reutilización de prefijos de prompt.

## Casos de uso

- Asistente de código en local sobre una RTX 4090 de 24 GB: el artefacto está diseñado y probado para ejecutarse en una única GPU consumer con los expertos enrutados en memoria host fijada o en streaming desde el GGUF.
- Integración en pipelines de CI/CD para revisión y generación de parches: el modelo devuelve tool calls en formato OpenAI y salidas estructuradas, lo que facilita encadenarlo con scripts de automatización.
- Agente de programación multi-paso con acceso a herramientas: la combinación de reasoning, tool calling DSML y contexto largo permite bucles de agente con historiales extensos.
- Análisis de documentación técnica con imágenes: el soporte de visión (`--vision`) permite procesar capturas de pantalla, diagramas o errores visuales junto con texto.
- Servicio de inferencia multiusuario en una sola GPU: hasta 64 peticiones concurrentes y reutilización de prefijos de prompt reducen el coste por consulta en cargas de trabajo con system prompts compartidos.
- Despliegue en entornos con VRAM limitada: la opción de streaming de expertos desde disco y el cómputo parcial en hilos de CPU permiten ejecutar el modelo cuando ni siquiera los pesos en host fijada son viables.
- Evaluación comparativa de técnicas de cuantización y poda: el artefacto documenta la representación exacta de cada componente, útil como referencia para medir el impacto de IQ1_M/IQ2_XXS y de la poda RCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el modelo está diseñado para caber en una única GPU de 24 GB (etiqueta `rtx-4090`), manteniendo los expertos enrutados en memoria host fijada (61,5 GiB) o en streaming desde el archivo GGUF.
- GPU recomendadas: RTX 4090 (caso de referencia del autor); el contenedor `ghcr.io/iamwavecut/ninfer-all:cuda13.4` cubre GPUs recientes y `cuda12.9` está indicado para Pascal y Volta.
- Cabe en GPU consumer: sí, en una GPU de 24 GB, con requisito adicional de RAM host para los expertos fijados o de almacenamiento rápido para streaming.
- Despliegue: NInfer-all (fork de NInfer); las builds upstream de NInfer rechazan el archivo. Está disponible como binario en GitHub Releases y como imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- Almacenamiento: el repo ocupa 77,1 GB; la tabla Engram IQ4_NL es una descarga aparte y consume disco, no memoria de GPU.
- Latencia y throughput: no disponible; con expertos en host, hilos de CPU calculan parte de los expertos faltantes de cada paso de decodificación mientras la GPU copia el resto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 (este) | no disponible (MoE con 192 de 384 expertos por bloque, 6 activos) | no disponible | no disponible | MIT | Solo NInfer-all; 77,1 GB; expertos en host o streaming; 24 GB de VRAM |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | no disponible | no disponible | no disponible | MIT | Conversión del release sin podar orientado a uso general; cuantización IQ1_M |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible | Release sin poda de expertos, recomendado por ISTA-DASLab para uso general |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all | no disponible | no disponible | no disponible | MIT | Release actualizada del 14 de diciembre de 2026, con tabla Engram propia |

## Limitaciones y advertencias

- La poda del 50 % de los expertos reduce capacidad fuera de los dominios usados para calibrar la búsqueda de expertos; ISTA-DASLab recomienda los releases sin poda para uso general.
- El artefacto solo funciona con NInfer-all; las builds upstream de NInfer lo rechazan y no es compatible con vLLM, llama.cpp ni Ollama.
- Requiere descargar por separado la tabla Engram en IQ4_NL y esta debe coincidir con el digest que declara el modelo.
- El modelo está desactualizado respecto a la revisión 1214 publicada el 14 de diciembre de 2026, que tiene su propia tabla Engram.
- Las etiquetas del repositorio mencionan decodificación especulativa y drafting DSpark, funciones que dependen del motor y no del archivo de pesos.
- Uso con expertos en host o streaming implica latencia dependiente de la CPU, la RAM y el almacenamiento; no hay cifras publicadas de throughput.
- Riesgo de alucinación, sesgos y cobertura de idiomas inherentes al modelo base: no disponible en la documentación proporcionada.
- La licencia MIT permite uso comercial, pero el respaldo del código de inferencia (NInfer-all) y el mantenimiento del proyecto dependen de un único mantenedor que solicita patrocinio.
- No se publican datos de benchmarks ni de longitud de contexto, por lo que cualquier afirmación de rendimiento debe validarse empíricamente antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Release sin poda de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- DeepSeek-V4.1-Flash-1017 original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Conversión IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Release 1214 IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram de la release 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Contacto del mantenedor para patrocinio: https://selit.ski/#contact
- Referencias arXiv citadas en las etiquetas: arxiv:2604.18556, arxiv:2605.00649
