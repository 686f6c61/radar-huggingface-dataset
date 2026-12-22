# Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF

## Resumen

RLDX-1.1-FT-GR1-Backbone-GGUF es una cuantizacion en formato GGUF de los pesos del tronco (backbone) del modelo RLWRLD/RLDX-1.1-FT-GR1, publicada por Xylolabs para su uso con llama.cpp en tareas de extraccion de caracteristicas (feature extraction). El modelo base esta construido sobre una arquitectura Qwen3-VL, con un decodificador de 18 capas y una torre de vision de 27 bloques, y esta orientado a politicas de robotica.

El repositorio contiene unicamente los pesos del backbone, es decir, sin las cabezas de politica ni el resto de componentes no troncales (listados en OMITTED-TENSORS.tsv). Su proposito principal es obtener embeddings de la capa 17, por lo que la pipeline declarada es feature-extraction y no generacion de texto. Incluye cuantizaciones desde Q8_0 (5,035 GB) hasta Q2_K (2,010 GB), con metricas de divergencia KL y similitud coseno de embeddings frente al backbone en BF16.

Con 4.732.314.112 parametros en los metadatos del Hub y un tamano de repositorio de 31,6 GB, el modelo resulta relevante para quienes necesitan desplegar el tronco de una politica robotica multimodal en entornos con memoria limitada usando llama.cpp, sin depender de las cabezas completas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (decodificador de 18 capas y torre de vision de 27 bloques) |
| Parametros totales | 4.732.314.112 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | RLWRLD Model License v2.0 (componentes Qwen3-VL bajo Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj en Q8_0 y BF16 e imatrix |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del backbone de RLWRLD/RLDX-1.1-FT-GR1, que a su vez se basa en Qwen3-VL. La arquitectura combina un decodificador transformer de 18 capas con una torre de vision de 27 bloques, lo que habilita el procesamiento conjunto de texto e imagen. Al tratarse de una version "backbone-only", se han eliminado las cabezas no troncales (documentadas en OMITTED-TENSORS.tsv), de modo que el modelo no genera texto ni acciones de politica: su salida son representaciones internas, en particular los embeddings de la capa 17.

Las cuantizaciones se han generado con imatrix (RLDX-1.1-FT-GR1-Backbone.imatrix.gguf) y se acompanan de sidecars mmproj en Q8_0 (1,16 GB) y BF16 (0,75 GB) para el componente de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Extraccion de caracteristicas y embeddings de la capa 17 mediante llama.cpp con soporte `qwen3vl`.
- Procesamiento multimodal texto-imagen gracias a la torre de vision de 27 bloques y a los sidecars mmproj.
- Pooling configurable en el servidor de embeddings (`--pooling mean` en el ejemplo de la model card).
- Compatible con endpoints (`endpoints_compatible`) y con el pipeline de feature-extraction.
- No incluye generacion de texto, tool calling, razonamiento multi-paso ni modo de pensamiento, al haberse eliminado las cabezas no troncales.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de embeddings para politicas roboticas: el modelo permite obtener representaciones de la capa 17 que alimentan cabezas de politica o controladores externos, manteniendo la fidelidad del backbone en BF16 con cuantizaciones de 3 a 5 GB.
- Servidor de embeddings multimodal en produccion: con `llama-server --embeddings --pooling mean` se puede exponer un endpoint HTTP que procese pares texto-imagen y devuelva vectores para busqueda o recuperacion.
- Busqueda semantica de imagenes y texto: los embeddings de la capa 17 permiten indexar y recuperar contenido multimodal en sistemas de RAG o catalogos visuales.
- Clasificacion y deteccion sobre representaciones preentrenadas: al congelar el backbone y entrenar cabezas ligeras, se reutiliza el conocimiento de Qwen3-VL en tareas downstream sin cargar el modelo completo.
- Despliegue en entornos con memoria limitada: las variantes IQ4_XS (2,714 GB) o Q3_K_M (2,464 GB) permiten ejecutar el backbone en GPUs de consumo o en CPU, con una similitud coseno de embeddings superior a 0,999.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y coseno por cuantizacion facilitan elegir el compromiso entre tamano y fidelidad en pipelines de investigacion.
- Integracion en pipelines de robotica con llama.cpp: al usar el formato GGUF y el soporte `qwen3vl`, el modelo se integra en flujos existentes de llama.cpp sin requerir frameworks adicionales.

## Benchmarks y rendimiento

Medido en NVIDIA H200 con llama.cpp (`-ngl 99`) frente al backbone en BF16 sobre WikiText-2, chat, texto reservado y 12 sondas de embeddings de la capa 17:

| Cuantizacion | Tamano | KL media | Coseno emb. capa 17 (nRMSE) |
|---|---:|---:|---:|
| Q8_0 | 5,035 GB | 0,00789 | 0,99997 (0,0081) |
| Q6_K | 3,888 GB | 0,01063 | 0,99997 (0,0078) |
| Q5_K_M | 3,409 GB | 0,01758 | 0,99993 (0,0115) |
| Q4_K_M | 2,957 GB | 0,04786 | 0,99976 (0,0212) |
| IQ4_NL | 2,840 GB | 0,05968 | 0,99967 (0,0245) |
| IQ4_XS* | 2,714 GB | 0,06125 | 0,99968 (0,0243) |
| Q3_K_M* | 2,464 GB | 0,14137 | 0,99924 (0,0373) |
| IQ3_M* | 2,349 GB | 0,20126 | 0,99889 (0,0451) |
| IQ3_XXS* | 2,044 GB | 0,38057 | 0,99785 (0,0631) |
| Q2_K* | 2,010 GB | 0,42027 | 0,99728 (0,0718) |

Las variantes marcadas con asterisco estan por debajo de 4,5 bpw y estan pensadas para entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 2 GB (Q2_K) y 5 GB (Q8_0) para los pesos del backbone, mas 0,75-1,16 GB para el sidecar mmproj en BF16 o Q8_0.
- GPU recomendadas: el autor ha medido con NVIDIA H200 (`-ngl 99`); cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones bajas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores para Q4_K_M e inferiores; las variantes IQ3 y Q2 amplian el margen en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling mean`), y cualquier runtime compatible con GGUF y `qwen3vl`; requiere sidecars mmproj para la parte de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RLDX-1.1-FT-GR1-Backbone-GGUF | 4,73 B | no disponible | GGUF | RLWRLD v2.0 (no comercial sin permiso) | Solo backbone, feature extraction |
| RLWRLD/RLDX-1.1-FT-GR1 | no disponible | no disponible | no disponible | RLWRLD v2.0 | Modelo base completo con cabezas de politica |
| Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix | no disponible | no disponible | no disponible | no disponible | Politica robotica completa para Tenstorrent Tensix |

No se dispone de datos suficientes para comparar el rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Al ser "backbone-only", no genera texto ni acciones: no debe usarse como modelo conversacional ni como politica completa.
- La licencia RLWRLD Model License v2.0 prohibe el uso comercial sin permiso escrito; los componentes Qwen3-VL heredados permanecen bajo Apache-2.0.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_M, IQ3_XXS, Q2_K) degradan notablemente la KL media (hasta 0,42 en Q2_K) y estan destinadas a entornos con memoria limitada.
- Requiere llama.cpp con soporte `qwen3vl` y los sidecars mmproj para el procesamiento de vision; sin ellos la parte multimodal no funciona.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion, al no ser un modelo generativo.
- El repositorio ocupa 31,6 GB en total, aunque cada archivo de cuantizacion individual es mucho menor.
- La fecha de creacion y actualizacion del repositorio es de diciembre de 2026, por lo que el ecosistema de soporte puede estar en evolucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Backbone-GGUF
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1
- Politica completa: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
- Licencia Apache-2.0 de componentes Qwen3-VL: LICENSE-APACHE-2.0 y NOTICE (en el repositorio)
- Benchmarks detallados: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio)
- Tensiones omitidas: OMITTED-TENSORS.tsv (en el repositorio)
