# superbolt-labs/Qwen3.5-27B-GGUF

## Resumen

SuperBolt Qwen3.5-27B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3.5-27B, publicada por superbolt-labs para su uso con llama.cpp. El modelo base es un transformer denso de 27B parametros con atencion hibrida (64 capas, de las cuales 16 son de atencion completa con GQA y 48 son lineales/SSM con estado recurrente fijo) y capacidad nativa de vision-lenguaje, ya que el repositorio incluye el proyector multimodal en BF16 (`Qwen3.5-27B-mmproj-BF16.gguf`).

El valor diferencial de esta publicacion es el proceso de cuantizacion: una matriz de importancia (imatrix) calibrada sobre cinco dominios disjuntos y verificacion mediante divergencia KL exacta en FP64 frente a la referencia BF16. La escalera incluye nueve variantes, desde `Q8_0` (28,16 GiB, KLD medio 0,0033) hasta `IQ2_XXS` (11,76 GiB, KLD medio 0,1274), con umbral de calidad fijado por el autor en 0,20 nats de KLD. La variante `SB-IQ1_M` (0,2057 nats) se excluyo por superar ese limite.

La relevancia practica es que permite ejecutar un modelo de 27B con contexto nativo de 256K y multimodalidad en equipos de consumo con 24-32 GB de VRAM, seleccionando el nivel de cuantizacion segun el presupuesto de memoria y la perdida de fidelidad aceptable. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 16 capas de atencion completa con GQA + 48 capas lineales/SSM con estado recurrente, 64 capas totales |
| Parametros totales | 27B (repo: 5.815.389 parametros en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K nativo por peticion; capacidad agregada de KV en pool segun cuantizacion (hasta 564K con IQ2_XXS en 32 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix en `model.imatrix.gguf`; proyector `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura hibrida: 64 capas, de las cuales 16 son de atencion completa con Grouped-Query Attention y 48 son capas lineales/SSM con estado recurrente fijo. Esto reduce drasticamente el coste de memoria de la cache KV respecto a un transformer puramente atencional. Los calculos del autor indican 34,00 KiB/token en KV Q8_0 para las 16 capas de atencion (~18 KiB/token en Q4_0, 64 KiB/token en BF16), mientras las 48 capas SSM no consumen KV creciente. El modelo soporta ademas entrada multimodal nativa (vision-lenguaje) mediante el proyector incluido.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion en la informacion proporcionada. El proceso de cuantizacion (parte relevante de este repo) se basa en cuantizacion guiada por sensibilidad ("SuperBolt Dynamic"), calibrada con una imatrix de cinco dominios disjuntos (matematicas, programacion, tool-use y otros) y verificada con KLD exacta en FP64 frente a la referencia BF16, reportando tambien la tasa de coincidencia Top-1%.

## Capacidades

- Generacion de texto y razonamiento en un modelo denso de 27B con 64 capas.
- Capacidades de codigo y matematicas verificadas cuantitativamente mediante KLD por dominio (Math KLD y Coding KLD en la tabla de cuantizaciones).
- Soporte de tool calling / function calling, con KLD especifico medido por dominio (`Tool-Use KLD` entre 0,0147 y 0,1598 segun variante).
- Capacidad multimodal nativa vision-lenguaje mediante el proyector `Qwen3.5-27B-mmproj-BF16.gguf`.
- Contexto efectivo de hasta 256K tokens por peticion, ampliable en total agregado con pooling de KV.
- Compatible con el servidor `llama-server` de llama.cpp con `--jinja` para plantillas de chat y `-fa 1` para atencion rapida.
- Modo "thinking" y etiquetas think: no disponible en la informacion proporcionada (no se menciona explicitamente).

## Casos de uso

- Analisis de documentos extensos: con 256K tokens de contexto nativo, el modelo puede procesar contratos, informes tecnicos o expedientes completos en una sola pasada sin fragmentacion, manteniendo coherencia entre secciones.
- Asistentes de codigo integrados en IDE y CI/CD: la variante Q4_K_XL (KLD 0,0050 en codigo) ofrece un equilibrio razonable para autocompletado y revisión, y el tool calling permite invocar linters, ejecutar tests o consultar APIs.
- Atencion al cliente multi-turno: el modelo soporta conversaciones largas con historial extenso gracias al contexto de 256K y a la cache KV eficiente (34 KiB/token en Q8_0), permitiendo mantener contexto de cliente durante toda la sesion.
- Analisis de imagenes y documentos escaneados: el proyector multimodal BF16 permite pasar capturas, graficos o PDFs renderizados junto con prompts de texto para extraccion de datos o QA visual.
- Despliegue en estaciones de trabajo con una RTX 4090 (24 GB): la variante Q4_K_XL ocupa 18,95 GiB de pesos, dejando 3,6 GB para KV Q8_0 (unos 106K tokens), suficiente para tareas de desarrollo asistido local sin salida a la nube.
- Razonamiento matematico asistido: la cuantizacion Q8_0 mantiene un Math KLD de 0,0003 frente a BF16, lo que permite usar el modelo en pipelines de resolucion de problemas numericos con fidelidad casi identica al original.
- Servicio self-hosted multiusuario: con 32 GB de VRAM se pueden servir hasta 347K tokens de KV en Q4_K_XL, repartidos entre peticiones concurrentes via `llama-server`, ofreciendo un servicio de inferencia privado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.). El autor si publica metricas de fidelidad de cuantizacion:

| Variante GGUF | Tamano | KLD medio | Top-1% | Math KLD | Coding KLD | Tool-Use KLD | KV disp. 24G / 32G (Q8_0) |
|---|---:|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 28,16 GiB | 0,0033 | 99,17% | 0,0003 | 0,0006 | 0,0147 | — / 2,3G (70K) |
| SB-Q6_K_XL | 24,87 GiB | 0,0039 | 99,15% | 0,0005 | 0,0010 | 0,0162 | — / 5,6G (169K) |
| SB-Q5_K_XL | 20,82 GiB | 0,0053 | 98,70% | 0,0017 | 0,0017 | 0,0189 | 1,7G (50K) / 9,7G (291K) |
| SB-Q4_K_XL | 18,95 GiB | 0,0106 | 97,81% | 0,0034 | 0,0050 | 0,0294 | 3,6G (106K) / 11,6G (347K) |
| SB-IQ4_XS | 17,73 GiB | 0,0128 | 97,57% | 0,0047 | 0,0059 | 0,0329 | 4,8G (143K) / 12,8G (384K) |
| SB-Q3_K_XL | 16,11 GiB | 0,0285 | 96,35% | 0,0130 | 0,0140 | 0,0544 | 6,4G (192K) / 14,4G (433K) |
| SB-IQ3_XXS | 14,84 GiB | 0,0370 | 95,50% | 0,0172 | 0,0288 | 0,0697 | 7,7G (230K) / 15,7G (471K) |
| SB-Q2_K_XL | 13,39 GiB | 0,0681 | 92,95% | 0,0252 | 0,0526 | 0,1191 | 9,1G (274K) / 17,1G (515K) |
| SB-IQ2_XXS | 11,76 GiB | 0,1274 | 89,59% | 0,0519 | 0,1170 | 0,1598 | 10,7G (323K) / 18,7G (564K) |

## Requisitos de hardware

- VRAM para inferencia (pesos): entre 11,76 GiB (IQ2_XXS) y 28,16 GiB (Q8_0). A esto hay que sumar el proyector multimodal BF16 y la cache KV (34,00 KiB/token en Q8_0 para las 16 capas de atencion).
- GPU recomendadas: A100 40/80 GB, H100, L40S para cuantizaciones altas con contexto largo; RTX 4090 (24 GB) o A6000 para Q4_K_XL/IQ4_XS con 100-150K tokens de contexto; RTX 3090/4090 para IQ3_XXS si se prioriza memoria.
- Cabe en GPU de consumo: si. En 24 GB caben Q4_K_XL (18,95 GiB), IQ4_XS (17,73 GiB), Q3_K_XL (16,11 GiB), IQ3_XXS, Q2_K_XL e IQ2_XXS; Q5_K_XL (20,82 GiB) cabe pero con solo 1,7 GB de KV (~50K tokens). Q6_K_XL y Q8_0 solo caben en 32 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja`), y cualquier frontend compatible con llama.cpp (Ollama, KoboldCpp, LM Studio, texto-generacion-webui).
- Latencia y throughput: no se han publicado datos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| superbolt-labs/Qwen3.5-27B-GGUF | 27B (base) | 256K nativo | GGUF (9 variantes) | Apache 2.0 | Cuantizacion verificada con KLD, imatrix 5 dominios, proyector multimodal |
| Qwen/Qwen3.5-27B (base) | 27B | 256K nativo | safetensors BF16 | Apache 2.0 | Modelo original en BF16, referencia para las cuantizaciones |
| Modelos GGUF genericos de 27B–32B | ~27-32B | variable | GGUF | variable | No disponible en la informacion proporcionada |

No se dispone de datos en la informacion proporcionada para comparar resultados de benchmarks con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada (no hay informe de evaluación de sesgos del modelo base ni de estas cuantizaciones).
- Riesgo de alucinacion: no cuantificado. Las cuantizaciones extremas (IQ2_XXS, Q2_K_XL) degradan apreciablemente la fidelidad (KLD 0,0681 y 0,1274, con Top-1% por debajo del 93%), lo que puede aumentar errores en tareas de razonamiento y generacion.
- Tool-use es el dominio mas sensible a la cuantizacion: el Tool-Use KLD sube de 0,0147 (Q8_0) a 0,1598 (IQ2_XXS), aproximadamente un orden de magnitud, por lo que para agentes y function calling conviene no bajar de Q4_K_XL o Q5_K_XL.
- Contexto: el limite nativo por peticion es 256K; los valores superiores en la tabla de KV reflejan capacidad agregada de pool entre peticiones concurrentes, no contexto por peticion.
- Licencia: Apache 2.0 en el repo de cuantizaciones, heredada del modelo base. No se identifica restriccion explicita para uso comercial derivada de la licencia del repo; conviene revisar la model card del modelo base Qwen/Qwen3.5-27B para terminos adicionales.
- Repositorio recien creado (0 descargas, 0 likes) y sin datos de evaluacion independiente; los numeros publicados son autoinformados por el autor.
- El repo ocupa 1,0 GB de espacio, por lo que los pesos GGUF pueden no estar completos o requerir descarga en otros lugares: verificar la disponibilidad real de cada fichero antes de desplegar.

## Enlaces

- Hugging Face (repo): https://huggingface.co/superbolt-labs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Coleccion SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/qwen35-27b-6b3599964d811035bccb4b5e
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Proyector multimodal: https://huggingface.co/superbolt-labs/Qwen3.5-27B-GGUF/resolve/main/Qwen3.5-27B-mmproj-BF16.gguf
- Matriz de importancia: https://huggingface.co/superbolt-labs/Qwen3.5-27B-GGUF/resolve/main/model.imatrix.gguf
- Receipts de verificacion KLD: https://huggingface.co/superbolt-labs/Qwen3.5-27B-GGUF/resolve/main/gguf_5domain_kld.json
- Sumas SHA256: https://huggingface.co/superbolt-labs/Qwen3.5-27B-GGUF/resolve/main/SHA256SUMS.txt
