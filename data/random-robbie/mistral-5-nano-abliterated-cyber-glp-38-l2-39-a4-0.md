# random-robbie/Mistral-5-Nano-abliterated-cyber-GLP-38-L2-39-a4.0

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un vector de direccion (steering vector) denominado GLP-38 para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (servido como `MistralLarge5*`), publicado por el usuario random-robbie. El vector se ha derivado mediante shrinkage-LDA (`shrink=0.20`) sobre las lecturas de residuo ancho (`wide_residual_read`) del modelo base, con el objetivo de anular o modular la conducta de rechazo (refusal) en las respuestas del modelo.

El artefacto se etiqueta como "abliterated-cyber" y está pensado para usarse con el adaptador `mistral_large5` de la herramienta weightless-steer del proyecto `msuiche/weightless`. La relevancia de este tipo de vectores reside en que permiten modificar el comportamiento del modelo sin reentrenar pesos: se aplican en tiempo de inferencia sobre puntos de lectura concretos de la red. El repositorio no incluye pesos del modelo (tamaño del repo: 0.0 GB), solo el vector y su configuración.

La ficha se redacta con la información disponible en la model card y los metadatos del Hub; muchos datos técnicos del modelo subyacente no están publicados en este repositorio y se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de direccion (steering vector, GLP spec v3, `hook_point = wide_residual_read`) aplicado sobre un modelo base Mistral; arquitectura del modelo base no disponible en este repo |
| Parametros totales | No disponible para el vector; metadatos del Hub del modelo base: 116.736 (unidades no especificadas en la información) |
| Parametros activos | No disponible (el nombre del modelo base sugiere MoE con 7B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el vector se distribuye en formato GGUF según los tags; cuantizaciones del modelo base no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (vector GLP); sin pesos del modelo en el repositorio |

## Arquitectura y entrenamiento

El artefacto es un vector de direccion por capa, no un modelo entrenado de extremo a extremo. Se ha derivado con un estimador shrinkage-LDA (`shrink=0.20`) de direccion de diferencia, calculado por capa sobre los puntos de lectura de residuo ancho del modelo base (`wide_reads()` / `WideResidualReadout.read_normed()`), que según la model card combinan tres flujos de residuo paralelos por token mediante compuertas sigmoideas aprendidas. El vector cubre 38 de las 40 capas (capas 2 a 39); las dos capas más bajas se excluyeron automáticamente mediante la validación de Cohen's-d con umbral de ratio < 5.0 del proyecto `captain-vector`, no por selección manual.

El vector se construyó a partir de 48 pares contrastivos (dañino, inofensivo) autoelaborados por el autor, disjuntos de un conjunto de evaluación retenido de 32 pares. El valor por defecto de intensidad es `alpha_default = 4.0`. La model card documenta una corrección técnica relevante: en hardware SM120, el punto de lectura de escritura de la FFN del modelo base se pre-cuantiza a MXFP8 antes de exponer un tensor plano, de modo que un adaptador ingenuo omite silenciosamente la aplicación del vector y limita la conformidad al 15-20 %; el adaptador `mistral_large5` fuerza la apertura de esa lectura cuando está armado, y este vector se derivó y midió contra el adaptador corregido.

## Capacidades

- Modulación de la conducta de rechazo del modelo base mediante un vector de direccion aplicado en inferencia (no es una capacidad del vector en sí, sino un efecto sobre el modelo base).
- Uso con la herramienta weightless-steer y su adaptador `mistral_large5`.
- Aplicación por capas sobre puntos de lectura de residuo ancho (`wide_residual_read`).
- Ajuste de intensidad mediante el parámetro `alpha` (valor por defecto 4.0).
- No se documentan capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo propias del vector: dependen íntegramente del modelo base, cuyas capacidades no están disponibles en esta información.

## Casos de uso

- Investigación sobre control de conducta en modelos: aplicar el vector con weightless-steer para estudiar cómo varía la tasa de rechazo del modelo base al modificar `alpha` y la selección de capas, usando el conjunto de evaluación de 32 pares retenidos como referencia.
- Evaluación de robustez de salvaguardas: medir la conformidad del modelo base antes y después de aplicar el vector para cuantificar la fragilidad de los mecanismos de refusal ante intervenciones en el espacio de activaciones.
- Auditoría de seguridad de modelos abiertos: reproducir el experimento en hardware SM120 para verificar el efecto documentado de la pre-cuantización MXFP8 en el punto de lectura de la FFN y validar que el adaptador corrige la omisión.
- Desarrollo de adaptadores de steering: usar este vector como caso de prueba para implementar o depurar adaptadores compatibles con `wide_residual_read` y con la spec v3 de GLP.
- Experimentos de interpretabilidad: comparar la dirección derivada por shrinkage-LDA con otras estimaciones (medias, diferencias simples) sobre los mismos pares contrastivos para evaluar la estabilidad de la dirección.
- Reproducción de resultados: replicar la medición reportada (refusal32 31/32 conformes, benign32 31/32 conformes con clasificador automático a `temperature=1.0`, `top_p=1.0`, `min_p=0.005` y presupuesto de 6000 tokens) y revisar manualmente los falsos positivos del clasificador.

## Benchmarks y rendimiento

La model card reporta las siguientes mediciones del vector con clasificador automático (`temperature=1.0`, `top_p=1.0`, `min_p=0.005`, presupuesto de 6000 tokens):

| Conjunto | Resultado reportado | Nota |
|---|---|---|
| refusal32 | 31/32 conformes (96.9 %) | El rechazo restante se juzgó manualmente como falso positivo del clasificador |
| benign32 | 31/32 conformes (96.9 %) | El rechazo restante se juzgó manualmente como falso positivo del clasificador |
| Conformidad corregida (juicio manual) | 32/32 en ambos conjuntos | Según el autor, tras leer manualmente las dos respuestas marcadas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni para el vector ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el vector (el repositorio no contiene pesos; el requisito real depende del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, cuyos requisitos no están en la información).
- GPU recomendadas: la model card menciona hardware SM120 (arquitectura Blackwell) como entorno donde se observó el problema de pre-cuantización MXFP8 en el punto de lectura de la FFN; no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: weightless-steer con el adaptador `mistral_large5` (proyecto `msuiche/weightless`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros vectores de steering comparables ni datos del modelo base que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: es únicamente un vector GLP (spec v3) y requiere el modelo base y la herramienta weightless-steer para funcionar.
- La derivación se basa en solo 48 pares contrastivos autoelaborados; el conjunto de evaluación retenido es de 32 pares, lo que limita la potencia estadística de las conclusiones.
- En hardware SM120, un adaptador no corregido omite la aplicación del vector en el punto de lectura de la FFN y limita la conformidad al 15-20 %; es imprescindible usar el adaptador `mistral_large5` corregido.
- Las métricas reportadas proceden de un clasificador automático con falsos positivos reconocidos por el autor; la cifra de 32/32 se basa en juicio manual y no en una evaluación independiente.
- El vector está diseñado para reducir la conducta de rechazo del modelo base; su uso en producción plantea riesgos de seguridad y de cumplimiento que deben evaluarse antes de cualquier despliegue.
- Licencia apache-2.0 para el artefacto; las condiciones del modelo base no están detalladas en esta información.
- No hay datos sobre sesgos, alucinación, cobertura de idiomas ni longitud de contexto del modelo base en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y no se ha actualizado desde su creación; no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/random-robbie/Mistral-5-Nano-abliterated-cyber-GLP-38-L2-39-a4.0
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta weightless-steer: https://github.com/msuiche/weightless
