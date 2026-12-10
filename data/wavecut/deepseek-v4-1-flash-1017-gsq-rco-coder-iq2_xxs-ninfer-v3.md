# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 es un artefacto de inferencia en formato NInfer v3, publicado por WaveCut, que empaqueta una versión podada y cuantizada del modelo DeepSeek-V4.1-Flash-1017, originalmente desarrollado por DeepSeek. El punto de partida es el build "Coder" de ISTA-DASLab, que elimina 192 de los 384 expertos enrutados de cada uno de los 40 bloques del transformer, seleccionados mediante el método RCO para preservar código, uso de herramientas, contexto largo y visión. Se mantiene la cuantización por tensor del build IQ2_XXS original en los 192 expertos restantes, con seis expertos activos por token.

El artefacto está pensado para ejecutarse en una única GPU de 24 GB (por ejemplo, una RTX 4090) usando el motor NInfer-all, que coloca los expertos enrutados en memoria de host fijada (61,5 GiB) o los transmite desde el propio fichero. Incluye soporte para visión, tool calling estilo OpenAI, salida estructurada, decodificación especulativa con borradores DSpark y reutilización de prefijos de prompt. El repositorio ocupa 77,1 GB y contiene un único fichero `.ninfer` de 71,85 GiB.

La relevancia de este artefacto es doble: por un lado, demuestra que es posible servir un modelo de la familia DeepSeek-V4.1 con capacidades multimodales y de código en hardware de consumo; por otro, ilustra las técnicas de poda de expertos y cuantización mixta (GSQ, RCO, STQ) que permiten reducir drásticamente los requisitos de memoria a costa de capacidad fuera de los dominios calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención latente, expertos compartidos, Engram, torre de visión y drafter DSpark |
| Parametros totales | no disponible (repo de 77,1 GB; fichero de 71,85 GiB) |
| Parametros activos | 6 expertos enrutados por token (de 192 por bloque tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS (expertos enrutados); Q5_K (expertos compartidos, proyecciones, cabeza de salida); Q8_0 (atención latente); FP32 (router, compresores, indexadores, normas); BF16/FP16 (torre de visión); STQ trellis (drafter DSpark); IQ4_NL (tabla Engram, descarga separada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia DeepSeek-V4.1-Flash-1017. Cada uno de los 40 bloques contiene originalmente 384 expertos enrutados, de los que se activan 6 por token; el build Coder de ISTA-DASLab elimina 192 expertos por bloque mediante el método RCO, calibrado para conservar código, uso agéntico de herramientas, contexto largo y visión. Además, el modelo incorpora expertos compartidos, atención latente, módulos Engram (tabla de proyecciones separada) y una torre de visión con alineador para entrada image-text-to-text.

El artefacto de WaveCut no reentrena el modelo: conserva byte a byte los bloques ggml de cada tensor del GGUF de origen y el motor NInfer-all multiplica los bloques in situ. La cuantización es mixta y por tensor: los expertos enrutados usan IQ1_M, IQ2_XXS e IQ2_XS según el bloque y la proyección; los expertos compartidos y la cabeza de salida usan Q5_K; la atención latente usa Q8_0 en las proyecciones de query y down, y Q5_K en la up y las salidas agrupadas; el router y las matrices de hiperconexión se ensanchan a FP32 desde BF16/F16. El drafter DSpark (tres bloques `mtp.0..2`) proviene del pack Sushi STQ de beamster y usa palabras trellis STQ (`uint16`), vectores de signo Hadamard FP16 y tablas de Markov BF16. La torre de visión se toma del `mmproj` BF16 de ISTA-DASLab, con sesgos de enrutamiento de posiciones de imagen en FP32.

## Capacidades

- Generación de texto y razonamiento general, con modo de razonamiento (etiquetas think) soportado por el motor.
- Generación y edición de código, con calibración específica del proceso de poda hacia dominios de programación.
- Uso agéntico de herramientas: llamadas DSML devueltas como tool calls estilo OpenAI.
- Salida estructurada (structured output) para integración en pipelines.
- Procesamiento de imágenes: pipeline image-text-to-text con torre de visión y alineador.
- Contexto largo: el proceso de poda preserva explícitamente la capacidad de contexto largo.
- Decodificación especulativa mediante borradores DSpark (`--spec dspark`) y drafting por búsqueda en contexto.
- Hasta ocho peticiones concurrentes y reutilización de prefijos de prompt en el motor NInfer-all.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en estación de trabajo local: con una RTX 4090 de 24 GB y los expertos en host, el modelo puede autocompletar, revisar y generar código en un IDE sin depender de la nube, gracias a su calibración específica para dominios de programación.
- Agente de herramientas en pipelines de CI/CD: las llamadas DSML se devuelven como tool calls estilo OpenAI, lo que permite integrar el modelo en flujos que invocan linters, compiladores o APIs de despliegue.
- Análisis de capturas y diagramas: la torre de visión permite pasar imágenes de pantallas, diagramas de arquitectura o errores de consola y obtener explicaciones o parches de código asociados.
- Prototipado con salida estructurada: útil para extraer datos de documentos técnicos o generar JSON validable en aplicaciones internas, aprovechando el soporte de structured output del motor.
- Servicio multiusuario ligero: con hasta ocho peticiones concurrentes y reutilización de prefijos de prompt, puede atender a un pequeño equipo de desarrollo sobre una sola GPU.
- Investigación sobre poda de expertos y cuantización mixta: el artefacto sirve como referencia reproducible para estudiar el impacto de eliminar el 50 % de los expertos enrutados y de combinar IQ1_M, IQ2_XXS e IQ2_XS en un mismo modelo.
- Despliegue con decodificación especulativa: el drafter DSpark permite acelerar la generación en entornos con latencia crítica, manteniendo los tokens de la decodificación normal tras la verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB es el objetivo declarado del artefacto (una única GPU de 24 GB), con los expertos enrutados en memoria de host fijada (61,5 GiB) o transmitidos desde el fichero.
- GPU recomendadas: RTX 4090 (24 GB) como plataforma de referencia del autor; no se especifican otras.
- Cabe en GPU de consumo: sí, en RTX 4090 según el autor; el resto de la memoria se cubre con RAM del sistema.
- Opciones de despliegue: exclusivamente el motor NInfer-all (rama `master` de iamwavecut/ninfer-all); los builds estándar de NInfer rechazan este fichero. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona que, con expertos en host, los hilos de CPU calculan parte de los expertos faltantes de cada llamada de decodificación mientras la GPU copia el resto.
- Almacenamiento: 77,1 GB para el repositorio y 71,85 GiB para el fichero `.ninfer`; la tabla Engram se descarga aparte y ocupa disco, no VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 | no disponible (MoE, 6 activos) | no disponible | IQ1_M/IQ2_XXS/IQ2_XS/Q5_K/Q8_0/FP32 | MIT | NInfer-all |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF | no disponible (MoE, 6 activos) | no disponible | IQ2_XXS por tensor | no disponible | GGUF |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (sin podar) | no disponible (MoE, 6 activos) | no disponible | GSQ-RCO | no disponible | GGUF |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3 | no disponible (MoE, 6 activos) | no disponible | IQ1_M | MIT | NInfer-all |

## Limitaciones y advertencias

- La poda elimina el 50 % de los expertos enrutados; ISTA-DASLab advierte de que esto reduce capacidad fuera de los dominios sobre los que se calibró la búsqueda de expertos y recomienda los releases sin podar para uso general.
- El artefacto solo funciona con NInfer-all; los builds estándar de NInfer lo rechazan porque la familia de modelo y los formatos `gguf_*` solo existen en esa rama.
- Requiere descargar por separado la tabla Engram (IQ4_NL), que ocupa disco adicional; no hay tabla mayor disponible para este modelo en NInfer-all.
- El drafter DSpark está entrenado para el modelo sin podar; la verificación mantiene los tokens de la decodificación normal, pero la aceleración puede no ser óptima.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, aunque el proceso de poda declara preservar la capacidad de contexto largo.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los artefactos de los que deriva (ISTA-DASLab, beamster).
- El autor solicita patrocinio para costear las GPU de NInfer-all; el proyecto depende de una sola persona, lo que supone un riesgo de mantenimiento para producción.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Modelo base (GGUF podado): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Release sin podar de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Artefacto IQ1_M de NInfer: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Pack Sushi STQ de beamster: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
- Papers referenciados en tags: arXiv:2604.18556, arXiv:2605.00649
