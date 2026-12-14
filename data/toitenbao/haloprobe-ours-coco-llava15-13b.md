# ToiTenBao/haloprobe-ours-coco-llava15-13b

## Resumen

HaLoProbe (variante COCO sobre LLaVA-1.5-13B) es una sonda de deteccion de alucinaciones de objeto, no un modelo generativo. Desarrollada por el usuario ToiTenBao, se entrena sobre las representaciones internas del modelo base `llava-hf/llava-1.5-13b-hf` para predecir si una mencion de objeto en la respuesta del modelo corresponde realmente a un objeto presente en la imagen. El repositorio publica tres checkpoints independientes (semillas 0, 42 y 1337), junto con las caracteristicas cacheadas del corpus y los umbrales de decision seleccionados en validacion.

El problema que aborda es la alucinacion de objetos en modelos vision-lenguaje: el modelo base puede mencionar objetos que no estan en la imagen, y esta sonda actua como clasificador auxiliar sobre estados ocultos de capas concretas (10, 15, 20, 25 y 30 de las 40 del decoder) para detectar esas menciones espurias. La relevancia practica esta en que permite filtrar o marcar salidas del VLM sin reentrenar el modelo generativo, con un coste de inferencia bajo.

La sonda es especifica de la variante de 13B: el autor advierte explicitamente que no es intercambiable con la version de 7B, ya que las caracteristicas, la geometria y los umbrales dependen del modelo base. El repositorio ocupa 7,3 GB e incluye features precalculadas sobre COCO, AMBER y POPE-Adversarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal/clasificador sobre estados ocultos de LLaVA-1.5-13B (decoder de 40 capas, hidden 5120, 40 cabezas) |
| Parametros totales | No disponible (sonda auxiliar; el modelo base tiene 13B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints por semilla y caches de features (formato concreto no especificado); metadatos en JSON |

Datos adicionales de la model card: grid de parches de vision 24 x 24; capas de sonda 10, 15, 20, 25 y 30; capa TruthPrInt: 20; semillas 0, 42 y 1337 (independientes, no deben combinarse en ensemble).

## Arquitectura y entrenamiento

La sonda se construye sobre un corpus generado por el propio LLaVA-1.5-13B: 10.000 imagenes de COCO train2014 divididas 80/20 por imagen, con 8.000 imagenes de entrenamiento y 54.253 spans de objeto, y 2.000 imagenes de holdout con 13.789 spans. Las captiones del corpus las genera el modelo de 13B, por lo que el corpus no coincide con el de la version de 7B. Se entrenan tres semillas independientes y se selecciona el umbral por mejor F1 en el split de validacion de COCO, que despues se congela; no se ajusta nada sobre el holdout de test, AMBER ni POPE. Cada checkpoint lleva incorporado su umbral seleccionado en su propio split de entrenamiento-validacion.

El repositorio incluye, ademas de los checkpoints, caches de features sobre el corpus de 13B (`cache/coco/{train,holdout}/`), features zero-shot de AMBER por semilla (`cache/amber/seed*/`) y de POPE-Adversarial (`cache/pope_adversarial/`), junto con `metadata/model_profile.json` (id de modelo, capas, anchura, cabezas, grid de vision), `metadata/thresholds.json` y `metadata/manifest.json` (procedencia del corpus y origen de la cache). El autor indica que antes de usar los artefactos hay que comparar `metadata/model_profile.json` con la salida de `model_workflow.sh show-profile`; si no coinciden, la cache debe reconstruirse.

## Capacidades

- Deteccion de alucinaciones de objeto: clasifica menciones de objeto como verdaderas o alucinadas a partir de estados ocultos del VLM.
- Evaluacion zero-shot sobre AMBER y POPE-Adversarial usando umbrales congelados de COCO.
- Reproducibilidad mediante tres semillas independientes con intervalos de media y desviacion tipica.
- Reutilizacion de features cacheadas para evitar recalcular representaciones del modelo base.
- Verificacion de compatibilidad de perfil de modelo mediante metadatos y script de workflow.
- No incluye generacion de texto, vision, tool calling, agentes ni capacidades multilingues propias: depende completamente del modelo base LLaVA-1.5-13B.

## Casos de uso

- Filtrado de salidas de un VLM en produccion: ejecutar LLaVA-1.5-13B, extraer estados de las capas 10-30 y aplicar la sonda para marcar menciones de objeto sospechosas antes de mostrar la respuesta al usuario.
- Auditoria de sistemas de captioning: procesar un lote de imagenes con el VLM y usar la sonda para cuantificar la tasa de objetos alucinados por categoria o por tipo de escena.
- Investigacion en interpretabilidad: analizar que capas (10, 15, 20, 25, 30) contienen mas senal predictiva sobre la veracidad de una mencion, usando la capa TruthPrInt 20 como referencia.
- Benchmarking de modelos vision-lenguaje: emplear la sonda como metrica auxiliar de fidelidad de objetos en evaluaciones internas, complementando POPE o AMBER.
- Construccion de datasets de preferencia: etiquetar pares (imagen, mencion) como correctos o alucinados para entrenar tecnicas de mitigacion o DPO sobre el VLM.
- Guardrail en pipelines de anotacion automatica: descartar o enviar a revision humana aquellas descripciones con alta probabilidad de objeto alucinado, reduciendo coste de revision.
- Reproduccion de experimentos: reutilizar las caches de features publicadas para comparar variantes de sonda sin reejecutar el modelo de 13B.

## Benchmarks y rendimiento

Resultados publicados en la model card (media +/- desviacion tipica sobre las tres semillas):

| Benchmark | n | Positivos | AUROC | AUPRC | ACC | F1 |
|---|---|---|---|---|---|---|
| COCO test holdout (vista de menciones) | 13.787 | 16,19% | 0,9315 +/- 0,0019 | 0,7381 +/- 0,0076 | 0,8935 +/- 0,0017 | 0,6929 +/- 0,0092 |
| AMBER (zero-shot estricto, umbrales COCO congelados) | 2.367 filas / 977 imagenes | 5,37% | 0,8526 +/- 0,0126 | 0,2829 +/- 0,0121 | 0,8527 +/- 0,0277 | 0,3290 +/- 0,0357 |
| POPE-Adversarial (zero-shot) | 3.000 | 18,9% | 0,6012 +/- 0,0434 | 0,2389 +/- 0,0313 | No disponible | No disponible |

Nota del autor: en AMBER el universo de objetos es el conjunto etiquetado por humanos `(imagen, sustantivo)`; los sustantivos que menciona el 13B y que no tienen etiqueta AMBER no se puntuan (se emparejaron 2.367 de 3.350 pares candidatos).

## Requisitos de hardware

- La sonda en si es ligera; el coste dominante es ejecutar el modelo base LLaVA-1.5-13B para extraer estados ocultos.
- VRAM estimada para el modelo base: aproximadamente 26-28 GB en FP16; en cuantizacion de 8 bits, en torno a 14-16 GB; en 4 bits, alrededor de 8-10 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para el modelo base en precision completa: A100 40/80 GB, H100, L40S. En consumer, RTX 4090 (24 GB) puede alojar el modelo en 8 bits o 4 bits.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el flujo descrito es extraccion de features y aplicacion de la sonda con los metadatos y el script `model_workflow.sh`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 7,3 GB, incluyendo checkpoints y caches de features.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otras sondas de alucinacion ni con variantes de HaLoProbe sobre otros modelos base. Como referencia interna, el propio autor senala que la version de 7B no es intercambiable con esta de 13B.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para responder preguntas ni generar texto; requiere el modelo base LLaVA-1.5-13B y sus estados ocultos.
- Especificidad de modelo: features, geometria y umbrales dependen del 13B; mezclar artefactos con el 7B u otra variante invalida los resultados.
- Las tres semillas son independientes y no deben combinarse en ensemble segun el autor.
- Los umbrales se seleccionan en validacion de COCO y se congelan; en dominios distintos (AMBER, POPE) el F1 cae de forma notable (0,33 en AMBER, AUROC 0,60 en POPE-Adversarial), lo que limita el uso directo en produccion sin recalibracion.
- El corpus se genera con captions del propio modelo, lo que puede introducir sesgos del modelo base en la distribucion de menciones.
- En AMBER solo se puntuan los pares con etiqueta humana, de modo que las metricas no cubren todos los objetos mencionados.
- Licencia no disponible: no puede confirmarse el uso comercial. Verificar antes de integrar en productos.
- Riesgo de alucinacion del propio clasificador: la sonda puede producir falsos positivos y negativos; los valores de AUPRC en AMBER y POPE sugieren precision limitada en escenarios con pocos positivos.
- Idiomas soportados no documentados; el corpus es COCO, predominantemente en ingles.
- No hay informacion sobre sesgos demograficos o geograficos de la sonda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ToiTenBao/haloprobe-ours-coco-llava15-13b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-13b-hf
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios o demos.
