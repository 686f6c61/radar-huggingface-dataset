# tysirai/Prov-GigaPath

## Resumen

Prov-GigaPath es un modelo fundacional de patología digital desarrollado por Microsoft Research y la Universidad de Washington (Xu et al., *Nature* 2024), diseñado para extraer representaciones de imágenes histopatológicas de portaobjetos completos (whole-slide images). El modelo combina un codificador de mosaicos (tile encoder) basado en ViT-g con parches de 16x16 y aproximadamente 1.100 millones de parámetros, y un codificador de portaobjetos (slide encoder) que agrega la información a nivel de tejido.

La ficha que nos ocupa, `tysirai/Prov-GigaPath`, no aloja pesos propios: es un grafo de inferencia alojado que carga los pesos originales de `prov-gigapath/prov-gigapath` en el commit `64f9e26c` y verifica su SHA-256. Expone únicamente el codificador de mosaicos, cuya salida `features` es el token de clase de 1536 dimensiones, útil para tareas de clasificación mediante sondeo lineal (linear probe).

Su relevancia radica en que permite consumir un modelo fundacional de patología de referencia mediante una interfaz Python sencilla (`tysirai.load`), con fidelidad verificada frente a la implementación original de timm. No obstante, el propio README advierte de que el uso está restringido a investigación y no debe emplearse para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g (Vision Transformer) con parches de 16x16 |
| Parametros totales | ~1.100 millones (codificador de mosaicos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224) |
| Tipos de cuantizacion | float32 (pesos), ejecución con autocast en float16 |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | pytorch_model.bin (cargado externamente desde prov-gigapath/prov-gigapath) |

## Arquitectura y entrenamiento

El componente expuesto es el codificador de mosaicos de Prov-GigaPath, un Vision Transformer de escala "g" (ViT-g) con parches de 16x16 y aproximadamente 1.100 millones de parámetros. La entrada son mosaicos H&E redimensionados con interpolación bicúbica a 256 píxeles, recortados centralmente a 224 y normalizados con la media y desviación estándar de ImageNet. La salida `features` es el token de clase de 1536 valores, equivalente al descrito en el README de `prov-gigapath/prov-gigapath`.

El modelo completo publicado en *Nature* 2024 incluye además un codificador de portaobjetos que agrega las representaciones de los mosaicos, pero esta ficha **no utiliza** dicho codificador. Los datos de entrenamiento no están revelados en la información disponible; el paper original describe el uso de datos del mundo real de patología digital. El grafo ejecuta el codificador bajo `torch.autocast` en float16 manteniendo los pesos en float32, y permite forzar float32 configurando el nodo `enc`.

## Capacidades

- Extracción de características (embeddings) de 1536 dimensiones a partir de mosaicos histopatológicos H&E de 224x224.
- Soporte para clasificación aguas abajo mediante sondeo lineal (linear probe, receta `probe/1`).
- Procesamiento por lotes: la salida tiene forma `Tensor(B, F)`.
- Ejecución en float16 con autocast o en float32 puro.
- Verificación de integridad de pesos mediante SHA-256.
- No incluye generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No incluye el codificador de portaobjetos ni capacidades de visión general fuera del dominio histopatológico.

## Casos de uso

- Clasificación de subtipos tumorales: usar los embeddings de 1536 dimensiones como entrada a un clasificador lineal entrenado con datos etiquetados del centro, aprovechando que el codificador ya ha aprendido representaciones de morfología tisular.
- Recuperación de imágenes similares (image retrieval): indexar los vectores `features` de una base de mosaicos y recuperar los más cercanos por similitud coseno para búsqueda de casos análogos.
- Agrupamiento no supervisado de tejidos: aplicar clustering (k-means, UMAP) sobre los embeddings para descubrir patrones morfológicos sin etiquetas.
- Control de calidad de preparaciones: detectar mosaicos con artefactos o tejido no diagnóstico comparando sus embeddings con los de una referencia validada.
- Análisis de biomarcadores por correlación: entrenar regresores lineales sobre los embeddings para predecir expresión génica o puntuaciones de biomarcadores a partir de la morfología.
- Investigación en modelos fundacionales de patología: usar el codificador como extractor congelado en pipelines de aprendizaje débilmente supervisado (multiple instance learning) a nivel de portaobjetos.
- Validación de pipelines propios: comparar los embeddings obtenidos con esta ficha frente a la implementación de timm (`hf-hub:prov-gigapath/prov-gigapath`) para verificar fidelidad numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento proporcionada es la fidelidad numérica frente a la implementación original sobre 8 mosaicos sintéticos de 224x224:

| Salida | Diferencia en float32 | Diferencia en float16 | atol | rtol |
|---|---|---|---|---|
| `features` | 0.0e+00 | 9.3e-03 | 0.05 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB en float32 (1.100 millones de parámetros x 4 bytes) más el overhead de activaciones; en float16 con autocast, los pesos siguen en float32, por lo que el pico de memoria no se reduce de forma significativa.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes de muchos mosaicos; RTX 4090 o RTX A6000 para lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM (RTX 3070/4060 Ti en adelante), con lotes reducidos.
- Opciones de despliegue: el grafo `tysirai` (interfaz `tysirai.load("hf://tysirai/Prov-GigaPath@v1")`); la implementación original es compatible con timm y PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito adicional: el repositorio de pesos original está restringido (gated), por lo que es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prov-GigaPath (tile encoder, esta ficha) | ~1.100 M | 224x224 | Apache-2.0 (pesos); uso solo investigación según README | Pesos gated en prov-gigapath/prov-gigapath; grafo en tysirai |
| H-optimus-0 | no disponible | no disponible | no disponible | Referenciado en la model card como recomendación de autocast; datos no disponibles |
| Otros modelos fundacionales de patología | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Uso restringido a investigación: el README original indica "research use only" y que cualquier uso desplegado, comercial o no, queda fuera de alcance, pese a que la licencia declarada sea Apache-2.0. Esta contradicción debe resolverse antes de cualquier uso en producción.
- No apto para diagnóstico clínico: la model card lo declara explícitamente ("not for diagnosis").
- Solo se expone el codificador de mosaicos; el codificador de portaobjetos no está incluido, por lo que no se obtienen representaciones a nivel de portaobjeto completo.
- Dominio limitado a histopatología H&E; no es un modelo de visión general ni de lenguaje.
- Los datos de entrenamiento no están revelados, lo que impide evaluar sesgos de composición del dataset.
- El repositorio de pesos está gated: sin token de Hugging Face y aceptación de términos, la carga falla.
- En float16 la fidelidad frente al original es de 9.3e-03; para aplicaciones sensibles a precisión numérica se recomienda ejecutar en float32.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero los embeddings pueden producir clasificaciones erróneas si el sondeo lineal se entrena con datos insuficientes o no representativos.
- El tamaño del repositorio es de 0.0 GB porque los pesos no se copian; la descarga real depende del repositorio externo.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/tysirai/Prov-GigaPath
- Pesos originales: https://huggingface.co/prov-gigapath/prov-gigapath
- Commit de pesos referenciado: https://huggingface.co/prov-gigapath/prov-gigapath/resolve/64f9e26c15019f2d4f6d9113c6822f88bb16b01b/pytorch_model.bin
- Código original: https://github.com/prov-gigapath/prov-gigapath
- Paper: Xu et al., "A whole-slide foundation model for digital pathology from real-world data", Nature 2024
