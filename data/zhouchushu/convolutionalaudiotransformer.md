# zhouchushu/ConvolutionalAudioTransformer

## Resumen

Convolutional Audio Transformer (CAT) es un codificador de audio de propósito general preentrenado sobre AudioSet, desarrollado por Bing Han, Chushu Zhou, Chenda Li, Wangyou Zhang y Yanmin Qian. No es un modelo generativo ni un sistema de reconocimiento de voz: su función es producir representaciones vectoriales de audio (embeddings de 768 dimensiones) que sirven como base para tareas downstream como clasificación de eventos sonoros, reconocimiento de comandos o etiquetado de escenas acústicas.

La innovación principal es la combinación de patch embeddings multirresolución con una regularización externa: las representaciones intermedias del estudiante se alinean con los embeddings de un profesor CLAP congelado. Esta señal de supervisión adicional, junto con el preentrenamiento auto-supervisado, permite que dos variantes compactas (91M y 98M parámetros, 11 y 12 capas) alcancen resultados competitivos en benchmarks de audio tras un fine-tuning supervisado.

El modelo se distribuye como checkpoints de Fairseq (`.pt`) para extracción de características, probing lineal congelado e inicialización de fine-tuning. Con licencia Apache 2.0 y un tamaño de repositorio de 1,6 GB, está pensado para investigadores que necesiten un encoder de audio ligero y reutilizable, no para despliegues de inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con patch embeddings multirresolucion (Convolutional Audio Transformer) |
| Parametros totales | 91M (CAT-11L) / 98M (CAT-12L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; el ejemplo de la model card procesa hasta 1.024 frames log-Mel (aprox. 10 s a 16 kHz con frame_shift de 10 ms) |
| Tipos de cuantizacion | no disponible (solo se publican checkpoints Fairseq en punto flotante) |
| Idiomas soportados | no disponible (modelo de audio, no de texto; el entrenamiento en AudioSet cubre eventos sonoros y habla de forma generica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoints de preentrenamiento Fairseq con pesos y configuracion, sin estado del optimizador) |

## Arquitectura y entrenamiento

CAT es un transformer de vision adaptado al audio: la entrada son frames log-Mel de 128 bins que se tratan como una "imagen" y se dividen en parches mediante patch embeddings multirresolución. Sobre esa secuencia de tokens opera un encoder transformer de 11 o 12 capas que produce tokens de 768 dimensiones; el embedding a nivel de clip se obtiene promediando los tokens de parche.

El preentrenamiento es auto-supervisado sobre AudioSet y se complementa con una regularización de representación externa: las representaciones intermedias del estudiante se alinean con los embeddings de un profesor CLAP congelado. Ambos checkpoints se entrenaron durante 400.000 actualizaciones. La model card no detalla el número exacto de tokens de audio vistos, la composición del dataset más allá de AudioSet ni si se aplicaron etapas de RLHF o DPO (no aplicables a un encoder de este tipo).

## Capacidades

- Extracción de características de audio: genera tokens de parche y un embedding de clip de 768 dimensiones a partir de log-Mel de 128 bins.
- Clasificación de eventos sonoros tras fine-tuning supervisado (AudioSet, ESC-50).
- Reconocimiento de comandos de voz tras fine-tuning (Speech Commands v2).
- Evaluación con probing lineal congelado en tareas EVAR (nueve tareas).
- Inicialización de fine-tuning downstream para tareas de audio.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio generativo).

## Casos de uso

- Clasificación de eventos sonoros en producción: fine-tuning sobre AudioSet o un dataset propio para etiquetar clips de audio en pipelines de monitorización acústica, aprovechando los 91M-98M parámetros para inferencia ligera.
- Detección de comandos de voz en dispositivos embebidos: el tamaño reducido del encoder permite integrarlo en sistemas de wake-word o control por voz tras un fine-tuning específico.
- Etiquetado automático de archivos de audio: extracción de embeddings de 768 dimensiones para agrupar o indexar grandes colecciones de audio por similitud semántica.
- Búsqueda y recuperación de audio por contenido: usar los embeddings de clip como índice vectorial para recuperación por similitud entre fragmentos de audio.
- Preprocesamiento para modelos multimodales: servir como encoder de audio congelado en arquitecturas que necesiten una representación compacta de la señal acústica.
- Investigación en aprendizaje auto-supervisado de audio: punto de partida reproducible (recetas y código en GitHub) para experimentos de probing lineal y comparación de estrategias de regularización externa.
- Clasificación de escenas acústicas y monitorización ambiental: fine-tuning sobre datasets de escenas para tareas de vigilancia o análisis de entornos.

## Benchmarks y rendimiento

Resultados del paper con fine-tuning supervisado inicializado desde los checkpoints preentrenados. AudioSet en mAP (%) y ESC-50 / Speech Commands v2 en accuracy (%). Media e intervalo de confianza al 95 % sobre seis ejecuciones.

| Modelo | AS-2M | AS-20K | ESC-50 | Speech Commands v2 |
|---|---:|---:|---:|---:|
| CAT-11L | 50,16 ± 0,07 | 47,69 ± 0,09 | 98,48 ± 0,09 | 98,36 ± 0,09 |
| CAT-12L | 50,35 ± 0,09 | 47,76 ± 0,09 | 98,58 ± 0,08 | 98,33 ± 0,07 |

CAT-12L alcanza además un 73,5 % de accuracy media en probing lineal sobre las nueve tareas EVAR. No se proporcionan comparaciones directas con otros encoders en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 91M-98M parámetros en punto flotante, el peso de los pesos ronda los 0,4 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para extracción de características en lotes pequeños; A100 o H100 no son necesarias para inferencia, solo para reentrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: Fairseq (librería oficial del checkpoint), con el módulo `examples/cat` del repositorio; no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otros encoders de audio en la información disponible. Los modelos comparables habituales en esta categoría (wav2vec 2.0, HuBERT, BEATs, AST) no aparecen referenciados en la model card, por lo que no se ofrece tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Es un encoder de características, no un modelo generativo: no produce texto ni responde a instrucciones.
- El preentrenamiento se limita a AudioSet; el rendimiento fuera de esa distribución (audio médico, música, entornos muy ruidosos) no está documentado.
- Los benchmarks reportados corresponden a fine-tuning supervisado con seis ejecuciones; no hay datos de robustez ante dominio desplazado.
- No se documentan sesgos específicos, pero AudioSet tiene desequilibrios conocidos de clases y procedencia geográfica que pueden propagarse.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Dependencia de Fairseq y de un módulo de usuario (`examples/cat`) para cargar el checkpoint, lo que complica la integración en stacks modernos.
- El ejemplo de la model card limita la entrada a 1.024 frames; el comportamiento con audios más largos no está documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/zhouchushu/ConvolutionalAudioTransformer
- Repositorio de código y recetas: https://github.com/realzhouchushu/CAT
- Paper (PDF): https://github.com/realzhouchushu/CAT/blob/main/paper/main_v3.pdf
- Instrucciones de instalación del encoder: https://github.com/realzhouchushu/CAT#installation
- Configuración de probing lineal EVAR: https://github.com/realzhouchushu/CAT#evar-linear-probing
