# Xylolabs/Raon-1-nano-GGUF

## Resumen

Raon-1-nano GGUF es la versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs. El modelo base pertenece a KRAFTON y cuenta con 3.130.811.440 parámetros (aproximadamente 3,13 mil millones), lo que lo sitúa en la categoría de modelos pequeños orientados a generación de texto conversacional en coreano e inglés.

La relevancia de esta publicación radica en que facilita la ejecución local del modelo mediante llama.cpp, con cuantizaciones que van desde Q2_K (1,58 GB) hasta Q8_0 (3,39 GB), permitiendo desplegarlo en GPUs de consumo y en Apple Silicon. El repositorio incluye métricas detalladas de degradación de precisión (KL y top-1 frente a BF16) para cada cuantización, lo que permite elegir el equilibrio entre tamaño y fidelidad.

Una particularidad importante es que estos GGUF se han generado sin el bloque MTP (multi-token prediction) del modelo original y requieren un fork específico de llama.cpp mantenido por KRAFTON (rama `raon-1-nano`), compilado con CUDA, ya que la build solo de CPU falla al cargar los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no especificados en la información proporcionada) |
| Parametros totales | 3.130.811.440 (~3,13B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K según la model card (ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar imatrix (`Raon-1-nano.imatrix`, 5,49 MB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base KRAFTON/Raon-1-nano en la documentación proporcionada. Los metadatos indican que es un modelo de generación de texto conversacional con aproximadamente 3,13 mil millones de parámetros. La model card menciona que el modelo original incluye un bloque MTP (multi-token prediction), que ha sido eliminado en esta conversión a GGUF.

Tampoco se especifican los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas del modelo base. La contribución de Xylolabs se limita a la conversión a GGUF y la cuantización, con generación de un fichero imatrix para las cuantizaciones IQ. Las métricas de fidelidad publicadas (KL divergence y top-1 agreement frente a BF16 en WikiText-2, chat y un conjunto held-out) permiten evaluar la pérdida de precisión de cada nivel de cuantización.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta multi-turno (etiqueta `conversational` en los metadatos).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Ejecución local mediante llama.cpp con soporte de plantilla Jinja (`--jinja`).
- Contexto extenso: la model card indica soporte de hasta 256K tokens en GPUs de 24 GB o más y en Apple Silicon.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional local en coreano e inglés: el modelo puede gestionar diálogos multi-turno en un portátil con Apple Silicon o una GPU de consumo, gracias a que la cuantización Q8_0 ocupa solo 3,39 GB y mantiene un 97,98 % de top-1 frente a BF16.
- Procesamiento de documentos largos: con soporte de hasta 256K tokens de contexto, es adecuado para resumir o responder preguntas sobre contratos, informes o código extenso sin truncar el contexto.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,08 GB) o IQ4_XS (1,88 GB) permiten ejecutar el modelo en GPUs de 4-8 GB de VRAM con una degradación controlada (91,47 % y 89,72 % de top-1 respectivamente).
- Aplicaciones de atención al cliente en coreano: el modelo está optimizado para conversación y puede integrarse en backends con llama-server exponiendo una API compatible con OpenAI.
- Prototipado e investigación: al ser un modelo de 3B con licencia Apache 2.0, es adecuado para experimentación académica y fine-tuning sobre tareas específicas sin restricciones comerciales.
- Generación de texto en pipelines de CI/CD: mediante llama-server con `--jinja` y contexto configurable, puede integrarse en flujos automatizados de generación de documentación o resúmenes técnicos.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (KL divergence y top-1 agreement frente a BF16) en tres conjuntos: WikiText-2, chat y held-out.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,001190 | 97,98 % | 0,001486 | 98,29 % | 0,001247 | 97,53 % |
| Q6_K | 2,65 GB | 0,004322 | 95,72 % | 0,005693 | 96,55 % | 0,004300 | 95,41 % |
| Q5_K_M | 2,36 GB | 0,008291 | 94,22 % | 0,011795 | 94,72 % | 0,007685 | 94,08 % |
| Q4_K_M | 2,08 GB | 0,021528 | 91,47 % | 0,030931 | 92,49 % | 0,018727 | 91,61 % |
| Q4_K_S | 2,06 GB | 0,025219 | 90,99 % | 0,034254 | 91,86 % | 0,021622 | 91,47 % |
| IQ4_XS | 1,88 GB | 0,034674 | 89,72 % | 0,046046 | 90,35 % | 0,030148 | 89,59 % |
| Q3_K_M | 1,69 GB | 0,083391 | 84,37 % | 0,112255 | 85,00 % | 0,075470 | 84,18 % |
| Q2_K | 1,58 GB | 0,281645 | 73,55 % | 0,348756 | 73,55 % | 0,259067 | 72,45 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,58 GB (Q2_K) y 3,39 GB (Q8_0) solo para los pesos; hay que añadir la caché KV, que con contexto de 32K o más puede ser significativa.
- GPU recomendadas: según la model card, cabe en GPUs de 24 GB o más (por ejemplo, RTX 4090, A100, H100) y en Apple Silicon Macs con hasta 256K de contexto usando Q8_0.
- GPUs de consumo: las cuantizaciones Q4_K_M (2,08 GB) e IQ4_XS (1,88 GB) son viables en GPUs de 4-8 GB de VRAM, como RTX 3060 o RTX 4060, siempre que se ajuste el tamaño de contexto.
- Despliegue: requiere el fork `krafton-ai/llama.cpp`, rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior, compilado con CUDA. La build solo de CPU falla con una aserción al cargar estos ficheros.
- Comando de ejemplo: `llama-server -m Raon-1-nano-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. La model card menciona que hay "rivals" en el fichero BENCHMARKS.md, pero no se incluyen sus cifras en el material disponible.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (rama `raon-1-nano` de krafton-ai/llama.cpp) y compilación con CUDA; no funciona con builds estándar de llama.cpp ni con la build solo de CPU.
- Los ficheros GGUF se han generado sin el bloque MTP del modelo original, por lo que no se aprovecha esa capacidad.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Las cuantizaciones agresivas (Q3_K_M y Q2_K) muestran una degradación notable: top-1 de 84,37 % y 73,55 % respectivamente, lo que las hace poco recomendables para producción.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero LICENSE incluido en el repositorio.
- El contexto de 256K es una afirmación de la model card; el ejemplo de ejecución usa 32K, y el consumo de memoria de la caché KV a contextos muy largos no está cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp (rama `raon-1-nano`)
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks completo: `BENCHMARKS.md` dentro del repositorio de Hugging Face
