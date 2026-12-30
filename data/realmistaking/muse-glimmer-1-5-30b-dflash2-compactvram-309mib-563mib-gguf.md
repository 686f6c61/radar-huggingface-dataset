# realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF

## Resumen

Muse Glimmer 1.5 30B DFlash2 CompactVRAM es un paquete de modelos borrador (draft models) en GGUF diseñado para acelerar la decodificación especulativa de un modelo objetivo separado: Muse Glimmer 1.5 30B. Lo publica el usuario realmistaking sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-assistant, y su propósito no es generar texto por sí mismo, sino actuar como asistente especulativo en llama.cpp mediante el tipo de borrador `draft-dflash2`.

La relevancia de esta publicación radica en su optimización extrema de memoria: los borradores compactos ocupan aproximadamente 309 MiB y 563 MiB de pesos, con paquetes adicionales "ZE" (Zero Entropy) que añaden entre 25 y 27 MiB para un servidor optimizado en Linux x86-64 con CUDA 13 y arquitectura SM89. Según la model card, el borrador de 309 MiB añade entre 396 y 402 MiB de VRAM pico al servidor y multiplica por 1,64–2,35 la velocidad de decodificación en caliente respecto a Glimmer solo con contexto de 128K, medido sobre 41 GGUF objetivo en una RTX 4080 SUPER de 16 GB.

El conjunto está pensado para entornos con VRAM limitada (12 GB y 16 GB) que necesitan mantener contextos largos de 128K o 512K sin sacrificar el modelo objetivo. El repositorio ocupa 4,0 GB e incluye múltiples cuantizaciones experimentales (IQ2_XXS, IQ2_XS, IQ3_S, Q2_K, entre otras) y variantes de selección de tablas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa (DFlash2) sobre llama.cpp; arquitectura interna del borrador no disponible |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; los tags mencionan variantes de 7.460M a 10.650M, pero no se confirma) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 128K y 512K (según tags y benchmarks a 128K) |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q2_K, Q3_K_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_M, UD-IQ3_XXS, UD-IQ3_M, UD-Q2_K_XL, UD-Q3_K_XL y variantes GSQ-RCO y AD-IQ2 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del borrador ni sobre su proceso de entrenamiento en la documentación proporcionada. El modelo base es meta-models/Muse-Glimmer-1.5-30B-assistant, y esta publicación es una cuantización de un asistente de decodificación especulativa, no un modelo generativo autónomo.

La innovación técnica destacable es el mecanismo DFlash2 integrado en llama.cpp (`--spec-type draft-dflash2`), que permite usar estos borradores junto a un modelo objetivo Muse Glimmer 1.5 30B sin necesidad de fork ni compilación adicional. Los paquetes ZE (Zero Entropy) incluyen un servidor optimizado separado para Linux x86-64, NVIDIA Ada SM89 y CUDA 13, con decodificación adaptativa. Las variantes "Stock 563" expanden dos tablas de selección para compatibilidad con llama.cpp upstream, pasando de 600,20 MiB a 615,92 MiB de pesos en un archivo de 628,39 MiB.

## Capacidades

- Aceleración de decodificación especulativa para Muse Glimmer 1.5 30B en llama.cpp.
- Compatibilidad con contextos largos de 128K y 512K.
- Funcionamiento en entornos de VRAM reducida (12 GB y 16 GB).
- Integración directa con `llama-server` mediante `--model-draft` y `--spec-type draft-dflash2`.
- Descarga automática mediante `llama download -hf`.
- Paquetes ZE con servidor optimizado para Linux x86-64, SM89 y CUDA 13.
- No es un modelo conversacional ni generativo por sí mismo: requiere un modelo objetivo separado.

## Casos de uso

- Inferencia local en GPU de 16 GB: usar el borrador de 309 MiB junto a un GGUF objetivo de Glimmer 1.5 30B para obtener 1,64–2,35× de velocidad de decodificación en caliente a 128K sin exceder el presupuesto de VRAM.
- Despliegue en GPU de 12 GB: emplear el borrador compacto para mantener contextos de 128K en tarjetas con menos memoria, donde un modelo objetivo solo no cabría con margen suficiente.
- Servidores de producción con llama.cpp: añadir `--spec-type draft-dflash2` y `--model-draft` al servidor existente sin recompilar ni cambiar el GGUF objetivo.
- Evaluación comparativa de cuantizaciones: el repositorio incluye un dataset de benchmarks (dflash2_128k_quant_comparison) con 41 GGUF objetivo probados en RTX 4080 SUPER para decidir qué cuantización usar.
- Entornos con CUDA 13 y SM89: desplegar los paquetes ZE en Linux x86-64 para obtener entre un 14 % y un 60 % de mejora adicional sobre el borrador stock, según el tamaño.
- Distribución de modelos: los distribuidores pueden empaquetar el borrador de 309 MiB junto a su GGUF objetivo para ofrecer decodificación especulativa lista para usar.

## Benchmarks y rendimiento

| Configuración | Tamaño de archivo | Decodificación en caliente a 128K | VRAM extra del servidor | Comparado con | Objetivos probados |
|---|---:|---:|---:|---|---:|
| 309 Stock | 321,90 MiB | 1,64–2,35× | +396–402 MiB | Glimmer solo | 21 |
| 563 Stock | 628,39 MiB | +6,3–17,3 % | +306–308 MiB | 309 Stock | 6 |
| 309 ZE | 348,32 MiB (+27 MiB) | +14–27 % | +70–78 MiB | 309 Stock | 9 |
| 563 ZE | 600,20 MiB (+25 MiB) | +31–60 % | +336–342 MiB | 309 Stock | 6 |

Las mediciones se realizaron en una RTX 4080 SUPER de 16 GB sobre 41 GGUF objetivo a 128K. El rango de 1,64–2,35× cubre los 21 pares con dos lanzamientos por configuración y excluye el llenado inicial del prompt. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM adicional para el borrador: +396–402 MiB con 309 Stock, +306–308 MiB con 563 Stock, +70–78 MiB con 309 ZE y +336–342 MiB con 563 ZE.
- GPU de referencia en las pruebas: NVIDIA RTX 4080 SUPER de 16 GB.
- Cabe en GPU de consumo de 12 GB y 16 GB según los tags y la documentación.
- Paquetes ZE: requieren Linux x86-64, NVIDIA Ada SM89 y CUDA 13.
- Despliegue: `llama-server` de llama.cpp con soporte para `draft-dflash2` y `llama download` para descarga automática.
- Throughput: 1,64–2,35× la velocidad de decodificación en caliente de Glimmer solo a 128K con 309 Stock; hasta +60 % adicional con 563 ZE.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B DFlash2 309 Stock | Borrador especulativo | 321,90 MiB (archivo) | 128K / 512K | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B DFlash2 563 Stock | Borrador especulativo | 628,39 MiB (archivo) | 128K / 512K | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B DFlash2 309 ZE | Borrador especulativo optimizado | 348,32 MiB (archivo) | 128K / 512K | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B (objetivo) | Modelo objetivo | 30B | No disponible | No disponible | Hugging Face |

No se dispone de información sobre otros borradores especulativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere un modelo objetivo Muse Glimmer 1.5 30B separado para funcionar.
- Solo soporta inglés según los metadatos del repositorio.
- Los paquetes ZE están restringidos a Linux x86-64, NVIDIA Ada SM89 y CUDA 13; no funcionan en otras plataformas.
- Las variantes Stock y ZE no son intercambiables sin ajustar los flags del servidor y el archivo de borrador.
- Varios archivos comparten el nombre IQ2_XXS, por lo que es obligatorio especificar el nombre completo del archivo al descargar.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se han publicado evaluaciones de calidad de generación ni benchmarks estándar; las métricas disponibles son exclusivamente de velocidad de decodificación.
- Riesgo de alucinación y sesgos: no evaluados en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el objetivo deben verificar sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de benchmarks: https://huggingface.co/datasets/realmistaking/muse-glimmer-1.5-30b-16gb-benchmarks
- Instrucciones RUN.md: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/RUN.md
- Descarga 309 Stock: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/Glimmer-1.5-30B-DFlash2-309MiB-stock-IQ2_XXS.gguf
- Descarga 563 Stock: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/Glimmer-1.5-30B-DFlash2-563MiB-stock-mixed-IQ2_XXS.gguf
