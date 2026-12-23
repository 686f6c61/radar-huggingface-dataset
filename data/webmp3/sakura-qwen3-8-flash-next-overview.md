# webmp3/Sakura-Qwen3.8-Flash-Next-Overview

## Resumen

Sakura · Qwen3.8 Flash-Next es un repositorio de documentación e infraestructura que agrupa distintas compilaciones comunitarias derivadas de un modelo base de tipo Mixture-of-Experts (MoE) de la familia Qwen. Lo publica el usuario webmp3 en Hugging Face y no contiene pesos en sí: su función es indexar, describir y comparar las distintas variantes de cuantización GGUF disponibles en repositorios separados, indicando el linaje de cada una, el número de expertos retenidos y su cobertura de pruebas real.

El interés del proyecto radica en que documenta de forma explícita las diferencias entre linajes (Swift, ISTA/GSQ-RCO, Gyro-M/trellis), entre ediciones (Original 352E y Compact CP2) y entre niveles de cuantización, además de advertir de que las etiquetas "2.5-bit" o "3-bit" son atajos para tieres mixtos y no medias exactas de bits por fichero. La edición Compact CP2 altera la tabla de búsqueda N-Gram/PLE y requiere un runtime personalizado emparejado, por lo que no es un preset de 2 bits aplicable a todo el modelo.

La información disponible no detalla la arquitectura interna del backbone ni el tamaño total de parámetros, pero sí que el modelo original mantiene 512 expertos enrutados por capa con 10 expertos activos por token, y que las variantes 352E retienen 352 de esos 512 expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con 512 expertos enrutados por capa en la configuracion original; 10 expertos activos por token |
| Parametros totales | no disponible |
| Parametros activos | 10 expertos enrutados activos por token (numero de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ2_XS, IQ3_XXS, Q2_0, TQ2_0 (trellis) y edicion Compact CP2 con tabla N-Gram/PLE modificada |
| Idiomas soportados | en, de, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (shards multiples; los pesos residen en repositorios separados) |

## Arquitectura y entrenamiento

El backbone es un transformer de tipo Mixture-of-Experts con 512 expertos enrutados por capa y 10 expertos activos por token en la configuración original. Las variantes "352E" podan el enrutado a 352 expertos por capa, seleccionados según el enrutado en alemán e inglés, lo que reduce el tamaño del modelo a costa de cobertura de expertos. La edición Compact CP2 modifica la tabla de búsqueda N-Gram/PLE manteniendo el tier del backbone, y es una transformación con pérdida que exige un runtime personalizado emparejado.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Se documentan tres linajes: Swift (fine-tune de UkisAI Swift 1.5), ISTA/GSQ-RCO (origen de cuantización, no un fine-tune) y Gyro-M (codificación trellis de AgentionAI). La variante Darwin-R3 añade un injerto de 496 tensores sobre ISTA. El repositorio incluye adaptadores MTP (multi-token prediction) emparejados de aproximadamente 2,44 GiB en los paquetes Compact Swift 352E e ISTA Q2_0 512E; Gyro-M no incluye adaptador MTP.

## Capacidades

- Generación de texto en inglés, alemán y chino.
- Razonamiento y generación de código según el linaje base (el repositorio menciona comparativas históricas de código sobre builds podadas, sin transferibilidad a CP2).
- Predicción multi-token (MTP) mediante adaptadores emparejados en determinados paquetes Compact.
- Ejecución local en hardware de memoria unificada (UMA), con pruebas reportadas en sistemas Strix Halo de 64 GB.
- Soporte multilingüe limitado a los tres idiomas listados en la model card.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Evaluación de cuantizaciones GGUF para despliegue local: el repositorio permite comparar tamaño en disco, número de shards, linaje y cobertura de pruebas de cada build antes de descargar decenas de GiB.
- Inferencia local en equipos con memoria unificada de 64 GB: las builds Compact CP2 (Swift 352E, ISTA Q2_0 512E, Gyro-M) reportan inferencia local limitada en Strix Halo, útiles para prototipos en portátiles o mini-PC con GPU integrada.
- Pruebas de enrutado multilingüe en alemán e inglés: las variantes 352E se podaron según el enrutado en esos idiomas, por lo que sirven para estudiar el impacto de la poda de expertos en tareas bilingües.
- Investigación sobre compresión de tablas N-Gram/PLE: la edición CP2 permite analizar el efecto de representaciones de tabla personalizadas frente al backbone original.
- Comparativas reproducibles de calidad de cuantización: el repositorio distingue explícitamente qué builds tienen pruebas de inferencia y PPL y cuáles no, lo que facilita seleccionar candidatos para benchmarks propios.
- Integración en pipelines de inferencia con runtime personalizado: los paquetes Compact incluyen carpeta de runtime completa y `START.cmd` para Windows x64 con binarios Vulkan, orientados a despliegues controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona una comparativa histórica de código sobre builds podadas (Swift, ISTA y Darwin 352E) bajo un protocolo común, pero no incluye puntuaciones numéricas y advierte de que no son transferibles a CP2.

## Requisitos de hardware

- Tamaño en disco de los GGUF principales (no equivale a memoria residente ni a pico de RAM/VRAM): Swift IQ3_XXS 352E CP2 43,881 GiB (2 shards); ISTA Q2_0 512E CP2 47,557 GiB (2 shards); Gyro-M 512E CP2 47,503 GiB (1 shard); Swift 2.5-bit 352E 53,080 GiB; ISTA 3-bit 352E 58,106 GiB; ISTA + Darwin-R3 3-bit 352E 58,662 GiB.
- Adaptadores MTP adicionales de unos 2,44 GiB en los paquetes Compact Swift 352E e ISTA Q2_0 512E.
- Las builds Compact CP2 reportan inferencia local limitada en sistemas con 64 GB de memoria unificada (Ryzen AI Max+ 392 / Strix Halo), con Windows x64 y binarios Vulkan.
- La model card advierte de que el tamaño de fichero no demuestra que el modelo quepa en 64 GB UMA, ya que la caché KV, los buffers de trabajo y las asignaciones CPU/GPU comparten memoria física.
- GPU recomendadas: no disponible.
- Opciones de despliegue: runtime personalizado incluido en los paquetes Compact CP2 (Windows x64 / Vulkan); para las builds Original 352E se indica el fork de Unsloth `qwen4exp/mtp` en el commit `6fcaa16`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakura Qwen3.8 Flash-Next (352E/512E, CP2 y Original) | no disponible (MoE con 512 expertos, 10 activos por token) | no disponible | MIT | GGUF en repositorios comunitarios separados |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es documentación y herramientas; los GGUF están en repositorios separados.
- Las builds son compilaciones comunitarias independientes y no cuentan con el respaldo de los proyectos de origen.
- La edición Compact CP2 es con pérdida y requiere un runtime personalizado emparejado; no funciona con cargadores estándar.
- Las etiquetas "2.5-bit" y "3-bit" son atajos para tieres mixtos, no medias exactas de bits por fichero.
- El tamaño en disco no garantiza que el modelo quepa en memoria: en 64 GB UMA, Windows, asignaciones CPU/GPU, caché KV y buffers comparten memoria física.
- Las builds CP2 tienen cobertura de pruebas limitada (inferencia limitada y PPL); no se han ejecutado pruebas exhaustivas.
- Los adaptadores MTP no son intercambiables entre linajes (los de Agention no son compatibles con el head histórico del fork de Unsloth).
- Las conversiones de tablas entre Gyro y Swift requieren comprobaciones propias; la coincidencia de dimensiones de tensor no justifica trasplantes arbitrarios.
- Se eliminaron seis releases Compact CP2 el 2026-12-10 por no haberse ejecutado nunca, y una build Swift 3-bit el 2026-12-22.
- El soporte de idiomas se limita a inglés, alemán y chino.
- Riesgo de alucinación y sesgos conocidos: no disponible.
- La licencia MIT permite uso comercial, pero las builds derivadas de terceros pueden estar sujetas a condiciones adicionales de sus linajes de origen.

## Enlaces

- Repositorio principal: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Overview
- Compact Swift IQ3_XXS 352E CP2: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Compact-Swift-IQ3_XXS-352E-CP2-GGUF
- Compact ISTA Q2_0 512E CP2: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Compact-ISTA-Q2_0-512E-CP2-GGUF
- Compact Gyro-M 512E CP2: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Compact-Gyro-M-512E-CP2-GGUF
- Original Swift 2.5-bit 352E: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF
- Original ISTA 3-bit 352E: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-ISTA-3bit-352E-GGUF
- Original ISTA + Darwin-R3 3-bit 352E: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-ISTA-Darwin-R3-3bit-352E-GGUF
- README en chino simplificado: README_zh.md (dentro del repositorio principal)
