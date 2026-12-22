# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Xylolabs/Qwen3.6-35B-A3B-GGUF es la coleccion de pesos cuantizados en formato GGUF del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs Inc. para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 34.660.610.688 parametros totales segun los metadatos del Hub, aunque la nomenclatura "A3B" indica aproximadamente 3.000 millones de parametros activos por token, lo que permite una inferencia mucho mas rapida que un modelo denso del mismo tamano.

El repositorio ofrece mas de una veintena de variantes de cuantizacion (desde IQ1_S de 7,484 GB hasta Q8_0 de 36,845 GB), cada una acompanada de metricas de fidelidad respecto al GGUF BF16 del mismo modelo medidas en WikiText-2 y en texto retenido. Esta informacion de calidad por tamano es util para elegir el compromiso entre huella de memoria y perdida de precision.

La relevancia actual radica en que permite ejecutar un modelo de ~35B parametros con arquitectura MoE en hardware de consumo y en servidores moderados mediante llama.cpp, con licencia Apache-2.0 y soporte de ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura del modelo base |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_S, IQ2_XXS, IQ2_XS, IQ2_M, Q2_K, IQ3_S, IQ3_XXS, IQ3_M, Q4_K_S, Q3_K_M, IQ4_NL, IQ4_XS-Q8_0, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta ficha describe unicamente el proceso de cuantizacion, no la arquitectura ni el entrenamiento del modelo base. Por la nomenclatura Qwen3.6-35B-A3B y los metadatos del Hub (34.660.610.688 parametros totales), se trata de un transformer Mixture-of-Experts con un total de ~35B parametros y un subconjunto activo de aproximadamente 3B por token, segun la convencion de nombres del autor original. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimensiones de atencion, numero de expertos, composicion del dataset de entrenamiento, numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

El trabajo tecnico de este repositorio es la cuantizacion. La model card indica el uso de imatrix (etiqueta "imatrix" en el Hub) y publica metricas de divergencia KL frente al GGUF BF16 del mismo modelo, evaluadas sobre WikiText-2 (80 chunks) y texto retenido (40 chunks). Las cuantizaciones de mayor calidad (Q8_0, Q6_K, Q5_K_M, Q4_K_M) muestran valores de KL medio por debajo de 0,02, mientras que las variantes IQ1 e IQ2 de menor tamano superan 0,3-0,9, lo que cuantifica la perdida de fidelidad en los extremos de compresion.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.6, no detalladas en la model card de esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: con las variantes Q4_K_M (22,123 GB) o Q3_K_M (16,839 GB) el modelo cabe en tarjetas de 24 GB o 16 GB respectivamente, permitiendo ejecutar un MoE de ~35B en local con llama.cpp y `-ngl 99`.
- Servidores de bajo presupuesto con CPU y GPU mixtas: las variantes IQ3_M (15,440 GB) o IQ2_M (11,523 GB) reducen la huella de memoria a niveles compatibles con equipos de 16 GB de RAM/VRAM, a costa de un KL medio de 0,09-0,17.
- Asistentes conversacionales en ingles y coreano: el modelo esta etiquetado como "conversational" y soporta ambos idiomas, lo que lo hace adecuado para chatbots y atencion al cliente en esos mercados.
- Evaluacion y prototipado de aplicaciones basadas en Qwen3.6: al ser una cuantizacion del modelo oficial, permite probar prompts, plantillas y flujos de generacion antes de desplegar la version BF16 en produccion.
- Despliegue en entornos con restricciones de memoria: la tabla de KL por tamano permite seleccionar la cuantizacion minima que cumple un umbral de calidad (por ejemplo, Q4_K_M con KL medio 0,0167 o Q5_K_M con 0,0098) segun el presupuesto de VRAM.
- Integracion en pipelines de llama.cpp y servidores compatibles con la API de OpenAI: el tag "endpoints_compatible" indica que el repositorio esta preparado para endpoints compatibles, lo que facilita su uso en infraestructuras existentes.
- Generacion de codigo y texto tecnico: siempre que se valide la calidad de la cuantizacion elegida, el modelo base Qwen3.6 esta orientado a tareas de generacion de codigo y razonamiento, aunque la model card de esta cuantizacion no aporta benchmarks especificos.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Publica unicamente metricas de fidelidad de la cuantizacion frente al GGUF BF16 del mismo modelo:

| Cuantizacion | Tamano | Mean KL | Wiki KL | Held KL |
|---|---:|---:|---:|---:|
| IQ1_S | 7,484 GB | 0,939220 | 0,924784 | 0,953655 |
| IQ1_M | 8,239 GB | 0,689175 | 0,673380 | 0,704971 |
| IQ2_S | 9,421 GB | 0,586840 | 0,566083 | 0,607598 |
| IQ2_XXS | 9,497 GB | 0,433666 | 0,399560 | 0,467771 |
| IQ2_XS | 10,507 GB | 0,327593 | 0,289048 | 0,366138 |
| IQ2_M | 11,523 GB | 0,169461 | 0,134445 | 0,204478 |
| Q2_K | 12,291 GB | 0,139738 | 0,107824 | 0,171652 |
| IQ3_S | 13,002 GB | 0,381751 | 0,361903 | 0,401599 |
| IQ3_XXS | 13,211 GB | 0,100317 | 0,068922 | 0,131711 |
| IQ3_M | 15,440 GB | 0,093946 | 0,076887 | 0,111004 |
| Q4_K_S | 16,490 GB | 0,309144 | 0,282544 | 0,335743 |
| Q3_K_M | 16,839 GB | 0,042489 | 0,030494 | 0,054484 |
| IQ4_NL | 18,029 GB | 0,216909 | 0,187941 | 0,245876 |
| IQ4_XS-Q8_0 | 19,536 GB | 0,023641 | 0,017360 | 0,029922 |
| Q4_K-Q8_0 | 20,543 GB | 0,021723 | 0,015488 | 0,027959 |
| Q4_K_M | 22,123 GB | 0,016674 | 0,012551 | 0,020796 |
| Q5_K_M | 26,456 GB | 0,009834 | 0,007332 | 0,012336 |
| Q6_K | 29,308 GB | 0,007973 | 0,006163 | 0,009782 |
| Q8_0 | 36,845 GB | 0,004688 | 0,003856 | 0,005521 |

Resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.): no disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion; el tamano del archivo GGUF es una aproximacion del minimo de memoria para los pesos (7,5 GB con IQ1_S hasta 36,8 GB con Q8_0), a lo que hay que sumar la cache KV y el contexto.
- GPU recomendadas: para Q4_K_M (22,1 GB) se necesita una GPU con al menos 24 GB (RTX 3090/4090, L4, A10G); para Q8_0 (36,8 GB) son necesarias A100 40/80 GB, H100 o RTX A6000; para variantes IQ2/IQ3 caben en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) o incluso 12 GB con IQ2_M (11,5 GB) si se deja margen para el contexto.
- Cabe en GPU de consumo: si, usando cuantizaciones Q3_K_M o inferiores en tarjetas de 16-24 GB; Q4_K_M es el punto de equilibrio recomendado para 24 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por la etiqueta "endpoints_compatible" del Hub, endpoints compatibles con la API de OpenAI; no se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables. La comparativa se limita a la relacion entre cuantizaciones del mismo modelo base:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-GGUF (Q4_K_M) | 34.660.610.688 totales (~3B activos, no confirmado) | no disponible | Apache-2.0 | GGUF |
| Qwen/Qwen3.6-35B-A3B (BF16) | 34.660.610.688 totales | no disponible | Apache-2.0 | safetensors (no confirmado) |
| Otras cuantizaciones GGUF de Qwen3.6-35B-A3B | 34.660.610.688 totales | no disponible | Apache-2.0 | GGUF |

No se han identificado en la informacion proporcionada modelos alternativos de la misma categoria con datos comparables.

## Limitaciones y advertencias

- Las cuantizaciones agresivas (IQ1, IQ2 y algunas IQ3) presentan divergencias KL elevadas (0,16-0,94 de media) frente al BF16, lo que implica degradacion notable de la calidad; no son recomendables para tareas sensibles a la precision.
- La cuantizacion Q4_K_S muestra un KL medio de 0,309, superior a la de Q3_K_M (0,042), lo que sugiere que no todas las variantes siguen un orden monotono de calidad por tamano; conviene consultar la tabla antes de elegir.
- El modelo base esta declarado solo para ingles y coreano; no hay garantia de calidad en castellano ni en otros idiomas.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No se dispone de informacion sobre longitud de contexto soportada, tool calling ni capacidades de agente en esta cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia y las condiciones del modelo base Qwen/Qwen3.6-35B-A3B por si impone requisitos adicionales.
- El repositorio ocupa 317,6 GB en total por incluir todas las cuantizaciones; descargar solo el archivo GGUF de la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
