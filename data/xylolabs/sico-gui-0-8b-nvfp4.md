# Xylolabs/Sico-GUI-0.8B-NVFP4

## Resumen

Sico-GUI-0.8B-NVFP4 es una cuantización en formato NVFP4 (FP4 E2M1 con grupos de 16, generada con ModelOpt y el método OBS/GPTQ) del modelo multimodal microsoft/Sico-GUI-0.8B, publicada por Xylolabs. El modelo base es un modelo de 0,8B de parámetros de la familia qwen3_5 con pipeline image-text-to-text, orientado a tareas de interfaz gráfica y texto, y esta versión lo comprime a un repositorio de 1,0 GB manteniendo los pesos de visión y el proyector en BF16.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de menos de mil millones de parámetros en GPUs NVIDIA con soporte de FP4 nativo (H200, DGX Spark) mediante vLLM 0.35.0, con una pérdida de calidad medida y documentada frente al BF16 original. El autor publica métricas de divergencia KL, perplejidad y acierto top-1 sobre WikiText-2, ventanas de chat y ventanas held-out, lo que facilita evaluar el compromiso entre tamaño y precisión antes de llevarlo a producción.

La cuantización solo redondea los pesos (W4A16 en la práctica), sin escalas de activación, y el autor documenta que su uso con activaciones de 4 bits empeora la perplejidad, por lo que el caso de uso previsto es la inferencia con pesos FP4 y activaciones en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5), texto y vision; pesos de vision y proyector en BF16 |
| Parametros totales | 0,8B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de despliegue con vLLM) |
| Tipos de cuantizacion | NVFP4 (ModelOpt, FP4 E2M1, grupo 16), cuantizacion de pesos con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base Microsoft); se aplica ademas la licencia del modelo Qwen subyacente |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5 y tiene un pipeline image-text-to-text, es decir, procesa texto e imágenes para generar texto. Esta versión no reentrena el modelo: aplica una cuantizacion NVFP4 de pesos con escalas por grupo de 16 elementos, calibrada mediante OBS/GPTQ sobre el checkpoint microsoft/Sico-GUI-0.8B (revision 38c4a817a311). Los pesos de la torre de visión y el proyector multimodal se mantienen en BF16 sin cuantizar.

La actualizacion del 22 de diciembre de 2026 sustituye los pesos para que las capas que vLLM fusiona compartan una única escala y elimina las escalas de activación. El autor indica que el archivo solo redondea los pesos: al añadir activaciones de 4 bits, la perplejidad sobre DGX Spark empeora de 32,3 y 42,5 a 34,8 y 49,3 en WikiText-2 y held-out respectivamente. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional a partir de entradas de texto e imágenes (pipeline image-text-to-text).
- Comprension de capturas de pantalla e interfaces graficas, segun la orientacion GUI del modelo base (no hay evaluaciones especificas publicadas en esta ficha).
- Razonamiento de preguntas cortas sobre hechos y aritmetica: el autor reporta 45 aciertos sobre 60 preguntas cortas frente a 41 del BF16, con decodificacion greedy y modo de pensamiento desactivado.
- Modo de pensamiento (thinking): la model card menciona que las pruebas se hicieron con el modo de pensamiento desactivado; no se detalla su comportamiento.
- Contexto de hasta 32.768 tokens en el despliegue recomendado con vLLM.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).

## Casos de uso

- Automatizacion de agentes GUI: el modelo puede interpretar capturas de pantalla y generar acciones o texto de ayuda en flujos de automatizacion de escritorio, con un tamaño suficientemente reducido para ejecutarse en una GPU con soporte FP4 y a baja latencia.
- Asistentes de soporte dentro de aplicaciones: al aceptar texto e imagen, puede responder dudas sobre la interfaz a partir de una captura del usuario, con un contexto de hasta 32.768 tokens que permite incluir historial largo de conversacion.
- Clasificacion y anotacion de capturas de pantalla a gran escala: su huella de memoria de 0,99 GB permite procesar lotes masivos en una H200 o DGX Spark para etiquetar elementos de UI, describir pantallas o detectar errores visuales.
- Despliegue en hardware NVIDIA compacto: en DGX Spark mantiene las mismas metricas de perplejidad que en H200 (32,3 en WikiText-2 y 42,5 en held-out), lo que lo hace apto para prototipos o servicios locales con presupuesto de memoria limitado.
- Generacion de texto con contexto largo: para tareas de resumen de documentos o conversaciones extensas, el limite de 32.768 tokens cubre documentos de varias decenas de paginas con un coste de memoria minimo.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL (media 0,08357) y acuerdo top-1 del 85,68 % permiten usar este checkpoint como referencia en pipelines de validacion de cuantizaciones en produccion.
- Pruebas de integracion continua con vLLM: al servir con `--quantization modelopt_fp4`, el modelo se puede incluir en un pipeline de tests de regresion donde se comparen respuestas frente al BF16 de referencia.
- Asistente educativo o de calculo rapido: con 45/60 aciertos en preguntas cortas de hechos y aritmetica, puede usarse en tareas acotadas donde la precision no sea critica y el coste por consulta sea el factor dominante.

## Benchmarks y rendimiento

El autor publica metricas frente al BF16 del modelo base, calculadas sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens, con las escalas que aplica vLLM:

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0,99 GB | 0,06266 | 0,09438 | 0,09366 | 0,08357 | 85,68 % | 5/7 (BF16 5/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 32,3 | 42,5 |
| BF16, NVIDIA H200 | - | 31,7 | 40,5 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 32,3 | 42,5 |
| BF16, NVIDIA DGX Spark | - | 31,7 | 40,5 |

Ademas, el autor indica:
- Con activaciones de 4 bits tambien cuantizadas, la perplejidad en DGX Spark sube a 34,8 y 49,3 en lugar de 32,3 y 42,5.
- En 60 preguntas cortas de hechos y aritmetica, el archivo NVFP4 acierta 45 y el BF16 acierta 41 (DGX Spark, decodificacion greedy, modo de pensamiento desactivado).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferencia en vLLM con el archivo de 0,99 GB; el autor documenta ejecucion en una NVIDIA H200 y en una DGX Spark (memoria unificada). No se detalla VRAM minima adicional por la cache KV, aunque con 32.768 tokens de contexto y un modelo de 0,8B el overhead es reducido frente a modelos mayores.
- GPU recomendadas: NVIDIA H200 (probado en vLLM 0.35.0), NVIDIA DGX Spark (probado, mismos valores de perplejidad) y, en general, GPUs NVIDIA con soporte claro de FP4.
- Cabe en GPU de consumo: no disponible; el formato NVFP4 y la ruta `modelopt_fp4` de vLLM estan orientados a arquitecturas NVIDIA compatibles con FP4, y no se aportan pruebas en GPUs de consumo (RTX 4090, etc.).
- Opciones de despliegue: vLLM 0.35.0 con `vllm serve Xylolabs/Sico-GUI-0.8B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`; compatible con la libreria `transformers`. No se documentan llamada.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-0.8B-NVFP4 | 0,8B | 32.768 | NVFP4 (grupo 16) | MIT + licencia Qwen | KL media 0,08357, top-1 85,68 % frente al BF16 base |
| microsoft/Sico-GUI-0.8B (BF16) | 0,8B | no disponible en esta ficha | BF16 | MIT + licencia Qwen | Referencia: perplejidad 31,7 WikiText-2 y 40,5 held-out |
| Otras cuantizaciones del mismo modelo | 0,8B | no disponible | otras cuantizaciones | MIT + licencia Qwen | Enlaces a BENCHMARKS.md y accuracy-by-size.csv disponibles en el repositorio |

No se proporcionan datos de modelos alternativos de la misma categoria; la comparativa se limita al BF16 de referencia y a las demás cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base de 0,8B conviene auditar sesgos en aplicaciones sensibles.
- Riesgo de alucinacion: propio de un modelo de 0,8B; en las pruebas del autor acierta 45 de 60 preguntas cortas, lo que implica un 25 % de errores en ese conjunto.
- La cuantizacion introduce perdida medible: KL media de 0,08357, top-1 del 85,68 % y aumento de perplejidad de 31,7 a 32,3 (WikiText-2) y de 40,5 a 42,5 (held-out).
- Usar activaciones NVFP4 empeora significativamente los resultados (perplejidad 34,8 y 49,3); el archivo esta pensado para redondear solo pesos.
- Limitaciones de contexto o idioma: no se listan idiomas soportados; el contexto de 32.768 tokens es el maximo documentado en el comando de vLLM, no necesariamente el maximo del modelo base.
- Restricciones de licencia: el modelo base de Microsoft es MIT, pero se aplica ademas la licencia del modelo Qwen subyacente, que debe revisarse antes de un uso comercial.
- Requiere soporte NVFP4 (ruta `modelopt_fp4` de vLLM); en GPUs sin FP4 habra que recurrir a otras cuantizaciones del mismo modelo.
- El recuento de parametros del ID no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir del nombre.
- El proyecto tiene solo 452 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B (revision 38c4a817a311)
- Model card original del base: https://huggingface.co/microsoft/Sico-GUI-0.8B/blob/38c4a817a311d8c823b45d3f3ef94050acdae9bd/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio del proyecto Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL media: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-NVFP4/resolve/main/accuracy-top1-dark.png
