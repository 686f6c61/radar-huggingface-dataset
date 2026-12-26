# tysirai/FLAIR-IDRiD-DME

## Resumen

FLAIR-IDRiD-DME es un modelo de clasificacion multiclase de imagenes de fondo de ojo para estimar el riesgo de edema macular diabetico (DME) segun la escala de IDRiD (grados 0 a 2). Lo publica TysirAI como modelo de tipo "rebuild" sobre el encoder FLAIR (Foundation Language-Image Model of the Retina), desarrollado por Silva-Rodriguez et al. y presentado en Medical Image Analysis (2025). La version actual es v2, publicada el 23 de diciembre de 2026.

El modelo combina el encoder visual-textual FLAIR, congelado, con una cabeza lineal de regresion logistica ajustada sobre las 413 imagenes del split oficial de entrenamiento de IDRiD. Resuelve un problema concreto de cribado oftalmologico: asignar a cada retinografia un grado de riesgo de DME a partir de una unica imagen, con una interfaz muy sencilla (`images` como entrada y logits, probabilidades y etiqueta como salidas).

Es relevante porque demuestra como reutilizar un foundation model de retina con supervision en lenguaje natural para tareas clinicas acotadas sin reentrenar el encoder, y porque publica metricas de validacion explicitas (kappa cuadratico de 0,753 en el split de test de IDRiD). El tamano del repositorio es de 0,1 GB; el numero de parametros no esta verificado y no se debe inferir de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR (vision-lenguaje para retina) congelado mas cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: varios datasets publicos de FLAIR y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (`model.safetensors` del encoder original y `head.safetensors` con los tensores de la cabeza) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de FLAIR, un foundation model de retina que codifica conocimiento experto mediante supervision en texto (paper: Silva-Rodriguez et al., Medical Image Analysis 99, 103357, 2025). Sobre ese encoder congelado se monta una cabeza de clasificacion: una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza y C = 0,1. La cabeza se ajusto sobre las 413 imagenes del split oficial de entrenamiento de IDRiD; el valor de C se selecciono mediante kappa cuadratico sobre 41 de esas imagenes, ya que el split oficial no incluye particion de validacion.

Los datos de preentrenamiento citados son los datasets publicos de fondo de ojo del paper FLAIR, mas `tysirai/RFMiD-Cls@v1` e `tysirai/IDRiD-Cls@v1` para el preentrenamiento, y `tysirai/IDRiD-Cls@v1` para el ajuste de la cabeza. La version v2 elimina la copia de los pesos del encoder: en la primera carga se descarga el fichero original desde Hugging Face y se genera el mismo `model.safetensors` (mismo SHA-256). Requiere una release de TysirAI posterior a v0.1.6; las anteriores cargan v1.

## Capacidades

- Clasificacion multiclase de retinografias en tres grados de riesgo de edema macular diabetico (0 a 2) segun IDRiD.
- Salida de logits por clase (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional) en formato tensor.
- Procesamiento por lotes: las salidas tienen dimension de batch B.
- Interfaz de carga y ejecucion mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/FLAIR-IDRiD-DME@v2")`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad de entrada adicional.

## Casos de uso

- Cribado de retinopatia diabetica en entornos de investigacion: el modelo asigna un grado de riesgo de DME a cada retinografia, lo que permite priorizar revisiones en cohortes grandes antes de la lectura por un oftalmologo.
- Analisis retrospectivo de cohortes: procesar lotes de imagenes de estudios ya archivados para estratificar pacientes por riesgo de DME y correlacionar con variables clinicas.
- Validacion de pipelines de imagen medica: servir como referencia reproducible (con metricas publicadas y prueba de fidelidad) para comparar preprocesados de fondo de ojo o variantes de extraccion de caracteristicas.
- Educacion y prototipado clinico: integrar el modelo en cuadernos o demos que muestren a estudiantes como un foundation model con supervision textual se adapta a una tarea de clasificacion concreta con una cabeza lineal.
- Investigacion en adaptacion congelada: usar el encoder FLAIR fijo y sustituir la cabeza logistica por otras tareas oftalmologicas, reutilizando el mismo patron de interfaz.
- Benchmarking de modelos de retina: comparar los resultados de FLAIR-IDRiD-DME (kappa cuadratico 0,753 en test de IDRiD) frente a otros modelos en la misma particion y protocolo.

## Benchmarks y rendimiento

Resultados publicados en la model card para el split de test de IDRiD (protocolo `retina/idrid-dme@v1`):

| Metrica | Valor |
|---|---|
| Kappa cuadratico | 0,753 (intervalo del 95 %: 0,614 a 0,864) |
| Accuracy | 0,825 |
| Balanced accuracy | 0,662 |
| Macro F1 | 0,682 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El numero de parametros del encoder no esta verificado y el repositorio ocupa 0,1 GB, pero no se debe inferir el tamano de pesos ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `tysirai` (version posterior a v0.1.6 para v2); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: la primera carga descarga el fichero `model.safetensors` original desde Hugging Face, por lo que requiere conectividad en el primer arranque.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/FLAIR-IDRiD-DME v2 | Encoder FLAIR congelado + cabeza logistica | Clasificacion multiclase de riesgo de DME (IDRiD, 3 clases) | Imagen de fondo de ojo | Apache-2.0 | Hugging Face (tysirai) |
| jusiro2/FLAIR (encoder original) | Foundation model vision-lenguaje de retina | Representacion general de retina, multiples tareas | Imagen de fondo de ojo | Apache-2.0 | Hugging Face (jusiro2) |
| tysirai/IDRiD-Cls@v1 | Dataset de clasificacion | Clasificacion IDRiD (datos) | Imagen de fondo de ojo | no disponible | Hugging Face (tysirai) |
| tysirai/RFMiD-Cls@v1 | Dataset de clasificacion | Clasificacion RFMiD (datos) | Imagen de fondo de ojo | no disponible | Hugging Face (tysirai) |

No se dispone de datos comparativos de rendimiento frente a otros modelos de clasificacion de DME en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse para decision clinica.
- Sesgos conocidos: no disponibles. El ajuste se realizo sobre 413 imagenes de IDRiD y la seleccion de C sobre 41 imagenes, lo que limita la representatividad poblacional.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea; la balanced accuracy de 0,662 y el macro F1 de 0,682 indican un rendimiento desigual entre clases.
- Incertidumbre de las metricas: el intervalo del 95 % del kappa cuadratico (0,614 a 0,864) es amplio, coherente con un conjunto de test pequeno.
- Limitaciones de idioma y contexto: no se documentan idiomas soportados; la tarea es puramente visual.
- Restricciones de licencia: pesos y codigo Apache-2.0, pero los datos de entrenamiento incluyen IDRiD bajo CC-BY-4.0 y otros datasets publicos con condiciones propias; conviene revisar las obligaciones de atribucion si se redistribuye el modelo.
- Dependencia de version: v2 requiere una release de TysirAI posterior a v0.1.6; versiones anteriores cargan v1. La primera carga descarga los pesos originales desde Hugging Face.
- Fidelidad numerica: la model card fija tolerancias de fidelidad (atol 0,01 en logits y 0,001 en probabilidades) que deben tenerse en cuenta al comparar ejecuciones entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/FLAIR-IDRiD-DME
- Paper FLAIR (Silva-Rodriguez et al., Medical Image Analysis 99, 103357, 2025): no disponible como URL en la informacion proporcionada
- Codigo original FLAIR: https://github.com/jusiro/FLAIR
- Pesos originales FLAIR: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
- Dataset tysirai/IDRiD-Cls@v1: no disponible como URL en la informacion proporcionada
- Dataset tysirai/RFMiD-Cls@v1: no disponible como URL en la informacion proporcionada
