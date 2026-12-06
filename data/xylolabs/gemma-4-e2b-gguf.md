# Xylolabs/gemma-4-E2B-GGUF

## Resumen

Gemma 4 E2B es un modelo de lenguaje multimodal desarrollado por Google DeepMind, publicado en abierto bajo licencia Apache 2.0. Forma parte de la familia Gemma 4, que incluye cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) con arquitecturas densas y de mezcla de expertos (MoE). El modelo procesa texto e imagen como entrada (y audio en los tamanos E2B, E4B y 12B) y genera texto como salida, con una ventana de contexto de hasta 256.000 tokens y soporte para mas de 140 idiomas.

La ficha que nos ocupa corresponde a la cuantizacion GGUF publicada por Xylolabs para su uso con `llama.cpp`. Esta version elimina las torres de vision y audio del modelo original, por lo que es exclusivamente de texto, y ofrece ocho niveles de cuantizacion (desde Q8_0 hasta Q2_K) con metricas de divergencia KL frente a los pesos BF16 de referencia. El modelo base cuenta con 4.647.450.147 parametros totales.

Su relevancia practica radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware de consumo con un peso de entre 3 y 5 GB, manteniendo una fidelidad alta en las cuantizaciones Q8_0, Q6_K y Q5_K_M (top-1 superior al 95 % frente a BF16). Es una opcion realista para despliegues en GPU de 24 GB o en equipos con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; densa o MoE segun variante, no especificado para E2B) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256.000 tokens (modelo base); 32.000 tokens recomendados en la guia de hardware de esta cuantizacion |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con fichero imatrix) |
| Idiomas soportados | Ingles y coreano declarados en esta cuantizacion; el modelo base soporta mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos (MoE). Gemma 4 incorpora modos de razonamiento configurables (thinking modes) y procesamiento multimodal de texto, imagen (con relacion de aspecto variable) y audio en las variantes E2B, E4B y 12B. El informe tecnico esta referenciado en arXiv:2607.02770. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas.

Esta cuantizacion concreta ha sido generada por Xylolabs con `llama.cpp` (version b8730 o superior) y elimina las torres de vision y audio, conservando unicamente los pesos de texto. Incluye un fichero `.imatrix` para las cuantizaciones IQ, lo que mejora la calidad de los niveles bajos. Las metricas de fidelidad se calculan sobre WikiText-2 y sobre un conjunto held-out, comparando la divergencia KL y la coincidencia top-1 frente a los pesos BF16 de referencia.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think) en el modelo base.
- Capacidades de codigo y matematicas heredadas de la familia Gemma 4.
- Procesamiento multimodal de imagen y audio en el modelo original (no incluido en esta cuantizacion GGUF, que es solo texto).
- Soporte multilingue de mas de 140 idiomas en el modelo base; esta cuantizacion declara ingles y coreano.
- No se especifica en la informacion disponible soporte de tool calling, function calling ni capacidades de agente multi-paso para esta variante.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Inferencia local en GPU de consumo: con el fichero Q4_K_M (3,4 GB) el modelo cabe en tarjetas de 8-12 GB y deja espacio para contexto amplio, lo que permite desplegar generacion de texto en un portatil con GPU dedicada.
- Generacion de texto en produccion con `llama.cpp`: la version Q8_0 (4,96 GB) mantiene un 98,17 % de coincidencia top-1 con BF16, adecuada para servicios que priorizan fidelidad sobre tamano.
- Procesamiento de documentos largos: la ventana de contexto del modelo base (hasta 256K tokens) permite resumir o extraer informacion de documentos extensos; la guia de hardware recomienda 32K tokens para un equilibrio entre memoria y contexto.
- Traduccion y atencion multilingue: el soporte de mas de 140 idiomas del modelo base lo hace util para traduccion automatica y asistentes en varios idiomas, con especial cobertura declarada de ingles y coreano.
- Asistentes conversacionales en entornos con recursos limitados: los ficheros Q3_K_M y Q2_K (3,2 y 3,0 GB) permiten ejecutar el modelo en equipos con poca VRAM, a costa de una perdida notable de fidelidad (top-1 del 82,3 % y 69,0 % respectivamente).
- Despliegue en estaciones de trabajo con memoria unificada: en Mac Studio M5 Max o DGX Spark el fichero Q8_0 se ejecuta con 32K de contexto, habilitando entornos de desarrollo sin GPU dedicada.
- Prototipado e investigacion: al ser Apache 2.0 y estar cuantizado, sirve para experimentar con la familia Gemma 4 sin necesidad de infraestructura de servidor.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (WikiText-2 y held-out) frente a los pesos BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 0,001667 | 98,167 % | 0,002171 | 97,706 % | 6/7 |
| Q6_K | 3,840 GB | 0,004696 | 96,990 % | 0,005515 | 95,745 % | 6/7 |
| Q5_K_M | 3,627 GB | 0,011240 | 95,147 % | 0,012424 | 93,961 % | 6/7 |
| Q4_K_M | 3,427 GB | 0,040073 | 91,225 % | 0,043000 | 88,922 % | 6/7 |
| Q4_K_S | 3,365 GB | 0,043101 | 90,696 % | 0,048305 | 88,216 % | 7/7 |
| IQ4_XS | 3,303 GB | 0,048299 | 90,480 % | 0,057354 | 88,000 % | 6/7 |
| Q3_K_M | 3,200 GB | 0,177145 | 82,275 % | 0,191855 | 78,745 % | 6/7 |
| Q2_K | 2,987 GB | 0,526959 | 69,039 % | 0,675012 | 62,902 % | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,0 GB (Q2_K) y 5,0 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto KV.
- GPU recomendadas segun la guia del autor: RTX 4090/3090 (24 GB) y RTX 5090 (32 GB) con Q8_0 y 32K de contexto; RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, con Q4_K_M o inferiores en tarjetas de 8-12 GB; con Q8_0 en 24 GB.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 y 512 GB).
- Opciones de despliegue: `llama.cpp` version b8730 o superior (comando de ejemplo con `llama-completion`); compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B (esta cuantizacion) | 4.647.450.147 | Hasta 256K (32K recomendado) | Apache 2.0 | GGUF | Solo texto; vision y audio omitidos |
| Gemma 4 E4B | no disponible | Hasta 256K | Apache 2.0 | safetensors/GGUF | Variante superior de la familia, con audio |
| Gemma 4 12B | no disponible | Hasta 256K | Apache 2.0 | safetensors/GGUF | Variante de mayor capacidad, con audio |
| Gemma 4 26B A4B | no disponible | Hasta 256K | Apache 2.0 | safetensors/GGUF | Arquitectura MoE de la familia |

Los datos de rendimiento comparativo entre variantes de Gemma 4 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Esta cuantizacion omite las torres de vision y audio: no puede procesar imagenes ni audio aunque el modelo base si pueda.
- La perdida de fidelidad es severa en Q3_K_M y Q2_K (top-1 del 82,3 % y 69,0 % frente a BF16); no se recomiendan para produccion.
- Solo se declaran ingles y coreano en esta cuantizacion, aunque el modelo base soporte mas de 140 idiomas; el rendimiento en otros idiomas puede degradarse.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad especificas de esta variante.
- El modelo base esta publicado bajo Apache 2.0, pero conviene revisar el fichero NOTICE y la licencia de Gemma 4 enlazada por Google antes de uso comercial.
- Requiere `llama.cpp` b8730 o superior; versiones anteriores pueden no cargar correctamente los pesos.
- La guia de hardware recomienda 32K de contexto, muy por debajo de los 256K del modelo base; contextos mayores incrementan el consumo de memoria KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Benchmarks completos de la cuantizacion: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF/blob/main/BENCHMARKS.md
