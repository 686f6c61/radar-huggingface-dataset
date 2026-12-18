# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es un repositorio de cuantizaciones GGUF calibradas del modelo abliterated hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored, a su vez derivado del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview). Lo publica el usuario Xylolabs y esta pensado para su ejecucion en llama.cpp, con soporte para cuantizaciones de muy baja precision (desde IQ1_S) que permiten cargar un modelo de 422.234.747.987 parametros en equipos con memoria limitada.

El modelo base es un transformer de mezcla de expertos (MoE) con 422.1B parametros totales y 24.1B activos, ventana de contexto de 1M tokens, entrada multimodal texto e imagen, y esfuerzos de razonamiento configurables (low, high, max). La variante Uncensored aplica abliteration selectiva: solo 106 escritores del residual stream en bloques 8 a 49 se ortogonalizan contra el subespacio de rechazo, dejando intactos los expertos enrutados MXFP4.

La relevancia de esta publicacion reside en que ofrece cuantizaciones medidas y verificadas (KL, Top-1, answer check) sobre un modelo frontera abierto, con opciones desde 8.51 bpw hasta 1.74 bpw, lo que permite desplegar el modelo en configuraciones de memoria muy distintas, aunque el tamano del repositorio (1509.1 GB) y los requisitos de hardware siguen siendo elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido GDN + DSA (segun requisitos de llama.cpp con soporte nemochonk) |
| Parametros totales | 422.234.747.987 (422.1B) |
| Parametros activos | 24.1B |
| Longitud de contexto | 1M tokens (modelo base); ejemplo de uso con -c 32768 |
| Tipos de cuantizacion | Q8_0, MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (Mistral 5 Ecosystem Open-Weight License) |
| Formato de pesos | GGUF (multiples shards por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 422.1B parametros totales con 24.1B activos, arquitectura descrita en los requisitos de ejecucion como hibrida GDN + DSA (requiere un build de llama.cpp con soporte nemochonk). El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens, y en la variante de chat se menciona tokenizacion tekken de Mistral v15. El modelo base fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition.

La variante Uncensored se obtiene mediante abliteration: se ortogonalizan 106 escritores BF16 del residual stream en los bloques 8 a 49 contra el subespacio de rechazo, mientras que los expertos enrutados MXFP4 permanecen sin modificar. Las cuantizaciones GGUF se calibraron con llama-perplexity sobre 160x512 tokens en WikiText-2, Mistral v15 chat y texto held-out, usando imatrix. Los expertos MoE enrutados del modelo upstream son MXFP4 nativos de 4.25 bits; Q8_0 almacena todos los pesos en 8 bits uniformes para runtimes sin kernels MXFP4 nativos. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el dataset de preentrenamiento.

## Capacidades

- Generacion de texto con razonamiento configurable en tres niveles: low, high (por defecto) y max.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Fortaleza declarada en cargas de trabajo agenticas y de codigo, incluyendo uso de herramientas multi-paso y tareas de horizonte largo.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Soporte de tool calling y function calling, con recomendacion de descomponer tareas en pasos explicitos y definir las herramientas disponibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante uncensored/abliterated que reduce el comportamiento de rechazo en el residual stream.
- No se mencionan capacidades de audio ni de salida de imagen.

## Casos de uso

- Copilotos de codigo: el modelo puede integrarse en IDE o pipelines de CI/CD para generacion y revision de codigo, aprovechando su fortaleza declarada en coding y su ventana de 1M tokens para mantener contexto de repositorios completos.
- Flujos agenticos multi-paso: con soporte de tool calling y esfuerzo de razonamiento max, es adecuado para agentes que descomponen tareas y llaman a herramientas en secuencias largas.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes tecnicos o expedientes completos sin troceado agresivo, con entrada de imagenes para documentos escaneados.
- Automatizacion de tareas de terminal: los benchmarks del modelo base incluyen Terminal-Bench, lo que sugiere uso en entornos de linea de comandos y automatizacion de operaciones.
- Atencion al cliente con contexto largo: conversaciones multi-turno extendidas con historial completo gracias a la ventana de 1M tokens y al ajuste de esfuerzo de razonamiento segun la latencia requerida.
- Investigacion y experimentacion con modelos abliterated: el repositorio permite estudiar el efecto de la abliteration selectiva y de distintas cuantizaciones (de Q8_0 a IQ1_S) sobre la calidad medida con KL y Top-1.
- Despliegue en hosts con memoria limitada: las cuantizaciones de menos de 4.5 bits por peso (IQ3_XXS, IQ2_XS, IQ1_S) estan pensadas explicitamente para equipos con restricciones de memoria, a costa de mayor degradacion (KL de 0.127 a 1.152).

## Benchmarks y rendimiento

Metricas de cuantizacion medidas con llama-perplexity (160x512 tokens sobre WikiText-2, Mistral v15 chat y texto held-out):

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check | Shards |
|---|---:|---:|---:|---:|---:|---|
| Q8_0 | 448.96 GB | 8.51 | 0.00275 | 98.13% | 7/7 | 11 |
| MXFP4_MOE | 233.34 GB | 4.42 | 0.00263 | 98.14% | 7/7 | 6 |
| Q3_K_XL | 196.70 GB | 3.73 | 0.07213 | 91.33% | 7/7 | 5 |
| IQ3_XXS | 175.21 GB | 3.32 | 0.12733 | 87.91% | 7/7 | 4 |
| IQ2_XS | 138.22 GB | 2.62 | 0.48408 | 75.47% | 7/7 | 4 |
| IQ1_S | 91.70 GB | 1.74 | 1.15191 | 61.78% | 7/7 | 3 |

Benchmarks del modelo base (Mistral 5 Flash Preview, esfuerzo Max) segun Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Flash Preview (Max) | DeepSeek V4.1 Flash 1214 (Max) | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40.4 | 40.6 | 31.3 | 38.0 |
| AA-Briefcase v1.1 | 58.7 | 56.8 | 49.9 | 56.5 |
| AutomationBench-AA | 71.4 | 73.4 | 62.2 | 69.0 |
| GDP.pdf | 27 | 22.8 | 11.2 | 16.2 |
| FrontierCode 2.0-AA | 24.9 | 28.4 | 21.6 | 28.8 |
| Terminal-Bench 4.1 | 44.4 | 53.0 | 40.9 | 49.0 |
| Terminal-Bench-Science 0.1 | 22.9 | 30.5 | 9.5 | 1 |

## Requisitos de hardware

- Hardware de referencia del modelo base (sin cuantizar): 8xH100, 4xH200, 2xB200 o 2xB300.
- VRAM estimada para inferencia segun cuantizacion: desde 448.96 GB (Q8_0) hasta 91.70 GB (IQ1_S); MXFP4_MOE requiere 233.34 GB, Q3_K_XL 196.70 GB, IQ3_XXS 175.21 GB e IQ2_XS 138.22 GB.
- Cabe en GPU consumer solo en el extremo mas agresivo (IQ1_S, 91.70 GB) y aun asi requiere agregar VRAM de varias GPU o memoria del sistema; el resto de cuantizaciones excede la VRAM de una unica RTX 4090 (24 GB).
- Opciones de despliegue: llama.cpp / llama-server con build que incluya soporte nemochonk (GDN + DSA). Ejemplo de la model card: `llama-server -m IQ3_XXS/...-00001-of-00004.gguf -ngl 99 -fa on -fit off --special -c 32768 --host 0.0.0.0 --port 8080`.
- Requiere pasar `-fit off` y `--special` al usar llama-server con tokenizacion tekken de Mistral v15.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Intelligence Index | Licencia |
|---|---|---|---|---:|---|
| Mistral 5 Flash Preview (base de esta ficha) | 422.1B | 24.1B | 1M | 40.4 | Mistral 5 Ecosystem Open-Weight License |
| DeepSeek V4.1 Flash 1214 | 552B | 8B prefill / 16B decode | no disponible | 40.6 | no disponible |
| GLM-5.3 | 744B | 40B | no disponible | 31.3 | no disponible |
| Amazon Ergo | 1.1T | 55B | no disponible | 38.0 | no disponible |

En la comparativa del modelo base, Mistral 5 Flash Preview destaca en AA-Briefcase v1.1 (58.7) y GDP.pdf (27), queda por detras de DeepSeek V4.1 Flash 1214 en Intelligence Index total (40.4 frente a 40.6), AutomationBench-AA, FrontierCode 2.0-AA y Terminal-Bench 4.1, y por detras de Amazon Ergo en FrontierCode 2.0-AA y Terminal-Bench 4.1. Frente a GLM-5.3, supera en todos los benchmarks listados.

## Limitaciones y advertencias

- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- La abliteration reduce el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o no alineado con politicas de uso; en produccion conviene anadir filtros y evaluaciones propias.
- La cuantizacion degrada la calidad de forma medible: IQ2_XS (KL 0.484, Top-1 75.47%) e IQ1_S (KL 1.152, Top-1 61.78%) presentan perdidas sustanciales frente a MXFP4_MOE (KL 0.00263, Top-1 98.14%).
- El repositorio ocupa 1509.1 GB; es necesario descargar solo los shards de la cuantizacion elegida y mantener todos los ficheros de un mismo nivel en el mismo directorio.
- Requiere un build especifico de llama.cpp con soporte nemochonk (GDN + DSA) y flags especiales (`-fit off`, `--special`); otros runtimes pueden no funcionar.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones adicionales de uso; hay que revisar LICENSE.md y NOTICE antes de uso comercial.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no se han publicado tasas especificas para esta variante; el ajuste de esfuerzo de razonamiento (low/high/max) permite mitigar en parte, pero no elimina el riesgo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo abliterated upstream: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Benchmarks detallados del repo: BENCHMARKS.md (en el repositorio)
- Datos por tamano: accuracy-by-size.csv (en el repositorio)
- Checksums: MANIFEST (en el repositorio)
- Licencia: LICENSE.md (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
