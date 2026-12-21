# tysirai/Virchow

## Resumen

Virchow es un modelo de embedding (encoder de visión) especializado en histopatología, publicado en el Hub bajo el identificador `tysirai/Virchow` por el usuario tysirai. No es un modelo entrenado por tysirai: se trata de un contenedor o grafo de inferencia que carga los pesos originales de `paige-ai/Virchow` en un commit fijo y verifica su SHA-256, exponiendo una interfaz simple de imagen a vector de características. El modelo original corresponde a la arquitectura ViT-H/14 con activaciones SwiGLU y 632 millones de parámetros, descrita en el artículo de Vorontsov et al. publicado en Nature Medicine en 2024 sobre modelos fundacionales para patología computacional de grado clínico.

La tarea concreta es la generación de embeddings a partir de parches de tejido teñidos con hematoxilina y eosina (H&E), pensados para alimentar clasificadores lineales o pipelines de análisis de imagen médica. La salida `features` es un tensor de forma `[B, 2560]` que concatena el token de clase con la media de los tokens de parche, un vector de 2560 dimensiones por imagen. El modelo es relevante porque permite reutilizar un encoder de patología ya validado en la literatura sin reentrenar, aunque su uso está restringido a investigación y no a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-H/14 con SwiGLU (Vision Transformer) |
| Parametros totales | 632 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de 224 x 224 píxeles |
| Tipos de cuantizacion | float32 (pesos); inferencia con autocast en float16 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (cargado desde `paige-ai/Virchow` en el commit `19eebc84ae33e79f1b2d866e6ff90ae50e522f9a`) |

## Arquitectura y entrenamiento

El encoder es un Vision Transformer de tamaño grande con parches de 14 píxeles (ViT-H/14) y 632 millones de parámetros, con bloques MLP basados en SwiGLU. La entrada son parches de H&E redimensionados con interpolación bicúbica y recortados al centro a 224 x 224 píxeles, normalizados con la media y la desviación típica de ImageNet, siguiendo las transformaciones de `timm` indicadas en el README del modelo original. La salida `features` concatena el token de clase con la media de los tokens de parche, dando lugar a un vector de 2560 valores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; el campo de datos de entrenamiento figura como no divulgado tanto en la ficha de tysirai como en la del modelo original. La innovación técnica relevante es el propio modelo fundacional de patología: un encoder preentrenado a gran escala sobre imagen histopatológica que sirve como extractor de características para tareas posteriores mediante sondas lineales.

## Capacidades

- Extracción de embeddings de parches histopatológicos H&E de 224 x 224 píxeles.
- Salida de vector de 2560 dimensiones (token de clase concatenado con la media de tokens de parche).
- Compatible con clasificadores lineales (sonda lineal, receta `probe/1`) para tareas de clasificación sobre los embeddings.
- Inferencia en float32 y en float16 mediante `torch.autocast` (los pesos permanecen en float32).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.
- No dispone de modo de pensamiento, audio ni capacidades multilingües.

## Casos de uso

- Clasificación de subtipos tumorales: los embeddings de 2560 dimensiones se usan como entrada de un clasificador lineal entrenado con parches etiquetados, aprovechando que el encoder ya captura representaciones de tejido.
- Detección de cánceres raros: el modelo original se describe en el artículo de Nature Medicine como orientado a la detección de cánceres poco frecuentes, por lo que los embeddings pueden alimentar pipelines de cribado sobre biopsias.
- Búsqueda por similitud de parches: indexar los vectores de características en una base vectorial para recuperar parches morfológicamente similares en un archivo de imágenes.
- Agrupamiento no supervisado de tejidos: usar los embeddings para clustering (k-means, UMAP) y descubrir patrones morfológicos sin etiquetas.
- Control de calidad de imagen: detectar parches atípicos o artefactos comparando la distancia de sus embeddings frente a la distribución de referencia.
- Integración en pipelines de investigación: el grafo de tysirai expone una interfaz `model(images=images)` que devuelve `outputs["features"]`, lo que facilita su inclusión en cuadernos y scripts de análisis.
- Preentrenamiento de modelos aguas abajo: emplear los embeddings como características congeladas para entrenar cabezales específicos en tareas de segmentación o clasificación a nivel de parche.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 632 millones de parámetros en float32 los pesos ocupan aproximadamente 2,5 GB, y en float16 alrededor de 1,3 GB, a lo que hay que sumar el coste de activaciones según el tamaño del lote.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPU de consumo con al menos 4-6 GB de VRAM en float16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: la ficha solo documenta la librería `tysirai` con `tysirai.load("hf://tysirai/Virchow@v1")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El modelo original se usa con `timm` (`hf-hub:paige-ai/Virchow`).
- Latencia y throughput: no disponibles.
- Nota de despliegue: el repositorio `paige-ai/Virchow` está restringido (gated), por lo que es necesario aceptar sus términos en el Hub y configurar un token de Hugging Face para cargar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Virchow | 632 M | 224 x 224 píxeles | Embedding histopatológico | Apache-2.0 | Hub, pesos externos gated |
| paige-ai/Virchow | 632 M | 224 x 224 píxeles | Embedding histopatológico | Apache-2.0 | Hub, gated |
| H-optimus-0 | no disponible | no disponible | Embedding histopatológico | no disponible | Hub (mencionado en la ficha) |

La comparativa se limita a estas referencias porque la información proporcionada no incluye especificaciones de otros modelos de patología comparables. `tysirai/Virchow` no es un modelo distinto de `paige-ai/Virchow`: reutiliza exactamente sus pesos en el commit `19eebc84`, por lo que su rendimiento debería coincidir con el original dentro de las tolerancias de fidelidad declaradas.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la ficha indica explícitamente "Research use only; not for diagnosis", por lo que no debe emplearse en diagnóstico clínico.
- Los datos de entrenamiento no se divulgan, lo que impide evaluar sesgos de composición del dataset.
- El repositorio de pesos original está restringido (gated): requiere aceptar términos y un token de Hugging Face, lo que puede romper automatizaciones en CI.
- La fidelidad declarada frente al original es de 0.0e+00 en float32 y 1.1e-02 en float16 sobre 8 parches sintéticos de 224 x 224; la tolerancia para productos en float16 en otros dispositivos es de 0.05, por lo que puede haber pequeñas diferencias numéricas.
- El modelo no procesa texto ni otros tipos de imagen fuera de parches H&E normalizados con las transformaciones de `timm`; entradas fuera de ese formato pueden degradar los embeddings.
- No se proporcionan benchmarks ni métricas de rendimiento clínico en la información disponible.
- La licencia Apache-2.0 cubre código y pesos, pero no los datos de entrenamiento, cuyo uso queda sin especificar.
- El tamaño del repositorio en el Hub es de 0.0 GB porque los pesos no se copian: se cargan desde el repositorio externo, lo que introduce una dependencia de red y de disponibilidad de ese repositorio.

## Enlaces

- Hugging Face (contenedor tysirai): https://huggingface.co/tysirai/Virchow
- Modelo original: https://huggingface.co/paige-ai/Virchow
- Pesos originales (commit fijo): https://huggingface.co/paige-ai/Virchow/resolve/19eebc84ae33e79f1b2d866e6ff90ae50e522f9a/model.safetensors
- Artículo: Vorontsov et al., "A foundation model for clinical-grade computational pathology and rare cancers detection", Nature Medicine, 2024.
