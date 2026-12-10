# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. Este artefacto concreto, publicado por WaveCut, no es el modelo original sino una conversion del GGUF cuantizado UD-Q4_K_M de Unsloth al formato propietario `.ninfer` del motor de inferencia NInfer (rama `ninfer-all`), pensado para ejecutarse en GPUs de consumo como la RTX 3090 o la RTX A6000.

El modelo combina 40 capas: 30 de tipo Gated DeltaNet (atención lineal con estado recurrente) y 10 de atención dispersa (QSA), con 256 expertos enrutados por capa mas un experto compartido. Incluye ademas una torre de vision, un bloque MTP (multi-token prediction) para decodificacion especulativa y una tabla de embeddings n-gram con hash. Todo ello lo posiciona como un modelo multimodal texto-imagen con capacidad de razonamiento extendido y generacion acelerada.

La relevancia de este artefacto es practica: permite ejecutar un MoE de 35B con calidad cercana a Q4_K_M en hardware de gama alta de consumo, gracias a la preservacion byte a byte de los bloques ggml originales y a la re-cuantizacion selectiva de ciertas matrices (Q5_K a Q8_0) en el bloque MTP. El fichero pesa 23,11 GiB y requiere el motor NInfer-all, no las builds estandar de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (8 de 256 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0, BF16, FP32 segun componente (artefacto derivado de UD-Q4_K_M) |
| Idiomas soportados | no disponible (la tabla de propuestas incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer); origen GGUF |
| Tamano del fichero | 24.811.153.152 bytes (23,11 GiB) |
| Repositorio | 74,1 GB (incluye tabla n-gram separada) |
| Motor requerido | NInfer-all, commit `e626020593` o posterior |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE hibrido. De las 40 capas, 30 usan Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas, mientras que las 10 restantes emplean atencion dispersa (QSA) con proyecciones Q8_0 y un indexer en BF16. El enrutamiento MoE activa 8 de 256 expertos por capa mas un experto compartido, lo que da los ~3B parametros activos. Incorpora un embedding n-gram con hash (tabla IQ4_NL con constantes hash y SHA-256 `cd720cc0…`), una torre de vision en BF16 (0,9 GB, derivada de `mmproj-BF16.gguf`) y un bloque MTP en la capa 40 para decodificacion especulativa.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de este artefacto es la preservacion exacta de los bloques ggml del GGUF original tensor a tensor, con la unica excepcion de las matrices de hiper-conexion del bloque MTP (re-cuantizadas de Q5_K a Q8_0) y la construccion de una cabeza de propuestas de 131.072 filas extraidas de la cabeza de salida, que permite al bloque MTP generar borradores de tokens verificados por la cabeza completa.

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo de pensamiento (etiquetas think) segun la familia Qwen4.
- Procesamiento de imagen y video (pipeline `image-text-to-text`, torre de vision BF16 con preprocesadores de imagen y video).
- Generacion de codigo y matematicas (capacidad esperada de la familia Qwen4; sin benchmarks publicados en esta ficha).
- Decodificacion especulativa mediante bloque MTP con cabeza de propuestas de 131.072 tokens.
- Soporte multilingue: no confirmado; la tabla de propuestas incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura al menos de ruso e ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto de 23,11 GiB cabe en una RTX 3090 (24 GB) o RTX A6000 (48 GB) y permite ejecutar un MoE de 35B con ~3B activos, ideal para desarrolladores que quieren un modelo grande sin infraestructura de datacenter.
- Procesamiento de documentos con imagen: al incluir torre de vision, puede extraer texto y estructura de capturas, formularios o PDFs renderizados como imagen en pipelines de digitalizacion.
- Generacion de codigo asistida en local: con 3B parametros activos y decodificacion especulativa MTP, ofrece baja latencia por token para autocompletado en editores o integracion en CI/CD sin enviar codigo a la nube.
- Razonamiento con contexto largo: las 30 capas Gated DeltaNet reducen el coste en secuencias largas, adecuado para analisis de documentos extensos o resumen de conversaciones.
- Despliegue en entornos con requisitos de privacidad: al ser un artefacto local con licencia Apache 2.0, se puede usar en sectores regulados sin dependencia de APIs externas.
- Investigacion sobre decodificacion especulativa: el bloque MTP con cabeza de propuestas permite experimentar con tecnicas de aceleracion y comparar el impacto del borrador en la calidad de salida.
- Prototipado multimodal: la combinacion de vision y texto en un solo fichero facilita demos de captioning, VQA o descripcion de video en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~23,11 GiB para el fichero de pesos; se necesita VRAM adicional para el contexto KV, la tabla n-gram (en fichero separado) y buffers del motor. Una RTX 3090 de 24 GB queda muy justa; se recomienda A6000 (48 GB) o similar para margen.
- GPUs recomendadas: RTX 3090, RTX A6000 (etiquetadas explicitamente en el modelo), y por capacidad, A100/H100 para despliegues multi-usuario.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) con cuantizacion Q4_K_M y gestion cuidadosa del contexto; en GPUs de 16 GB no cabe el fichero completo.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), commit `e626020593` o posterior. Las builds estandar de NInfer rechazan este fichero. No es compatible con llama.cpp, vLLM, Ollama ni TGI directamente; habria que partir del GGUF original de Unsloth para esos motores.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP deberia reducir la latencia por token respecto a decodificacion autoregresiva pura, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este artefacto) | 35B | ~3B | no disponible | Apache 2.0 | NInfer-all |
| Qwen4-35B-A3B GGUF (Unsloth, original) | 35B | ~3B | no disponible | Apache 2.0 | llama.cpp, Ollama, etc. |
| Modelos MoE de ~30-40B de la competencia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. La diferencia principal frente al GGUF original de Unsloth es el formato y el motor: este artefacto solo funciona con NInfer-all y ofrece preservacion byte a byte de los bloques mas un bloque MTP actualizado.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all desde el commit `e626020593`; las builds estandar de NInfer lo rechazan. No es portable a llama.cpp, vLLM u Ollama.
- Dependencia de fichero auxiliar: la tabla n-gram no esta incluida y debe descargarse por separado (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3`); sin ella el modelo no funciona correctamente.
- Actualizacion del bloque MTP: si se descargo antes del 7 de diciembre de 2026, contiene pesos MTP obsoletos y debe descargarse de nuevo. Las caches de disco y perfiles de expertos previos quedan invalidados.
- VRAM ajustada: 23,11 GiB de pesos dejan poco margen en una RTX 3090 de 24 GB para contexto y buffers; riesgos de OOM con secuencias largas.
- Idiomas no documentados: no hay lista oficial de idiomas soportados; la cobertura multilingue no esta garantizada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta cuantizacion.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor del artefacto solicita patrocinio para costes de GPU; no hay restriccion legal adicional indicada.
- Proyecto con financiacion precaria: el autor advierte que no puede mantener los costes de GPU indefinidamente, lo que supone un riesgo de mantenimiento del motor NInfer-all.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram separada: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit requerido: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit del bloque MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
