# SLM-Records/SurjoLabs__Ember

## Resumen

Ember es un modelo de lenguaje causal de 2,87 millones de parametros desarrollado por SurjoLabs (publicado en el Hub bajo el espacio `SLM-Records`). Se trata de un modelo experimental de escala extrema, disenado para demostrar que arquitecturas recurrentes personalizadas pueden competir con transformers convencionales en el rango de los modelos sub-3M de parametros. Segun la model card, ocupa la posicion #2 en el Open SLM Leaderboard para modelos por debajo de 3M de parametros.

El modelo emplea una variante de Llama con dos innovaciones: atencion XSA (proyeccion con resta de valores) y capas recurrentes que reutilizan pesos en varias pasadas, de modo que alcanza una profundidad efectiva de 11 capas con solo 8 capas de pesos unicos. Usa un tokenizador ingles propio de 4.096 tokens y fue entrenado con 20.000 millones de tokens, una relacion parametros-tokens de aproximadamente 1:7.000, muy por encima del optimo de Chinchilla.

Su relevancia es fundamentalmente de investigacion: sirve como banco de pruebas para explorar eficiencia de tokens, arquitecturas recurrentes y sobreentrenamiento agresivo en modelos diminutos. No es un modelo orientado a produccion: la propia model card advierte de que el codigo no es estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal variante de Llama con atencion XSA (value-subtraction projection) y capas recurrentes (8 capas unicas, 11 efectivas) |
| Parametros totales | 2.870.432 (2,87M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y codigo personalizado) |

## Arquitectura y entrenamiento

Ember parte de un framework tipo Llama pero introduce dos mecanismos propios. La atencion XSA aplica una proyeccion con resta de valores, y las capas recurrentes reutilizan los mismos pesos a lo largo de varias pasadas, lo que equivale a una profundidad de 11 capas con unicamente 8 capas de pesos distintos. El tokenizador es un vocabulario ingles personalizado de 4.096 tokens: al mantener la tabla de embeddings pequena, cerca del 80% de los 2,87M de parametros se dedica a logica de computo del transformer en lugar de a embeddings.

El entrenamiento se realizo sobre 20.000 millones de tokens (relacion aproximada 1:7.000 parametros-tokens), con una mezcla de datos de 60% Finephrase (FineWeb-Edu sintetico), 20% DCLM (texto web), 10% FineMath (matematicas) y 10% CornStack (codigo). El optimizador combina Muon para matrices de pesos 2D y AdamW para embeddings y normalizaciones. La model card no menciona fases de RLHF o DPO; el entrenamiento descrito es de preentrenamiento sobre texto.

## Capacidades

- Generacion de texto causal en ingles, con decodificacion autoregresiva estandar.
- Razonamiento basico y resolucion de tareas de sentido comun y fisica elemental a escala muy reducida (segun los benchmarks reportados).
- Aritmetica basica: evaluado con ArithMark-3 (32,90%).
- Generacion de codigo muy limitada, derivada del 10% de CornStack en la mezcla de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Solo ingles; no hay capacidades multilingues declaradas.
- No dispone de modo thinking, vision ni audio.
- Requiere cargar el codigo de modelado del autor (`custom_code`, `trust_remote_code=True`).

## Casos de uso

- Investigacion academica sobre arquitecturas recurrentes: Ember permite estudiar como las capas recurrentes con reutilizacion de pesos afectan a la profundidad efectiva y a la eficiencia de tokens en escalas minimas, con un coste de computo muy bajo.
- Experimentos de sobreentrenamiento extremo: con una relacion 1:7.000 parametros-tokens, sirve para analizar curvas de perdida y saturacion de conocimiento en regimenes muy alejados de Chinchilla, replicando el setup con datasets propios.
- Prototipado de tokenizadores pequenos: su vocabulario de 4.096 tokens es un caso de estudio directo para medir el impacto del tamano del vocabulario en la proporcion de parametros dedicados a embeddings frente a computo.
- Evaluacion comparativa en leaderboards de SLM: integrable en el Language Model Evaluation Harness para obtener puntuaciones de HellaSwag, ARC y PIQA en modelos sub-3M y comparar arquitecturas.
- Educacion y demostraciones: al caber en cualquier GPU de consumo e incluso en CPU, permite ilustrar en aula el funcionamiento de un transformer causal completo con muy pocos recursos.
- Base para fine-tuning experimental: con licencia MIT y pesos safetensors, puede usarse como punto de partida para pruebas de ajuste en tareas sinteticas de matematicas o codigo, siempre que se revise antes el codigo de modelado, que el autor califica de inestable.
- Pruebas de infraestructura de despliegue: su tamano lo convierte en un banco de pruebas rapido para validar pipelines con `transformers`, servidores de inferencia o cuantizacion, antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (Open SLM Leaderboard, `acc_norm`):

| Benchmark | Puntuacion |
|---|---|
| HellaSwag | 27,35% |
| ARC-Easy | 33,25% |
| ARC-Challenge | 21,08% |
| PIQA | 54,41% |
| ArithMark-3 | 32,90% |
| Intelligence Index | 5,94 |

Los benchmarks HellaSwag, ARC y PIQA se evaluaron con Language Model Evaluation Harness; ArithMark-3 con el script proporcionado por el leaderboard. No se publican comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (2,87M de parametros, unos 6 MB de pesos) mas el estado de la cache KV, cuyo tamano depende de la longitud de contexto, no documentada.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no supone ninguna carga para GPUs de datacenter.
- Cabe en GPU de consumo sin dificultad y tambien puede ejecutarse en CPU, dado su tamano minimo.
- Opciones de despliegue: la model card solo documenta uso con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`, `trust_remote_code=True`, `torch_dtype=torch.bfloat16`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada con codigo remoto puede requerir adaptaciones para esos motores. No hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card unicamente indica que Ember ocupa la posicion #2 en el Open SLM Leaderboard para modelos de menos de 3M de parametros, sin nombrar ni detallar los modelos con los que se compara. Tampoco se ofrecen cifras de alternativas como modelos sub-3M de otras familias, por lo que no es posible construir una tabla comparativa con datos verificados.

## Limitaciones y advertencias

- Escala extrema: con 2,87M de parametros, la capacidad de conocimiento factual, razonamiento y coherencia es muy limitada; los benchmarks reportados (HellaSwag 27,35%, ARC-Challenge 21,08%) estan cerca o por debajo del azar en varias tareas.
- Riesgo alto de alucinacion y de texto incoherente en generaciones largas, propio de un modelo de este tamano con vocabulario de 4.096 tokens.
- Solo ingles; no hay soporte multilingue declarado.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- El codigo de modelado es personalizado y se carga con `trust_remote_code=True`; la propia model card advierte de que el codigo no es muy estable y desaconseja usar el archivo de modelado sin editarlo para entrenar modelos propios.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, pero conviene revisar el codigo remoto antes de integrarlo en produccion.
- Existe una version posterior, `SurjoLabs/Ember-2`, indicada en la model card como `new_version`; Ember debe considerarse una version preliminar.
- Sin datos publicados de cuantizaciones, latencia o throughput, no es posible garantizar su comportamiento en motores de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SurjoLabs__Ember
- Modelo sucesor mencionado en la model card: https://huggingface.co/SurjoLabs/Ember-2
- Agradecimiento a AxiomicLabs (referencia sobre atencion XSA): https://huggingface.co/AxiomicLabs
- Open SLM Leaderboard: no disponible (mencionado en la model card sin enlace)
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada
