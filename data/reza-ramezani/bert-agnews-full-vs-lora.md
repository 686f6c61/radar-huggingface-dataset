# reza-ramezani/bert-agnews-full-vs-lora

## Resumen

`bert-agnews-full-vs-lora` es un repositorio de investigación publicado por reza-ramezani que reúne 43 modelos entrenados en un experimento controlado de ajuste fino completo frente a LoRA sobre BERT-base en la tarea de clasificación de temas de AG News (cuatro clases: World, Sports, Business y Sci/Tech). No es un modelo único, sino una colección de checkpoints organizados por método y semilla (por ejemplo `main/full_ft/seed_17`, `main/lora_r32/seed_15` y la rama `ablation/`), pensada para reproducir resultados, comparar calibración y medir costes de entrenamiento de forma trazable.

El modelo base es `bert-base-uncased` (encoder transformer de unos 110 millones de parámetros, contexto de 512 tokens). El interés actual del repositorio es metodológico: cuantifica con cinco semillas la brecha de precisión entre ambos métodos, el ahorro real de tiempo (un tercio, no el 99 % que suele citarse), el ahorro de almacenamiento (adaptadores de 0,6 a 4,5 MB frente a 418 MB del modelo completo) y el efecto de la calibración mediante temperature scaling.

El repositorio ocupa unos 4,9 GB porque almacena todos los pesos de todos los experimentos. La utilidad práctica se limita a la clasificación de titulares y textos breves de noticias en inglés del dominio AG News; está declarado como material de investigación y docencia, no como un clasificador listo para producción en dominios generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base uncased) con cabeza de clasificación de secuencias de 4 etiquetas |
| Parametros totales | 109,5 M en ajuste fino completo (100 % entrenables); en las variantes LoRA se conserva el mismo backbone de ~110 M y se congelan, añadiendo 0,15 M–1,18 M de parámetros entrenables |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el backbone `bert-base-uncased` admite 512 tokens (dato del modelo base, no declarado en la ficha) |
| Tipos de cuantizacion | No disponible; los entrenamientos y medidas se realizaron en fp16 (Tesla T4) |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, con adaptadores en formato PEFT; también GGUF solo si se convierte manualmente (no disponible en el repo) |

Subcarpetas y variantes presentes:

| Ruta | Contenido |
|---|---|
| `main/<experimento>/seed_<n>/` | Ajuste fino completo y LoRA r=4, 8, 16 y 32; semillas 13–17 |
| `ablation/<experimento>/seed_<n>/` | 18 ejecuciones de ablación (diseño de LoRA y learning rate del ajuste completo) |
| `results/` | Índice de ejecuciones, diagnósticos y tests de significación en CSV |
| `RESULTS.md`, `METHODOLOGY.md` | Tablas completas y definiciones de métricas |

## Arquitectura y entrenamiento

La arquitectura es la de BERT-base: 12 capas de encoder transformer bidireccional, tokenización WordPiece con vocabulario `uncased` y una cabeza lineal de clasificación sobre el token [CLS] con 4 salidas. Sobre esa base se comparan dos regímenes de entrenamiento: ajuste fino completo (actualización de los 109,5 M de parámetros) y adaptación de bajo rango con LoRA en rangos r=4, 8, 16 y 32, donde solo se entrenan entre 0,15 M y 1,18 M de parámetros (0,14 %–1,07 % del total). No se aplicaron técnicas de RLHF ni DPO: es un ajuste supervisado estándar de clasificación con etiquetas cruzadas propias del dataset.

El conjunto de datos es `fancyzhx/ag_news`, un corpus de noticias en inglés de 2004 repartido en cuatro temas, con un split de test de 7.600 documentos. Cada configuración principal se ejecutó con cinco semillas (13–17), lo que permite comparaciones emparejadas por semilla y tests de McNemar con corrección de Holm sobre 20 comparaciones. Los entrenamientos se midieron en Tesla T4 en fp16: el ajuste completo consumió 34,1 minutos y 3,01 GB de pico de memoria, frente a 22,7–23,1 minutos y ~1,84 GB para LoRA. Se añadió además una rama de ablación de 18 ejecuciones para estudiar elecciones de diseño de LoRA y el learning rate del ajuste completo.

Hallazgos técnicos destacados según el autor: los adaptadores LoRA se calibran mejor sin post-proceso (ECE de 1,38–1,61 % frente a 2,53 % del ajuste completo) y, tras ajustar una temperatura sobre validación, todos bajan del 1 % de ECE. El learning rate predefinido de LoRA (3e-4) parece demasiado bajo: subirlo a 1e-3 en r=8 mejoró +0,55 puntos en validación, aunque la ganancia en test (+0,32 puntos) tiene un intervalo que incluye cero. Por ultimo, el truncado de documentos a la mitad del texto perjudica mucho más que añadir ruido.

## Capacidades

- Clasificación de texto en 4 clases temáticas (World, Sports, Business, Sci/Tech) mediante `text-classification`.
- Generación de logits y probabilidades calibradas por clase; el repositorio incluye los logits de las 43 ejecuciones en `results/`.
- Ajuste fino completo y adaptación LoRA intercambiables: permite estudiar el rendimiento de ambos métodos bajo el mismo pipeline.
- Ejecución con `merge_and_unload()` de PEFT para servir el adaptador sin penalización de latencia.
- Evaluación reproducible con semillas fijas y tests de significación estadística incorporados.
- Soporte de `pipeline("text-classification")` con submisión de carpeta (`subfolder=`) mediante el parámetro `subfolder` de transformers.
- Capacidades de generación abierta, razonamiento, código, matemáticas, visión, audio, tool calling, agentes o modo de razonamiento: no disponibles; es un encoder de clasificación.

## Casos de uso

- Investigación sobre PEFT: punto de partida reproducible para comparar ajuste fino completo con diferentes rangos LoRA, usando las cinco semillas y los tests de McNemar ya calculados en `results/`.
- Docencia en fine-tuning: ejemplo completo y trazable de cómo estructurar un experimento comparativo (semillas múltiples, intervalos de confianza, pendientes de ajuste de hiperparámetros y ablaciones).
- Clasificación de titulares de noticias en inglés: el checkpoint de ajuste completo (`main/full_ft/seed_17`) obtiene 94,75 % de exactitud en AG News y sirve para enrutar noticias breves a cuatro secciones en pipelines internos de demostracion.
- Estudio de calibración y cuantificación de incertidumbre: el repositorio expone ECE antes y después de temperature scaling, útil para diseñar capas de confianza en clasificadores.
- Selección de infraestructura de entrenamiento: las métricas de tiempo y pico de GPU (34,1 min/3,01 GB frente a 22,7 min/1,86 GB en T4) permiten estimar presupuestos de entrenamiento para adaptadores de bajo rango en hardware modesto.
- Registro y versionado de modelos: al guardar cada semilla y cada experimento en su propia carpeta safetensors, se puede auditar qué configuración produjo cada resultado y reproducir el punto de comparación.
- Evaluación de robustez por truncado: el hallazgo de que truncar a la mitad el documento degrada mucho más que introducir ruido sirve para definir políticas de preprocesado en clasificadores de textos largos.

## Benchmarks y rendimiento

Resultados declarados por el autor (5 semillas, medias, sin verificar por un tercero). Dataset: `fancyzhx/ag_news`, split test, 7.600 documentos. Hardware: Tesla T4, fp16. Las cifras de ECE, tiempo y memoria provienen de la tabla de resultados de la model card.

| Metodo (5 semillas) | Parametros entrenables | Accuracy % | Macro-F1 | ECE % | Entrenamiento (min) | Pico GPU (GB) | Tamano guardado |
|---|---|---|---|---|---|---|---|
| Full fine-tuning | 109,5 M (100 %) | 94,75 ± 0,13 | 94,76 | 2,53 ± 0,82 | 34,1 | 3,01 | 418 MB |
| LoRA r=4 | 0,15 M (0,14 %) | 93,73 ± 0,16 | no disponible | 1,38 ± 0,22 | 23,1 | 1,84 | 0,6 MB |
| LoRA r=8 | 0,30 M (0,27 %) | 94,12 ± 0,13 | no disponible | 1,46 ± 0,12 | 23,0 | 1,84 | 1,1 MB |
| LoRA r=16 | 0,59 M (0,54 %) | 94,18 ± 0,34 | no disponible | 1,61 ± 0,38 | 23,0 | 1,84 | 2,3 MB |
| LoRA r=32 | 1,18 M (1,07 %) | 94,59 ± 0,14 | 94,59 | 1,51 ± 0,17 | 22,7 | 1,86 | 4,5 MB |

Otros hallazgos medidos por el autor:

| Observacion | Dato |
|---|---|
| Brecha de accuracy LoRA frente a full FT | 1,02 puntos en r=4; 0,16 puntos en r=32 (emparejada por semilla) |
| Significacion (McNemar, corrección de Holm) | En r=4, las cinco semillas siguen siendo significativas sobre 20 tests; en r=32 ningún test individual detecta la diferencia en 7.600 documentos |
| Latencia a batch size 1 | ~12 ms con adaptador sin fusionar frente a ~8 ms del modelo completo; la diferencia desaparece tras `merge_and_unload()` |
| Calibración | ECE sin post-proceso de 1,4–1,6 % en LoRA y 2,5 % en full FT; con temperature scaling todas las variantes por debajo del 1 % |
| NLL tras temperature scaling | El ajuste completo obtiene menor NLL que r=4, 8 y 16 |
| Ablacion de learning rate | En r=8, subir el LR de 3e-4 a 1e-3 mejora +0,55 puntos en validación y +0,32 en test (intervalo que incluye cero) |
| Truncado | Reducir cada documento a su primera mitad degrada la métrica mucho más que añadir ruido |

## Requisitos de hardware

- Inferencia con el modelo completo (BERT-base, 4 clases): ~418 MB de pesos en fp32; en fp16 aproximadamente la mitad. Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, Tesla T4) y en CPU.
- Ajuste fino completo: pico de 3,01 GB en fp16 con Tesla T4, medido por el autor. GPU recomendadas: T4, L4, A10, A100 o RTX 4090; una GPU de 8 GB es suficiente.
- LoRA: pico de 1,84–1,86 GB en fp16 con T4, con adaptadores de 0,6–4,5 MB; apto para GPU de 4 GB o menos en adecuado batch.
- Despliegue: compatible con la librería `transformers` (`AutoModelForSequenceClassification` y `pipeline`). Se puede servir con vLLM, TGI, ONNX Runtime o TorchServe tras exportación; `llama.cpp` u Ollama solo tras conversión a GGUF, no incluida en el repositorio.
- Latencia: ~8 ms por petición a batch size 1 con modelo completo fusionado; ~12 ms con adaptador LoRA sin fusionar. Throughput agregado no disponible.

## Comparativa con modelos similares

Mismo backbone (BERT-base) y misma tarea (clasificación de temas en AG News); las alternativas se muestran a título de referencia general, ya que el repositorio no publica comparaciones frente a ellas.

| Modelo | Parametros | Contexto | Rendimiento en AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `reza-ramezani/bert-agnews-full-vs-lora` (full FT) | 109,5 M | no disponible (backbone 512) | 94,75 % accuracy, 94,76 % macro-F1 | MIT | Hugging Face, repo de 4,9 GB con 43 ejecuciones |
| `reza-ramezani/bert-agnews-full-vs-lora` (LoRA r=32) | ~110 M + 1,18 M adaptador | no disponible | 94,59 % accuracy | MIT | Hugging Face, adaptador de 4,5 MB sobre `bert-base-uncased` |
| `google-bert/bert-base-uncased` sin ajustar | 110 M | 512 tokens | No disponible en la información; requiere ajuste supervisado | Apache 2.0 | Hugging Face |
| DistilBERT-base ajustado en AG News | ~66 M | 512 tokens | No disponible en la información | Apache 2.0 (backbone) | Hugging Face, varios checkpoints de la comunidad |

La ventaja estructural del repositorio frente a un checkpoint aislado es su trazabilidad: 43 ejecuciones con logits, métricas y ajustes guardados, además de la comparación directa entre métodos de ajuste.

## Limitaciones y advertencias

- Dominio muy estrecho: el modelo solo conoce cuatro temas de noticias en inglés de 2004 y asignará una de esas cuatro etiquetas a cualquier entrada, incluso fuera de dominio.
- No fue evaluado en noticias actuales, otros dominios ni otros idiomas; las etiquetas `language: en` y el corpus AG News limitan su uso a texto en inglés.
- AG News tiene sus propias condiciones de uso; el autor recomienda revisarlas antes de utilizar los datos derivados.
- Los hiperparámetros de LoRA no se ajustaron por rango; el propio autor advierte que las brechas reportadas son específicas de esta configuración y pueden sobrestimar lo que un LoRA bien ajustado cedería.
- Riesgo de alucinación de etiquetas: al ser un clasificador, no hay texto generado, pero puede producir confianza alta en predicciones incorrectas fuera del dominio. El ECE de 2,5 % en ajuste completo sin calibrar debe tenerse en cuenta.
- Calibración: sin temperature scaling, el modelo de ajuste completo tiene peor ECE que LoRA; con escalado, todos mejoran pero el modelo completo conserva menor NLL.
- Latencia: un adaptador LoRA sin fusionar añade ~4 ms por inferencia a batch size 1; debe usarse `merge_and_unload()` en producción.
- Tamaño del repositorio: 4,9 GB por almacenar todos los experimentos; la descarga de un modelo concreto requiere usar `subfolder`.
- Resultados no verificados: las métricas del model-index tienen `verified: false`; proceden del autor y no de una evaluación independiente.
- Licencia MIT declarada para el repositorio, pero la del modelo base (`bert-base-uncased`) y los términos del dataset son independientes y deben revisarse para uso comercial.
- El contexto efectivo y la cuantización no están documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reza-ramezani/bert-agnews-full-vs-lora
- Código, tests y metodología en GitHub: https://github.com/reza-ramezani/Fine-Tuning-BERT-with-LoRA-for-classification-of-AGNewsHF-Dataset
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Documentación de PEFT (adaptadores LoRA): https://huggingface.co/docs/peft
