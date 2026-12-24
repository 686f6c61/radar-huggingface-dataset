# tysirai/Virchow

## Resumen

Virchow v1 es un modelo codificador (encoder) de tipo ViT-H/14 con SwiGLU publicado por TysirAI en el Hub de Hugging Face, empaquetado como nodo `hosted` de su librería `tysirai`. No es un modelo nuevo entrenado por TysirAI: es un grafo que carga los pesos originales de `paige-ai/Virchow`, el modelo fundacional de patología computacional presentado por Vorontsov et al. en *Nature Medicine* (2024), fijado al commit `19eebc84`, y expone una interfaz sencilla de entrada (`images`) y salida (`features`).

El modelo resuelve el problema de obtener embeddings de parches histopatológicos H&E de forma reproducible: transforma una imagen de parche de 224 x 224 en un vector de 2560 dimensiones (class token concatenado con la media de los patch tokens). Sobre esa salida se puede entrenar una sonda lineal (receta `probe/1` del autor) para tareas de clasificación o detección de cáncer.

Es relevante porque, aunque los pesos son los mismos que los de `paige-ai/Virchow`, el envoltorio fija una versión concreta por SHA-256, documenta el preprocesado exacto (redimensionado bicúbico y recorte central a 224, normalización con media y desviación típica de ImageNet) y reporta un test de fidelidad frente a la implementación de `timm` con `hf-hub`. El repositorio tiene un tamaño de 0,0 GB porque no copia los pesos: estos se descargan del repositorio original, que está restringido (*gated*).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-H/14 con SwiGLU (Vision Transformer) |
| Parametros totales | 632 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por parche; entrada fija de 224 x 224 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (`model.safetensors` en `paige-ai/Virchow`, commit `19eebc84`) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer grande con parche de 14 x 14 (ViT-H/14) y bloque de alimentación hacia delante con activación SwiGLU, con 632 millones de parámetros. La salida `features` se construye concatenando el class token con la media de los patch tokens, lo que da un vector de 2560 valores por imagen. La entrada esperada son parches H&E redimensionados en bicúbico y recortados en el centro a 224 x 224, normalizados con la media y la desviación típica de ImageNet según las transformaciones `timm` del README original.

TysirAI no publica detalles propios de entrenamiento: los datos de entrenamiento figuran como *undisclosed* tanto en la model card como en el bloque de licencias. La model card cita como origen el artículo de Vorontsov et al. (*Nature Medicine*, 2024) sobre un modelo fundacional para patología computacional de grado clínico y detección de cánceres raros, pero no se detallan el número de tokens ni la composición del dataset, ni si hubo etapas de ajuste con RLHF o DPO (no aplicables de forma directa a un encoder de imágenes).

Una innovación práctica del empaquetado es el control de fidelidad: el nodo carga los pesos externos verificando su SHA-256 y ofrece la opción de ejecutar el encoder bajo `torch.autocast` en float16 (manteniendo los pesos en float32). En 8 parches sintéticos de 224 x 224, las features coinciden con la implementación original (`timm hf-hub:paige-ai/Virchow`) con una diferencia de 0,0 en float32 y 1,1e-02 en float16, con una tolerancia de 0,05 para los productos en float16 en otros dispositivos.

## Capacidades

- Extracción de embeddings de parches histopatológicos H&E: entrada de imagen, salida `Tensor(B, F)` de 2560 dimensiones por parche.
- Clasificación aguas abajo mediante sonda lineal (receta `probe/1`) sobre los embeddings extraídos.
- Soporte de procesamiento por lotes (dimensión de batch B en la salida).
- Ejecución en GPU con autocast en float16 y ruta alternativa en float32 (recomendada en CPU).
- Integración programática mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Virchow@v1")`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multimodalidad texto-imagen.

## Casos de uso

- Clasificación de tejido en pipelines de patología digital: se extraen embeddings de parches H&E con el encoder y se entrena una sonda lineal (receta `probe/1`) para distinguir tejido tumoral de sano en un flujo de análisis de biopsias.
- Detección de cánceres raros como fase de cribado: el modelo original se presenta para detección de cánceres raros; usar los embeddings de 2560 dimensiones como representación de parche permite entrenar clasificadores específicos con pocas muestras etiquetadas.
- Indexación y búsqueda por similitud de imágenes histológicas: al producir vectores comparables por parche, se puede construir un índice vectorial para recuperar casos morfológicamente parecidos en un archivo de casos.
- Preprocesado para modelos de visión-lenguaje en patología: los embeddings pueden servir de entrada a cabeceras o adaptadores que generen informes descriptivos a partir de parches.
- Control de calidad y agrupamiento no supervisado: agrupar parches por similitud de embedding para detectar artefactos de tinción, duplicados o regiones atípicas en un lote de portaobjetos.
- Investigación reproducible en benchmarks de patología: el envoltorio fija commit y SHA-256 de los pesos y documenta el preprocesado, lo que facilita replicar resultados de evaluación entre laboratorios.
- Integración en servidores de inferencia con GPU: el grafo se ejecuta bajo autocast en float16 con pesos en float32, adecuado para lotes de parches en un servicio interno de extracción de características.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad numérica frente a la implementación de referencia (diferencia de 0,0 en float32 y 1,1e-02 en float16 sobre 8 parches sintéticos, tolerancia 0,05), no resultados de tareas como AUC en conjuntos de patología.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 632 millones de parámetros en float32 los pesos ocupan aproximadamente 2,5 GB, y bajo autocast en float16 se añade el coste de las activaciones, por lo que se recomienda una GPU con al menos 4-8 GB de VRAM para lotes pequeños.
- GPU recomendadas: el autor indica que el modelo está pensado para GPU; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no se confirma compatibilidad explícita, pero por tamaño de pesos es viable en tarjetas de consumo con suficiente VRAM; no hay datos del autor al respecto.
- CPU: funciona, pero el autor advierte que con autocast en float16 resultó unas diez veces más lento que en float32 (medido con `timm` ViT-B/16 y torch 2.15) y que los kernels de precisión reducida de torch han provocado instrucciones ilegales en algunas CPU (incidencia #403). En CPU debe fijarse el `dtype` del nodo `enc` a float32.
- Opciones de despliegue: la librería `tysirai` es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Virchow v1 | 632 M (ViT-H/14 con SwiGLU) | Parche 224 x 224, salida de 2560 dimensiones | Sin benchmarks publicados; fidelidad 0,0 (float32) y 1,1e-02 (float16) frente al original | Apache-2.0 (código y pesos); datos no revelados | Hub de Hugging Face, pesos externos en `paige-ai/Virchow` (repositorio restringido) |
| paige-ai/Virchow | 632 M | Parche 224 x 224 | Resultados del artículo de *Nature Medicine* 2024 (no incluidos en esta ficha) | Apache-2.0 | Repositorio restringido en el Hub; requiere aceptar términos y token |
| H-optimus-0 | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Mencionado en la model card como referencia de recomendaciones de autocast |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con otras alternativas de patología computacional.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico.
- Los datos de entrenamiento no se han revelado, por lo que no se pueden evaluar sesgos de composición del dataset ni sesgos por tipo de tejido, tinción o población.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí existe riesgo de falsos positivos o negativos en clasificadores entrenados sobre los embeddings, que dependen de la calidad del conjunto de ajuste.
- La salida es un vector de características, no una predicción clínica: requiere una sonda o cabecera entrenada para cada tarea.
- Responsabilidad de la licencia: el código y los pesos son Apache-2.0, pero el repositorio de pesos original `paige-ai/Virchow` está restringido, de modo que el uso exige aceptar sus términos en el Hub y disponer de un token de Hugging Face.
- Dependencia de hardware: en CPU, ejecutar con autocast en float16 puede ser unas diez veces más lento y ha provocado instrucciones ilegales en algunas CPU; debe usarse float32.
- La fidelidad se validó sobre 8 parches sintéticos, no sobre un conjunto clínico amplio; en otros dispositivos la tolerancia en float16 se relaja a 0,05.
- El paquete tiene tamaño de repositorio 0,0 GB: no autónomo, depende de la descarga y verificación de los pesos externos en tiempo de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Virchow
- Modelo original: https://huggingface.co/paige-ai/Virchow
- Pesos originales (commit fijado): https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Artículo: Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection", Nature Medicine, 2024 (sin enlace directo en la información disponible)
