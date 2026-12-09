# Tabimpute/MatrixFormer

## Resumen

MatrixFormer es una red neuronal preentrenada de 77.998.688 parámetros diseñada específicamente para la compleción de matrices numéricas (matrix completion) y la imputación de datos faltantes en datos tabulares. Desarrollada por Tabimpute, la propuesta central es que un único checkpoint preentrenado puede rellenar entradas ausentes en cualquier matriz 2D numérica sin necesidad de entrenamiento específico por tarea ni ajuste fino, preservando exactamente los valores observados. Se publica bajo licencia Apache 2.0 con pesos en safetensors y un runtime independiente en PyTorch.

La arquitectura emplea bloques de atención por filas y columnas (ocho bloques), anchura de 768, 16 cabezas de atención, 12 tokens de contexto por eje y 5.000 bins de salida. Las predicciones se obtienen a partir de la media distribucional, no de muestreo aleatorio. El modelo está pensado para flujos de trabajo científicos y de análisis de datos donde faltan valores en paneles numéricos, y su relevancia actual radica en ofrecer una alternativa de un solo modelo (no un ensemble) frente a métodos clásicos de imputación como MICE o KNN.

El modelo se distribuye como un checkpoint de aproximadamente 312 MB, con soporte de inferencia en CPU y GPU CUDA (no MPS), y una interfaz de línea de comandos para uso offline. Su contexto de trabajo por defecto es de hasta 2.000 filas por 1.000 columnas, con ventanas solapadas para matrices mayores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atención por filas y columnas (8 bloques) |
| Parámetros totales | 77.998.688 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 tokens por eje; ventana de hasta 2.000 filas x 1.000 columnas |
| Tipos de cuantización | No disponible (inferencia en float32 y BF16) |
| Idiomas soportados | No disponible (modelo numérico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint `.pth` para uso offline) |

## Arquitectura y entrenamiento

MatrixFormer es un transformer con atención bidimensional: ocho bloques que alternan atención sobre filas y sobre columnas, con anchura de 768, 16 cabezas y 12 tokens de contexto por eje. La salida se discretiza en 5.000 bins y la predicción puntual corresponde a la media de la distribución resultante. La normalización de entrada se realiza por columna usando únicamente valores observados, y la salida se revierte a las unidades originales. La atención, las operaciones feed-forward y la decodificación se ejecutan en microbatches con streaming, sin acortar la atención dentro de una ventana de contexto.

El entrenamiento publicado se basa en datos sintéticos y no requiere profesor ni ensemble. El prior empaquetado combina paneles científicos, tareas de imputación espectral y de factores latentes con patrones de ausencia estructurada, ratings dispersos y paneles de puntuaciones; los pesos de pérdida por dominio son 0,35, 0,35, 0,20 y 0,10 respectivamente (pesos de pérdida, no probabilidades de muestreo). El objetivo combina pérdidas Huber, NLL de densidad de soporte completo y CDF. La receta por defecto ejecuta 250.000 actualizaciones del optimizador generando 1.000.000 de matrices de entrenamiento, con validación sintética independiente, checkpoints atómicos reanudables y recomputación de activaciones. El repositorio incluye además un entrenador independiente para inicializar y entrenar un MatrixFormer desde cero.

## Capacidades

- Compleción de matrices numéricas 2D con valores faltantes marcados como `np.nan`, preservando exactamente las entradas observadas.
- Imputación de datos tabulares sin entrenamiento específico por tarea ni ajuste fino.
- Predicción puntual mediante la media distribucional, con salida en float64 y mismas unidades y forma que la entrada.
- Procesamiento de matrices de hasta 2.000 filas por 1.000 columnas por defecto, con ventanas solapadas para tamaños mayores.
- Inferencia en CPU y GPU CUDA (no soporta MPS).
- Ejecución en línea de comandos y modo offline con checkpoint local.
- Entrenamiento sintético opcional desde cero con el trainer incluido.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo puramente numérico.

## Casos de uso

- Imputación de paneles científicos con valores ausentes: el modelo rellena huecos en matrices de mediciones experimentales sin alterar los valores observados, adecuado por su entrenamiento sobre paneles científicos sintéticos.
- Limpieza de datasets tabulares antes de análisis estadístico: sustituye valores faltantes en matrices numéricas normalizando por columna con valores observados, útil en pipelines de preprocesamiento.
- Compleción de matrices de ratings dispersos: gracias al prior de ratings dispersos del entrenamiento, puede rellenar matrices de puntuaciones con alta proporción de ausencias.
- Imputación en sistemas de recomendación basados en matrices usuario-ítem: completa entradas faltantes de una matriz de interacciones numéricas para alimentar modelos posteriores.
- Procesamiento de matrices grandes por ventanas: con ventanas solapadas de hasta 2.000x1.000, permite imputar datasets que exceden la memoria de una sola pasada.
- Ejecución offline en entornos sin red: mediante `--download-only` y `--local-dir`, se puede desplegar en máquinas aisladas con el runtime instalado, sin peticiones de red en inferencia.
- Entrenamiento de variantes propias: el trainer sintético incluido permite reproducir el flujo de entrenamiento con datos sintéticos y checkpoints reanudables para adaptar el modelo a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Checkpoint de aproximadamente 312 MB, además de PyTorch y sus dependencias.
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo cabe holgadamente en GPUs de consumo, pero la cuadrícula oculta ocupa memoria del dispositivo y contextos mayores pueden requerir VRAM sustancial.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16 para `device="cuda"`; GPUs CUDA más antiguas deben usar `precision="float32"`. No se soporta MPS.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint (unos 312 MB), aunque el consumo real depende del tamaño de la matriz y de la ventana de contexto configurada.
- Opciones de despliegue: runtime propio `matrixformer` (PyTorch 2.4+), línea de comandos `python -m matrixformer`, modo offline con `local_dir`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatrixFormer | 77.998.688 | 2.000 x 1.000 (ventana) | Compleción de matrices numéricas | Apache 2.0 | Hugging Face + GitHub |
| Métodos clásicos de imputación (MICE, KNN) | No aplica | No aplica | Imputación tabular | Variable | Bibliotecas estándar |
| Modelos tabulares de propósito general | No disponible | No disponible | Predicción tabular | Variable | No disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparación se limita a características estructurales.

## Limitaciones y advertencias

- Solo acepta matrices numéricas 2D no vacías con al menos un valor observado; no soporta cadenas, infinitos ni matrices completamente ausentes.
- Los IDs y el texto libre deben eliminarse y las variables categóricas preprocesarse por separado.
- Los ceros y los números centinela cuentan como observaciones, lo que puede sesgar la imputación si se usan como marcadores de ausencia.
- Las ventanas más pequeñas que el contexto por defecto pueden cambiar las predicciones; el ajuste de `max_rows` y `max_cols` afecta a la memoria y al resultado.
- La cuadrícula oculta ocupa memoria del dispositivo; contextos grandes pueden requerir VRAM considerable.
- No soporta MPS (Apple Silicon).
- No es un modelo lingüístico: no tiene capacidades multilingües, de tool calling, agentes, visión ni audio.
- Riesgo de alucinación en el sentido de imputaciones plausibles pero incorrectas; no se han publicado métricas de error en la información disponible.
- La receta de entrenamiento por defecto no garantiza reproducir las puntuaciones de benchmark publicadas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del repositorio y del paper para condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Tabimpute/MatrixFormer
- Código y guía de instalación: https://github.com/jacobf18/MatrixFormer
- Página del proyecto: https://jacobf18.github.io/MatrixFormer/
- Paper: https://arxiv.org/abs/2610.06751
- Guía de entrenamiento sintético: https://github.com/jacobf18/MatrixFormer/blob/main/TRAINING.md
- Selector de instalación de PyTorch: https://pytorch.org/get-started/locally/
