# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all es un artefacto cuantizado en formato GGUF del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. Lo publica el usuario WaveCut como empaquetado especifico para NInfer-all, un fork del motor de inferencia NInfer, y deriva directamente del GGUF UD-IQ4_XS de Unsloth, que a su vez cuantiza los pesos oficiales de Qwen.

El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atencion dispersa QSA), 256 expertos enrutados por capa con un experto compartido, un bloque de decodificacion especulativa MTP (multi-token prediction), una torre de vision y un embedding de n-gramas con哈希. El pipeline declarado es image-text-to-text, por lo que cubre tanto texto como imagenes.

Su relevancia practica radica en el despliegue local: el artefacto ocupa 21,6 GB en disco y conserva los bloques ggml de cuantizacion por tensor (IQ4_XS para gate y up, Q4_K para down, Q8_0/Q5_K/Q6_K en proyecciones y cabezales), de modo que el motor multiplica los bloques en su sitio sin descomprimirlos. Es una opcion pensada para GPUs de consumo con 24 GB de VRAM, como la RTX 3090 que aparece en las etiquetas del repositorio. El artefacto incluye la torre de vision, el bloque MTP y el cabezal de propuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA); MoE con 256 expertos enrutados + 1 compartido por capa; torre de vision; bloque MTP |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | Aproximadamente 3 000 millones (8 expertos enrutados + compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 segun el tensor; cuantizacion dinamica UD (Unsloth Dynamic) |
| Idiomas soportados | no disponible (el corpus de ranking del cabezal de propuestas incluye 1 024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ninfer; repo de 21,6 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido con mezcla de expertos: 40 capas en total, de las cuales 30 usan Gated DeltaNet (una arquitectura de espacio de estados con puertas) y 10 emplean atencion dispersa QSA. Cada capa dispone de 256 expertos enrutados, de los que se activan ocho por token, mas un experto compartido que suma aproximadamente 3 000 millones de parametros activos. La arquitectura incluye ademas un embedding de n-gramas disperso (hashed n-gram embedding), una torre de vision para entradas de imagen y video, y un bloque MTP con cabezal de propuestas para decodificacion especulativa.

No se dispone de informacion detallada sobre los datos de entrenamiento (numero de tokens, composicion del corpus, si hubo RLHF o DPO) en la documentacion consultada. El artefacto es una cuantizacion del GGUF oficial de Unsloth, no un reentrenamiento: el autor indica que la re-cuantizacion se limita a las matrices de hiper-conexion (80 matrices "up" pasan de Q6_K a Q8_0 con el redondeo de referencia de ggml) y que el resto de tensores conserva byte a byte sus bloques ggml. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos que Qwen publico ese dia, tomados del GGUF de Unsloth en la revision 400b9113. Las proyecciones de atencion dispersa usan Q8_0 con un indexador en BF16; las capas Gated DeltaNet usan Q5_K para query, key, value y la puerta z, y Q8_0 para la salida y las proyecciones a y b. Los routers se almacenan en BF16 (a partir de los F32 del GGUF, que son exactos en BF16).

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con unos 3B activos por token.
- Procesamiento de imagen y video: el artefacto incluye la torre de vision (Unsloth mmproj-BF16, 0,9 GB) y las configuraciones de preprocesado de imagen y video de la release.
- Decodificacion especulativa nativa mediante el bloque MTP: el cabezal de propuestas proyecta con 131 072 filas del cabezal de salida (los tokens mas frecuentes del corpus de ranking del repositorio) y el cabezal completo verifica cada borrador.
- Soporte de herramientas y agentes: no disponible de forma explicita en la documentacion consultada.
- Capacidades multilingues: no disponible; solo consta la inclusion de 1 024 tokens rusos frecuentes en el corpus del cabezal de propuestas.
- Modos especiales: no disponible (no hay referencia a modos de pensamiento en la documentacion consultada).

## Casos de uso

- Asistente multimodal local en estacion de trabajo con una RTX 3090 (24 GB): el artefacto ocupa 21,6 GB y, segun las etiquetas del repositorio, esta pensado y probado para RTX 3090 con NInfer-all; permite preguntas sobre imagenes y generacion de texto sin salir de la GPU.
- Analisis de documentos con imagenes y tablas: la combinacion de torre de vision y un tronco MoE de 35B (3B activos) sirve para describir capturas, extraer datos de graficos o resumir paginas escaneadas en un flujo local.
- Inferencia de bajo presupuesto por token: al activar solo 8 de 256 expertos mas el compartido, el coste por token se acerca al de un modelo de 3B pese a la calidad de un 35B, lo que lo hace idoneo para servicios con muchos usuarios concurrentes en una sola GPU.
- Aceleracion con decodificacion especulativa: el bloque MTP y el cabezal de propuestas incluidos permiten borradores de varios tokens por paso si el motor NInfer-all los explota, reduciendo la latencia en generaciones largas.
- Evaluacion y prototipado de arquitecturas hibridas: investigadores que quieran comparar capas Gated DeltaNet frente a atencion dispersa QSA tienen aqui un artefacto cuantizado y listo para ejecutar.
- Experimentos en ingles y, ocasionalmente, en ruso: el corpus de ranking del cabezal de propuestas incluye 1 024 tokens rusos frecuentes, aunque no hay garantia de calidad multilingue; sirve para probar el comportamiento del draft en ese idioma.
- Pipelines de investigacion con GPU de consumo: el artefacto se distribuye como imagen Docker de NInfer-all (cuda13.4 y cuda12.9 para Pascal y Volta), lo que simplifica reproducir experimentos en entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 21,6 GB; con los bloques cuantizados (IQ4_XS/Q4_K/Q8_0/BF16) y la torre de vision en BF16, el pico de memoria debe rondar los 24 GB si se carga todo en GPU. No hay datos oficiales de VRAM en la documentacion.
- GPU recomendadas: RTX 3090 (24 GB), segun la etiqueta rtx-3090 del repositorio; el proyecto cita Pascal y Volta (imagen cuda12.9) y Ada/Hopper (cuda13.4) para el motor NInfer-all. No hay listado explicito de A100/H100.
- Prestaciones en consumer GPU: cabe en GPUs de 24 GB como la RTX 3090; no se indica soporte para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all), desde el commit e626020593 o posterior. NInfer original rechaza el archivo porque la familia de modelos y los formatos gguf_* solo existen en NInfer-all. Se puede usar la imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta). No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Observaciones |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, Qwen) | 35B totales, ~3B activos | no disponible | Apache 2.0 | NInfer-all (formato GGUF propio), GGUF | Pesos oficiales; el artefacto NInfer.all deriva de su GGUF de Unsloth |
| Qwen4-35B-A3B UD-IQ4_XS (Unsloth) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF generico (llama.cpp y derivados) | Mismo modelo, cuantizacion dinamica UD; el artefacto de WaveCut re-cuantiza matrices de hiper-conexion a Q8_0 |
| Qwen4-35B-A3B-GGUF (Unsloth, base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF generico | Repositorio fuente del que se copian los bloques; incluye mmproj-BF16 para vision |

No se dispone de datos de benchmarks para realizar una comparativa de rendimiento entre estas variantes.

## Limitaciones y advertencias

- El archivo solo funciona con NInfer-all (ramas master de iamwavecut/ninfer-all, commit e626020593 o posterior); NInfer original lo rechaza y no hay soporte documentado en llama.cpp, Ollama o vLLM.
- El bloque MTP se actualizo el 7 de diciembre de 2026: una copia descargada antes contiene el bloque antiguo y debe volver a descargarse. Al ser un artefacto nuevo, las cachés de contexto en disco y los perfiles de expertos grabados con el archivo anterior empiezan de cero.
- La re-cuantizacion propia del autor afecta a las 80 matrices "up" de hiper-conexion (de Q6_K a Q8_0); el resto de tensores conserva los bloques ggml del GGUF de origen byte a byte, pero no hay comparativa publicada de calidad frente al GGUF original.
- No hay informacion sobre sesgos, idiomas soportados ni rendimiento en benchmarks; no se recomienda asumir calidad multilingue ni evaluar en produccion sin verificacion propia.
- La documentacion no menciona soporte de tool calling ni de agentes; debe comprobarse en el motor NInfer-all.
- El autor de NInfer-all advierte de que el proyecto depende de alquileres de GPU pagados de su bolsillo (varios cientos de dolares al mes) y busca patrocinio: existe riesgo de mantenimiento continuo del motor y del formato gguf_*.
- La licencia Apache 2.0 permite uso comercial, pero el requisito de un motor de tercera parte (NInfer-all) implica evaluar la estabilidad y el mantenimiento de ese fork.
- El modelo base Qwen4-35B-A3B no es un artefacto revisado por Qwen; esta es una conversión comunitaria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de Qwen con los pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Motor NInfer original: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit minimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y cuda12.9 para Pascal y Volta)
- Contacto del autor para patrocinio: https://selit.ski/#contact
