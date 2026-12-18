# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Xylolabs/Qwen3.6-35B-A3B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Qwen/Qwen3.6-35B-A3B, generada por Xylolabs para su ejecucion con llama.cpp y otros motores compatibles con GGUF. El modelo base es un transformer Qwen de 34.660.610.688 parametros (aproximadamente 34,66 mil millones) con arquitectura MoE (denominacion A3B, con aproximadamente 3 mil millones de parametros activos por token segun la nomenclatura del modelo base). Esta ficha describe la version cuantizada publicada por Xylolabs, no el modelo original en BF16.

El repositorio ofrece un abanico amplio de cuantizaciones, desde IQ2_M (11,523 GB) hasta Q8_0 (36,845 GB), con tablas de fidelidad frente a BF16 medidas en una NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, conversacion y texto reservado. Esto lo convierte en una opcion practica para desplegar un modelo de ~35B en hardware con VRAM limitada, eligiendo el equilibrio entre tamano y perdida de calidad (KL media).

La relevancia actual radica en que permite ejecutar localmente un modelo de gran tamano con cuantizaciones por debajo de 4,5 bits por peso (IQ2_M, Q2_K, IQ3_XXS) para entornos con poca memoria, y cuantizaciones de alta fidelidad (Q6_K, Q8_0) para servidores. La licencia Apache-2.0 facilita el uso comercial, y el soporte declarado de ingles y coreano cubre escenarios bilingues concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen con arquitectura MoE (denominacion A3B del modelo base) |
| Parametros totales | 34.660.610.688 (~34,66B) |
| Parametros activos | ~3B (segun la nomenclatura A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS-Q8_0, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (y otras en la pestana Files) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), segun indica la nomenclatura A3B del identificador. El repositorio de Xylolabs no documenta detalles del entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF/DPO), por lo que esa informacion debe consultarse en la model card del modelo base. No se dispone de datos sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

La contribucion tecnica de este repositorio es la cuantizacion: se han generado pesos GGUF con diferentes esquemas (K-quants, I-quants y combinaciones mixtas como IQ4_XS-Q8_0 o Q4_K-Q8_0), acompanados de una evaluacion de fidelidad frente a BF16 mediante divergencia KL media sobre WikiText-2, conversacion y texto reservado, medida en NVIDIA H200 con llama.cpp y `-ngl 99`. Las cuantizaciones marcadas con asterisco estan por debajo de 4,5 bits por peso y se orientan a entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6-35B-A3B (no detallados en la informacion disponible).
- Compatibilidad con llama.cpp mediante el formato GGUF y ejecucion con `llama-cli -m <archivo>.gguf -ngl 99`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad multilingue limitada a ingles y coreano segun los metadatos.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: usando Q4_K_M (22,123 GB) o IQ4_XS-Q8_0 (19,536 GB) se puede ejecutar el modelo con llama.cpp en GPUs de 24 GB (por ejemplo, RTX 4090) con offload completo (`-ngl 99`), manteniendo una KL media de 0,014858 y 0,019853 respectivamente frente a BF16.
- Servidores con VRAM muy limitada: las variantes IQ2_M (11,523 GB) y Q2_K (12,291 GB) permiten cargar el modelo en GPUs de 12-16 GB, aceptando una perdida de fidelidad mayor (KL media 0,141775 y 0,117136) para tareas de generacion menos sensibles a la precision.
- Asistentes conversacionales bilingues ingles-coreano: el modelo base y sus cuantizaciones declaran soporte de ambos idiomas, adecuado para atencion al cliente o chatbots en esos mercados.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye tablas de KL media, KL por dominio (WikiText-2, chat, held-out) y graficas de top-1 match frente a tamano, utiles para estudiar el compromiso entre compresion y calidad en modelos MoE de ~35B.
- Integracion en pipelines de inferencia basados en llama.cpp: al ser GGUF, puede servirse con llama.cpp server o envoltorios compatibles (Ollama, entre otros) para prototipos y pruebas de concepto.
- Generacion de texto en entornos sin acceso a la nube: al ejecutarse localmente con llama.cpp, permite procesar texto sensible sin enviar datos a servicios externos, con la cuantizacion Q6_K (29,308 GB) o Q8_0 (36,845 GB) para maxima fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si publica metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL media y por dominio) medidas en NVIDIA H200 con llama.cpp (`-ngl 99`):

| Cuantizacion | Tamano | KL media | Wiki KL | Chat KL | Held KL |
|---|---:|---:|---:|---:|---:|
| IQ2_M* | 11,523 GB | 0,141775 | 0,134445 | 0,086403 | 0,204478 |
| Q2_K* | 12,291 GB | 0,117136 | 0,107824 | 0,071933 | 0,171652 |
| IQ3_XXS* | 13,211 GB | 0,081447 | 0,068922 | 0,043709 | 0,131711 |
| Q3_K_M* | 16,839 GB | 0,035828 | 0,030494 | 0,022506 | 0,054484 |
| IQ4_XS-Q8_0* | 19,536 GB | 0,019853 | 0,017360 | 0,012276 | 0,029922 |
| Q4_K-Q8_0 | 20,543 GB | 0,018408 | 0,015488 | 0,011777 | 0,027959 |
| Q4_K_M | 22,123 GB | 0,014858 | 0,012551 | 0,011227 | 0,020796 |
| Q5_K_M | 26,456 GB | 0,008724 | 0,007332 | 0,006504 | 0,012336 |
| Q6_K | 29,308 GB | 0,006908 | 0,006163 | 0,004780 | 0,009782 |
| Q8_0 | 36,845 GB | 0,004220 | 0,003856 | 0,003284 | 0,005521 |

Las cuantizaciones con asterisco estan por debajo de 4,5 bits por peso y se destinan a configuraciones con memoria limitada. El repositorio remite a BENCHMARKS.md y accuracy-by-size.csv para comparaciones completas y puntuaciones top-1.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,5 GB (IQ2_M) y 36,8 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV y overhead del runtime.
- GPU recomendadas segun cuantizacion: Q4_K_M (22,1 GB) e IQ4_XS-Q8_0 (19,5 GB) encajan en GPUs de 24 GB como RTX 4090 o A10G; Q6_K (29,3 GB) y Q8_0 (36,8 GB) requieren GPUs de 40-48 GB o superiores (A100 40/80 GB, H100, L40S); IQ2_M y Q2_K pueden ejecutarse en GPUs de 12-16 GB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizaciones de hasta Q4_K_M; en GPUs de 16 GB con IQ3_XXS o inferiores; en GPUs de 12 GB con IQ2_M o Q2_K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y otros motores compatibles con GGUF; los tags del Hub indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Las mediciones de fidelidad se realizaron en NVIDIA H200 con llama.cpp (`-ngl 99`), pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento en tareas para este modelo en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos MoE de ~30-35B en GGUF):

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-GGUF | 34,66B | ~3B (segun nomenclatura A3B) | No disponible | Apache-2.0 | GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 34,66B | ~3B (segun nomenclatura A3B) | No disponible | Apache-2.0 | Safetensors (BF16) |
| Alternativas MoE de ~30B en GGUF | No disponible | No disponible | No disponible | No disponible | GGUF |

No se han encontrado en la informacion proporcionada resultados de benchmarks que permitan comparar el rendimiento de este modelo frente a alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; deben evaluarse en la model card del modelo base Qwen/Qwen3.6-35B-A3B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; las cuantizaciones de baja precision (IQ2_M, Q2_K, IQ3_XXS) incrementan la divergencia frente a BF16 (KL media de 0,081 a 0,142) y pueden degradar la coherencia.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible en la informacion proporcionada; los idiomas declarados son solo ingles y coreano, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; debe conservarse el aviso de licencia.
- Caveats para produccion: las cuantizaciones por debajo de 4,5 bits por peso estan pensadas para entornos con memoria limitada y no para maxima calidad; el tamano del repositorio (317,6 GB) implica que descargar el conjunto completo de cuantizaciones no es practico, conviene descargar solo el archivo deseado; no hay datos publicados de latencia ni throughput; la fecha de creacion del repositorio (2026-11-14) y actualizacion (2026-12-17) deben verificarse frente a la disponibilidad actual del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
