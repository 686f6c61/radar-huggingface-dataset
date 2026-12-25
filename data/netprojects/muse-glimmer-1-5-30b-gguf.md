# netprojects/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la colección de cuantizaciones GGUF del modelo denso Muse-Glimmer-1.5-30B de Meta, publicada por NetProjects entre el 19 y el 24 de diciembre de 2026 para su uso con llama.cpp. El modelo base es un transformer denso de 30.000 millones de parámetros diseñado para generación de código y flujos de trabajo con agentes, con ventana de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable.

El problema que resuelve es doble: por un lado, ofrecer una versión ejecutable en hardware de consumo o estaciones de trabajo modestas del modelo BF16 original; por otro, hacerlo con cuantizaciones de alta fidelidad medidas token a token contra el modelo completo. La receta LayerFit, propia del publicador, produce un Q4_K_M de 16,9 GB con un 98,89 % de fidelidad (94,5 % de coincidencia en el siguiente token sobre respuestas del propio modelo y 94,8 % sobre documentos), que se coloca como la mejor opción de la clase de 16 GB.

Es relevante porque combina tres capacidades poco frecuentes en un único archivo GGUF: entrada de imágenes (mediante un proyector multimodal, mmproj), tool calling y decodificación especulativa con el drafter DFlash-2 de Meta, que según las mediciones del autor casi duplica el rendimiento en edición de código (de 32 a 69 tok/s). Además, el repositorio incluye 41 builds evaluados con la metodología QuantMark, lo que permite elegir el compromiso tamaño/calidad con cifras concretas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B de Meta), con proyector multimodal para visión |
| Parámetros totales | 27.854.794.240 (~27,9 B) según metadatos del Hub |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | IQ2_XXS, IQ2_M, IQ3_XXS, Q3_K_XL, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q6_K_XL, Q8_0, más variantes LayerFit; proyector mmproj en BF16, Q8_0 y Q4_K_M; drafter DFlash-2 en Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros sin mezcla de expertos. Hereda la arquitectura multimodal de la familia Muse-Glimmer: un proyector de visión independiente (mmproj) que convierte las imágenes en tokens de entrada para el modelo de lenguaje. La model card del repositorio GGUF no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon fases de RLHF o DPO: esos datos no están disponibles en la información proporcionada.

Las particularidades técnicas documentadas son de despliegue más que de entrenamiento. El modelo admite esfuerzo de razonamiento configurable y se integra con DFlash-2, un drafter de Meta que propone los siguientes tokens y el modelo principal los verifica, con un coste aproximado de 2 GB adicionales de memoria. Las cuantizaciones emplean imatrix y la receta LayerFit de NetProjects (asignación diferenciada de precisión por capas), y se han validado con llama.cpp a partir del commit `f35cbcac` (18 de diciembre de 2026). Los ajustes de muestreo recomendados por Meta son temperature 1.0, top-p 0.95 y top-k 64.

## Capacidades

- Generación de texto conversacional en español y otros idiomas (idiomas exactos no disponibles).
- Razonamiento con esfuerzo ajustable, equivalente a un modo de pensamiento configurable.
- Generación y edición de código.
- Entrada de imágenes a través del proyector mmproj: recuento de objetos, formas, gráficos, facturas, capturas de código y tarjetas de embarque (14/14 preguntas correctas en las pruebas del publicador).
- Tool calling y function calling, verificados en cada archivo GGUF.
- Flujos de agente con razonamiento multi-paso, orientados a tareas de programación.
- Contexto de hasta 1M tokens para documentos extensos y conversaciones largas.
- Decodificación especulativa mediante el drafter DFlash-2 de Meta.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).

## Casos de uso

- Edición de código asistida en local: con el drafter DFlash-2 el modelo pasa de 32 a 69 tok/s en tareas de edición de código, lo que permite integrarlo en un editor o en un servidor de desarrollo personal sin depender de la nube. El archivo Q4_K_XL (15,7 GB) cabe en un Mac de 32 GB.
- Agente de programación autónomo en CI/CD: su soporte de tool calling y de razonamiento multi-paso permite encadenar llamadas a herramientas (ejecutar tests, leer ficheros, abrir PR) como paso previo a la revisión humana.
- Análisis de documentos largos: la ventana de 1M tokens permite cargar contratos, expedientes o bases de código completas en una sola pasada, algo viable en un servidor con la versión Q5_K_M o Q6_K y suficiente RAM.
- Atención al cliente con contexto largo: conversaciones multi-turno de muchas horas con historial íntegro, usando el archivo LayerFit-Q4_K_M en una estación de 32 GB para evitar la pérdida de contexto por truncado.
- Procesamiento de facturas y documentos escaneados: la entrada de imagen (mmproj Q8_0, 2,1 GB) permite extraer datos de facturas y tarjetas de embarque localmente, sin enviar documentos sensibles a terceros.
- Interpretación de gráficos y capturas de pantalla: análisis de dashboards o capturas de código para tareas de soporte y documentación técnica.
- Prototipado e investigación de agentes: la licencia Apache 2.0 y la disponibilidad de cuantizaciones desde 10,7 GB (IQ2_XXS) facilitan experimentar en portátiles de 18 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Sí constan las métricas de fidelidad frente al BF16 de Meta en llama.cpp, medidas token a token con QuantMark:

| Archivo | Tamaño | Coincidencia en respuestas | Coincidencia en documentos | KL en documentos |
|---|---|---|---|---|
| LayerFit-IQ2_XXS | 10,7 GB | 90,1 % | 88,3 % | 0,1002 |
| LayerFit-IQ2_M | 12,3 GB | 91,5 % | 90,0 % | 0,0709 |
| LayerFit-IQ3_XXS | 13,1 GB | 92,2 % | 92,0 % | 0,0453 |
| LayerFit-Q3_K_XL | 14,1 GB | 92,7 % | 92,3 % | 0,0387 |
| LayerFit-IQ4_XS | 15,7 GB | 94,1 % | 94,8 % | 0,0204 |
| LayerFit-Q4_K_XL (recomendado) | 15,7 GB | 93,6 % | 94,3 % | 0,0223 |
| LayerFit-Q4_K_M | 16,9 GB | 94,5 % | 94,8 % | 0,0184 |
| LayerFit-Q5_K_M | 18,5 GB | 96,0 % | 97,0 % | 0,0070 |
| Q5_K_M | 19,2 GB | 95,8 % | 96,7 % | 0,0070 |
| Q6_K | 22,9 GB | 98,0 % | 98,2 % | 0,0021 |
| Q6_K_XL | 23,5 GB | 98,0 % | 98,5 % | 0,0017 |
| Q8_0 | 29,6 GB | 98,8 % | 99,4 % | 0,0003 |

Según QuantMark, LayerFit-Q4_K_M alcanza un 98,89 % de fidelidad y es la mejor opción de la clase de 16 GB; Q8_0 obtiene un 99,93 %, a la par con el mejor build (99,94 %). Los proyectores mmproj (BF16 3,9 GB, Q8_0 2,1 GB y Q4_K_M 1,3 GB) obtuvieron 14/14 en las preguntas de imagen en los tres casos.

## Requisitos de hardware

- VRAM/RAM según cuantización: de 10,7 GB (IQ2_XXS) a 29,6 GB (Q8_0) para los pesos, más el proyector mmproj (1,3 a 3,9 GB) si se usa visión y unos 2 GB adicionales si se activa el drafter DFlash-2.
- Encaje por equipos, según la tabla del publicador: 18 GB de memoria unificada para IQ2_XXS e IQ2_M; 24 GB para IQ3_XXS y Q3_K_XL; 32 GB para IQ4_XS, Q4_K_M y Q4_K_XL; 36 GB para Q5_K_M; 48 GB para Q6_K y Q6_K_XL; 64 GB o más para Q8_0.
- GPU de consumo: el modelo cabe en tarjetas consumer de 24 GB (por ejemplo, RTX 4090 o RTX 3090) con cuantizaciones Q3_K_XL o inferiores, y en tarjetas de 32 GB con Q4_K_XL o Q4_K_M. Para Q6_K y Q8_0 se necesita hardware de 48 GB o más (A6000, A100 80 GB, H100, o Mac con memoria unificada amplia).
- Despliegue: llama.cpp con `llama-server` (probado con commit `f35cbcac`); en el repositorio no se mencionan otras opciones como vLLM u Ollama, aunque el formato GGUF es compatible con herramientas que lo consumen.
- Rendimiento: en edición de código, 32 tok/s sin drafter y 69 tok/s con drafter DFlash-2 en el entorno de pruebas del publicador (el modelo y la cuantización empleados no se detallan en el fragmento disponible).

## Comparativa con modelos similares

No se han publicado en la información disponible datos de modelos comparables de la misma categoría (30B densos con visión, tool calling y contexto de 1M). Las referencias disponibles dentro del propio repositorio son las cuantizaciones alternativas del mismo modelo base, resumidas en la tabla de benchmarks anterior. El modelo BF16 original de Meta (`meta-models/Muse-Glimmer-1.5-30B`) sirve como línea base de fidelidad (100 %).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no se publican tasas; en uso de producción conviene aplicar verificaciones externas, especialmente con cuantizaciones bajas (IQ2/IQ3, con hasta un 10-12 % de discrepancia token a token respecto al BF16).
- Idiomas: la lista de idiomas soportados no está disponible; no se garantiza cobertura fuera de los idiomas de entrenamiento del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE y los términos del modelo base de Meta.
- Los archivos IQ2 e IQ3 presentan degradación apreciablemente mayor (KL de 0,0453 a 0,1002 frente a 0,0184 en LayerFit-Q4_K_M); para tareas de razonamiento o código en producción se recomienda Q4_K_M o superior.
- Requiere llama.cpp de 18 de diciembre de 2026 o posterior; versiones anteriores pueden no cargar correctamente el modelo, el proyector o la decodificación especulativa.
- El repositorio ocupa 258,6 GB en total, por lo que descargar todos los archivos no es práctico; hay que seleccionar uno o dos builds concretos.
- La ventana anunciada de 1M tokens no implica calidad uniforme en todo el rango; no hay evaluaciones publicadas de rendimiento con contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Evaluación QuantMark del modelo: https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Petición en el Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/discussions/29
- Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
- NetProjects: https://netprojects.com
- Licencia: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF/blob/main/LICENSE
