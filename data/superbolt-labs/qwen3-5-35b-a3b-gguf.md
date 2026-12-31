# superbolt-labs/Qwen3.5-35B-A3B-GGUF

## Resumen

Qwen3.5-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Combina atencion hibrida: 10 capas de atencion completa con GQA y 30 capas lineales/SSM con estado recurrente fijo, lo que reduce drasticamente el coste de la cache KV en contextos largos. El modelo es nativo vision-lenguaje y admite hasta 256K tokens de contexto en una sola peticion.

Esta ficha corresponde a la cuantizacion GGUF publicada por superbolt-labs, denominada "SuperBolt Dynamic GGUF", orientada a llama.cpp. El autor aplica una matriz de importancia calibrada con cinco dominios disjuntos y verifica cada nivel de cuantizacion con divergencia KL en FP64 frente a la referencia BF16, publicando los resultados en un fichero JSON de recibos. La relevancia practica es alta: permite ejecutar un MoE de 35B con vision en GPUs de consumo (24-32 GB) manteniendo una fidelidad declarada superior al 97% de coincidencia Top-1 en cuantizaciones de 4 bits.

La ficha describe tanto el modelo base como la cuantizacion; todos los datos de arquitectura y rendimiento provienen de la model card del repositorio de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion: 40 capas (10 de atencion completa GQA + 30 lineales/SSM con estado recurrente fijo) |
| Parametros totales | 35B (aproximadamente; metadatos del Hub: 96.051.579 parametros de pesos) |
| Parametros activos | 3B (aproximadamente) |
| Longitud de contexto | 256K tokens nativos por peticion; capacidad total de KV agrupada superior en peticiones concurrentes |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M (esquema SuperBolt Dynamic) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B es un MoE disperso de 40 capas con atencion hibrida: 10 capas de atencion completa con Grouped Query Attention y 30 capas lineales o de espacio de estado (SSM) con estado recurrente fijo. Esta combinacion implica que solo las 10 capas de atencion completa consumen cache KV proporcional a la longitud del contexto, mientras que las 30 restantes mantienen un estado de tamano constante. Segun la model card, el coste es de 10,62 KiB/token en Q8_0 (20,00 KiB/token en BF16 y 5,62 KiB/token en Q4_0), lo que permite contextos muy largos con muy poca memoria adicional.

El modelo es nativo vision-lenguaje y se distribuye con un proyector multimodal separado (`mmproj-BF16.gguf`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de superbolt-labs utiliza una matriz de importancia calibrada con cinco dominios disjuntos (`model.imatrix.gguf`) y se verifica con divergencia KL exacta en FP64 frente a la referencia BF16, con resultados publicados en `gguf_5domain_kld.json`.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de hasta 256K tokens.
- Capacidad multimodal nativa de vision-lenguaje mediante el proyector `mmproj-BF16.gguf`.
- Razonamiento matematico y generacion de codigo (la model card reporta KLD especificos para los dominios de matematicas y programacion).
- Soporte de tool calling / function calling (la model card reporta KLD especifico para el dominio de uso de herramientas).
- Ejecucion en llama.cpp con soporte de plantilla Jinja (`--jinja`) para chat y herramientas.
- Modo de razonamiento con etiquetas think (segun la nomenclatura de la familia Qwen3.5; no se detalla en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Atencion con Flash Attention (`-fa 1`) y cache KV cuantizada (Q8_0, Q4_0) para reducir memoria.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens nativos y a la cache KV reducida (10,62 KiB/token en Q8_0), lo que abarata mantener historiales extensos en produccion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o asistencia en editores, con la cuantizacion Q5_K_XL o Q6_K_XL como equilibrio entre calidad y huella de memoria.
- Analisis de documentos con imagenes: al ser nativo vision-lenguaje, permite extraer informacion de capturas, diagramas o PDFs escaneados usando el proyector mmproj en BF16 junto con una cuantizacion Q4_K_XL.
- Agentes autonomos multi-paso: el soporte de function calling y el contexto largo permiten encadenar llamadas a herramientas y mantener el estado de la tarea en una sola ventana.
- Asistente de razonamiento matematico: los KLD medidos en el dominio de matematicas (0,0018 en Q8_0 y 0,0052 en Q4_K_XL) indican que la cuantizacion conserva bien este dominio, adecuado para tutoria o resolucion de problemas.
- Despliegue en estacion de trabajo con GPU de consumo: la variante IQ4_XS (19,32 GiB) o Q4_K_XL (21,64 GiB) cabe en GPUs de 24 GB con cache KV Q8_0, permitiendo servir el modelo en local para prototipado o entornos con requisitos de privacidad.
- Procesamiento de codigo base extenso: con 256K de contexto y solo 10 capas que escalan con la longitud, es viable analizar repositorios completos o ficheros muy grandes en una sola pasada.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K). Publica en su lugar metricas de fidelidad de cuantizacion: divergencia KL media frente a BF16 y coincidencia Top-1, desglosadas por dominio.

| GGUF | Tamano | KLD media | Top-1 | KLD matematicas | KLD codigo | KLD tool-use |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 35,65 GiB | 0,0077 | 98,09% | 0,0018 | 0,0055 | 0,0232 |
| SB-Q6_K_XL | 29,29 GiB | 0,0076 | 98,28% | 0,0020 | 0,0061 | 0,0215 |
| SB-Q5_K_XL | 25,16 GiB | 0,0094 | 97,73% | 0,0026 | 0,0075 | 0,0258 |
| SB-Q4_K_XL | 21,64 GiB | 0,0136 | 97,44% | 0,0052 | 0,0087 | 0,0368 |
| SB-IQ4_XS | 19,32 GiB | 0,0152 | 96,84% | 0,0068 | 0,0089 | 0,0387 |
| SB-Q3_K_XL | 17,88 GiB | 0,0248 | 95,86% | 0,0112 | 0,0171 | 0,0539 |
| SB-IQ3_XXS | 15,53 GiB | 0,0369 | 94,85% | 0,0178 | 0,0287 | 0,0620 |
| SB-Q2_K_XL | 14,39 GiB | 0,0528 | 93,38% | 0,0210 | 0,0482 | 0,0830 |
| SB-IQ2_XXS | 11,33 GiB | 0,1064 | 90,20% | 0,0562 | 0,0929 | 0,1568 |
| SB-IQ1_M | 10,25 GiB | 0,1752 | 87,20% | 0,0888 | 0,1584 | 0,2185 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q8_0 ocupa 35,65 GiB, Q6_K_XL 29,29 GiB, Q5_K_XL 25,16 GiB, Q4_K_XL 21,64 GiB, IQ4_XS 19,32 GiB, Q3_K_XL 17,88 GiB, IQ3_XXS 15,53 GiB, Q2_K_XL 14,39 GiB, IQ2_XXS 11,33 GiB e IQ1_M 10,25 GiB. A esto se suma la cache KV y el proyector multimodal en BF16.
- Cache KV: 10,62 KiB/token en Q8_0, 20,00 KiB/token en BF16 y 5,62 KiB/token en Q4_0. La model card indica margen KV disponible de 0,9 GB (82K tokens) en GPU de 24 GB y 8,9 GB (853K tokens) en GPU de 32 GB para Q4_K_XL.
- GPUs recomendadas: A100/H100 para Q8_0 y Q6_K_XL; RTX 4090 (24 GB) o RTX 3090 para Q4_K_XL e IQ4_XS con cache KV Q8_0; GPUs de 16 GB para Q3_K_XL o IQ3_XXS.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q4_K_XL o IQ4_XS, y en GPUs de 16 GB con cuantizaciones de 3 bits.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con `-ngl 99 -fa 1` y `--jinja`; el formato GGUF tambien es compatible con Ollama y otros motores basados en llama.cpp. No se menciona soporte en vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (BF16, base) | 35B totales / 3B activos | 256K | Apache 2.0 | safetensors (original) | Referencia de calidad; requiere ~70 GB en BF16 |
| Qwen3.5-35B-A3B SuperBolt Dynamic GGUF (este) | 35B totales / 3B activos | 256K | Apache 2.0 | GGUF (Q8_0 a IQ1_M) | Cuantizacion verificada con KLD; 10,25-35,65 GiB |
| MoE de ~30B alternativos (por ejemplo, familia Mixtral) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar directamente con alternativas de la misma categoria; la comparativa se limita al modelo base y a la disponibilidad de formatos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al tratarse de un modelo de Qwen, deben asumirse los sesgos habituales de modelos entrenados principalmente con datos web.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible. El contexto nativo es de 256K tokens por peticion; los valores superiores reflejan capacidad agrupada de KV entre peticiones concurrentes, no un contexto por peticion mayor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No obstante, la cuantizacion hereda las condiciones del modelo base.
- Caveats para produccion: las cuantizaciones por debajo de 4 bits (Q3_K_XL e inferiores) muestran degradacion apreciable (KLD media > 0,024 y Top-1 < 96%); IQ2_XXS e IQ1_M presentan KLD > 0,1 y no son recomendables para tareas sensibles. El proyector multimodal debe cargarse en BF16 para mantener la calidad de vision. Los datos de benchmarks de tareas no estan publicados, por lo que la evaluacion de calidad en tareas concretas requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/superbolt-labs/Qwen3.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Coleccion SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/qwen35-35b-a3b-6b35c552dfba3cd101577a15
- Recetas y lanzadores de servicio: https://github.com/superbolt-labs/recipes
- Fichero de recibos KLD: https://huggingface.co/superbolt-labs/Qwen3.5-35B-A3B-GGUF/blob/main/gguf_5domain_kld.json
- Checksums: https://huggingface.co/superbolt-labs/Qwen3.5-35B-A3B-GGUF/blob/main/SHA256SUMS.txt
