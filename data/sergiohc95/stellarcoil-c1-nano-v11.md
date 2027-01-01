# SergioHC95/stellarcoil-c1-nano-v11

## Resumen

SergioHC95/stellarcoil-c1-nano-v11 es un modelo neuronal ligero de predicción presentado por el usuario SergioHC95 en Hugging Face, etiquetado con los términos `coilstellaration`, `stellarator` y `onnx`. Según la model card, se trata de un "predictor neuronal puro FP32 ultrarrápido de dos pistas" con 33.745 parámetros y sin cuantización INT8. El problema que aborda se enmarca en el diseño de bobinas de stellarators (dispositivos de confinamiento magnético para fusión), un dominio de optimización física donde los modelos muy pequeños y rápidos pueden integrarse en bucles de búsqueda o evaluación.

La relevancia del modelo radica en su tamaño extremadamente reducido (33.745 parámetros) y en su declaración de cumplimiento *clean-room* (`no_eval_training: true`), es decir, que no habría tenido exposición a los límites del split `eval` del dataset `proxima-fusion/coilstellaration` durante el entrenamiento, la generación del profesor, la calibración ni la selección. La model card reporta métricas "ver batim" de dos variantes: `DESC VAR 0.2343/0.4008` y `FIX 0.2663/0.4198`, aunque no se detalla qué magnitudes representan esos pares de números.

El repositorio aparece creado y actualizado el 1 de enero de 2027, con 0 descargas, 0 likes y un tamaño de repositorio de 0.0 GB, lo que sugiere un artefacto muy pequeño o un repositorio sin pesos publicados en el momento de la consulta. No hay pipeline, licencia ni idiomas declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (predictor neuronal de dos pistas, etiquetas `coilstellaration`, `stellarator`) |
| Parametros totales | 33.745 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en metadatos; la model card indica "pure FP32" y "0 INT8" |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (etiqueta `onnx`); no se detalla si hay safetensors u otros formatos |

## Arquitectura y entrenamiento

La model card describe un "predictor neuronal puro FP32 ultrarrápido de dos pistas" con 33.745 parámetros y sin cuantización INT8. Las dos pistas soportadas son `fixed_shape` y `variable_shape`, lo que sugiere que el modelo predice una variable objetivo bajo dos regímenes de diseño: geometría fija y geometría variable. No se especifica el tipo de red (MLP, transformer, u otra), el número de capas, las dimensiones ocultas ni las funciones de activación.

En cuanto al entrenamiento, la única información disponible es la declaración de cumplimiento *clean-room*: `no_eval_training: true`, con "cero exposición a los límites del split `eval` de `proxima-fusion/coilstellaration` durante el entrenamiento, la generación del profesor, la calibración o la selección". Esto indica que se empleó algún esquema de destilación o generación de un modelo profesor ("teacher generation"), pero no se detallan el número de tokens, la composición del dataset, la función de pérdida ni si hubo ajuste por refuerzo o preferencias. Tampoco se describe ninguna innovación técnica más allá del bajo coste computacional derivado del tamaño.

## Capacidades

- Predicción sobre dos pistas: `fixed_shape` y `variable_shape`, según la model card.
- Ejecución en FP32 puro, sin cuantización INT8, orientada a inferencia ultrarrápida.
- Despliegue mediante ONNX (etiqueta `onnx`), lo que permite ejecución portable en distintos runtimes.
- Métricas reportadas: `DESC VAR 0.2343/0.4008` y `FIX 0.2663/0.4198` (sin detalle de la magnitud ni del conjunto de evaluación).
- Generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponible; el modelo está orientado a un dominio físico específico (bobinas de stellarator), no a tareas de lenguaje.
- Modo de razonamiento extendido, audio u otras modalidades: no disponible.

## Casos de uso

- Búsqueda y optimización de bobinas de stellarator: el modelo puede actuar como evaluador rápido (surrogate) dentro de un bucle de optimización, sustituyendo evaluaciones físicas costosas por inferencias ONNX en FP32 con 33.745 parámetros, lo que reduce el coste por iteración.
- Filtrado previo de candidatos de diseño: en un pipeline que genere miles de geometrías de bobinas, el predictor de dos pistas (`fixed_shape` y `variable_shape`) puede ordenar candidatos antes de pasar los mejores a un simulador físico completo.
- Integración en herramientas de diseño asistido: al ser un ONNX pequeño, puede embeberse en aplicaciones de escritorio o notebooks de investigación para estimar la calidad de una configuración sin depender de GPU.
- Prototipado de algoritmos de optimización: sirve como banco de pruebas para comparar algoritmos (evolutivos, gradiente, búsqueda aleatoria) con un objetivo de evaluación barato y reproducible.
- Validación de metodologías *clean-room*: su declaración `no_eval_training: true` lo convierte en un caso de estudio para evaluar prácticas de separación estricta entre entrenamiento y evaluación en dominios científicos.
- Despliegue en entornos con recursos limitados: su tamaño (33.745 parámetros, FP32) permite ejecución en CPU y en dispositivos embebidos, útil para demostraciones o prototipos educativos sobre fusión y stellarators.
- Comparación de regímenes de diseño: las dos pistas permiten contrastar resultados entre geometría fija y variable en un mismo framework de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta las cifras `DESC VAR 0.2343/0.4008` y `FIX 0.2663/0.4198`, sin especificar la métrica, el conjunto de evaluación ni modelos de referencia, por lo que no es posible construir una comparativa fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 33.745 parámetros en FP32, el peso del modelo ocupa aproximadamente 135 KB (33.745 × 4 bytes), por lo que cabe en cualquier GPU, CPU o dispositivo embebido.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. Si se usa GPU, cualquier modelo consumer (por ejemplo, RTX 4090) resulta sobredimensionado.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU sin aceleración.
- Opciones de despliegue: ONNX Runtime (etiqueta `onnx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la model card lo describe como "ultra-fast" sin cifras concretas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (predictores neuronales para bobinas de stellarator con dos pistas y formato ONNX).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero al ser un predictor físico, sus salidas pueden ser inexactas fuera de la distribución de entrenamiento; no se documenta el dominio de validez.
- Limitaciones de contexto o idioma: no disponible; el modelo no es de lenguaje, por lo que no hay ventana de contexto ni cobertura idiomática declarada.
- Restricciones de licencia para uso comercial: la licencia no está declarada en los metadatos, por lo que no puede asumirse uso comercial sin consultar al autor.
- Metadatos incompletos: no hay pipeline, idiomas, licencia ni tamaño de pesos publicados (el repositorio figura con 0.0 GB), lo que dificulta verificar la disponibilidad real de los artefactos.
- Métricas sin contexto: las cifras `DESC VAR 0.2343/0.4008` y `FIX 0.2663/0.4198` no indican qué magnitud miden ni sobre qué conjunto, por lo que no deben interpretarse como rendimiento absoluto.
- Ausencia de validación externa: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso o revisión por terceros.
- Cumplimiento *clean-room*: la declaración `no_eval_training: true` es una afirmación del autor; no se aporta evidencia verificable en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c1-nano-v11
- Dataset referenciado en la model card: `proxima-fusion/coilstellaration` (no se proporciona URL directa en la información disponible)
