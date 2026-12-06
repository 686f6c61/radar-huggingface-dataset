# quorumbio/esm2-650m-protein-subcellular-localization-signal-peptide

## Resumen

El modelo `quorumbio/esm2-650m-protein-subcellular-localization-signal-peptide` es un clasificador de proteinas derivado de ESM-2 (versión de 650 millones de parámetros, `biohub/esm2_t33_650M_UR50D`), afinado por quorumbio para dos tareas concretas: predicción multi-etiqueta de localización subcelular en 10 clases y detección de péptido señal en el extremo N-terminal. El modelo recibe una secuencia de aminoácidos y devuelve, por un lado, una probabilidad por cada una de las 10 localizaciones (núcleo, citoplasma, extracelular, mitocondria, membrana celular, retículo endoplasmático, plastidio, aparato de Golgi, lisosoma/vacuola y peroxisoma) y, por otro, la probabilidad de que la proteína tenga péptido señal. Es la variante "grande" de un modelo hermano de 150M con el mismo dataset y los mismos heads.

El interés práctico está en su utilidad como herramienta de anotación funcional en pipelines de bioinformática: sustituye a clasificadores específicos por compartimento y a predictores de péptido señal independientes con un único modelo transformer preentrenado en UniProt. La model card es inusualmente honesta: declara que la mejora frente a la variante de 150M es marginal en la mayoría de métricas (macro AUROC +0,010) y que en predicción de péptido señal el modelo grande no supera al pequeño. Se publica en formato safetensors y ONNX (fp32 e int8), con licencia Apache 2.0.

El checkpoint liberado corresponde a una única semilla (seed 13); la model card recomienda el modelo de 150M para la mayoría de usos por su menor tamaño, demo en navegador y validación sobre tres semillas. Este 650M tiene sentido cuando se prioriza la calidad de ranking de localización y se dispone de recursos para un modelo de ~651M parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder, 33 capas), con cabezas de clasificación multi-etiqueta (10 localizaciones) y binaria (péptido señal) |
| Parametros totales | 651.056.064 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; el pipeline trunca secuencias de más de 1000 residuos conservando los primeros 600 y los últimos 400 |
| Tipos de cuantizacion | fp32 (ONNX, 2598,7 MB) e int8 (ONNX cuantizado, 652,7 MB); pesos PyTorch en safetensors sin cuantizar |
| Idiomas soportados | No aplica (entrada de secuencias de proteínas, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (con pesos externos en `model.onnx_data` para fp32), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de ESM-2 de 650M parámetros (`esm2_t33_650M_UR50D`), un encoder transformer de 33 capas preentrenado de forma autosupervisada sobre secuencias de proteínas de UniProt. Sobre ese backbone se añaden dos cabezas: una de clasificación multi-etiqueta con 10 salidas (una por localización subcelular, con activación sigmoide independiente por clase) y otra binaria para la presencia de péptido señal N-terminal. El ajuste fino se realizó sobre el dataset `quorumbio/swissprot-subcellular-localization-signal-peptide`, con un split de test de 2336 proteínas de Swiss-Prot particionado por similitud de secuencia (clustering con MMseqs2), de modo que las proteínas de test no comparten homología con las de entrenamiento. Los umbrales por clase se seleccionaron exclusivamente sobre el conjunto de validación.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF/DPO (no aplica en un clasificador de este tipo). Sí documenta el proceso de evaluación: bootstrap por clústeres emparejado para comparar con la variante de 150M, y verificación del export ONNX contra PyTorch sobre 150 secuencias de test de hasta 500 residuos (diferencia máxima absoluta de probabilidad de 1,2e-06 en fp32 y 0,140 en int8; coincidencia de decisiones del 100,0% en fp32 y 99,8% en int8). El checkpoint publicado corresponde a una sola semilla (seed 13); se reporta una segunda ejecución (seed 1) en la sección de variación entre semillas de la model card.

## Capacidades

- Predicción multi-etiqueta de localización subcelular en 10 clases (núcleo, citoplasma, extracelular, mitocondria, membrana celular, retículo endoplasmático, plastidio, aparato de Golgi, lisosoma/vacuola, peroxisoma), con probabilidad y decisión sí/no por umbral ajustado en validación.
- Predicción binaria de presencia de péptido señal N-terminal, con probabilidad calibrada por umbral (0,75 en el test reportado).
- Procesamiento de secuencias largas: el pipeline trunca secuencias de más de 1000 residuos conservando los primeros 600 y los últimos 400.
- Export ONNX con dos salidas (`loc_logits` de 10 dimensiones y `sp_logit` escalar), listo para inferencia en producción sin dependencia de PyTorch.
- Inferencia por lotes mediante el script `quorum_loc` incluido en el repositorio (`load` y `predict`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de secuencias, no un modelo generativo.
- No dispone de capacidades multimodales (visión, audio) ni de modo "thinking".

## Casos de uso

- Anotación funcional a gran escala de proteomas: clasificar decenas de miles de secuencias de UniProt o de genomas recién ensamblados por compartimento subcelular, usando el export ONNX int8 (652,7 MB) para reducir coste de inferencia en CPU.
- Priorización de dianas en descubrimiento de fármacos: identificar rápidamente proteínas de membrana celular o extracelulares (clases con AP de 0,746 y 0,926 respectivamente) como candidatas a dianas accesibles o a proteínas secretadas.
- Detección de péptido señal en pipelines de secreción recombinante: filtrar constructos con alta probabilidad de péptido señal (AUROC 0,992, MCC 0,946) antes de diseñar experimentos de expresión y secreción.
- Triaje en anotación manual de bases de datos: usar las probabilidades del modelo como señal previa para que los curadores de Swiss-Prot revisen primero las entradas con mayor incertidumbre, especialmente en clases débiles como Golgi, lisosoma/vacuola y peroxisoma.
- Integración en pipelines de bioinformática basados en contenedores: el ONNX fp32 con pesos externos permite desplegar el modelo en servicios de inferencia sin GPU dedicada, manteniendo coherencia de decisiones del 100% con PyTorch.
- Análisis de proteínas de membrana y mitocondriales en estudios de localización: las clases con mayor volumen de test (núcleo, 716 positivos; citoplasma, 842; mitocondria, 221) tienen AP entre 0,750 y 0,887, suficiente para cribados exploratorios.
- Control de calidad en datasets de proteínas: detectar secuencias con localización inconsistente respecto a la anotación existente para revisión manual.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de Swiss-Prot particionado por homología (2336 proteínas; 450 positivos de péptido señal). El checkpoint y los umbrales se eligieron solo sobre validación. Los datos no están verificados de forma independiente (`verified: false` en el model-index).

| Tarea | Métrica | Valor |
|---|---|---|
| Localización subcelular (10 clases, multi-etiqueta) | Macro AUROC | 0,935 |
| Localización subcelular (10 clases, multi-etiqueta) | Macro F1 (umbrales elegidos en validación) | 0,655 |
| Péptido señal | AUROC | 0,992 |
| Péptido señal | MCC (umbral elegido en validación) | 0,946 |

Desglose por clase de localización (test):

| Clase | Positivos test | AUROC | AP | F1 | AP (150M) | F1 (150M) |
|---|---|---|---|---|---|---|
| Núcleo | 716 | 0,931 | 0,887 | 0,777 | 0,874 | 0,785 |
| Citoplasma | 842 | 0,904 | 0,818 | 0,798 | 0,820 | 0,779 |
| Extracelular | 351 | 0,984 | 0,926 | 0,871 | 0,892 | 0,861 |
| Mitocondria | 221 | 0,917 | 0,750 | 0,721 | 0,773 | 0,737 |
| Membrana celular | 295 | 0,930 | 0,746 | 0,684 | 0,728 | 0,693 |
| Retículo endoplasmático | 192 | 0,928 | 0,692 | 0,636 | 0,619 | 0,630 |
| Plastidio | 84 | 0,983 | 0,869 | 0,809 | 0,884 | 0,883 |
| Aparato de Golgi | 78 | 0,900 | 0,375 | 0,366 | 0,381 | 0,342 |
| Lisosoma/vacuola | 88 | 0,921 | 0,434 | 0,500 | 0,367 | 0,361 |
| Peroxisoma | 35 | 0,954 | 0,446 | 0,383 | 0,405 | 0,432 |

Comparación 650M frente a 150M sobre las mismas proteínas de test (bootstrap por clústeres emparejado): macro AUROC de localización +0,010 [+0,001, +0,019]; macro AP +0,020 [-0,008, +0,052]; AP de clases raras +0,033 [-0,048, +0,128]; macro F1 -0,001 [-0,043, +0,042]. Péptido señal: AUROC -0,002 [-0,008, +0,003]; MCC -0,007 [-0,019, +0,004]. Es decir, la mejora solo es clara en el ranking de localización; en el resto de métricas las diferencias no son concluyentes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,6 GB solo de pesos (2598,7 MB en ONNX fp32), más activaciones; con secuencias de hasta ~1000 residuos, el consumo total se mantiene holgadamente por debajo de 8 GB en GPU.
- VRAM estimada en int8: aproximadamente 0,65 GB de pesos (652,7 MB), más activaciones; cabe en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp32 (RTX 3060, RTX 4060, RTX 4090, A100, H100); para int8 basta con GPUs de gama baja o inferencia en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales; el modelo de 650M es manejable incluso en portátiles con GPU integrada para el export int8.
- Opciones de despliegue: transformers (PyTorch, safetensors), ONNX Runtime (fp32 o int8), y cualquier servidor compatible con ONNX. La model card no menciona soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles. La model card indica explícitamente que no se ha medido la velocidad y que se espera que sea más lenta que la variante de 150M, sin dar cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quorumbio/esm2-650m-protein-subcellular-localization-signal-peptide | 651M | Secuencias truncadas a primeros 600 + últimos 400 residuos | Macro AUROC localización 0,935; AUROC péptido señal 0,992 | Apache 2.0 | Hugging Face, ONNX fp32/int8 |
| quorumbio/esm2-protein-subcellular-localization-signal-peptide (150M) | ~150M | Misma política de truncado | Macro AUROC localización 0,926; AUROC péptido señal 0,994; macro F1 0,650 | Apache 2.0 | Hugging Face, demo en navegador, validado sobre 3 semillas |
| ESM-2 650M base (`biohub/esm2_t33_650M_UR50D`) | 651M | Modelo de lenguaje de proteínas, sin cabezas de clasificación específicas | No comparable directamente (requiere ajuste fino para estas tareas) | No disponible en la información proporcionada | Hugging Face |

La comparación más relevante es interna: el 650M mejora el ranking de localización (macro AUROC +0,010) pero no supera al 150M en péptido señal ni en F1 macro, y consume aproximadamente 4 veces más parámetros. No se dispone de comparación con otros clasificadores especializados de localización subcelular (por ejemplo, DeepLoc) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento débil en clases minoritarias: Golgi (AP 0,375), lisosoma/vacuola (AP 0,434) y peroxisoma (AP 0,446) quedan por debajo de 0,5 de AP; las decisiones sobre estas clases deben tratarse con cautela.
- El AUROC sobreestima el rendimiento en clases raras; la propia model card recomienda usar AP y F1 como métricas de referencia.
- El checkpoint publicado corresponde a una única semilla (seed 13); no hay validación multi-semilla del 650M, a diferencia del 150M.
- La mejora frente al 150M es marginal y solo clara en macro AUROC de localización; en péptido señal el modelo grande no mejora al pequeño.
- Truncado de secuencias: las proteínas de más de 1000 residuos pierden la región central (se conservan solo los primeros 600 y los últimos 400 residuos), lo que puede afectar a la predicción de péptido señal en casos límite y a la localización de proteínas largas.
- El export int8 se validó solo sobre 150 secuencias de hasta 500 residuos, no sobre el test completo; la diferencia máxima de probabilidad frente a PyTorch fue de 0,140 y la coincidencia de decisiones del 99,8%.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación; no debe usarse como única fuente para anotación definitiva.
- Sesgos de datos: el entrenamiento se basa en Swiss-Prot, con posible sobrerrepresentación de organismos modelo y de proteínas bien caracterizadas; el rendimiento en proteomas poco representados (por ejemplo, eucariotas no modelo o procariotas) no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base ESM-2 y de los datos de Swiss-Prot (que tienen sus propias condiciones de uso).
- No es un modelo generativo ni conversacional: no admite instrucciones en lenguaje natural ni tool calling; la interfaz es exclusivamente secuencia de proteína como entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quorumbio/esm2-650m-protein-subcellular-localization-signal-peptide
- Modelo hermano de 150M: https://huggingface.co/quorumbio/esm2-protein-subcellular-localization-signal-peptide
- Modelo base ESM-2 650M: https://huggingface.co/biohub/esm2_t33_650M_UR50D
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/quorumbio/swissprot-subcellular-localization-signal-peptide
- Repositorio de ESM (Meta AI): https://github.com/facebookresearch/esm
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
