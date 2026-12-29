# RonTon05/shieldnet-phobert-03-mtl-1phase-full-s42

## Resumen

`RonTon05/shieldnet-phobert-03-mtl-1phase-full-s42` es un modelo de clasificacion de texto en vietnamita obtenido mediante fine-tuning de `vinai/phobert-base-v2` (RoBERTa) sobre un corpus de segmentos de dominios web, con el objetivo declarado de evaluar seguridad de dominios (*domain-security*). El autor, RonTon05, lo enmarca en el proyecto «shieldnet» y lo entrena en modo multitarea (*mtl*) durante una fase, con 136.385.033 parametros y una longitud maxima de contenido de 256 tokens.

Resuelve dos tareas simultaneas a nivel de segmento: una clasificacion binaria (dominio peligroso o no peligroso) y una categorizacion en 7 clases. Ademas, documenta una agregacion a nivel de dominio (mediante `max`, `top2_mean` o `mean` de las puntuaciones por segmento) para obtener una decision unica por dominio, lo que resulta util si el objetivo final es filtrar sitios completos y no fragmentos individuales.

Es relevante ahora porque la ficha incluye metricas de test sobre un conjunto *domain-disjoint* (dominios no vistos en entrenamiento), con Macro-F1 de 0,9205 en la tarea binaria y 0,8121 en la de 7 clases, lo que permite evaluar su generalizacion a dominios nuevos. El repositorio tiene 50 descargas y 0 likes, y no declara licencia ni pipeline, por lo que debe tratarse como un experimento de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (base: `vinai/phobert-base-v2`) |
| Parametros totales | 136.385.033 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_content_length` en la configuracion de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | vietnamita (`vi`, segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `vinai/phobert-base-v2`, un encoder tipo RoBERTa preentrenado en vietnamita, y anade cabeceras para dos tareas de clasificacion sobre la representacion del documento o segmento. El entrenamiento es multitarea en una sola fase (`mode: mtl`, `base_schedule: null`), con pesos iguales para ambas tareas (`w1: 1.0`, `w2: 1.0`), sin incertidumbre bayesiana (`uncertainty: false`), sin tasas de aprendizaje diferenciadas (`diff_lr: false`), sin congelado inicial (`freeze_epochs: 0`) y sin suavizado de etiquetas (`label_smoothing: 0.0`).

Los datos de entrenamiento son segmentos de dominios web: 61.654 filas de entrenamiento procedentes de 5.381 dominios, 9.322 filas de validacion de 1.152 dominios y 9.160 filas de test de 1.159 dominios, con particion *domain-disjoint*. La configuracion usada es batch de 64 con acumulacion de gradiente 2 (batch efectivo de 256), 10 epocas, tasa de aprendizaje 2e-5 y semilla 42. El entrenamiento completo duro 17.022 segundos (unas 4,7 horas) y la mejor Macro-F1 de validacion fue 0,8391204443320206. No se documenta el numero de tokens totales ni la composicion del corpus, ni si hubo RLHF o DPO (el modelo es un encoder de clasificacion, por lo que no aplica generacion ni alineacion conversacional).

## Capacidades

- Clasificacion binaria a nivel de segmento: determina si un fragmento (segmento de contenido de un dominio) es peligroso o no, con salida de probabilidad calibrada (Brier y ECE reportados).
- Categorizacion en 7 clases a nivel de segmento, con probabilidades por clase.
- Agregacion a nivel de dominio a partir de las puntuaciones de los segmentos (`max`, `top2_mean`, `mean`), pensada para emitir una etiqueta unica por dominio.
- Procesamiento de texto en vietnamita; no se declara soporte multilingue.
- Sin capacidades de generacion de texto, codigo, matematicas, vision, audio, *tool calling* ni razonamiento agente multi-paso: es un encoder de clasificacion.
- No dispone de modo de razonamiento (*thinking*) ni de etiquetas think.

## Casos de uso

- Filtrado de dominios maliciosos en un navegador o proxy corporativo: el modelo puntua segmentos de la pagina y, agregando con `top2_mean` por dominio, se obtiene una decision con F1 de peligro de 0,8806 y PR-AUC de 0,9403 sobre dominios no vistos.
- Sistemas de reputacion de enlaces para producto web (buscadores, foros, marketplaces): cada URL nueva se evalua en el momento de la moderacion, sin depender de listas negras previas, gracias a que el test se hizo sobre dominios disjuntos.
- Moderacion de contenido generado por usuarios en vietnamita: los segmentos de texto se clasifican en las 7 categorias (Accuracy 0,9550, Macro-F1 0,8121) para priorizar revision humana por categoria.
- Enriquecimiento de alertas de seguridad (SOAR/SIEM): las probabilidades por segmento y la ECE baja (0,0174 en la tarea binaria) permiten umbrales fiables para automatizar bloqueos sin revisar manualmente todos los casos.
- Analisis de riesgo en correos o mensajes entrantes: si el contenido sigue el formato de segmento usado en entrenamiento (maximo 256 tokens), puede puntuarse como paso previo al sandboxing o al cuarentena.
- Priorizacion de auditorias de seguridad en un rango de dominios: ordenar los candidatos por la probabilidad agregada `top2_mean` y revisar solo el 5-10 % superior, con base en la recall de peligro de 0,9219 en esa agregacion.
- Investigacion sobre clasificacion multitarea en vietnamita: el checkpoint y su configuracion completa permiten reproducir el experimento (semilla 42) y comparar estrategias de agregacion a nivel de dominio.

## Benchmarks y rendimiento

Tarea 1 — clasificacion binaria (nivel de segmento, test domain-disjoint):

| Accuracy | Macro F1 | Danger Precision | Danger Recall | Danger F1 | PR-AUC | Brier | ECE |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0,9779 | 0,9205 | 0,8383 | 0,8681 | 0,8530 | 0,9332 | 0,0188 | 0,0174 |

Tarea 1 — agregacion a nivel de dominio:

| Agregacion | PR-AUC | Danger Precision | Danger Recall | Danger F1 | Macro F1 | ECE |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `max` | 0,9379 | 0,7625 | 0,9531 | 0,8472 | 0,9128 | 0,0341 |
| `top2_mean` | 0,9403 | 0,8429 | 0,9219 | 0,8806 | 0,9325 | 0,0223 |
| `mean` | 0,9189 | 0,8829 | 0,7656 | 0,8201 | 0,8997 | 0,0259 |

Tarea 2 — categorizacion en 7 clases (nivel de segmento):

| Accuracy | Macro F1 | Weighted F1 |
| :---: | :---: | :---: |
| 0,9550 | 0,8121 | 0,9541 |

F1 por clase: clase 0 = 0,5517; clase 1 = 0,5590; clase 2 = 0,8000; clase 3 = 0,9468; clase 4 = 0,9254; clase 5 = 0,9272; clase 6 = 0,9746.

No se han publicado resultados de benchmarks comparativos frente a modelos similares (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa: 136,4 M de parametros en fp32 equivalen a unos 0,55 GB de pesos, mas activaciones y margen del runtime; en fp16/bf16 el modelo ronda los 0,27 GB de pesos. Los 1,6 GB del repositorio incluyen, previsiblemente, estado del optimizador y checkpoints, no solo los pesos de inferencia.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente para inferencia en bf16/fp16; A100, H100 o L4 estan sobredimensionadas, pero son adecuadas si se procesa en lotes muy grandes.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 e incluso en CPU (la latencia dependera del numero de segmentos).
- Opciones de despliegue: `transformers` (libreria declarada en el Hub); Inferencia por lotes con `vLLM` no aplica de forma estandar al ser un modelo de clasificacion tipo encoder (vLLM esta orientado a generacion); exportacion a ONNX o TorchScript es posible, pero no se documenta soporte en llama.cpp u Ollama al no haber pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de entrenamiento, el autor invirtio 17.022 s para 10 epocas con batch efectivo de 256 sobre 61.654 filas, pero no se reportan medidas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RonTon05/shieldnet-phobert-03-mtl-1phase-full-s42` | 136,4 M | 256 tokens | Macro-F1 binaria 0,9205; Macro-F1 7 clases 0,8121 (test domain-disjoint) | no disponible | Hugging Face, 50 descargas, 0 likes |
| `vinai/phobert-base-v2` (modelo base) | ~135 M | 258 tokens (corta entradas mas largas que 256) | No aplicable: es un modelo preentrenado sin cabeceras de clasificacion especificas | Publicado por VinAI; consultar la ficha del modelo | Hugging Face, ampliamente usado |
| `vinai/phobert-large` | ~370 M | 258 tokens | No comparable directamente: requiere fine-tuning propio | Consultar la ficha del modelo | Hugging Face |
| `FacebookAI/xlm-roberta-base` | ~278 M | 512 tokens | No comparable directamente: multilingue, requiere fine-tuning | MIT (segun el modelo original) | Hugging Face |

La comparativa con modelos de *domain-security* especificos no esta disponible en la informacion proporcionada; no se dispone de evaluaciones directas contra otros detectores de dominios maliciosos.

## Limitaciones y advertencias

- Licencia: no declarada en el Hub; sin licencia explicita no hay autorizacion clara de uso comercial. Ademas, el modelo base `vinai/phobert-base-v2` tiene sus propias condiciones que conviene revisar.
- Sesgos y dominio de aplicacion: el entrenamiento es sobre un corpus concreto de dominios web (5.381 dominios) y datos en vietnamita; el rendimiento fuera de ese tipo de contenido (correo, chat, documentos legales) no esta validado.
- Clases minoritarias: las clases 0 y 1 de la tarea de 7 categorias tienen F1 comprometidos (0,5517 y 0,5590), por lo que su uso como etiqueta automatica sin revision humana es arriesgado.
- Calibracion: la ECE reportada es baja en el test (0,0174 a nivel de segmento; 0,0223 a nivel de dominio con `top2_mean`), pero no hay garantia de que se mantenga con cambios de distribucion ni con otras agregaciones.
- Longitud: `max_content_length` de 256 tokens obliga a trocear documentos largos en segmentos, lo que introduce dependencia de la estrategia de troceado no documentada por el autor.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en falsos positivos y negativos en la clasificacion; Precision de peligro a nivel de segmento es 0,8383, es decir, en torno a un 16 % de los positivos son falsos positivos.
- Reproducibilidad: el README no documenta el numero total de tokens de entrenamiento, la composicion del dataset, el pipeline (no disponible en el Hub) ni el procedimiento de tokenizacion por segmentos; conviene tratar el checkpoint como experimental.
- Estado del repositorio: 0 likes y 50 descargas; no hay evidencia de mantenimiento ni de versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RonTon05/shieldnet-phobert-03-mtl-1phase-full-s42
- Modelo base `vinai/phobert-base-v2`: https://huggingface.co/vinai/phobert-base-v2
- Repositorio del proyecto «shieldnet»: no disponible
- Paper o publicacion tecnica: no disponible
- Demos o espacios: no disponible
- Repositorio de codigo: no disponible
