# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen. Esta ficha cubre el artefacto concreto `WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all`, una conversion en formato GGUF de la cuantizacion dinamica UD-IQ4_XS de Unsloth, preparada especificamente para el motor de inferencia NInfer-all (fork de NInfer mantenido por iamwavecut).

El artefacto combina pesos cuantizados de precision mixta (IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 segun el tensor) con la torre de vision en BF16 y el bloque MTP (multi-token prediction) actualizado el 7 de diciembre de 2026, lo que permite decodificacion especulativa con borradores generados por el propio modelo. Su relevancia practica es que cabe en una GPU de consumo como la RTX 3090 (tag explicito del repositorio), con un repositorio de 21,6 GB y mas de 128.000 descargas acumuladas.

La arquitectura destaca por ser hibrida: 40 capas, de las cuales 30 son Gated DeltaNet (atencion lineal recurrente) y 10 son atencion dispersa QSA, con 256 expertos enrutados por capa (8 activos mas un experto compartido), embeddings de n-gramas con hashing y torre de vision, lo que lo convierte en un modelo multimodal image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa con 8 activos + experto compartido, embeddings de n-gramas con hashing, torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (gate y up de expertos), Q4_K (down de expertos), Q5_K (query/key/value/gate de GDN, tabla de tokens, bloque MTP), Q6_K (cabeza de salida, cabeza de propuesta), Q8_0 (expertos compartidos, proyecciones QSA, salida y proyecciones a/b de GDN, matrices de hiperconexion), BF16 (routers, indexador, torre de vision, controles GDN), FP32 (dt_bias, A_log) |
| Idiomas soportados | no disponible (la cabeza de propuesta incluye 1.024 tokens rusos frecuentes en el corpus de ranking) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; torre de vision como `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 35B con 40 capas que alternan dos mecanismos de atencion: 30 capas de Gated DeltaNet (una forma de atencion lineal recurrente con estado) y 10 capas de atencion dispersa QSA. Cada capa enruta cada token entre 256 expertos, activando 8 mas un experto compartido, lo que mantiene el coste de inferencia en el entorno de los 3B de parametros activos. Ademas incorpora un modulo de embeddings de n-gramas con hashing, una torre de vision para entrada multimodal (imagen y video) y un bloque MTP (multi-token prediction) con su propia cabeza de propuesta.

En este artefacto concreto, los pesos proceden de la cuantizacion dinamica UD-IQ4_XS de Unsloth y se han reorganizado para NInfer-all: cada tensor conserva los bloques ggml del GGUF original byte a byte, salvo las matrices de hiperconexion almacenadas como Q6_K/Q5_K, que se recuantizan a Q8_0; los routers se conservan en BF16 (exactos desde los F32 originales), los expertos se ordenan por experto (un rango contiguo de bytes por experto) y la cabeza de propuesta usa 131.072 filas de la cabeza de salida en sus bloques Q6_K. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia (revision `400b9113` de Unsloth). No se dispone de datos sobre el corpus de entrenamiento, numero de tokens, ni sobre uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con razonamiento y conocimiento general propio de un modelo de 35B.
- Entrada multimodal image-text-to-text: la torre de vision procesa imagenes y video (se incluyen las configuraciones de preprocesado de ambos).
- Decodificacion especulativa nativa mediante el bloque MTP y la cabeza de propuesta (131.072 filas de la cabeza de salida), que permite proponer varios tokens por paso y verificar con la cabeza completa.
- Eficiencia computacional gracias al MoE (8 de 256 expertos activos) y a las 30 capas Gated DeltaNet de coste lineal en longitud de secuencia.
- Capacidad multilingue: no documentada de forma oficial; la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura relevante del ruso en el corpus de ranking.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con la torre de vision en BF16 (0,9 GB) y el modelo cuantizado en formato GGUF, se puede desplegar en una RTX 3090 para tareas de descripcion de imagenes, extraccion de informacion de capturas y preguntas sobre documentos escaneados sin depender de servicios en la nube.
- Generacion de codigo asistida con ventana eficiente: las 30 capas Gated DeltaNet reducen el coste de secuencias largas, lo que lo hace adecuado para autocompletar sobre ficheros extensos en editores integrados (LSP, plugins de IDE) ejecutados en hardware local.
- Procesado de video y transcripcion visual: el preprocesador de video incluido permite extraer resumenes de clips o generar descripciones temporales en pipelines offline, aprovechando los 3B activos para throughput alto.
- Investigacion en cuantizacion y motores de inferencia: el artefacto conserva cada bloque ggml byte a byte y documenta las recuantizaciones de hiperconexion, lo que sirve como referencia reproducible para estudiar precision mixta en modelos MoE hibridos.
- Evaluacion de decodificacion especulativa: el bloque MTP actualizado y la cabeza de propuesta permiten medir ganancias de throughput al generar borradores frente a la verificacion con la cabeza completa, en un entorno que cabe en una sola GPU.
- Atencion al cliente o chat multi-turno con imagenes: el pipeline image-text-to-text permite a un agente gestionar conversaciones donde el usuario adjunta imagenes; la cuantizacion reduce el coste por replica en despliegues self-hosted con licencia Apache 2.0.
- Docencia y experimentacion: al ser un formato GGUF de 21,6 GB con licencia permisiva, es una opcion practica para universidades que quieran estudiar MoE hibridos y fusionar vision y lenguaje en hardware de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 21,6 GB, de los cuales aproximadamente 0,9 GB corresponden a la torre de vision en BF16; el texto cuantizado en precision mixta ronda los 20 GB, de modo que se necesita una GPU con 24 GB o mas para cargarlo completo, con margen para el contexto y el estado KV/GDN.
- GPU recomendadas: el autor etiqueta explicitamente `rtx-3090` (24 GB). La documentacion de NInfer-all menciona imagenes Docker `cuda13.4` y `cuda12.9` para GPUs Pascal y Volta, por lo que se dirigen a GPUs de datacenter y consumo recientes, si bien no se detallan modelos concretos como A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090 y equivalentes de esa clase). No cabe en GPUs de 16 GB sin reduce el contexto o recurrir a offload, que no esta documentado.
- Opciones de despliegue: motor NInfer-all (fork de iamwavecut/ninfer, rama master), con binarios en GitHub releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. Las builds stock de NInfer rechazan el archivo; el autor indica que no hay soporte para vLLM, llama.cpp, Ollama ni TGI en este artefacto.
- Latencia y throughput estimados: no disponible; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | 35B totales / ~3B activos, multimodal | no disponible | Benchmark no disponible | Apache 2.0 | HF (formato NInfer GGUF, 21,6 GB) |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | Benchmark no disponible | Apache 2.0 | HF (formato GGUF estandar) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Benchmark no disponible | Apache 2.0 | HF (pesos originales) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia clave entre las tres variantes es el formato y el motor: el original de Qwen es la referencia en pesos sin cuantizar, el de Unsloth es la cuantizacion UD-IQ4_XS en GGUF compatible con el ecosistema llama.cpp, y el de WaveCut esta repaquetado para NInfer-all con MTP añadido y decodificacion especulativa.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds stock de NInfer rechazan el archivo; debera usarse la rama master de iamwavecut/ninfer-all (commit `e626020593` o posterior), con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` en Pascal/Volta).
- Bloque MTP actualizado el 7 de diciembre de 2026: las descargas anteriores contienen el bloque antiguo; hay que volver a descargar el archivo. Ademas, las caches de contexto en disco o perfiles de expertos grabados con la version antigua no son reutilizables.
- Riesgo de alucinacion propio de un modelo generativo de 35B, no medido en la informacion disponible.
- Sesgos conocidos: no documentados; el corpus de entrenamiento no se detalla.
- Idiomas: no se documenta el conjunto de idiomas soportados; solo se indica que la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que no garantiza cobertura uniforme del ruso en el resto de tareas.
- Contexto: no se ha publicado la longitud de contexto soportada, lo que impide planificar despliegues con ventanas muy largas.
- Licencia Apache 2.0 permisiva para uso comercial, pero las condiciones del fork NInfer-all y de la cuantizacion de Unsloth deberian revisarse por separado.
- El autor solicita patrocinio para financiar el alquiler de GPU con el que mantiene NInfer-all; la continuidad del proyecto depende de ese apoyo, un riesgo de mantenimiento a considerar en produccion.
- El modelo base es Qwen4-35B-A3B; cualquier limitacion documentada por el equipo Qwen en la model card original aplica igualmente aqui.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de Qwen con el MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de NInfer-all que soporta el archivo: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Motor NInfer original (sin soporte para este archivo): https://github.com/Neroued/ninfer
- Contacto para patrocinio del autor: https://selit.ski/#contact
