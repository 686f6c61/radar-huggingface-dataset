# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Xylolabs/Qwen3.6-35B-A3B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen3.6-35B-A3B, publicado por Xylolabs. No es un modelo entrenado desde cero, sino una redistribucion optimizada para llama.cpp y llama-cli del modelo base Qwen/Qwen3.6-35B-A3B, con pesos de precision mixta generados mediante OBS y GPTQ. El repositorio incluye 18 variantes de cuantizacion, desde IQ1_S (7,484 GB) hasta Q8_0 (36,845 GB), con metricas de divergencia KL frente al BF16 del mismo modelo.

El modelo base tiene 34.660.610.688 parametros totales (aproximadamente 35B) y, segun la nomenclatura A3B, se trata de una arquitectura de mezcla de expertos con aproximadamente 3B de parametros activos por token. Esta combinacion permite ejecutar un modelo de 35B en hardware de consumo con cuantizaciones bajas, manteniendo un coste computacional por token equivalente al de un modelo de 3B activos. El repositorio acumula 17.650 descargas y esta orientado a despliegues locales con memoria limitada.

La relevancia actual del repositorio radica en la disponibilidad de cuantizaciones con metricas de calidad publicadas por variante (KL media, KL en wiki, chat y held-out), lo que permite elegir el compromiso tamano-calidad de forma informada. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_XS-Q8_0, IQ4_NL, Q2_K, Q3_K_M, Q4_K_S, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos con 34.660.610.688 parametros totales y una nomenclatura A3B que indica aproximadamente 3B de parametros activos por token. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, numero de expertos, datos de entrenamiento, numero de tokens vistos, composicion del dataset ni si hubo fases de RLHF o DPO.

El trabajo de Xylolabs consiste en generar pesos GGUF de precision mixta mediante OBS (Optimal Brain Surgeon) y GPTQ, calibrados para reducir el error de cuantizacion respecto al BF16 del mismo modelo. Las cuantizaciones se evaluaron frente al BF16 del propio modelo con `-ngl 99` sobre tres particiones de texto con igual peso (wiki, chat y held-out), y se publican valores de KL media, KL por particion y tasas de coincidencia top-1. La tabla de archivos incluye ademas el valor bpw (bits por peso) para las variantes marcadas como pendientes.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational del repositorio.
- Razonamiento y generacion de codigo: capacidades propias del modelo base Qwen3.6-35B-A3B, aunque no se detallan en la informacion disponible.
- Soporte multilingue limitado a ingles y coreano segun los metadatos del repositorio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con llama.cpp.
- No se documentan en la informacion proporcionada capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue local en equipos con GPU de consumo: las variantes IQ2_M (11,523 GB) o Q2_K (12,291 GB) permiten ejecutar un modelo de 35B en GPUs de 12-16 GB de VRAM, con una KL media de 0,117-0,142 frente al BF16.
- Servidores con 24 GB de VRAM: la variante Q4_K_M (22,123 GB) ofrece una KL media de 0,014858, adecuada para asistentes conversacionales en produccion con calidad cercana al modelo original.
- Entornos de memoria muy limitada: IQ1_S (7,484 GB) e IQ1_M (8,239 GB) permiten cargar el modelo en GPUs de 8 GB, aceptando una mayor perdida de calidad (metricas pendientes de publicacion).
- Aplicaciones en coreano e ingles: el modelo base declara soporte para ambos idiomas, por lo que las cuantizaciones son utilizables en tareas de generacion de texto y chat en esos dos idiomas.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KL media, KL por particion y graficas de coincidencia top-1, lo que permite a un equipo de investigacion seleccionar la cuantizacion optima para su presupuesto de memoria.
- Integracion en pipelines con llama.cpp: el formato GGUF y la compatibilidad con llama-cli (`llama-cli -m Qwen3.6-35B-A3B-Q4_K_M.gguf -ngl 99`) facilitan la inclusion del modelo en herramientas locales de generacion de texto.
- Prototipado rapido en estaciones de trabajo sin GPU de datacenter: al ser un MoE con aproximadamente 3B de parametros activos, el coste por token es bajo incluso en cuantizaciones de 4-5 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio publica unicamente metricas de fidelidad de cuantizacion frente al BF16 del mismo modelo:

| Cuantizacion | Tamano (GB) | KL media | KL wiki | KL chat | KL held | bpw |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_M | 11,523 | 0,141775 | 0,134445 | 0,086403 | 0,204478 | no disponible |
| Q2_K | 12,291 | 0,117136 | 0,107824 | 0,071933 | 0,171652 | no disponible |
| IQ3_XXS | 13,211 | 0,081447 | 0,068922 | 0,043709 | 0,131711 | no disponible |
| Q3_K_M | 16,839 | 0,035828 | 0,030494 | 0,022506 | 0,054484 | no disponible |
| IQ4_XS-Q8_0 | 19,536 | 0,019853 | 0,017360 | 0,012276 | 0,029922 | no disponible |
| Q4_K-Q8_0 | 20,543 | 0,018408 | 0,015488 | 0,011777 | 0,027959 | no disponible |
| Q4_K_M | 22,123 | 0,014858 | 0,012551 | 0,011227 | 0,020796 | no disponible |
| Q5_K_M | 26,456 | 0,008724 | 0,007332 | 0,006504 | 0,012336 | no disponible |
| Q6_K | 29,308 | 0,006908 | 0,006163 | 0,004780 | 0,009782 | no disponible |
| Q8_0 | 36,845 | 0,004220 | 0,003856 | 0,003284 | 0,005521 | no disponible |
| Q4_K_S | 16,490 | pendiente | pendiente | pendiente | pendiente | 3,806 |
| IQ4_NL | 18,029 | pendiente | pendiente | pendiente | pendiente | 4,161 |
| IQ3_M | 15,440 | pendiente | pendiente | pendiente | pendiente | 3,564 |
| IQ3_S | 13,002 | pendiente | pendiente | pendiente | pendiente | 3,001 |
| IQ2_S | 9,421 | pendiente | pendiente | pendiente | pendiente | 2,174 |
| IQ2_XXS | 9,497 | pendiente | pendiente | pendiente | pendiente | 2,192 |
| IQ2_XS | 10,507 | pendiente | pendiente | pendiente | pendiente | 2,425 |
| IQ1_M | 8,239 | pendiente | pendiente | pendiente | pendiente | 1,902 |
| IQ1_S | 7,484 | pendiente | pendiente | pendiente | pendiente | 1,727 |

Las variantes por debajo de 4,5 bpw estan marcadas en la model card como destinadas a entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 8 GB (IQ1_S, 7,484 GB de pesos) y 38 GB (Q8_0, 36,845 GB de pesos), mas el margen para contexto KV.
- GPU recomendadas: no disponibles de forma explicita en la informacion proporcionada. Por tamano de pesos, las variantes de 2-3 bits caben en GPUs de 12-16 GB; Q4_K_M (22,123 GB) requiere al menos 24 GB; Q8_0 (36,845 GB) requiere 40-48 GB.
- Cabe en GPU de consumo: si, en variantes IQ1_S, IQ1_M, IQ2_S, IQ2_XXS, IQ2_XS, IQ2_M, Q2_K, IQ3_S, IQ3_XXS e IQ3_M, con tamanos de pesos entre 7,484 y 15,440 GB.
- Opciones de despliegue: llama.cpp / llama-cli (comando documentado: `llama-cli -m Qwen3.6-35B-A3B-Q4_K_M.gguf -ngl 99`), y cualquier runtime compatible con GGUF. No se documentan otras opciones en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo base Qwen3.6-35B-A3B (35B totales, aproximadamente 3B activos, licencia Apache 2.0) es comparable en categoria a otros MoE de tamano similar, pero no se dispone de sus cifras de benchmarks ni de las de sus alternativas en el material facilitado.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M) estan declaradas por el autor como destinadas a entornos con memoria limitada, con perdida de calidad creciente; las variantes IQ1 e IQ2 presentan KL media de 0,117-0,142.
- Las variantes Q4_K_S, IQ4_NL, IQ3_M, IQ3_S, IQ2_S, IQ2_XXS, IQ2_XS, IQ1_M e IQ1_S tienen metricas de KL pendientes de publicacion, por lo que su calidad real no esta verificada.
- Los idiomas declarados son unicamente ingles y coreano; el rendimiento en castellano no esta documentado.
- No se documentan en la informacion disponible sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye informacion sobre datos de entrenamiento del modelo base que pueda afectar a obligaciones adicionales.
- El repositorio ocupa 317,6 GB en total; descargar todas las variantes no es practico y conviene seleccionar una unica cuantizacion.
- Al ser una cuantizacion de terceros (Xylolabs) sobre el modelo base de Qwen, la fidelidad final depende tanto del proceso OBS/GPTQ como de la variante elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
