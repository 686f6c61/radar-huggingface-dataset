# RonTon17/shieldnet-phobert-04-mtl-2phase-warmup-both-s42

## Resumen
`RonTon17/shieldnet-phobert-04-mtl-2phase-warmup-both-s42` es un modelo derivado de `vinai/phobert-base-v2` ajustado con aprendizaje multitarea para seguridad de dominios en vietnamita. Aborda dos tareas complementarias sobre segmentos de contenido: cribado binario de dominios o segmentos que violan las politicas de contenido, y clasificacion en 7 categorias tematicas (contenido politico violento, noticias, contenido para adultos violento, apuestas violentas, juegos, finanzas y otros). El proyecto se etiqueta como "shieldnet", con los tags `domain-security` y `mtl`, y esta disenado para escenarios de moderacion o filtrado a nivel de dominio web.

El modelo tiene 136.385.033 parametros, parte de la arquitectura RoBERTa base en vietnamita de PhoBERT (`vinai/phobert-base-v2`) y se entreno durante 10 epocas en dos fases (1 epoca de calentamiento de cabezas y 9 epocas de ajuste completo) sobre 59.844 segmentos de 5.381 dominios. La evaluacion se hizo con particiones disjuntas por dominio, lo que reduce el riesgo de fuga de informacion entre entrenamiento y prueba. Es relevante porque publica resultados detallados de validacion y test tanto a nivel de segmento como de dominio, incluyendo PR-AUC, tasas de falsos positivos y desglose por clase, lo que facilita evaluar su idoneidad en produccion.

El punto fuerte declarado es la tarea 1 de cribado binario (F1 macro de 0,9066 en test y PR-AUC agregado a nivel de dominio de hasta 0,9576 con agregacion `max`) y la clasificacion clara de clases mayoritarias como finanzas u "otros". La tarea 2 de 7 clases tiene un F1 macro mas bajo (0,7386 en test) por el escaso soporte real de clases raras como C0 (contenido politico violento), con un F1 de 0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (base de PhoBERT, `vinai/phobert-base-v2`) con cabezas multitarea |
| Parametros totales | 136.385.033 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; longitud maxima de contenido usada en entrenamiento: 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte del checkpoint `vinai/phobert-base-v2` y anade cabezas de clasificacion multitarea para las dos tareas de seguridad de dominios. El entrenamiento se estructura en dos fases: la fase 1 congela el encoder y calienta las cabezas con un learning rate de 5e-4 durante 1 epoca (`freeze_epochs: 1`, `freeze_mode: encoder_only`); la fase 2 descongela el modelo completo y ejecuta 9 epocas con `lr: 2e-5`. Se usan pesos de tarea `w1: 1.0` y `w2: 1.0`, sin incertidumbre ni learning rates diferenciados, y sin label smoothing (`label_smoothing: 0.0`).

El entrenamiento emplea un batch de 64 con acumulacion de gradientes de 2 (batch efectivo de 256), semilla 42 y una duracion total de 14.960,3 segundos (249,3 minutos). El dataset se dividio por dominio: 59.844 segmentos de 5.381 dominios para entrenamiento, 10.926 segmentos de 1.152 dominios reales para validacion y 9.317 segmentos de 1.157 dominios no vistos para test. La model card indica que la particion de test contiene 0 % de datos sinteticos y que los dominios de validacion y test son completamente distintos. El mejor checkpoint se selecciona por F1 macro de validacion y se restaura con `load_best_model_at_end=True` (mejor valor: 0,855295 en la epoca 9 de la fase 2).

## Capacidades
- Clasificacion binaria a nivel de segmento para detectar contenido que viola politicas de dominio (tarea 1).
- Clasificacion multitarea en 7 categorias (C0 a C6) a nivel de segmento: contenido politico violento, noticias, contenido para adultos violento, apuestas violentas, juegos, finanzas y otros (tarea 2).
- Agregacion de puntuaciones a nivel de dominio mediante `max`, `top2_mean` o `mean`, reportada por el autor en la evaluacion.
- Procesamiento de texto en vietnamita con una longitud maxima de contenido de 256 tokens.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre; es un modelo de clasificacion de secuencia, no un modelo generativo.

## Casos de uso
- Moderacion y filtrado de dominios web: puntuar segmentos de texto extraidos de paginas y agregar por dominio con `max` o `top2_mean` para marcar dominios que requieran revision humana, aprovechando un PR-AUC de 0,9576 con `max` y una tasa de falsos positivos a nivel de segmento del 1,23 % en test.
- Cribado previo en un pipeline de rastreo web: usar la tarea 1 como primera etapa para descartar mayoritariamente contenido licito antes de un analisis mas costoso, con un accuracy de 0,9745 y un recall de 0,8117 en test.
- Clasificacion tematica de dominios para inventarios de contenido: asignar categorias C1 a C6 para etiquetado de noticias, juegos, finanzas u "otros", con F1 de 0,9748 en C6, 0,9479 en C5 y 0,9154 en C3 en test.
- Deteccion de sitios de apuestas o contenido para adultos: usar la clase C3 (F1 de 0,9154 en test) y C2 (F1 de 0,9231 en test) para priorizar dominios de riesgo en sistemas de cumplimiento.
- Investigacion sobre moderacion multilingue: usar la configuracion y las particiones disjuntas por dominio como referencia reproducible para estudiar el rendimiento en vietnamita y comparar con modelos de otras lenguas.
- Analisis de fraude o riesgo financiero en contenido web: aplicar la etiqueta C5 (finanzas) para agrupar dominios financieros en estudios de mercado o controles de cumplimiento.
- Monitorizacion de dominios emergentes: puntuar dominios nuevos no vistos durante el entrenamiento, dado que la evaluacion se hizo sobre 1.157 dominios no vistos, aunque debe revisarse el rendimiento en clases raras.

## Benchmarks y rendimiento

Evaluacion en test retenido (9.317 segmentos, 1.157 dominios no vistos, 0 % sintetico), checkpoint restaurado de mejor validacion:

| Tarea y metrica | Resultado |
|---|---|
| Tarea 1 (binaria, por segmento): accuracy | 0,9745 |
| Tarea 1: F1 macro | 0,9066 |
| Tarea 1: precision de violacion | 0,8430 |
| Tarea 1: recall de violacion | 0,8117 |
| Tarea 1: F1 de violacion | 0,8270 |
| Tarea 1: PR-AUC | 0,9138 |
| Tarea 1: tasa de falsos positivos por segmento | 0,0123 |
| Tarea 1: TP / FP / TN / FN | 569 / 106 / 8510 / 132 |

Agregacion a nivel de dominio en test:

| Agregacion | PR-AUC | Precision de violacion | Recall de violacion | F1 de violacion | F1 macro |
|---|---:|---:|---:|---:|---:|
| `max` | 0,9576 | 0,7456 | 0,9692 | 0,8428 | 0,9097 |
| `top2_mean` | 0,9452 | 0,7895 | 0,9231 | 0,8511 | 0,9152 |
| `mean` | 0,9238 | 0,8889 | 0,7385 | 0,8067 | 0,8923 |

Tarea 2 (7 clases, por segmento) en test:

| Metrica | Resultado |
|---|---|
| Accuracy | 0,9549 |
| F1 macro | 0,7386 |
| F1 ponderado | 0,9528 |

| Clase | F1 en test |
|---|---:|
| C0 (contenido politico violento) | 0,0000 |
| C1 (noticias) | 0,5312 |
| C2 (contenido para adultos violento) | 0,9231 |
| C3 (apuestas violentas) | 0,9154 |
| C4 (juegos) | 0,8776 |
| C5 (finanzas) | 0,9479 |
| C6 (otros) | 0,9748 |

Resumen en validacion (mejor epoca, 10.926 segmentos, 1.152 dominios): tarea 1 con accuracy 0,9875, F1 macro 0,9529, F1 de violacion 0,9125, PR-AUC 0,9596 y 70 falsos positivos; tarea 2 con accuracy 0,9661, F1 macro 0,7577 y F1 ponderado 0,9659. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks genericos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB solo para pesos (136,4 M de parametros); con activaciones y batch moderado, entre 1 y 2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,27 GB para pesos; cabe comodamente en cualquier GPU consumer de 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien se puede ejecutar en CPU para lotes pequenos.
- Cabe en GPU consumer: si, incluida una GTX 1650 de 4 GB o inferiores con cuantizacion o batch pequeno.
- Opciones de despliegue: `transformers` de Hugging Face con `safetensors`; el autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo de clasificacion con cabezas personalizadas, no es directamente compatible con servidores generativos.
- Latencia y throughput estimados: no disponibles. La model card solo informa del tiempo de entrenamiento (14.960,3 s para 10 epocas).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idioma | Licencia | Resultado | Disponibilidad |
|---|---|---|---|---|---|---|
| `RonTon17/shieldnet-phobert-04-mtl-2phase-warmup-both-s42` | 136.385.033 | No disponible; entrenado con 256 tokens | Vietnamita | No disponible | F1 macro tarea 1 en test: 0,9066 | Hugging Face, 0 descargas y 0 likes |
| `vinai/phobert-base-v2` | No disponible en la informacion | No disponible | Vietnamita | No disponible | Modelo base; sin metricas de esta tarea | Hugging Face |
| Otros modelos de clasificacion de seguridad de dominios | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparables publicados para otros modelos de moderacion en vietnamita en la informacion disponible.

## Limitaciones y advertencias
- Clase C0 (contenido politico violento) con F1 de 0 en validacion y test: solo hay 6 segmentos reales en validacion y 11 en test, por lo que el modelo no debe usarse para detectar esta categoria.
- La clase C1 (noticias) tiene un F1 de 0,5312 en test, notablemente inferior al resto; puede confundirse con clases mayoritarias.
- Caida de rendimiento entre validacion y test (F1 macro de tarea 1: 0,9529 frente a 0,9066; tarea 2: 0,7577 frente a 0,7386) atribuida por el autor a particiones estrictamente disjuntas por dominio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no es un modelo generativo, por lo que el riesgo se limita a clasificaciones erroneas.
- Limitacion de idioma: solo vietnamita; no se garantiza funcionamiento en castellano ni en otras lenguas.
- Longitud de contexto: la model card no declara ventana de contexto oficial; el entrenamiento uso hasta 256 tokens de contenido, por lo que segmentos mas largos deben dividirse o truncarse.
- Licencia no disponible: deben verificarse las condiciones de uso comercial tanto del modelo como de la base `vinai/phobert-base-v2` antes de llevarlo a produccion.
- El repositorio tiene 0 descargas y 0 likes y se creo el 1 de enero de 2027; no existe evidencia externa de validacion por terceros.
- La model card menciona un articulo ("the paper") del que no se proporciona enlace, por lo que las metricas de test no se pueden contrastar con una publicacion revisada.

## Enlaces
- Hugging Face: https://huggingface.co/RonTon17/shieldnet-phobert-04-mtl-2phase-warmup-both-s42
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
