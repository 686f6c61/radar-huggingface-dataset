# turkishai/bert-offensive-lang-detection-tr

## Resumen
`turkishai/bert-offensive-lang-detection-tr` es una réplica (copia de pesos) del modelo `TURKCELL/bert-offensive-lang-detection-tr`, un clasificador binario de lenguaje ofensivo en turco. Se obtiene mediante fine-tuning de `dbmdz/bert-base-turkish-128k-uncased` sobre el corpus `offenseval2020_tr`, compuesto por 31.756 tuits anotados (25.625 no ofensivos y 6.131 ofensivos en train; 2.812 y 716 en test).

El modelo resuelve un problema concreto de moderación de contenido: distinguir entre críticas duras legítimas y ataques dirigidos a personas en texto corto de redes sociales. Tiene 184.346.882 parámetros y un tamaño de repositorio de 0,7 GB en formato safetensors, lo que permite ejecutarlo en GPU de consumo o incluso en CPU con cuantización.

Es relevante porque los clasificadores de toxicidad en turco son escasos en comparación con los disponibles en inglés, y porque el modelo se distribuye bajo licencia MIT, lo que facilita su integración en pipelines de moderación comerciales sin restricciones de atribución obligatoria más allá del aviso de licencia correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base turco sin distinguir mayúsculas, `dbmdz/bert-base-turkish-128k-uncased`) |
| Parametros totales | 184.346.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la documentación; el backbone BERT base admite hasta 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | text-classification (clasificación binaria: 0 = no ofensivo, 1 = ofensivo) |
| Dataset de entrenamiento | `offenseval2020_tr` (31.756 tuits) |
| Métricas declaradas | accuracy, f1, precision, recall |
| Descargas / likes | 35 descargas, 0 likes |

## Arquitectura y entrenamiento
El modelo parte de `dbmdz/bert-base-turkish-128k-uncased`, un BERT base entrenado con un vocabulario de 128.000 tokens y sin distinguir mayúsculas. Sobre esa base se ha realizado un fine-tuning de clasificación binaria con la cabeza [CLS] típica de BERT, usando el dataset OffensEval 2020 en turco con 31.756 tuits etiquetados como ofensivos o no ofensivos.

El preprocesado documentado incluye transformación de caracteres acentuados, conversión a minúsculas con reglas turcas (`I` → `ı`, `İ` → `i`), eliminación de menciones (`@usuario`), hashtags, URLs, puntuación, emojis punteados y emojis, y desasciificación para restaurar caracteres turcos. El autor indica que la eliminación de dígitos y la conservación de hashtags no tuvieron efecto medible en el rendimiento.

## Capacidades
- Clasificación binaria de texto en turco: distingue entre contenido ofensivo (1) y no ofensivo (0).
- Análisis de textos cortos típicos de redes sociales (tuits de menos de 280 caracteres, aunque admite entradas más largas hasta el límite del backbone).
- Detección de insultos directos frente a críticas duras dirigidas a objetos o situaciones.
- No es un modelo generativo: no produce texto, solo una etiqueta de clase y su probabilidad asociada.
- No dispone de tool calling, capacidades agénticas, modo de razonamiento, visión ni audio.
- Capacidad multilingüe limitada: entrenado exclusivamente en turco; el rendimiento en otros idiomas no está documentado.

## Casos de uso
- Moderación de comentarios en redes sociales: el modelo clasifica cada tuits o comentario entrante en milisegundos, permitiendo filtrar o marcar automáticamente contenido ofensivo antes de su publicación.
- Sistemas de alerta para comunidades online: integrar el clasificador en un pipeline que marque mensajes con probabilidad alta de ofensividad para revisión humana posterior, reduciendo la carga de los moderadores.
- Análisis de sentimiento y toxicidad para investigación social: cuantificar el volumen de lenguaje ofensivo en corpus de tuits turcos recogidos en periodos electorales o eventos concretos.
- Filtrado previo de datasets de entrenamiento: eliminar elementos ofensivos de corpus en turco antes de emplearlos en el entrenamiento de otros modelos.
- Protección de menores en foros y chats: desde una API de moderación en tiempo real, bloquear mensajes con alta probabilidad de insulto en plataformas dirigidas a público infantil.
- Análisis de reputación de marca: monitorizar menciones de una marca en turco y separar quejas legítimas de ataques insultantes, usando además la distinción que sugiere el autor sobre críticas duras frente a insultos directos.
- Detección de acoso en herramientas de atención al cliente: revisar el tono de los mensajes dirigidos a agentes humanos y escalar los casos ofensivos.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks en la información disponible. La model card declara las métricas accuracy, f1, precision y recall, pero no proporciona sus valores concretos.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: entre 0,4 y 0,6 GB para los pesos de un BERT base con 184 millones de parámetros, más margen para activaciones y batch.
- VRAM estimada en CPU: inferencia viable en CPU para batches pequeños, con latencias del orden de decenas de milisegundos por texto corto; no se proporcionan cifras exactas.
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, T4, A10, A100 y H100. En consumer GPU cabe sin problemas.
- Opciones de despliegue: `transformers` con PyTorch o TensorFlow, `optimum` con ONNX Runtime, y servidores de inferencia como TorchServe o TGI. No hay variantes GGUF publicadas, aunque la arquitectura BERT permite la conversión a llama.cpp si se necesita.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/bert-offensive-lang-detection-tr` | 184.346.882 | no disponible (BERT base, hasta 512) | Clasificación binaria ofensivo/no ofensivo en turco | MIT | Hugging Face |
| `TURKCELL/bert-offensive-lang-detection-tr` | 184.346.882 (mismos pesos) | no disponible | Igual que el anterior | MIT según el repositorio original | Hugging Face; es la versión fuente |
| `dbmdz/bert-base-turkish-128k-uncased` | ~110 M (base BERT) | hasta 512 | Modelo base preentrenado, requiere fine-tuning | no disponible en la información proporcionada | Hugging Face |
| `offenseval2020_tr` (dataset) | no aplica | no aplica | Corpus anotado para evaluación de detección de ofensividad | no disponible | Hugging Face Datasets |

## Limitaciones y advertencias
- Sesgos derivados del corpus: los 31.756 tuits de `offenseval2020_tr` proceden de una recolección concreta de Twitter y pueden no representar el lenguaje ofensivo de otras plataformas o registros.
- Desequilibrio de clases: en train hay 25.625 ejemplos no ofensivos frente a 6.131 ofensivos; en test, 2.812 frente a 716. El modelo puede tender a predecir la clase mayoritaria.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero sí puede asignar etiquetas erróneas, especialmente en sarcasmo, ironía o insultos encubiertos.
- Limitaciones de idioma: solo turco. El rendimiento en textos mixtos o con jerga en otros idiomas no está documentado.
- Dependencia del preprocesado: el rendimiento depende de aplicar exactamente la cadena de limpieza documentada (desasciificación, minúsculas turcas, eliminación de menciones, URLs y emojis). Saltarse este paso puede degradar las predicciones.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright y la licencia. No obstante, el autor de la copia recomienda citar el trabajo original de Turkcell.
- Advertencia sobre la copia: la model card indica que los pesos se han conservado de la versión original de Turkcell; la copia solo cambia la presentación. Para producción se recomienda verificar contra la versión fuente.
- Uso responsable: no debe emplearse como único mecanismo de moderación sin revisión humana, dado el riesgo de falsos positivos en crítica legítima.

## Enlaces
- Hugging Face: https://huggingface.co/turkishai/bert-offensive-lang-detection-tr
- Versión original de Turkcell: https://huggingface.co/TURKCELL/bert-offensive-lang-detection-tr
- Repositorio original (commit citado): https://huggingface.co/TURKCELL/bert-offensive-lang-detection-tr/tree/9bf45aca47edac81a9f2c073bc4c13aac874fc72
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-128k-uncased
- Dataset Oficial OffensEval 2020 TR: https://huggingface.co/datasets/offenseval2020_tr
- Dataset complementario del autor: https://huggingface.co/datasets/Toygar/turkish-offensive-language-detection
- Tarjeta de demostración: https://turkishai-blog.static.hf.space/kartlar/bert-offensive-lang-detection-tr.html
- Blog relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Listado de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia MIT: https://opensource.org/license/mit
- Repositorio de desasciificador turco: https://github.com/emres/turkish-deasciifier
