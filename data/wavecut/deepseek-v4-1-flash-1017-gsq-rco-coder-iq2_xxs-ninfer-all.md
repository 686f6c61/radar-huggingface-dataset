# WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all es un artefacto cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario WaveCut para el motor de inferencia NInfer-all. Se trata de una variante con poda de expertos (expert pruning) realizada por ISTA-DASLab sobre la arquitectura MoE original de DeepSeek: en cada uno de los 40 bloques se eliminaron 192 de los 384 expertos enrutados, conservando los mas relevantes para codigo, uso de herramientas, contexto largo y vision mediante el metodo RCO. El resultado es un modelo de arquitectura Mixture-of-Experts especializado en tareas de programacion y agentes, con cuantizacion mixta IQ2_XXS/IQ1_M/IQ2_XS en los expertos y Q5_K/Q8_0 en las proyecciones de atencion latente.

El artefacto esta disenado para ejecutarse en una unica GPU de 24 GB (como una RTX 4090) manteniendo los expertos enrutados en memoria de host fijada (61,5 GiB) o en streaming desde el archivo, lo que permite servir el modelo en hardware de consumo con latencia gestionada por CPU y GPU en paralelo. Incluye soporte para hasta 64 peticiones concurrentes, reutilizacion de prefijos de prompt, razonamiento, llamadas a herramientas DSML convertidas a formato OpenAI, salida estructurada, entrada de imagenes y decodificacion especulativa mediante DSpark.

Su relevancia actual radica en que demuestra que un modelo MoE de gran escala puede ejecutarse en GPUs de consumo con tecnicas de cuantizacion agresiva, poda estructurada de expertos y gestion hibrida de memoria. No obstante, el modelo base original de DeepSeek es anterior a la actualizacion del 14 de diciembre de 2026, y existe una version mas reciente (1214) publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion latente y vision, basada en DeepSeek-V4.1-Flash-1017; 40 bloques con 192 expertos enrutados tras poda (de 384 originales) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | 6 expertos activos por token (segun la model card del autor) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta: expertos enrutados en IQ1_M (44 de 80 bancos), IQ2_XXS (25) e IQ2_XS (11); expertos compartidos en Q5_K; atencion latente en Q8_0 y Q5_K |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (conserva los bloques ggml originales byte a byte, multiplicados en su lugar por el motor) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixture-of-Experts (MoE) de DeepSeek-V4.1-Flash-1017, con 40 bloques y 384 expertos enrutados por bloque en el modelo original. ISTA-DASLab aplico una poda de expertos guiada por RCO que elimino la mitad (192) de los expertos enrutados de cada bloque, seleccionando los que preservaban capacidades de codigo, uso de herramientas agentico, contexto largo y vision. Tras la poda, cada token activa 6 expertos, una arquitectura dispersa que reduce el coste computacional frente a un modelo denso equivalente.

La cuantizacion es mixta y por tensor: los expertos enrutados conservan los bloques ggml del build IQ2_XXS original con tipos IQ1_M, IQ2_XXS e IQ2_XS; los expertos compartidos usan Q5_K; las proyecciones de atencion latente usan Q8_0 (query y down-projection) y Q5_K (up-projection y proyecciones de salida agrupadas). El artefacto no modifica los bloques ggml, sino que el motor NInfer-all los multiplica directamente in situ.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Si se menciona que el modelo soporta decodificacion especulativa mediante DSpark y context-lookup drafting, y que la atencion es de tipo latente (latent attention) con proyecciones cuantizadas de forma diferenciada. Tambien se indica que el modelo DeepSeek-V4.1-Flash-1017 base fue actualizado el 14 de diciembre de 2026, y que esta version del artefacto (1017) es anterior a la release 1214.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, incluyendo modo de razonamiento (thinking mode) con etiquetas think.
- Generacion de codigo especializada (build Coder), orientada a tareas de programacion y agentes automatizados de desarrollo.
- Llamadas a herramientas (tool calling): las llamadas DSML se devuelven como tool calls en formato OpenAI.
- Soporte de agentes y razonamiento multi-paso con reutilizacion de prefijos de prompt.
- Capacidad multimodal de texto e imagen (pipeline image-text-to-text): procesamiento de imagenes mediante el flag `--vision`.
- Salida estructurada (structured output) para generacion con esquemas JSON u otros formatos.
- Procesamiento de contexto largo (segun el diseno del modelo base y su seleccion de expertos orientada a long context).
- Decodificacion especulativa con DSpark (`--spec dspark`) y context-lookup drafting para reducir latencia.
- Hasta 64 peticiones concurrentes en un solo GPU de 24 GB.

## Casos de uso

- Servicio de asistencia al desarrollo en una RTX 4090: el modelo cabe en 24 GB con expertos en memoria de host fijada (61,5 GiB) y sirve hasta 64 peticiones concurrentes, lo que permite desplegar un asistente de codigo local para un equipo pequeno sin GPUs de datacenter.
- Generacion y revision de codigo en pipelines de CI/CD: con soporte de tool calling y salida estructurada, el modelo puede integrarse en un pipeline que examine pull requests, sugiera correcciones y emita resultados en JSON para ser consumidos por el sistema de integracion.
- Agentes automatizados de programacion multi-paso: la combinacion de llamadas a herramientas, razonamiento con etiquetas think y reutilizacion de prefijos de prompt permite construir agentes que ejecutan tareas complejas de varios pasos sobre repositorios.
- Analisis de capturas de pantalla y diagramas tecnicos: el flag `--vision` permite pasar imagenes junto con texto, util para generar codigo a partir de capturas de errores, diagramas de arquitectura o especificaciones en imagen.
- Atencion al cliente tecnica con contexto largo: el modelo puede gestionar conversaciones multi-turno extensas y reutilizar el prefijo del prompt entre peticiones, reduciendo el coste de prompt largo en un servidor dedicado.
- Prototipado rapido en entornos de investigacion con GPU unica: investigadores con una RTX 4090 pueden evaluar un MoE de gran escala con cuantizacion agresiva sin recurrir a clusters, usando el streaming de expertos desde disco o memoria fijada.
- Generacion de codigo en produccion con baja latencia: la decodificacion especulativa DSpark y el context-lookup drafting son mecanismos para reducir el tiempo por token en tareas de generacion repetitiva o de codigo estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del artefacto no incluye tablas de MMLU, HumanEval, GSM8K u otras metricas comparativas. La model card menciona que la poda de expertos tiene coste de capacidad fuera de los dominios calibrados, pero no cuantifica la perdida.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GB de VRAM en una GPU unica, con los expertos enrutados almacenados en memoria de host fijada (61,5 GiB) o en streaming desde el archivo GGUF (77,1 GB de repositorio). El modelo esta disenado para caber en una GPU de 24 GB.
- GPU recomendadas: RTX 4090 (mencionada explicitamente en los tags y la model card como objetivo de 24 GB). No se mencionan A100, H100 ni otras GPUs de datacenter, aunque tecnicamente podrian usar el mismo formato si el motor NInfer-all lo soporta.
- Cabe en GPU de consumo: si, en modelos de 24 GB como la RTX 4090. El Docker de NInfer-all tiene imagenes CUDA 13.4 y CUDA 12.9 para Pascal y Volta, lo que sugiere soporte para GPUs mas antiguas, aunque la VRAM minima no se detalla.
- Opciones de despliegue: exclusivamente NInfer-all, un fork de NInfer de iamwavecut. El motor stock NInfer rechaza el archivo porque la familia del modelo y los formatos `gguf_*` solo existen en NInfer-all. Se puede usar desde sus releases de GitHub o mediante el contenedor Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (CUDA 12.9 para Pascal y Volta). No se menciona soporte para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card indica que los hilos de CPU calculan una parte de los expertos faltantes de cada llamada de decodificacion mientras la GPU copia el resto, pero no da cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all (este) | No disponible; 6 expertos activos por token, 40 bloques x 192 expertos | No disponible | Mixta IQ1_M/IQ2_XXS/IQ2_XS + Q5_K/Q8_0 en GGUF | MIT | Hugging Face, motor NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | No disponible | No disponible | IQ1_M (un build de menor precision, segun el autor) | No disponible en la informacion | Hugging Face, motor NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all | No disponible | No disponible | IQ1_M | No disponible en la informacion | Hugging Face, release mas reciente del autor (14 de diciembre de 2026) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | No disponible; sin poda de expertos (384 por bloque) | No disponible | GGUF por tensor | No disponible en la informacion | Hugging Face; recomendado por ISTA-DASLab para uso general |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF | No disponible; build Coder con poda | No disponible | GGUF por tensor | No disponible en la informacion | Modelo base de este artefacto en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo original de DeepSeek en Hugging Face |

No se dispone de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de 192 de los 384 expertos enrutados por bloque tiene un coste de capacidad fuera de los dominios sobre los que se calibro la busqueda de expertos. ISTA-DASLab recomienda las releases sin poda para uso general.
- El modelo esta disenado y probado solo para NInfer-all. NInfer estandar rechaza el archivo porque la familia y los formatos `gguf_*` solo existen en el fork. No hay soporte documentado para llama.cpp, vLLM, Ollama u otros motores.
- Requiere descargar por separado la tabla Engram (WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all); ademas, la tabla ocupa espacio en disco, no en VRAM.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, cobertura de idiomas ni tamano de contexto, por lo que estos aspectos deben evaluarse empiricamente antes de usar en produccion.
- El modelo DeepSeek-V4.1-Flash-1017 fue actualizado el 14 de diciembre de 2026. Este artefacto corresponde a la version 1017 anterior; la release mas reciente del autor es WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all, con su propia tabla Engram.
- La licencia MIT del artefacto puede no reflejar las restricciones del modelo base original de DeepSeek, cuya licencia no esta disponible en la informacion proporcionada; debe verificarse antes de un uso comercial.
- El despliegue depende de un fork mantenido por un solo individuo (iamwavecut), que solicita patrocinio para costear las GPU de alquiler. Esto introduce un riesgo de mantenimiento a medio plazo.
- El rendimiento en tareas fuera de codigo, agentes, contexto largo y vision no esta validado por el autor; la seleccion de expertos se optimizo para esos dominios.

## Enlaces

- Hugging Face (artefacto actual): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Modelo base (Coder GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Release sin poda de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Conversion IQ1_M de NInfer: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram (IQ4_NL): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Release 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram de la release 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Motor NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Motor NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Papers citados en los tags: arxiv:2604.18556 y arxiv:2605.00649
