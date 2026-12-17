# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all

## Resumen

WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all es un artefacto de inferencia en formato GGUF cuantizado a Q8_0 del modelo Qwen4-35B-A3B, un mixture of experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. El modelo original lo desarrolla Qwen y la cuantizacion GGUF procede de Unsloth; este repositorio, mantenido por WaveCut, lo empaqueta especificamente para NInfer-all, un fork del motor de inferencia NInfer.

La relevancia de este artefacto radica en que preserva los bloques ggml Q8_0 byte a byte de cada tensor y los multiplica en su sitio dentro del motor, lo que permite ejecutar un MoE multimodal de 35B con un consumo de memoria muy inferior al de los pesos en BF16. Incluye la torre de vision, el bloque MTP (multi-token prediction) con su cabeza de propuesta y una tabla de n-gramas externa, lo que habilita generacion especulativa y entrada de imagen y texto.

Es importante senalar que este archivo solo funciona con NInfer-all: las compilaciones estandar de NInfer lo rechazan porque la familia de modelos y los formatos gguf_* existen unicamente en el fork. El artefacto se publico en diciembre de 2026 y acumula 19.043 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos enrutados, 8 activos mas 1 compartido por token |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (expertos, atencion, DeltaNet, cabeza de salida), BF16 (routers, indexer, torre de vision, bloque MTP), FP32/BF16 (controles GDN, normas, convolucion) |
| Idiomas soportados | no disponible (la tabla de propuesta incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE hibrida de 40 capas: 30 capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 capas de sparse attention (QSA). Cada capa MoE dispone de 256 expertos enrutados, de los que se activan 8 mas un experto compartido por token, lo que da lugar a unos 3.000 millones de parametros activos sobre 35.000 millones totales. Ademas incorpora un embedding de n-gramas con hash, una torre de vision para entrada multimodal y un bloque MTP (multi-token prediction) con cabeza de propuesta para decodificacion especulativa.

El artefacto conserva los bloques ggml Q8_0 de cada tensor sin reformatear: los expertos enrutados se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes. Los routers se guardan en BF16 (valores F32 del GGUF que caben exactamente en BF16), el indexer de las capas QSA en BF16 y los controles GDN, normas, convolucion, A_log y dt_bias en BF16/FP32 restaurados segun las convenciones del exportador de llama.cpp. La torre de vision es el mmproj-BF16.gguf de Unsloth (0,9 GB) con sus configuraciones de preprocesado de imagen y video. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia (commit e45bb952), tomados del GGUF actualizado de Unsloth (revision 400b9113); el resto de pesos permanece identico byte a byte. La tabla de n-gramas no esta incluida en el archivo: el componente ngram referencia una tabla externa publicada en WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con un MoE de 35B y ~3B activos.
- Entrada multimodal imagen-texto: la torre de vision en BF16 permite procesar imagenes y video con los preprocesadores incluidos.
- Decodificacion especulativa mediante el bloque MTP y su cabeza de propuesta de 131.072 filas (las mas frecuentes del corpus de ranking del repositorio).
- Embedding de n-gramas con hash para mejorar la representacion de secuencias frecuentes.
- Atencion hibrida: 30 capas Gated DeltaNet (estado recurrente, coste lineal) combinadas con 10 capas de sparse attention.
- Capacidades multilingues: no disponibles en la informacion proporcionada (la tabla de propuesta incluye 1.024 tokens rusos frecuentes).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en GPU de consumo: el formato Q8_0 con ~3B parametros activos permite ejecutar un MoE de 35B con torre de vision en tarjetas como RTX 3090 o RTX A6000, segun las etiquetas del repositorio, algo inviable con los pesos en BF16.
- Generacion de texto acelerada con decodificacion especulativa: el bloque MTP y la cabeza de propuesta permiten verificar borradores en paralelo, reduciendo la latencia por token en tareas de generacion larga.
- Procesamiento de documentos con imagenes: la torre de vision y los preprocesadores de imagen y video permiten extraer informacion de capturas, diagramas o fotogramas dentro de un pipeline de analisis documental.
- Despliegue en entornos con memoria limitada: al mantener los bloques ggml Q8_0 y multiplicarlos en su sitio, el motor evita descomprimir los pesos a un formato intermedio, lo que reduce la huella de memoria frente a cargas en BF16.
- Experimentacion con arquitecturas hibridas DeltaNet: las 30 capas Gated DeltaNet con estado recurrente permiten evaluar inferencia de coste lineal en contexto largo frente a transformers puros.
- Investigacion en motores de inferencia alternativos: el artefacto sirve como banco de pruebas para NInfer-all y para comparar el rendimiento de la cuantizacion Q8_0 frente a otras representaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 117,8 GB, pero el artefacto se distribuye en multiples archivos y el consumo en ejecucion depende de la carga de expertos; no se proporciona una cifra concreta de VRAM para inferencia.
- GPU recomendadas segun las etiquetas del repositorio: RTX 3090 y RTX A6000.
- Cabe en GPU de consumo: si, en RTX 3090 segun las etiquetas del autor; no se detallan otras tarjetas.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), disponible en GitHub releases o mediante la imagen Docker ghcr.io/iamwavecut/ninfer-all. Las compilaciones estandar de NInfer rechazan el archivo.
- Requiere ademas la tabla de n-gramas externa WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all (se recomienda la version BF16).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all | 35B | ~3B | no disponible | Apache 2.0 | Solo NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | no disponible | Apache 2.0 | GGUF generico (llama.cpp y otros) |
| Qwen/Qwen4-35B-A3B | 35B | ~3B | no disponible | Apache 2.0 | Pesos originales de Qwen |

El artefacto de WaveCut se diferencia de las otras dos variantes en que esta optimizado para NInfer-all, conserva los bloques ggml Q8_0 sin reformatear e incluye la torre de vision, el bloque MTP y la cabeza de propuesta en un unico paquete, a cambio de perder compatibilidad con motores estandar.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all; las compilaciones estandar de NInfer lo rechazan porque la familia de modelos y los formatos gguf_* existen unicamente en el fork.
- Dependencia de una tabla externa: la tabla de n-gramas no esta en el archivo y debe descargarse por separado (WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all); sin ella el componente ngram no puede cargarse.
- Actualizacion del bloque MTP: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque antiguo y deben volver a descargarse; ademas, el identificador del artefacto cambio, por lo que las caches de contexto en disco y los perfiles de expertos grabados con el archivo anterior dejan de ser validos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; como cualquier modelo generativo, requiere verificacion en produccion.
- Idiomas soportados: no disponibles; la tabla de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere un sesgo hacia ese idioma en la decodificacion especulativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion GGUF de Unsloth deben cumplir sus propias condiciones.
- Caveat de produccion: el autor solicita patrocinio para financiar las GPU de pruebas de NInfer-all, lo que indica que el soporte del motor depende de un mantenedor individual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit compatible: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
