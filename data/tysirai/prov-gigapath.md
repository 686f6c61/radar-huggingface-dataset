# tysirai/Prov-GigaPath

## Resumen

Prov-GigaPath es un modelo fundacional de patología digital desarrollado por Microsoft Research y socios académicos, publicado en Nature en 2024. Se trata de un ViT-gigante (ViT-g) preentrenado sobre millones de imágenes de portaobjetos completos (whole-slide images, WSI) procedentes de datos del mundo real, y se compone de dos etapas: un codificador de mosaicos (tile encoder) y un codificador de diapositivas completas. La entrada `tysirai/Prov-GigaPath` empaqueta únicamente el tile encoder como modelo alojado de extracción de características para histogramas H&E, devolviendo el token de clase de 1536 dimensiones.

La relevancia de esta entrada radica en que expone el codificador ViT-g (1.100 millones de parámetros, parches de 16 x 16) a través de la librería `tysirai`, cargando los pesos originales desde el repositorio `prov-gigapath/prov-gigapath` (commit `64f9e26c`) sin copiarlos. El modelo está pensado para investigación: no produce diagnósticos y su uso en producción, comercial o no, queda fuera del alcance según la model card original, pese a que la licencia de código y pesos figure como Apache-2.0. Con solo 46 descargas y 0 likes, es una entrada reciente (creada el 21 de diciembre de 2026) orientada a desarrolladores que necesitan extraer embeddings de patología digital de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer gigante (ViT-g), parches de 16 x 16 |
| Parametros totales | 1.100 millones (tile encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224 x 224 tras recorte central) |
| Tipos de cuantizacion | float32 (pesos), ejecución con autocast float16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica: modelo de imagen) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | pytorch_model.bin (float32, cargado externamente desde prov-gigapath/prov-gigapath); safetensors en el repo de la entrada |

## Arquitectura y entrenamiento

El modelo es un ViT-g con parches de 16 x 16 y 1.100 millones de parámetros, que actúa como tile encoder de la arquitectura Prov-GigaPath publicada por Xu et al. en Nature (2024). La entrada de imágenes se preprocesa redimensionando (bicúbico) a 256, aplicando un recorte central a 224 y normalizando con la media y desviación estándar de ImageNet, tal como indica el README original. La salida `features` corresponde al token de clase de 1536 valores; el codificador de diapositivas completo (slide encoder) no se incluye en esta entrada.

Los datos de entrenamiento no están revelados en la información disponible (`training_data: undisclosed`). La entrada no documenta número de tokens, composición del dataset ni etapas de RLHF/DPO (no aplica a un modelo de visión). La fidelidad de la implementación se verificó sobre 8 parches sintéticos de 224 x 224: las características coinciden con las del modelo original (timm hf-hub:prov-gigapath/prov-gigapath con las transforms del README) con una tolerancia atol de 0.0e+00 en float32 y 9.3e-03 en float16, y un umbral de fidelidad de atol 0.05, rtol 0 respecto a la salida de la ruta `features`.

## Capacidades

- Extracción de características de mosaicos de histopatología H&E (tile embeddings) de 1536 dimensiones mediante el token de clase.
- Generación de representaciones visuales para downstream tasks de patología mediante linear probing (receta probe/1 con clasificador lineal).
- Procesamiento de imágenes individuales de 224 x 224 (parches) en lotes (salida `Tensor(B, F)`).
- Ejecución en float16 con autocast (pesos en float32) o en float32 puro configurando el dtype del nodo `enc`.
- Verificación de integridad de pesos mediante SHA-256 al cargar desde el repositorio externo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión sin lenguaje).
- No incluye el codificador de diapositivas completas; el diagnóstico patológico no está soportado.

## Casos de uso

- Investigación en patología computacional: extracción de embeddings de parches H&E para entrenar clasificadores lineales (linear probe) que discriminen tejido tumoral frente a sano en cohortes de estudio.
- Búsqueda por similitud de imágenes histológicas: indexar los vectores de 1536 dimensiones en una base vectorial para recuperar parches morfológicamente parecidos en un corpus de portaobjetos.
- Clustering no supervisado de tejidos: agrupar miles de parches por similitud de embedding para descubrir subpoblaciones morfológicas sin etiquetas.
- Preprocesamiento de pipelines de WSI: como primer eslabón que convierte mosaicos H&E en representaciones vectoriales reutilizables por modelos posteriores o agregadores de diapositiva.
- Validación de reproducibilidad: comparar embeddings frente al modelo original (timm hf-hub) con las tolerancias documentadas (atol 0.05 en float16) para auditar pipelines de investigación.
- Prototipado de herramientas de análisis asistido por IA en laboratorio: servir embeddings en una API interna de I+D, siempre con estado de "solo investigación" y sin uso diagnóstico.
- Benchmarking de modelos de patología: usar los embeddings como línea base para comparar futuros codificadores de mosaicos en las mismas tareas de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la fidelidad frente al modelo original sobre 8 parches sintéticos: desviación máxima de 0.0e+00 en float32 y 9.3e-03 en float16, con umbral de aceptación atol 0.05 y rtol 0.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.100 millones de parámetros en float32, los pesos ocupan aproximadamente 4,4 GB, más la activaciones del lote (los parches de 224 x 224 tienen una activación moderada); en autocast float16 la memoria efectiva durante el cómputo se reduce, aunque los pesos permanecen en float32.
- GPU recomendadas: se indica que el modelo está pensado para GPU; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, un ViT-g de 1.100 M en float32 (aprox. 4,4 GB de pesos) entra en GPUs de consumo con 8-12 GB de VRAM, aunque el dato exacto de pico de memoria no está documentado.
- Opciones de despliegue: la librería `tysirai` (`tysirai.load("hf://tysirai/Prov-GigaPath@v1")`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión en este formato).
- Latencia y throughput: no disponibles. Como referencia de advertencia, en CPU con autocast float16 el modelo resultó unas 10 veces más lento que en float32 (medido con timm ViT-B/16 y torch 2.15); en CPU conviene fijar el dtype del nodo `enc` a float32.
- Requisito de acceso: el repositorio `prov-gigapath/prov-gigapath` está restringido (gated), por lo que hay que aceptar sus términos en el Hub y configurar un token de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Prov-GigaPath (esta entrada) | 1.100 M (ViT-g) | imagen 224 x 224 (parches) | embedding de patología | Apache-2.0 (uso solo investigación según README original) | Hub, pesos externos gated |
| prov-gigapath/prov-gigapath (original) | 1.100 M (tile encoder) + slide encoder | parches y WSI | tile + slide embedding | Apache-2.0 | Hub, gated |
| H-optimus-0 | no disponible | no disponible | embedding de patología | no disponible | Hub (referenciado en la documentación) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el README original indica "research use only" y que cualquier uso desplegado, comercial o no, queda fuera del alcance; no debe emplearse para diagnóstico clínico.
- Datos de entrenamiento no revelados (`training_data: undisclosed`), lo que impide evaluar sesgos de composición ni trazabilidad de las cohortes.
- Sesgos conocidos: no documentados en la información disponible; al tratarse de datos del mundo real, pueden existir sesgos demográficos o de institución no cuantificados.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero los embeddings pueden ser poco fiables en dominios fuera de la distribución de entrenamiento (otras tinciones o tejidos no representados).
- Limitaciones de contexto/dominio: solo procesa parches H&E de 224 x 224 tras redimensionado y recorte; no incluye el codificador de diapositivas, por lo que no genera representaciones de WSI completas.
- Advertencia de rendimiento en CPU: con autocast float16 la ejecución puede ser unas 10 veces más lenta y los kernels de precisión reducida de torch han provocado excepciones de instrucción ilegal en algunas CPUs; fijar float32 en CPU.
- Dependencia de pesos externos gated: la entrada no aloja los pesos; requiere aceptar los términos del repositorio `prov-gigapath/prov-gigapath` y disponer de token de Hugging Face.
- Repo de tamaño 0.0 GB: los pesos no están copiados en el repositorio de la entrada, sino que se cargan desde el commit fijado.
- Tolerancia de fidelidad limitada: en float16 la desviación puede llegar a 9.3e-03 y el umbral de aceptación es 0.05, por lo que pequeños cambios de precisión pueden alterar resultados en tareas sensibles.
- La entrada es un artefacto reciente (46 descargas, 0 likes); no hay evidencia de uso en producción ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face (esta entrada): https://huggingface.co/tysirai/Prov-GigaPath
- Hugging Face (pesos originales, gated): https://huggingface.co/prov-gigapath/prov-gigapath
- Pesos originales (commit fijado): https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin
- Código original: https://github.com/prov-gigapath/prov-gigapath
- Paper: Xu et al., "A whole-slide foundation model for digital pathology from real-world data", Nature 2024
- Ejemplo de entrada (histo/colon.png): https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- Fuente y licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
