# singhh5050/compsteer-exp234-20261126-pi05

## Resumen

`singhh5050/compsteer-exp234-20261126-pi05` es un conjunto de 39 politicas de robotica basadas en π0.5 (pi0.5), fine-tuneadas desde el checkpoint publico de RoboCasa (`robocasa/robocasa365_checkpoints`, ruta `pi05_pretrain_human300/multitask_learning/75000`) sobre subconjuntos de un mismo pool de episodios de la tarea RoboCasa `RecycleBottlesByType`. El experimento estudia como afecta la frecuencia de aparicion del valor de caption "low" (altura de acarreo) y su dependencia con el tipo de botella al comportamiento del modelo, comparando ademas objetivos de entrenamiento.

Cada brazo del experimento se entrena durante 2.000 actualizaciones con batch de 32. Los nombres de brazo siguen el patron `<metodo>_<conjunto_de_entrenamiento>[_s<semilla>]`, con prefijos `p` (fine-tuning plano con flow matching), `b` (muestreo balanceado sobre valores de altura), `h` (muestreo balanceado mas hinge contrastivo sobre el caption de altura) y variantes `hc0`, `hc1`, `hc2`, `hc12` que activan o desactivan el termino de frecuencia y el condicional. La evaluacion es el "closed-loop steering gap" (altura de acarreo indicada como alta menos indicada como baja) sobre 120 escenas reservadas.

Su relevancia es metodologica: permite analizar hasta que punto un modelo de politica VLA (vision-language-action) condiciona su comportamiento en funcion de una instruccion textual de estilo (`language steering`), y como el desbalanceo del dataset puede inducir o suprimir esa dependencia. El repositorio ocupa 485,2 GB y no tiene descargas ni likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica VLA pi0.5 / openpi; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (`max_token_len=200` en configuracion de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Orbax/OCDBT (formato openpi) |

## Arquitectura y entrenamiento

El modelo es una politica π0.5 de openpi, tomada del checkpoint `pi05_pretrain_human300/multitask_learning/75000` del modelo base RoboCasa y especializada mediante fine-tuning de flow matching sobre episodios de `RecycleBottlesByType`. Los 39 brazos combinan distintos conjuntos de entrenamiento (`full`, `low005`, `low01`, `low02`, `low04`, `dep50`, `dep75`, `dep100`), que varian la proporcion de acarreos "low" entre aproximadamente el 8 % y el 0,5 %, y en los brazos `dep*` ligan la probabilidad de botella de cristal dado un acarreo "low" a 0,50, 0,75 o 1,00. En `dep100` no se muestra ningun acarreo "low" de botella de plastico.

Los brazos `h` y `hc*` anaden una perdida hinge contrastiva sobre el caption de altura, con variantes que controlan el termino de frecuencia y el termino condicional (consultables en `run/how.json` de cada brazo). El prompt de inferencia sigue el formato `<task instruction>\nCurrent subtask: <caption>`, con `max_token_len=200` y normalizacion tomada de `checkpoint_<step>/assets/`. El tokenizador PaliGemma no se distribuye y openpi lo descarga desde `gs://big_vision/paligemma_tokenizer.model`.

## Capacidades

- Generacion de acciones en simulacion para la tarea RoboCasa `RecycleBottlesByType` (clasificacion y acarreo de botellas por tipo).
- Condicionamiento mediante lenguaje (`language steering`) sobre el valor de caption de altura de acarreo.
- Fine-tuning de politicas VLA con flow matching y perdidas auxiliares (hinge contrastivo, muestreo balanceado).
- Evaluacion mediante metrica de "closed-loop steering gap" entre instrucciones "high" y "low".
- No se documenta soporte de tool calling, function calling, agentes generales ni multimodalidad fuera del pipeline robocasiano.
- Capacidades multilingues no documentadas (los idiomas figuran como no disponibles).

## Casos de uso

- Estudio experimental de sesgo de dataset en politicas VLA: comparar los brazos `full`, `low005`, `low01`, `low02` y `low04` para medir cuanto se degrada el control linguistico de altura al reducir la representacion de acarreos raros.
- Analisis de confundidores entre atributo linguistico y tipo de objeto: usar los brazos `dep50`, `dep75` y `dep100` para ver si el modelo aprende una asociacion espuria entre "low" y botella de cristal.
- Comparacion de funciones de perdida: contrastar `p`, `b`, `h` y las variantes `hc0`, `hc1`, `hc2`, `hc12` para identificar si el termino hinge realmente separa las respuestas segun la instruccion de altura.
- Reproducibilidad metodologica: los `MANIFEST.json` con SHA-256 y los `run/` permiten auditar dataset, configuracion y metricas de cada brazo en un pipeline de investigacion.
- Sanity checks de integracion en openpi: montar el fork `robocasa-benchmark/openpi` con `pi05_pretrain_human300` para validar la carga de checkpoints Orbax/OCDBT y la normalizacion antes de lanzar experimentos nuevos.
- Generacion de checkpoints de referencia para ablation studies en entornos RoboCasa, usando cada brazo como linea base de un factor controlado (frecuencia, dependencia o objetivo).

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks. Indica unicamente que la evaluacion emplea el "closed-loop steering gap" (altura de acarreo indicada como alta menos indicada como baja) sobre 120 escenas reservadas, y advierte de que la tasa de exito de la tarea es baja en muchos brazos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la arquitectura y el numero de parametros no se detallan en la ficha).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (fork de RoboCasa `robocasa-benchmark/openpi` en commit `5a6beda9`), configuracion `pi05_pretrain_human300`, `max_token_len=200`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Consideracion de almacenamiento: el repositorio completo ocupa 485,2 GB, por lo que conviene descargar solo el brazo y el paso de checkpoint necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `singhh5050/compsteer-exp234-20261126-pi05` | no disponible | no disponible | RoboCasa `RecycleBottlesByType` | apache-2.0 | Hugging Face (0 descargas) |
| `robocasa/robocasa365_checkpoints` (checkpoint base) | no disponible | no disponible | RoboCasa multitarea | no disponible en la informacion | Modelo base referenciado en la ficha |
| Otras politicas pi0.5 de openpi | no disponible | no disponible | VLA de robotica general | no disponible en la informacion | Repositorio openpi |

No se dispone en la informacion proporcionada de datos de rendimiento que permitan una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoints de investigacion procedentes de experimentos unicos: la propia model card advierte de que la tasa de exito de la tarea es baja en muchos brazos.
- Uso exclusivo en simulacion (RoboCasa); no hay evidencia de transferencia a robot real.
- No se distribuye el tokenizador PaliGemma: es necesario que openpi lo descargue desde `gs://big_vision/paligemma_tokenizer.model`, lo que introduce una dependencia externa.
- Los brazos estan entrenados con 2.000 actualizaciones y batch 32, por lo que pueden estar insuficientemente entrenados para comparaciones definitivas.
- Licencia Apache 2.0 permite uso comercial, pero la clase de datos y el modelo base pueden tener sus propias condiciones no reflejadas en la ficha.
- Sesgos y alucinacion propios de un VLA no se analizan en la informacion disponible; no hay analisis de idiomas ni de comportamiento fuera de la tarea `RecycleBottlesByType`.
- El repositorio no incluye estado del optimizador ni pasos intermedios, solo el checkpoint final de cada brazo.
- Tamano del repositorio (485,2 GB) muy elevado para flujos de trabajo habituales; usar descargas por archivo y verificar contra `MANIFEST.json`.

## Enlaces

- Hugging Face: https://huggingface.co/singhh5050/compsteer-exp234-20261126-pi05
- Modelo base: `robocasa/robocasa365_checkpoints` (referenciado en la model card; no se proporciona URL)
- Fork de openpi: `robocasa-benchmark/openpi` en commit `5a6beda9` (referenciado en la model card; no se proporciona URL)
- Tokenizador PaliGemma: `gs://big_vision/paligemma_tokenizer.model` (referenciado en la model card)
