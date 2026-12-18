# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all

## Resumen

Qwen4-35B-A3B-Q8_0-NInfer.all es un artefacto de inferencia publicado por WaveCut para NInfer-all, un fork del motor NInfer (rama `master` de iamwavecut/ninfer-all). Deriva del GGUF Q8_0 de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), cuantizado a partir del modelo base Qwen4-35B-A3B de Qwen. No es un modelo nuevo: es un reempaquetado optimizado para un runtime concreto, con los bloques ggml de cada tensor preservados byte a byte y multiplicados en sitio por el motor.

El modelo subyacente es un mixture of experts de 35B parámetros totales con unos 3B activos por token, distribuido en 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA) con 256 expertos enrutados por capa, de los cuales se activan ocho más un experto compartido. Incluye además una torre de visión (pipeline `image-text-to-text`), una tabla de embeddings de n-gramas con hash y un bloque MTP (multi-token prediction) con su cabeza de propuestas, lo que habilita decodificación especulativa.

Su relevancia práctica es acotada pero clara: permite ejecutar un MoE multimodal de 35B en GPUs de consumo y de gama de estación de trabajo (los tags citan RTX 3090 y RTX A6000) con un formato Q8_0 que conserva precisión alta, a cambio de atarse a un runtime específico. El repositorio ocupa 117,8 GB y acumula 19.043 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts híbrido: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, más experto compartido, torre de visión y bloque MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (expertos, proyecciones, cabeza de salida, tabla de tokens); BF16/FP32 en routers, normas, convolución, controles GDN, indexador QSA y torre de visión |
| Idiomas soportados | no disponible (la model card menciona 1.024 tokens rusos frecuentes en la cabeza de propuestas) |
| Licencia | apache-2.0 |
| Formato de pesos | Artefacto NInfer v3 con bloques ggml Q8_0; torre de visión en `mmproj-BF16.gguf`; tabla de n-gramas en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de secuencia: 30 capas de Gated DeltaNet (un modelo de estado lineal con compuertas) y 10 capas de atención dispersa QSA con indexador en BF16. El componente MoE tiene 256 expertos enrutados por capa, con ocho activos más uno compartido, lo que da el ratio de ~3B activos sobre 35B totales. Se añade un embedding de n-gramas con hash (tabla publicada aparte, con filas Q8_0 y SHA-256 `3d2a20b5…`), una torre de visión en BF16 de 0,9 GB con preprocesadores de imagen y vídeo, y un bloque MTP en la capa 40 con cabeza de propuestas de 131.072 filas tomadas de la cabeza de salida.

El artefacto no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO: esa información corresponde al modelo base Qwen4-35B-A3B y no está en la información disponible. La innovación técnica destacable de este repositorio es de despliegue, no de entrenamiento: conserva los bloques ggml del GGUF original byte a byte (expertos en orden expert-major, de modo que cada experto es un rango contiguo de bytes) y el motor multiplica los bloques en sitio. La cabeza de propuestas reduce el coste de la decodificación especulativa proyectando solo las filas más frecuentes del corpus de ranking del repositorio, y la cabeza completa verifica cada borrador. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados de la revisión `400b9113` del GGUF de Unsloth; el resto de pesos no cambió.

## Capacidades

- Generación de texto y razonamiento con un MoE de 35B y ~3B activos por token.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión y preprocesadores de imagen y vídeo incluidos.
- Decodificación especulativa mediante bloque MTP y cabeza de propuestas, que acelera la generación sin cambiar la salida de texto sin borradores.
- Modelado de secuencias largas mediante capas Gated DeltaNet, que evitan el coste cuadrático de la atención completa en 30 de las 40 capas.
- Atención dispersa QSA en 10 capas con indexador BF16 para selección de tokens relevantes.
- Capacidades multilingües: no disponibles en la información proporcionada; la única referencia concreta es la inclusión de 1.024 tokens rusos frecuentes en la cabeza de propuestas.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en GPU de consumo: el artefacto está pensado y probado para NInfer-all en RTX 3090 y RTX A6000, de modo que un equipo con 24-48 GB de VRAM puede servir un MoE de 35B en Q8_0 con torre de visión, algo inviable con pesos en BF16.
- Generación de texto acelerada por decodificación especulativa: el bloque MTP y la cabeza de propuestas permiten que el motor proponga varios tokens por paso y los verifique con la cabeza completa, reduciendo la latencia por token en cargas de generación interactiva.
- Procesamiento de documentos con imagen: al incluir la torre de visión y los preprocesadores de imagen y vídeo, el modelo puede recibir capturas, escaneos o fotogramas y producir descripciones o extracción de texto en un mismo pipeline `image-text-to-text`.
- Evaluación de arquitecturas híbridas estado-espacio/atención: las 30 capas Gated DeltaNet frente a las 10 QSA permiten medir en producción el compromiso entre memoria de estado y calidad de recuperación en contextos largos.
- Servicio de chat multiusuario con caché de contexto en disco: la model card menciona caché de contexto en disco y perfiles de expertos por artefacto, lo que encaja con servir sesiones concurrentes reutilizando estado entre peticiones.
- Investigación reproducible sobre cuantización Q8_0: al preservar los bloques ggml byte a byte y documentar cada componente (routers en BF16, indexador BF16, normas en BF16/FP32), sirve como referencia para comparar motores de inferencia sin la variable de una recuantización distinta.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all` permite levantar el modelo en un entorno reproducible en lugar de compilar el fork desde fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 117,8 GB, pero el artefacto está diseñado para ejecutarse en GPUs de 24 GB (RTX 3090) y 48 GB (RTX A6000) según los tags del repositorio, lo que implica una carga de pesos bajo demanda desde disco o memoria del sistema en lugar de residente completa en VRAM. La distribución exacta de memoria no está documentada.
- GPU recomendadas: RTX 3090 y RTX A6000 son las citadas explícitamente por el autor. No hay datos para A100, H100 ni otras.
- GPU de consumo: sí, la RTX 3090 (24 GB) aparece como objetivo declarado.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer-all), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el archivo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Versión mínima del motor: commit `e626020593` o posterior; la release compatible listada es `2026-12-17.4`.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP está implementada, pero no se publican cifras de tokens por segundo.
- Almacenamiento: se necesita espacio para 117,8 GB de artefacto más la tabla de n-gramas en un repositorio separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q8_0-NInfer.all | 35B totales, ~3B activos | no disponible | sin benchmarks publicados | apache-2.0 | solo NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF (base de este artefacto) | 35B totales, ~3B activos | no disponible | sin datos en la información disponible | apache-2.0 | GGUF estándar, compatible con llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales, ~3B activos | no disponible | sin datos en la información disponible | apache-2.0 | pesos originales de Qwen |
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all | tabla de n-gramas, no es un modelo | no aplica | no aplica | no disponible | repositorio auxiliar para NInfer-all |

La comparación relevante es entre el artefacto NInfer-all y el GGUF de Unsloth del que deriva: el primero añade el bloque MTP actualizado, la cabeza de propuestas reducida y un empaquetado expert-major optimizado para multiplicación en sitio, pero pierde portabilidad porque solo lo carga NInfer-all. El modelo original de Qwen es la referencia de pesos sin cuantizar. No hay datos de benchmarks para establecer comparación de calidad entre ellos.

## Limitaciones y advertencias

- Dependencia dura de un runtime: las builds estándar de NInfer rechazan el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en NInfer-all. No funciona con llama.cpp, vLLM, Ollama ni TGI.
- Licencia: el artefacto declara apache-2.0, pero las obligaciones de atribución y las condiciones del modelo base Qwen4-35B-A3B deben verificarse en su propia ficha antes de uso comercial.
- Sesgos: no disponibles. No hay documentación sobre sesgos de género, etnia, idioma o dominio.
- Alucinación: no hay evaluación publicada de tasas de alucinación ni de fidelidad factual.
- Idiomas: no se declara la lista de idiomas soportados. La única señal es la inclusión de 1.024 tokens rusos frecuentes en la cabeza de propuestas, lo que sugiere un sesgo hacia ruso e inglés en la decodificación especulativa.
- Contexto: la longitud máxima de contexto no está documentada, lo que impide planificar cargas que dependan de ventanas largas pese a la arquitectura híbrida.
- Actualización de pesos: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo. El identificador de artefacto cambió, por lo que las cachés de contexto en disco y los perfiles de expertos previos se invalidan.
- Componente externo obligatorio: la tabla de n-gramas no está en este repositorio; el motor debe leerla desde `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all` o desde otra tabla compatible.
- Sostenibilidad del proyecto: el autor declara que financia los alquileres de GPU de su bolsillo y busca patrocinadores a largo plazo, lo que supone un riesgo de mantenimiento del fork.
- Sin benchmarks: no hay datos públicos de MMLU, HumanEval, GSM8K ni de rendimiento en visión que permitan validar el modelo antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo del motor: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Página de releases: https://github.com/iamwavecut/ninfer-all/releases
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
