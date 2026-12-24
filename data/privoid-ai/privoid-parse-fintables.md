# Privoid-ai/Privoid-Parse-FinTables

## Resumen

Privoid Parse FinTables es un adaptador LoRA desarrollado por Privoid sobre el modelo base de NVIDIA Nemotron 3.5 Parse, orientado a la extracción de tablas financieras a partir de imágenes, produciendo como salida LaTeX estructurado. El problema que aborda es el reconocimiento de estructura de tablas financieras (alineación de filas y columnas, celdas combinadas, encabezados), una tarea crítica en pipelines de document AI donde la exactitud de las celdas importa más que la generación de texto libre.

El adaptador mantiene el formato de salida nativo del modelo base (etiquetas de posición como `<x_0.0><y_0.0>`, bloques `tabular` de LaTeX y marcadores de clase `Text`), de modo que las herramientas existentes de Nemotron siguen funcionando sin cambios. Se entrenó sobre `docling-project/FinTabNet_OTSL`, un dataset financiero en formato OTSL, y está pensado para despliegue local y privado en entornos documentales.

Los resultados publicados reportan mejoras medibles frente al modelo sin adaptar: Cell F1 pasa de 0,701 a 0,762, Number F1 de 0,782 a 0,819 y la tasa de error de palabras de 0,363 a 0,205, con intervalos de confianza del 95 % calculados por remuestreo sobre empresas. La contrapartida es un coste de inferencia aproximadamente doble (6,1 s frente a 2,8 s por tabla) y un mayor porcentaje de tablas que agotan el límite de tokens (0,003 a 0,022). La ficha describe únicamente los datos disponibles en la información del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal image-text-to-text de tipo transformer (base: `nvidia/Nemotron-3.5-Parse`) con adaptador LoRA (PEFT) aplicado |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información del repositorio |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `openmdw-1.1` (tag `license: other`, con archivo LICENSE en el repositorio) |
| Formato de pesos | Safetensors (adaptador PEFT), con `custom_code` en el repositorio |
| Pipeline | `image-text-to-text` |
| Libreria | `peft` |
| Dataset de entrenamiento | `docling-project/FinTabNet_OTSL` |
| Tamano del repositorio | 0.0 GB (adaptador, no pesos completos) |
| Fecha de creacion / actualizacion | 2026-11-01 / 2026-12-23 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Privoid Parse FinTables es un adaptador LoRA sobre NVIDIA Nemotron 3.5 Parse, un modelo image-text-to-text con capacidad de reconocimiento de documentos y tablas. El adaptador no altera el formato de salida del modelo base: se conservan las etiquetas de coordenadas `<x_*><y_*>` y los bloques LaTeX `\begin{tabular}` con `\thead`, lo que permite reutilizar el postprocesado y el código de integración de Nemotron.

El entrenamiento se realizó sobre `docling-project/FinTabNet_OTSL`, un dataset de tablas financieras con anotaciones en formato OTSL (Optimized Table Structure Language). La evaluación se hizo sobre 1.600 imágenes de test correspondientes a 800 tablas de 45 empresas no utilizadas ni en entrenamiento ni en selección del modelo, con dos condiciones (clean y scan damaged) y categorías por tamano y presencia de celdas combinadas. Los intervalos de confianza del 95 % se obtuvieron por remuestreo de empresas completas, no de tablas individuales, dado que las tablas de una misma empresa están correlacionadas. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, esquema de pesos LoRA ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de tablas financieras en imágenes y conversión a LaTeX estructurado (`\begin{tabular}`, `\thead`).
- Reconocimiento de estructura de tabla: alineación de filas y columnas, celdas combinadas, filas de encabezado.
- OCR de texto y números dentro de la tabla, con salida de valores en celdas.
- Salida nativa del modelo base con etiquetas de posición y marcadores de clase (`<class_Text>`), compatible con herramientas Nemotron.
- Soporte de folios y tablas de contenido en documentos financieros (ejemplo: índice con referencias a páginas).
- Funcionamiento robusto en imágenes dañadas (scan damage simulado).
- Pipeline `image-text-to-text` con modo conversacional (tag `conversational`).
- No se documenta tool calling, function calling, agentes, modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Extracción de tablas de informes anuales en PDF escaneado: el modelo convierte las páginas financieras en bloques `tabular` de LaTeX reutilizables, manteniendo las etiquetas de posición del modelo base, lo que permite alimentar un pipeline de document understanding local y privado.
- Auditoría y análisis financiero: la conversión a celdas alineadas facilita la carga de balances, cuentas de resultados y notas en hojas de cálculo o bases de datos estructuradas para análisis contable.
- Indexación de carpetas de informes de empresas cotizadas: con la capacidad de manejar tablas de contenido y notas con referencias a páginas (como el ejemplo de la tabla de contenidos de TTWO), el modelo permite generar índices y mapas de documentos.
- Digitalización de documentos con baja calidad de escaneo: el modelo mejora la recuperación de texto en imágenes con scan damage (Cell F1 de 0,633 a 0,698 en la muestra), lo que lo hace adecuado para archivos históricos o escaneos degradados.
- Extracción de cifras en tablas con celdas combinadas: las tablas con merged cells muestran ganancia de +0,039 en Cell F1, lo que lo hace útil en estados financieros con encabezados agrupados.
- Despliegue en entorno privado on-premise: al ser un adaptador PEFT sobre un modelo base abierto, el flujo completo puede ejecutarse en servidor propio sin enviar documentos fuera de la organización, para documentos financieros confidenciales.
- Procesamiento por lotes en pipelines de document AI: el modelo mantiene el formato del modelo base y puede encadenarse con extractores de tablas existentes; conviene tener en cuenta la limitación de tablas grandes antes de usarlo en lotes con tablas extensas.

## Benchmarks y rendimiento

| Medida | Modelo sin adaptar | Privoid Parse | Cambio | Rango 95 % |
|---|---:|---:|---:|---:|
| Cell F1 | 0,701 | **0,762** | +0,061 | +0,053 a +0,070 |
| Number F1 | 0,782 | **0,819** | +0,037 | +0,026 a +0,050 |
| Exactitud en número de filas y columnas | 0,612 | **0,682** | +0,071 | +0,042 a +0,101 |
| Salida de tabla válida | 0,955 | **0,976** | +0,021 | +0,001 a +0,038 |
| Tasa de error de caracteres (menor es mejor) | 0,147 | **0,108** | -0,040 | -0,054 a -0,026 |
| Tasa de error de palabras (menor es mejor) | 0,363 | **0,205** | -0,157 | -0,181 a -0,135 |
| Aciertos del límite de tokens (menor es mejor) | 0,003 | **0,022** | +0,019 | +0,007 a +0,031 |

| Grupo | Imágenes | Modelo base | Privoid Parse | Cambio | Rango 95 % |
|---|---:|---:|---:|---:|---:|
| Todas las imágenes de test | 1.600 | 0,701 | 0,762 | +0,061 | +0,053 a +0,070 |
| Imágenes limpias | 800 | 0,770 | 0,827 | +0,057 | +0,047 a +0,068 |
| Scan damage simulado | 800 | 0,633 | 0,698 | +0,066 | +0,055 a +0,076 |
| Tablas pequenas | 1.036 | 0,682 | 0,756 | +0,073 | +0,063 a +0,084 |
| Tablas medianas | 518 | 0,736 | 0,781 | +0,046 | +0,033 a +0,060 |
| Tablas grandes | 46 | 0,738 | 0,703 | -0,035 | -0,133 a +0,022 |
| Tablas con celdas combinadas | 758 | 0,736 | 0,775 | +0,039 | +0,024 a +0,053 |

Advertencia del autor: Cell F1 es una medida propia del proyecto (alineación de filas y columnas y coincidencia exacta de texto de celda), no TEDS ni GriTS, por lo que no es comparable directamente con puntuaciones publicadas de otros trabajos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Rendimiento de inferencia:

| Metrica | Modelo sin adaptar | Privoid Parse |
|---|---:|---:|
| Tiempo mediano por tabla (una a una) | 2,8 s | 6,1 s |

Medido sobre una muestra de 20 tablas con una NVIDIA L4 vía Transformers con el adaptador aplicado. El pico de memoria GPU asignada fue de unos 2 GB en ambas evaluaciones, pero el monitor de Colab mostró hasta 18,7 GB durante la evaluación por lotes, por lo que el autor recomienda planificar más de 2 GB.

## Requisitos de hardware

- VRAM estimada: el autor reporta un pico de unos 2 GB de memoria asignada por inferencia individual, pero hasta 18,7 GB en evaluación por lotes; se recomienda planificar al menos 18-20 GB para lotes.
- GPU recomendadas: NVIDIA L4 es la GPU documentada en las mediciones; el modelo base y el adaptador no publican requisitos adicionales.
- Compatible con GPU de consumo: no hay confirmación explícita, pero los ~2 GB por inferencia individual sugieren que podría caber en GPU consumer con arquitectura equivalente a L4, siempre que se use el modelo base completo y el adaptador LoRA en precisión nativa.
- Opciones de despliegue: Transformers con PEFT (documentado); el repositorio incluye `custom_code`, por lo que las herramientas estándar (vLLM, llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: mediana de 6,1 s por tabla en L4, una tabla a la vez; no se documenta throughput batch.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid Parse FinTables | Adaptador LoRA sobre Nemotron 3.5 Parse | No disponible | No disponible | openmdw-1.1 | Hugging Face, 0 descargas en la fecha del dato |
| NVIDIA Nemotron 3.5 Parse | Modelo base image-text-to-text | No disponible en la información | No disponible | No disponible en la información | Hugging Face (`nvidia/Nemotron-3.5-Parse`) |
| Otros modelos de table recognition (TEDS/GriTS) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables con especificaciones suficientes en la información proporcionada. Como referencia directa, el modelo base sin adaptar tiene Cell F1 de 0,701 y 2,8 s por tabla, mientras que el adaptador sube a 0,762 y 6,1 s por tabla en la misma prueba, pero penaliza en tablas grandes (-0,035 en 46 imágenes, no concluyente).

## Limitaciones y advertencias

- Liberación experimental: el autor advierte que el adaptador falla de una forma nueva concreta (no descrita en el texto disponible) y pide revisar la sección "Known problems" antes de usarlo. Este documento no incluye esa sección.
- Regresión en tablas grandes: en 46 imágenes grandes el cambio fue -0,035 (rango -0,133 a +0,022), lo que no permite concluir beneficio en ese subconjunto.
- Aumento del consumo de tokens: la proporción de tablas que agotan el límite de tokens sube de 0,003 a 0,022, un aumento de más de siete veces, con riesgo de truncamiento en tablas densas.
- Mayores costes de latencia: 6,1 s frente a 2,8 s por tabla en la muestra L4, aproximadamente 2,2 veces más lento.
- Riesgo de alucinación de cifras: aunque no se documenta explícitamente, la extracción de números en tablas financieras es propensa a errores; Number F1 de 0,819 indica que aún hay un 18 % de números faltantes o incorrectos.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Licencia `openmdw-1.1`: se debe revisar el archivo LICENSE del repositorio (y la licencia del modelo base NVIDIA) para confirmar condiciones de uso comercial y redistribución; el texto no detalla restricciones.
- Necesita el modelo base completo: es un adaptador PEFT, no un modelo autocontenido; el repositorio pesa 0,0 GB.
- Sin métricas estándar: los resultados no son comparables con TEDS/GriTS ni con benchmarks generales, y no se han publicado.
- Reputación y adopción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Privoid-ai/Privoid-Parse-FinTables
- Modelo base NVIDIA Nemotron 3.5 Parse: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Dataset de entrenamiento: https://huggingface.co/datasets/docling-project/FinTabNet_OTSL
- Repositorio de referencia para formato OTSL: https://github.com/docling-project (inferido de la ruta del dataset; no enlazado directamente en la información)
- Artículo del autor: no disponible
- Demo: no disponible
- Paper: no disponible
- Otros enlaces relevantes: no disponible
