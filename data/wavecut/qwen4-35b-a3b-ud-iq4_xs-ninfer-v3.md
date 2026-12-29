# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La ficha que nos ocupa es un artefacto de cuantizacion especifico, publicado por WaveCut bajo el identificador `WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3`, construido sobre el GGUF UD-IQ4_XS de Unsloth y empaquetado para el motor de inferencia NInfer-all, un fork de NInfer.

El artefacto resuelve un problema de hardware concreto: ejecutar un MoE multimodal de 35B en una GPU de consumo como la RTX 3090 manteniendo la representacion cuantizada original por tensor del GGUF, sin recuantizar los bloques de expertos. Incluye la torre de vision en BF16, el bloque MTP (multi-token prediction) con su cabeza de propuestas, y controles en BF16/FP32, todo en un repositorio de 21,6 GB.

Su relevancia actual radica en que permite decodificacion especulativa con el bloque MTP y atencion lineal hibrida (30 capas Gated DeltaNet y 10 de atencion dispersa QSA) en hardware de gama alta de consumo, algo inaccesible con los pesos originales en BF16. El artefacto solo funciona con NInfer-all: las compilaciones estandar de NInfer lo rechazan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados, 8 activos + 1 compartido, bloque MTP, torre de vision |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q8_0, Q5_K, Q6_K, BF16/FP32; mixed-precision por tensor |
| Idiomas soportados | no disponibles (la cabeza de propuestas incluye 1.024 tokens frecuentes en ruso) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF / NInfer v3 (libreria `ninfer`) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de 40 capas con enrutado disperso: 256 expertos por capa, de los cuales se activan ocho junto a un experto compartido, lo que arroja unos 3.000 millones de parametros activos sobre 35.000 millones totales. El modelo combina 30 capas Gated DeltaNet (atencion lineal recurrente) con 10 capas de atencion dispersa QSA, incorpora un hashed n-gram embedding, una torre de vision para entrada imagen-texto y un bloque MTP (multi-token prediction) cuya cabeza de propuestas proyecta sobre 131.072 filas de la cabeza de salida.

Los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si documenta el artefacto es la representacion de cada componente: expertos en IQ4_XS/Q4_K organizados expert-major (un experto es un rango contiguo de bytes), expertos compartidos en Q8_0, proyecciones de las 10 capas QSA en Q8_0 con indexador BF16, capas Gated DeltaNet con query/key/value/gate en Q5_K y output/a/b en Q8_0, cabezas en Q6_K/Q5_K, routers en BF16, matrices de hyper-connection en Q8_0 (las up recuantizadas desde Q6_K con el redondeo de referencia de ggml) y torre de vision en BF16 (0,9 GB). El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Procesamiento de imagen y video: pipeline `image-text-to-text`, torre de vision en BF16 con preprocesadores de imagen y video.
- Decodificacion especulativa mediante el bloque MTP y su cabeza de propuestas (131.072 filas, incluidas 1.024 tokens frecuentes en ruso); el head completo verifica cada borrador.
- Atencion hibrida con ventana lineal (Gated DeltaNet) y atencion dispersa (QSA), orientada a eficiencia en contextos largos.
- Capacidad multilingue: no documentada en detalle; la seleccion de filas de la cabeza de propuestas sugiere cobertura destacada de ruso ademas de otros idiomas.
- Tool calling y agentes multi-paso: no confirmado en la informacion disponible.
- Thinking mode: no disponible.

## Casos de uso

- Inferencia multimodal local en estacion de trabajo: ejecutar un modelo de 35B con vision en una RTX 3090 (24 GB) gracias a la cuantizacion IQ4_XS y al reparto por expertos, sin depender de servicios en la nube.
- Generacion asistida con decodificacion especulativa: el bloque MTP permite proponer varios tokens por paso y verificar en paralelo con la cabeza completa, reduciendo la latencia en generacion de texto largo.
- Analisis de imagenes y video: la torre de vision en BF16 con los preprocesadores incluidos permite describir, clasificar o extraer informacion de imagenes y fotogramas de video.
- Procesamiento de documentos largos en el borde: la combinacion de Gated DeltaNet y atencion dispersa reduce el coste por token frente a atencion densa, adecuada para resumen y recuperacion de contexto extenso.
- Desarrollo con modelos locales de codigo y razonamiento: un MoE con 3B activos ofrece calidad de modelo grande a coste de computo de modelo pequeno, utilizable en entornos con una sola GPU.
- Experimentacion en investigacion de cuantizacion: el artefacto preserva los bloques ggml byte a byte (excepto hyper-connection), sirviendo como banco de pruebas para estudiar precision mixta por tensor y su efecto en calidad.
- Despliegue con cache de contexto en disco: el motor NInfer-all mantiene cache de disco por contexto y perfiles de expertos, aplicable en sesiones interactivas repetidas sobre los mismos documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~21,6 GB de pesos en disco; en inferencia hay que sumar la cache KV, los activos y el bloque MTP, por lo que 24 GB es el minimo practico. El tag `rtx-3090` del repositorio indica que este artefacto esta pensado y probado para esa GPU.
- GPUs recomendadas: RTX 3090 (escenario objetivo explicito); cualquier GPU con 24 GB o mas. Para Pascal y Volta existe imagen Docker con CUDA 12.9; para el resto, CUDA 13.4.
- ¿Cabe en GPU de consumo? Si, en RTX 3090 (24 GB) y modelos con VRAM igual o superior; con menos de 24 GB no hay datos que lo confirmen.
- Opciones de despliegue: NInfer-all (fork `iamwavecut/ninfer-all`, commit `e626020593` o posterior) en local via releases o Docker (`ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9`). El NInfer upstream y otros motores (llama.cpp, vLLM, Ollama, TGI) no soportan este formato.
- Latencia y throughput: no disponibles. La decodificacion especulativa via MTP es el mecanismo documentado para reducir latencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, BF16) | 35B totales / ~3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B UD-IQ4_XS (Unsloth GGUF) | 35B / ~3B | no disponible | no disponible | Apache-2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF), reutilizable en llama.cpp |
| Este artefacto (WaveCut NInfer-v3) | 35B / ~3B | no disponible | no disponible | Apache-2.0 | Solo NInfer-all; 21,6 GB en disco |
| Otros MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia clave frente al GGUF de Unsloth no esta en los pesos cuantizados, sino en el empaquetado para NInfer-all: bloque MTP con cabeza de propuestas, torre de vision en BF16 y control de precision por tensor. No hay datos de rendimiento comparativos en la informacion disponible.

## Limitaciones y advertencias

- Restriccion de motor: el archivo solo funciona con NInfer-all; las compilaciones estandar de NInfer lo rechazan, y llama.cpp, vLLM, Ollama y TGI no lo soportan.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; como todo modelo generativo de su clase, requiere verificacion en aplicaciones criticas.
- Sesgos: no documentados; la cabeza de propuestas incluye 1.024 tokens frecuentes en ruso, lo que sugiere un sesgo de idioma en la decodificacion especulativa (el head completo verifica los borradores).
- Licencia Apache-2.0: uso comercial permitido, pero el modelo base y el GGUF provienen de terceros (Qwen, Unsloth) cuyos terminos deben revisarse.
- Contexto e idiomas: no se especifican longitud de contexto ni lista de idiomas soportados.
- Actualizacion de pesos: si el archivo se descargo antes del 7 de diciembre de 2026, contiene el bloque MTP antiguo y hay que volver a descargarlo; ademas, el identificador cambio, por lo que caches de contexto en disco y perfiles de expertos previos deben regenerarse.
- Advertencia de proyecto: el autor solicita patrocinio para cubrir alquileres de GPU; la disponibilidad futura del proyecto NInfer-all no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Modelo base cuantizado (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualizacion MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer-all (repositorio): https://github.com/iamwavecut/ninfer-all
- NInfer-all (commit `e626020593`): https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer-all (releases): https://github.com/iamwavecut/ninfer-all/releases
- NInfer (upstream): https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
