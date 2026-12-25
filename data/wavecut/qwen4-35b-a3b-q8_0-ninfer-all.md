# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all

## Resumen

Qwen4-35B-A3B-Q8_0-NInfer.all es un artefacto de inferencia cuantizado a Q8_0 del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, publicado por el usuario WaveCut para su motor NInfer-all, un fork de NInfer. El modelo base procede de la familia Qwen4 desarrollada por Alibaba Qwen y la cuantizacion GGUF de referencia es la de Unsloth.

El artefacto empaqueta en un unico fichero los pesos del modelo en formato GGUF Q8_0 (expertos enrutados, expertos compartidos, cabezal de salida y tabla de tokens), la torre de vision en BF16, el bloque MTP (multi-token prediction) con su cabezal de propuesta y las proyecciones auxiliares de router y normas. El pipeline declarado es image-text-to-text, por lo que el modelo combina comprension de imagen y video con generacion de texto.

Su relevancia practica es acotada: no es un modelo nuevo, sino un formato de despliegue optimizado para ejecutarse con un motor concreto (NInfer-all) en GPUs de gama alta de consumo y estaciones de trabajo como RTX 3090 o RTX A6000. Las compilaciones estandar de NInfer rechazan el fichero y solo funciona con la rama master de iamwavecut/ninfer-all, la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o la variante `cuda12.9` para Pascal y Volta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet y 10 de atencion dispersa QSA), 256 expertos enrutados por capa, 8 expertos enrutados + 1 compartido activos por token; torre de vision y bloque MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (proyecciones y expertos), BF16 (router, torre de vision, indexer), FP32/BF16 en normas y controles GDN |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF NInfer v3 (artefacto `.all`), torre de vision BF16 integrada |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos con 40 capas: 30 capas de Gated DeltaNet (un mecanismo de atencion lineal con compuertas) y 10 capas de atencion dispersa QSA (Qwen Sparse Attention). Cada capa enruta cada token a 8 de 256 expertos, ademas de un experto compartido, lo que da un total de 35B parametros y unos 3B activos por token. La arquitectura incluye una incrustacion de n-gramas con hash, una torre de vision para entradas de imagen y video, y un bloque MTP (multi-token prediction) con cabezal de propuesta que permite decodificacion especulativa.

El artefacto no modifica los valores numericos del GGUF de Unsloth: conserva los bloques ggml byte a byte y el motor NInfer multiplica los bloques in situ. Los expertos estan almacenados en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes. El router se guarda en BF16, valor exacto a partir de los F32 originales, y las proyecciones de hiperconexion en Q8_0. La torre de vision es el `mmproj-BF16.gguf` de Unsloth (0,9 GB) con las configuraciones de preprocesado de imagen y video de la version. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen en ese dia (commit `e45bb952`) tomados del GGUF actualizado de Unsloth (revision `400b9113`); el resto de pesos es identico al artefacto anterior. La tabla de n-gramas no esta en el fichero: el componente `ngram` del modelo referencia su tabla (constantes de hash, filas Q8_0, SHA-256 `3d2a20b5…`), publicada aparte en `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all`.

No se dispone de informacion en la model card sobre el corpus de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO) ni sobre otras innovaciones del entrenamiento.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y video combinada con texto (pipeline image-text-to-text).
- Comprension de imagen y video mediante la torre de vision BF16 integrada.
- Razonamiento y generacion de texto en un modelo MoE de 35B parametros totales con ~3B activos por token.
- Decodificacion especulativa mediante el bloque MTP con cabezal de propuesta (131.072 filas del cabezal de salida, incluidas 1.024 fichas rusas frecuentes).
- Recuperacion de n-gramas mediante incrustacion con hash (requiere descargar la tabla de n-gramas aparte).
- Multi-turno y contexto largo: no confirmado en la informacion disponible (longitud de contexto no indicada).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada; se mencionan 1.024 fichas rusas frecuentes en el corpus de ranking del cabezal de propuesta.

## Casos de uso

- Despliegue de un MoE de 35B en GPUs de gama alta de consumo (RTX 3090) o de estacion de trabajo (RTX A6000): el formato Q8_0 de NInfer-all permite cargar el modelo con los expertos en bloques contiguos y multiplicarlos in situ, reduciendo la memoria frente a BF16.
- Inferencia acelerada con decodificacion especulativa: el bloque MTP propone tokens candidatos que el cabezal completo verifica, lo que permite reducir el numero de pasos de generacion en entornos de baja latencia.
- Analisis de imagenes y video en pipelines de vision por computador: la torre de vision BF16 integrada acepta imagen y video junto con instrucciones de texto.
- Investigacion sobre cuantizacion: el artefacto conserva los bloques ggml byte a byte, por lo que sirve para comparar el comportamiento de Q8_0 frente a otros formatos en una arquitectura MoE hibrida con capas Gated DeltaNet.
- Evaluacion de motores de inferencia alternativos: permite probar NInfer-all (rama master) frente a llama.cpp u otras herramientas sobre los mismos pesos GGUF.
- Entornos de investigacion en estaciones de trabajo con A6000: la combinacion de Q8_0, torre de vision y MTP encaja en un presupuesto de memoria de 48 GB de VRAM.
- Experimentos de recuperacion por n-gramas: la incrustacion con hash y la tabla publicada aparte permiten reproducir el mecanismo de memoria de n-gramas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en Q8_0: el repositorio ocupa 39,4 GB; el modelo Q8_0 de 35B parametros, con la torre de vision de 0,9 GB y las proyecciones auxiliares, requiere aproximadamente 40 GB de VRAM para inferencia, mas el espacio de contexto.
- GPUs recomendadas segun las etiquetas del artefacto: RTX 3090 y RTX A6000.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) no cabe el modelo completo en Q8_0 de forma directa; en RTX A6000 (48 GB) si cabe. Para cuantizaciones menores no hay datos en la informacion disponible.
- Opciones de despliegue: exclusivamente NInfer-all, la rama master de `iamwavecut/ninfer-all` desde el commit `e626020593` (la release de ese commit esta en la pagina de releases) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (variante `cuda12.9` para Pascal y Volta). Las compilaciones estandar de NInfer rechazan el fichero.
- Latencia y throughput: no disponibles.
- Nota: el artefacto requiere descargar la tabla de n-gramas por separado (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all`).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (Qwen, original) | 35B / ~3B | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / ~3B | no disponible | Apache 2.0 | Hugging Face |
| WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all | 35B / ~3B | no disponible | Apache 2.0 | Hugging Face, solo NInfer-all |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La diferencia entre el original, el GGUF de Unsloth y este artefacto es el formato y el motor de ejecucion, no la arquitectura ni los pesos numericos (salvo la actualizacion del bloque MTP del 7 de diciembre de 2026). No se han identificado en la informacion disponible modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- Dependencia de motor: el fichero solo funciona con NInfer-all (rama master desde el commit `e626020593`); las compilaciones estandar de NInfer lo rechazan y requieren una release o imagen Docker concretas.
- Tabla de n-gramas ausente: el componente `ngram` no esta incluido y hay que descargar `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all` por separado; sin ella el mecanismo de n-gramas no funciona.
- Actualizacion del bloque MTP: si el fichero se descargo antes del 7 de diciembre de 2026, contiene el bloque MTP antiguo y debe volver a descargarse; ademas, la cache de contexto en disco y el perfil de expertos registrados con el fichero anterior no son reutilizables.
- Modelo base malicioso o no verificado: se trata de un artefacto de tercera parte (WaveCut) derivado de Unsloth, no del repositorio oficial de Qwen; conviene validar los pesos antes de uso en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, aunque es un riesgo generico de los modelos de lenguaje.
- Limitaciones de contexto e idioma: no disponibles; solo se menciona la inclusion de 1.024 fichas rusas frecuentes en el corpus de ranking del cabezal de propuesta.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de un motor (NInfer-all) y de imagenes Docker mantenidos por un autor individual que solicita patrocinio; verifique la licencia del motor antes de produccion.
- Tamano del repositorio: 39,4 GB, lo que exige almacenamiento y ancho de banda considerables y limita el despliegue en entornos con disco reducido.
- Sin datos de benchmarks ni de rendimiento: no se puede garantizar la calidad frente a otras cuantizaciones sin evaluacion propia.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de NInfer-all que soporta el fichero: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de pesos MTP de Qwen (7 de diciembre de 2026): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor (patrocinio): https://selit.ski/#contact
