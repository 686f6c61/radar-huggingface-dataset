# realmistaking/Muse-Glimmer-1.5-30B-DFlash2-794-563-309-200MiB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-794-563-309-200MiB-GGUF es un paquete de cuantizaciones GGUF publicadas por el usuario realmistaking que contiene asistentes de decodificación especulativa (drafts) del tipo DFlash2 para el modelo objetivo Muse-Glimmer-1.5-30B, desarrollado por meta-models. No es un modelo de lenguaje completo: son pesos auxiliares que se cargan junto al modelo objetivo para acelerar la decodificación en llama.cpp mediante decodificación especulativa, sin necesidad de recompilar ni de aplicar forks del servidor.

El interés del paquete está en su huella de memoria. Según la model card, la variante compacta de 309 MiB añade entre 396 y 402 MiB de VRAM máxima al servidor y multiplica por 1,64–2,35 la velocidad de decodificación en caliente respecto a Glimmer solo con contexto de 128K, medido sobre 41 GGUF objetivo en una RTX 4080 SUPER de 16 GB. La variante de 563 MiB mejora ese margen entre un 6,3 y un 17,3 % adicional. Se ofrecen además paquetes "ZE" (Zero Entropy) con un servidor optimizado aparte para Linux x86-64, NVIDIA Ada SM89 y CUDA 13.

El modelo base es de 30B parámetros con soporte declarado de contexto largo (etiquetas de 128k y 512k), licencia Apache 2.0 y pipeline de text-generation en inglés. El repo pesa 4,0 GB y acumula 24.451 descargas y 4 likes desde su creación el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador especulativo DFlash2 (draft) para el modelo objetivo Muse-Glimmer-1.5-30B; la arquitectura interna de los drafter no se detalla |
| Parametros totales | No disponible para el draft (el objetivo es de 30B; el ID del repo sugiere 794M, dato sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 128k y 512k segun las etiquetas del modelo objetivo |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_S, IQ3_XXS, IQ3_M, Q2_K, Q3_K_M, UD-Q2_K_XL, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_M, UD-IQ3_XXS, UD-IQ3_M, UD-Q3_K_XL y variantes RCO/GSQ (entre otras listadas en las etiquetas) |
| Idiomas soportados | Ingles (segun la etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El artefacto no documenta entrenamiento propio: es una cuantización de un modelo base, `meta-models/Muse-Glimmer-1.5-30B-assistant`, con relación `quantized`. Lo que sí describe la model card es el mecanismo: se trata de asistentes DFlash2 para decodificación especulativa, cargados con `--spec-type draft-dflash2` junto a un modelo objetivo Glimmer 1.5 30B. El paquete reduce el coste en VRAM del draft mediante tablas selectoras compactas: las variantes etiquetadas como 309 y 563 corresponden al tamaño de pesos compactado, mientras que la versión "Stock 563" expande dos tablas selectoras para ser compatible con el llama.cpp upstream (615,92 MiB de pesos en un fichero de 628,39 MiB).

Además hay paquetes "ZE" con un servidor independiente optimizado para adaptar Zero Entropy (mencionada en las etiquetas junto con ORA-2.5 y ORA-3.1), que requieren Linux x86-64, NVIDIA Ada SM89 y CUDA 13. En esa configuración, el paquete ZE de 309 MiB ocupa 348,32 MiB (+27 MiB) y rinde entre un 14 y un 27 % más que el 309 Stock, con un sobrecoste de 70–78 MiB de VRAM; el de 563 MiB ocupa 600,20 MiB (+25 MiB) y rinde entre un 31 y un 60 % más frente al 309 Stock. No se publican detalles de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Aceleración de inferencia por decodificación especulativa: actúan como draft de un modelo objetivo Glimmer 1.5 30B, con un rango de mejora medido de 1,64–2,35× en decodificación en caliente a 128K.
- Compatibilidad directa con `llama-server` upstream si el binario incluye `draft-dflash2`; no requiere fork ni compilación.
- Modo activado por marcas de línea de comandos: `--spec-type draft-dflash2`, `-md` o `--model-draft` y descarga mediante `llama download -hf`.
- Funcionamiento en servidores con baja VRAM: el sobrecoste declarado es de 396–402 MiB para el 309 Stock y 306–308 MiB extra para el 563 Stock.
- Variante ZE con adaptive Zero Entropy mediante un servidor propio (Linux x86-64, SM89, CUDA 13).
- Capacidad de generación de texto: heredada del modelo objetivo, no del draft; el pipeline declarado es `text-generation` y el modelo base es un modelo conversacional de asistente.
- El paquete no añade tool calling, visión, audio ni etiquetas think; esas capacidades, si existen, dependen del modelo objetivo.

## Casos de uso

- Servidores llama.cpp con contexto largo (128K): activar el draft 309 Stock con `--spec-type draft-dflash2` para reducir el tiempo de generación en entornos donde el modelo objetivo ya está desplegado, con un sobrecoste de VRAM de menos de 400 MiB.
- Inferencia en GPUs de 16 GB: la card reporta pruebas con 41 GGUF objetivo en una RTX 4080 SUPER de 16 GB, por lo que el paquete es adecuado para máquinas donde el modelo 30B cuantizado deja poco margen libre de VRAM.
- Despliegues en GPUs de 12 GB: el paquete incluye etiquetas específicas de 12 GB y 16 GB de VRAM, lo que permite habilitar decodificación especulativa en configuraciones de gama media o consumo.
- Evaluación comparativa de cuantizaciones: el autor publica un dataset de benchmarks (`muse-glimmer-1.5-30b-16gb-benchmarks`) con la comparación de cuantizaciones en 128K, útil para desarrolladores que quieran replicar la selección de draft y cuantización.
- Optimización de throughput en Linux con NVIDIA Ada: usar los paquetes ZE con el servidor incluido para obtener incrementos adicionales del 14–60 % sobre el 309 Stock en máquinas con CUDA 13 y SM89.
- Integración en pipeline conversacional: al tratarse de pesos de asistente, se pueden servir conversaciones multi-turno con el modelo objetivo y el draft como acelerador, siempre que el llama.cpp instalado tenga soporte de `draft-dflash2`.
- Distribución de cuantizaciones: la sección "For model distributors" de la card orienta a quien empaqueta modelos sobre cómo elegir entre 309 Stock, 563 Stock y las variantes ZE según VRAM disponible y compatibilidad del binario.

## Benchmarks y rendimiento

La card reporta mediciones propias de decodificación en caliente a 128K sobre 41 GGUF objetivo en una RTX 4080 SUPER (16 GB), sin incluir el llenado inicial del prompt:

| Configuracion | Tamano de fichero | Decodificacion en caliente a 128K | VRAM extra del servidor | Comparado con | Objetivos probados |
|---|---:|---:|---:|---|---:|
| 309 Stock | 321,90 MiB | 1,64–2,35× | +396–402 MiB | Glimmer solo | 21 |
| 563 Stock | 628,39 MiB | +6,3–17,3 % | +306–308 MiB | 309 Stock | 6 |
| 309 ZE | 348,32 MiB (+27 MiB) | +14–27 % | +70–78 MiB | 309 Stock | 9 |
| 563 ZE | 600,20 MiB (+25 MiB) | +31–60 % | +336–342 MiB | 309 Stock | 6 |

El rango 1,64–2,35× corresponde a los 21 pares con dos lanzamientos por configuración incluidos en el gráfico. No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM extra del draft: 396–402 MiB (309 Stock), 306–308 MiB adicionales frente al 309 Stock para 563 Stock, y 70–78 MiB (309 ZE) o 336–342 MiB (563 ZE) respecto al 309 Stock.
- GPU de referencia del autor: NVIDIA RTX 4080 SUPER de 16 GB, con pruebas sobre 41 GGUF objetivo, dos lanzamientos por configuración y contexto de 128K.
- GPUs objetivo según las etiquetas: configuraciones de 12 GB y 16 GB de VRAM; el paquete está etiquetado como low-vram y compactvram.
- Paquetes ZE: Linux x86-64, NVIDIA Ada SM89 (por ejemplo, RTX 4000) y CUDA 13.
- Compatibilidad de binario: `llama-server --help` debe listar `draft-dflash2`; el llama.cpp upstream está soportado mediante los ficheros Stock.
- Opciones de despliegue: llama-server de llama.cpp, con descarga mediante `llama download -hf` o `-hfd`, o descarga manual del GGUF y uso de `--model-draft`.
- Latencia y throughput: no se publican cifras absolutas (tokens por segundo) en la información disponible; solo los factores multiplicativos de la tabla anterior.

## Comparativa con modelos similares

| Modelo | Tamano / rol | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (objetivo) | 30B, modelo principal | 128k–512k | Base sin draft: 1× | Apache 2.0 (según el usarser de este repo) | meta-models/Muse-Glimmer-1.5-30B |
| DFlash2 309 Stock (este repo) | Asistente draft compacto, 321,90 MiB | Hereda del objetivo | 1,64–2,35× frente a Glimmer solo | Apache 2.0 | Disponible en este repo |
| DFlash2 563 Stock (este repo) | Asistente draft, 628,39 MiB | Hereda del objetivo | +6,3–17,3 % frente al 309 Stock | Apache 2.0 | Disponible en este repo |
| DFlash2 309 ZE / 563 ZE (este repo) | Asistente draft con servidor optimizado | Hereda del objetivo | +14–27 % / +31–60 % frente al 309 Stock | Apache 2.0 | Disponible en este repo |
| Otros drafts genéricos (EAGLE, Medusa, draft de capa) | Asistentes para decodificación especulativa | Depende del servidor | No disponible | No disponible | No disponible en la información proporcionada |

No se han encontrado en la información proporcionada comparativas con asistentes draft de terceros para el mismo modelo objetivo.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un modelo objetivo Glimmer 1.5 30B separado; no genera texto por sí solo.
- Requiere un llama.cpp que liste `draft-dflash2` en `--help`; sin esa opción no funcionará el flujo indicado.
- Varios ficheros comparten el sufijo `IQ2_XXS`, por lo que hay que especificar siempre el nombre completo del archivo.
- Los paquetes ZE solo funcionan en Linux x86-64 con NVIDIA Ada SM89 y CUDA 13, y ejecutan un servidor propio distinto del instalado.
- Las cifras de mejora se midieron en una RTX 4080 SUPER de 16 GB, a 128K y excluyendo el llenado inicial del prompt; no son garantía para otras GPUs, contextos o cuantizaciones del objetivo.
- El alcance del recuento de parámetros está sin verificar; no se debe inferir el tamaño de pesos ni la VRAM a partir del nombre del repo.
- El modelo objetivo declara únicamente inglés; el soporte multilingüe no está garantizado.
- Las cuantizaciones de 2 y 3 bits (IQ2_XXS, Q2_K, IQ3_XXS, etc.) implican pérdida de calidad frente a formatos mayores; el repo no incluye una evaluación de calidad por cuantización.
- Riesgo de alucinación y sesgos: dependen del modelo objetivo, no evaluados en esta card.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar la licencia del modelo objetivo por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-794-563-309-200MiB-GGUF
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base de la cuantización: meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de paquetes CompactVRAM 309MiB/563MiB: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF
- Fichero 309 Stock: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/Glimmer-1.5-30B-DFlash2-309MiB-stock-IQ2_XXS.gguf
- Fichero 563 Stock: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/Glimmer-1.5-30B-DFlash2-563MiB-stock-mixed-IQ2_XXS.gguf
- Paquete 309 ZE: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/bundles/glimmer-compactvram-309MiB-ze-linux-x86_64-cuda13-sm89.tar.gz
- Paquete 563 ZE: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/bundles/glimmer-compactvram-563MiB-ze-linux-x86_64-cuda13-sm89.tar.gz
- Instrucciones de ejecución (RUN.md): https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/RUN.md
- Dataset de benchmarks de 16 GB: https://huggingface.co/datasets/realmistaking/muse-glimmer-1.5-30b-16gb-benchmarks/viewer/dflash2_128k_quant_comparison/development
