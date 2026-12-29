# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3 es un artefacto de inferencia empaquetado para NInfer de un modelo cuantizado de la familia Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros totales y unos 6.000 millones activos por token, desarrollado originalmente en el ecosistema Qwen y cuantizado por ISTA-DASLab bajo el esquema GSQ-RCO. El paquete lo produce el usuario WaveCut a partir del GGUF de ISTA-DASLab, conservando los bloques de cuantizacion ggml por tensor y activando una precision media de 3,50 bits por peso en los pesos del transformer.

El modelo resuelve el problema de ejecutar un MoE de gran tamano con capacidades multimodales (imagen y texto, con torre de vision) en hardware de consumo y estaciones de trabajo: GPUs RTX 3090, RTX 5090 o RTX Pro 6000, segun las etiquetas del repositorio. Su relevancia actual radica en la combinacion de cuantizacion extrema IQ3_S con decodificacion especulativa incorporada (bloque MTP y borrador DFlash2) y con hasta 64 peticiones concurrentes en el motor NInfer, lo que permite despliegues locales con throughput utilizable.

El repositorio ocupa 58,2 GB, esta bajo licencia qwen-community-license-1.0 y exige obligatoriamente el fork NInfer-all (rama master), ya que las versiones estandar de NInfer rechazan esta familia de formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 48 capas (36 Gated DeltaNet y 12 de atencion dispersa QSA), 512 expertos enrutados por capa con 10 activos por token, mas expertos compartidos; torre de vision de 27 bloques de ancho 1152 |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0, BF16/FP32; media de 3,50 bits por peso (IQ3_S como variante de release) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | GGUF adaptado a NInfer v3 (bloques ggml por tensor); torre de vision en `mmproj-Qwen3.8-Flash-Next-BF16.gguf` (BF16, 0,9 GB) |

## Arquitectura y entrenamiento

La arquitectura usa 125B parametros en una mezcla de expertos con 48 capas y 512 expertos enrutados por capa, de los que 10 se activan por token, con expertos compartidos adicionales. El backbone es hibrido: 36 capas de Gated DeltaNet (GDN, atencion lineal de estado recurrente) y 12 capas de atencion dispersa QSA, combinacion orientada a reducir el coste del mecanismo de atencion en contextos largos. El enrutador se mantiene en BF16 y las proyecciones de hiper-conexion se re-cuantizan de BF16 a Q8_0.

Los datos de entrenamiento (numero de tokens, composicion del dataset, procesos de RLHF o DPO) no estan disponibles en la informacion proporcionada. Como innovaciones tecnicas destacables, el artefacto incluye el bloque MTP (multi-token prediction) y el borrador DFlash2 de incoai para decodificacion especulativa, que NInfer activa por defecto cuando hay expertos en host salvo que se sobrescriba con `--spec`. Ademas, el GGUF asigna un tipo de cuantizacion por tensor y el motor multiplica directamente los bloques en su sitio, sin descomprimir. La cuantizacion varia por capa y proyeccion: gate/up usa IQ2_S (20 capas), IQ3_XXS (17), IQ3_S (10) e IQ4_XS (1); down usa IQ4_NL (39 capas) y Q2_0 (9).

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala con solo ~6B parametros activos.
- Comprension de imagenes y video: pipeline image-text-to-text con torre de vision Qwen3.5/3.6 de 27 bloques y fusion 2x2 de parches a la resolucion de 2560 del modelo de texto; incluye los preprocesadores de imagen y video del checkpoint.
- Decodificacion especulativa nativa mediante MTP y DFlash2, que acelera la generacion en NInfer-all.
- Servicio concurrente de hasta 64 peticiones con reutilizacion de prefijo de prompt y salida estructurada (structured output).
- Componente n-gram publicado por separado (tabla de hashes con filas IQ4_NL verificadas por SHA-256), util para tecnicas de n-gram buscada o especulacion.
- Soporte multilingue: no disponible (no se declara lista de idiomas).
- Tool calling y comportamiento de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa imagenes de capturas o productos adjuntas a la conversacion y responde en texto; la concurrencia de hasta 64 peticiones y la reutilizacion de prefijo permiten servir sesiones multi-turno con coste compartido de contexto.
- Analisis de documentos con imagenes: extraccion y descripcion de contenido de graficos o tablas escaneados usando la torre de vision + el bloque de texto, con salida estructurada para integrarla en pipelines de datos.
- Despliegue local de un MoE grande en estacion de trabajo: con cuantizacion IQ3_S (~3,5 bits por peso) y decodificacion especulativa DFlash2, un equipo con RTX 5090 o RTX Pro 6000 puede servir generation de larga duracion sin GPU de centro de datos.
- Generacion de codigo y razonamiento en entornos aislados: para equipos que no pueden enviar datos a APIs externas, el modelo puede actuar como asistente local con NInfer-all en contenedor Docker (cuda13.4).
- Evaluacion de cuantizaciones: este artefacto sirve como referencia reproducible para medir el impacto de IQ3_S frente a otras variantes del GSQ-RCO card y frente a cuantizaciones de mayor precision.
- Prototipado de agentes multimodales con salida estructurada: la combinacion de reutilizacion de prefijo y structured output permite construir bucles de razonamiento multi-paso donde el modelo devuelve JSON validado.
- Investigacion de atencion hibrida: revisar como bahavior de las 36 capas GDN y 12 QSA afecta al procesamiento de video, dado que el repo incluye las configuraciones de preprocesado de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 58,2 GB, lo que indica que la inferencia completa (pesos cuantizados + torre de vision BF16 de 0,9 GB + bloque MTP) requiere del orden de 58 GB de VRAM o una combinacion de VRAM y memoria de host.
- GPUs objetivo declaradas en tags: RTX 3090, RTX 5090 y RTX Pro 6000. Con 24 GB (RTX 3090/5090) no cabe el modelo completo y es necesario descargar expertos a memoria de host ("host experts"); RTX Pro 6000 (96 GB) permite mantenerlo integro en VRAM.
- No cabe en GPUs de consumo de 8-16 GB.
- Despliegue: exclusivamente NInfer-all (rama master, commit `5395ec30b` o posterior); imagenes de Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal/Volta). Las builds estandar de NInfer rechazan estos ficheros. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; a aceleracion mediante DFlash2 y hasta 64 peticiones concurrentes con reutilizacion de prefijo.
- Requisito adicional: tabla n-gram publicada aparte (`WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all`), necesaria si se usa el componente n-gram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Motor |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3 | 125B totales, ~6B activos | No disponible | GGUF IQ3_S ~3,5 bits/peso + vision BF16 | qwen-community-license-1.0 | NInfer-all (fork) |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 125B totales, ~6B activos | No disponible | GGUF GSQ-RCO (IQ3_S como recomendado) | No disponible | NInfer / llama.cpp (segun GGUF) |
| Qwen3.5/3.6 (familia base del tower de vision) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa; los modelos comparables mostrados son la variante de ISTA-DASLab de la que deriva el artefacto y la familia Qwen3.5/3.6 referenciada en la torre de vision.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos en la documentacion disponible.
- Riesgo de alucinacion: no se cuantifica; al ser un MoE cuantizado a ~3,5 bits/peso, es razonable esperar mayor degradacion en tareas de precision frente a BF16, aunque no se han publicado evaluaciones formales.
- Limitacion de contexto: la longitud maxima de contexto no se indica; las 36 capas Gated DeltaNet sugieren soporte de contextos largos, pero no hay cifra oficial.
- Idioma: el repositorio no declara los idiomas soportados.
- Licencia: qwen-community-license-1.0 (etiquetada como "other" en el repo). Es una licencia comunitaria con terminos adicionales; debe revisarse el archivo LICENSE antes de uso comercial.
- Dependencia critica de motor: solo funciona con NInfer-all (fork de iamwavecut/ninfer-all), no con NInfer upstream ni con llama.cpp/Ollama/vLLM. Requiere construir la rama master desde el commit `5395ec30b` o posterior.
- El componente n-gram no esta en el archivo; hay que descargar la tabla aparte y verificar el hash SHA-256 (`dd55c289...6cc3`).
- Las proyecciones de hiper-conexion se re-cuantizan a Q8_0 frente al BF16 del GGUF original; minima perdida adicional, pero es una modificacion respecto a la base.
- En GPUs de 24 GB el modelo no cabe: es obligatorio descargar expertos a host, lo que reduce throughput de forma no cuantificada.
- No hay evidencia publicada de tool calling ni de comportamiento agentico; no asumir estas capacidades en produccion sin validarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork requerido): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit minimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Contacto/sponsorship: https://selit.ski/#contact
- Paper de referencia arXiv:2604.18556 (segun tags)
- Paper de referencia arXiv:2605.00649 (segun tags)
