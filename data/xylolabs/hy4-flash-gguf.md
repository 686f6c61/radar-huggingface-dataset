# Xylolabs/Hy4-flash-GGUF

## Resumen
Hy4-flash-GGUF es la distribucion cuantizada en formato GGUF de Hy4-flash-FP8, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Tencent y empaquetado por Xylolabs para su uso con llama.cpp. El modelo emplea una arquitectura MoE (mixture of experts) con 218.938.353.741 parametros totales en pesos completos y una ventana de contexto que, segun los ejemplos de despliegue de la model card, se emplea a 8K tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~219.000 millones de parametros en hardware de consumo y estaciones de trabajo mediante cuantizaciones de 2 a 8 bits, con sidecars multimodales (proyectores `mmproj`) en Q8_0 y BF16. El repositorio ocupa 1345,1 GB e incluye un fichero de importancia (`imatrix`) de 809,74 MB usado para optimizar la cuantizacion.

El modelo esta orientado a conversaciones multi-turno y casos multimodales en ingles y chino, y se distribuye bajo la licencia Tencent Hy License Version 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal imagen-texto-a-texto |
| Parametros totales | 218.938.353.741 (pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma oficial; los ejemplos de despliegue utilizan 8192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, NVFP4, Q4M-E5, Q4M-E4, IQ4_XS-E4, Q3_K_M-E4, IQ3_M-E4, IQ3_XXS-E4, IQ2_M-E4, IQ2_XXS-E4 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (llama.cpp), con sidecars mmproj Q8_0 y BF16 e imatrix |

## Arquitectura y entrenamiento
El modelo base es `tencent/Hy4-flash-FP8`, un checkpoint multimodal de tipo imagen-texto-a-texto con arquitectura MoE segun los tags del repositorio. La variante GGUF conserva la estructura de expertos y anade un tensor especial `per_layer_token_embd.weight`, que en los ejemplos de despliegue de Xylolabs se fuerza a CPU (`--override-tensor '^per_layer_token_embd\.weight$=CPU'`), lo que sugiere un componente de embeddings por capa que se gestiona fuera de la GPU.

La model card menciona "Engram" en la tabla de ajuste de hardware para H100, referencia a un componente de memoria que se aloja en RAM del host, y describe una variante denominada Hy4.1-flash con la misma arquitectura. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Si se documenta el proceso de cuantizacion: se emplea un fichero `Hy4-flash.imatrix.gguf` para aplicar importance matrix, y se publican metricas de Mean KL frente a BF16 sobre WikiText-2 y texto reservado para cada cuantizacion.

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes mediante los proyectores `mmproj-Hy4-flash-Q8_0.gguf` (784,52 MB) y `mmproj-Hy4-flash-BF16.gguf` (1,04 GB).
- Ejecucion integrada en llama.cpp con soporte de plantilla Jinja (`--jinja`) para chat.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Idiomas ingles y chino.
- Despliegue en modo servidor (`llama-server`) con control de paralelismo mediante `-np`.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso
- Servidor de chat multimodal en local: desplegar `llama-server -hf Xylolabs/Hy4-flash-GGUF:Q4M-E4` con el proyector Q8_0 para atender peticiones de imagen y texto desde aplicaciones internas sin dependencia de APIs externas.
- Estaciones de trabajo con una sola GPU de 96 GB (RTX PRO 6000): ejecutar `IQ4_XS-E4` (122,58 GB) con `-ngl 99`, cargando 86,5 GB en GPU y 36,0 GB en RAM, para tareas de analisis de documentos escaneados.
- Servidores con H200 de 141 GB: usar `Q4M-E4` (133,45 GB) en una unica GPU cuando se requiera mantener toda la inferencia en memoria de GPU.
- Mac Studio de 192 GB o 256 GB de memoria unificada: ejecutar `Q4_K_M` (165,13 GB) o `Q6_K` (193,25 GB) como servidor personal o de equipo pequeno en memoria unificada.
- Evaluacion de calidad de cuantizaciones: usar los datos de Mean KL (por ejemplo, Q4M-E4 con 0,1944 frente a Q8_0 con 0,1250) para elegir el compromiso tamano/calidad segun la RAM disponible.
- Investigacion sobre cuantizacion iMatrix en MoE multimodales: reproducir el pipeline con `Hy4-flash.imatrix.gguf` y comparar las metricas de KL publicadas para validar tecnicas de cuantizacion de eventos de expertos (sufijos `-E4`, `-E5`).
- Despliegue multi-usuario en hardware mixto GPU y RAM: repartir capas con `-ngl` (por ejemplo `-ngl 16` con IQ2_XXS-E4 para GPU de 24 GB) y aumentar `-np` para servir varias conversaciones concurrentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion (Mean KL frente a BF16 sobre WikiText-2 y texto reservado):

| Cuantizacion | Tamano | Mean KL |
|---|---:|---:|
| Q8_0 | 228,9 GB | 0,1250 |
| Q6_K | 193,3 GB | 0,1228 |
| Q5_K_M | 176,7 GB | 0,1395 |
| Q4_K_M | 165,1 GB | 0,1791 |
| Q4_K_S | 159,5 GB | 0,1872 |
| NVFP4 | 158,9 GB | 0,2162 |
| Q4M-E5 | 141,4 GB | 0,1825 |
| Q4M-E4 | 133,5 GB | 0,1944 |
| IQ4_XS-E4 | 122,6 GB | 0,2034 |
| Q3_K_M-E4 | 114,2 GB | 0,2920 |
| IQ3_M-E4 | 108,1 GB | 0,3567 |
| IQ3_XXS-E4 | 100,5 GB | 0,4043 |
| IQ2_M-E4 | 91,9 GB | 0,5555 |
| IQ2_XXS-E4 | 83,1 GB | 0,7312 |

## Requisitos de hardware
- VRAM estimada segun la tabla de la model card (colocacion de pesos para texto a 8K):
  - GPU de 24 GB: `IQ2_XXS-E4` (83,07 GB), `-ngl 16`, 18,3 GB en GPU y 64,8 GB en RAM, host de 96 GB.
  - GPU de 32 GB: `IQ2_M-E4` (91,90 GB), `-ngl 20`, 25,9 GB en GPU y 66,0 GB en RAM, host de 96 GB.
  - H100 de 80 GB: `IQ3_XXS-E4` (100,53 GB) con Engram en RAM del host.
  - RTX PRO 6000 de 96 GB: `IQ4_XS-E4` (122,58 GB), `-ngl 99`, 86,5 GB en GPU y 36,0 GB en RAM, host de 64 GB.
  - H200 de 141 GB: `Q4M-E4` (133,45 GB) en una sola GPU.
  - B200 de 180 GB: `Q4_K_M` (165,13 GB) en una sola GPU.
  - B300 de 288 GB: `Q8_0` (228,86 GB) en una sola GPU.
- Memoria unificada: 128 GB (DGX Spark / Mac Studio) para `Q3_K_M-E4` (114,22 GB); 192 GB (Mac Studio) para `Q4_K_M` (165,13 GB); 256 GB (Mac Studio) para `Q6_K` (193,25 GB).
- Cabe en GPU de consumo de 24 GB y 32 GB con cuantizaciones de 2 bits y descarga parcial de capas a RAM del sistema; no cabe integramente en una GPU de consumo con cuantizaciones de 4 bits o superiores.
- Opciones de despliegue: llama.cpp (`llama-server`), con `-hf` para descarga directa y proyector de imagenes; el loader actual no carga `Q5_K_M`, `Q6_K` ni `Q8_0`, que requieren la build b12755 o superior (los `Q4_K_M`, `Q4_K_S` y `NVFP4` requieren b13735 o superior).
- Throughput: con `-np 1` la velocidad pasa de 57 a 77 tokens/s segun la model card (medido con Hy4.1-flash, misma arquitectura). No se documentan latencias por peticion.
- Ajuste recomendado: `--load-mode mmap --lazy-mode on -ngl 99 --jinja -c 8192 -np 1` y forzar `per_layer_token_embd.weight` a CPU.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada. La referencia interna citada es Hy4.1-flash, con la misma arquitectura, empleada para medir el efecto de `-np 1` en el rendimiento.

## Limitaciones y advertencias
- Licencia Tencent Hy License Version 1.0: es una licencia propietaria con condiciones propias; debe revisarse antes de cualquier uso comercial, especialmente los terminos de distribucion derivada y de servicio de modelo.
- Solo se declaran los idiomas ingles y chino; no hay garantia de calidad en castellano.
- Modelo multimodal: sin el proyector `mmproj` cargado (por ejemplo con `--no-mmproj`), la capacidad de imagen queda deshabilitada.
- Incompatibilidad conocida: las cuantizaciones `Q5_K_M`, `Q6_K` y `Q8_0` no cargan en las versiones actuales de llama.cpp, solo en la build b12755.
- Las cuantizaciones `Q4_K_M`, `Q4_K_S` y `NVFP4` requieren b13735; en la nota de cambio de 2026-12-29 se indica redescargar el fichero 2 de `Q4_K_M` y ambos ficheros de `Q4_K_S` y `NVFP4`.
- Las cuantizaciones de 2 bits (IQ2_XXS-E4, IQ2_M-E4) tienen un Mean KL alto (0,7312 y 0,5555), lo que implica perdida de fidelidad apreciable frente a BF16.
- No se publican resultados de benchmarks de tarea (MMLU, GSM8K, HumanEval), por lo que no hay evidencia publicada de calidad frente a otros modelos.
- No se documenta el numero de parametros activos por token ni el numero de expertos, lo que dificulta estimar el coste real de inferencia.
- El repo ocupa 1345,1 GB; el almacenamiento necesario para descargar todas las variantes es considerable.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad o seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/hy4-flash-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/NOTICE
- Benchmarks: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/Hy4-flash-GGUF/blob/main/accuracy-by-size.csv
