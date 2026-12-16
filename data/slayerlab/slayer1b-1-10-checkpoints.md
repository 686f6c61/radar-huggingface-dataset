# SlayerLab/Slayer1B-1.10-checkpoints

## Resumen

Slayer1B-1.10-checkpoints es un repositorio de puntos de control intermedios del modelo base Slayer1B 1.10, desarrollado por SlayerLab. No es un modelo final ni un modelo de chat: se trata de pesos de preentrenamiento (text completion) exportados durante el entrenamiento, uno por cada slot de datos, con el objetivo de permitir la evaluacion reproducible de la evolucion del modelo a lo largo del entrenamiento.

El modelo tiene 1.073.912.851 parametros (aproximadamente 1,07 mil millones) en precision float32, un tokenizador de 32.768 tokens y una arquitectura de tipo transformer autoregresivo definida por el codigo `train_gpt_ref_r23.py` incluido en cada paquete. El entrenamiento de la version 1.10 continua desde Slayer1B 1.09 en el update 95.000, con 1.048.576 tokens por update, y se divide en dos partes: la parte 1 (finalizada el 28 de noviembre de 2026) cubre los updates 1 a 9.530 con unos 10.000 millones de tokens en polaco e ingles, y la parte 2 (en entrenamiento) cubre los updates 9.531 a 21.450 con unos 12.500 millones de tokens (70% ingles, 30% polaco, incluyendo matematicas, codigo y texto web nuevo).

Su relevancia es principalmente de investigacion: permite analizar curvas de aprendizaje, comparar checkpoints intermedios frente a la version 1.09 y auditar el proceso de entrenamiento con pesos byte-identicos a los evaluados por el panel de evaluacion del autor. La licencia es Apache-2.0 y los datos de entrenamiento se declaran libres de material no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (definida en `train_gpt_ref_r23.py`); detalles internos de capas y atencion no disponibles |
| Parametros totales | 1.073.912.851 (float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se mencionan versiones cuantizadas) |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), mas `config.json`, `tokenizer.json`, `load_slayer.py`, `train_gpt_ref_r23.py` y `SHA256SUMS` por checkpoint |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo de aproximadamente 1,07 mil millones de parametros, con tokenizador de 32.768 tokens (id 0 reservado para end-of-text). El codigo de modelo y carga (`load_slayer.py`, `train_gpt_ref_r23.py`) es el mismo que en los paquetes 1.06-1.08, lo que sugiere continuidad arquitectonica entre versiones. No se proporcionan detalles sobre numero de capas, dimensiones de atencion, uso de atencion lineal o mecanismos de decodificacion especulativa.

El entrenamiento de 1.10 parte de los pesos de Slayer1B 1.09 en el update 95.000. Cada update consume 1.048.576 tokens. La parte 1 (updates 1-9.530) uso unos 10.000 millones de tokens en polaco e ingles; la parte 2 (updates 9.531-21.450) usa unos 12.500 millones de tokens con un 70% de ingles y un 30% de polaco, incluyendo matematicas, codigo y texto web nuevo en ambos idiomas. En la parte 2 ningun documento de entrenamiento se usa mas de dos veces en todo el historial. No se menciona RLHF, DPO ni ajuste por instrucciones: son pesos de modelo base para completar texto.

## Capacidades

- Generacion de texto por completado (modelo base, no chat ni instrucciones).
- Capacidades multilingues limitadas a polaco e ingles.
- Razonamiento y matematicas: la parte 2 del entrenamiento incluye datos de matematicas, aunque no hay benchmarks publicados en esta ficha.
- Generacion de codigo: la parte 2 incluye datos de codigo, sin resultados de evaluacion disponibles aqui.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking), vision o audio: no disponible.
- Evaluacion reproducible por checkpoint: cada carpeta contiene pesos byte-identicos a los puntuados por el panel de evaluacion del autor.

## Casos de uso

- Investigacion de curvas de aprendizaje: cargar checkpoints sucesivos (`step-00953`, `step-01906`, ...) y medir la evolucion de la perdida y de tareas de evaluacion en un mismo eje de updates, usando el codigo `load_slayer.py` incluido.
- Auditoria de entrenamiento: verificar con `SHA256SUMS` y el SHA-256 registrado en `config.json` que los pesos corresponden al checkpoint de entrenamiento exportado, para reproducir resultados del panel de evaluacion.
- Estudio de mezcla de datos: comparar checkpoints de la parte 1 (polaco e ingles) con los de la parte 2 (70% ingles, 30% polaco con matematicas y codigo) para analizar el efecto de la composicion del dataset.
- Analisis de contaminacion y repeticion: aprovechar la garantia de que en la parte 2 ningun documento se usa mas de dos veces para estudiar memorizacion y sobreajuste en checkpoints intermedios.
- Experimentos de continuacion de preentrenamiento: partir de un checkpoint intermedio (por ejemplo `step-09530`) como inicializacion para fine-tuning o entrenamiento adicional en dominios concretos.
- Evaluacion de tokenizador y modelos pequenos: usar el tokenizador de 32.768 tokens y el modelo de 1,07B en float32 como referencia en estudios comparativos de modelos pequenos multilingues.
- Completado de texto en polaco e ingles en entornos de investigacion: tareas de text completion con el modelo base, sin expectativas de seguir instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tabla de resultados por checkpoint en el Space de Slayer1B (seccion "1.10 checkpoint by checkpoint") y a las curvas de perdida y evaluacion en Track, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4,3 GB solo para pesos (1,07B x 4 bytes), mas overhead de activaciones y KV cache; en la practica, entre 5 y 6 GB en float32.
- Si se convirtiera a cuantizaciones de 16 bits o 8 bits, el peso bajaria a unos 2,1 GB o 1,1 GB respectivamente, pero no se publican versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float32 (RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100). El modelo cabe en GPU de consumo.
- El ejemplo de la model card carga el modelo en CPU en modo eval, lo que indica que la inferencia en CPU es viable para pruebas.
- Opciones de despliegue: el paquete incluye `load_slayer.py` para PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas directas en la informacion disponible. Como referencia estructural, el propio autor compara cada checkpoint con Slayer1B 1.09 en el update 95.000 sobre las mismas preguntas (tabla en el Space de Slayer1B), pero los valores no estan en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Slayer1B 1.10 (checkpoints) | 1,07B | no disponible | Apache-2.0 | Hugging Face (repo de checkpoints) |
| Slayer1B 1.09 | no disponible | no disponible | no disponible | Hugging Face (referencia del autor) |
| Slayer1B 1.10 (modelo final) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Son pesos de modelo base para completar texto: no siguen instrucciones ni mantienen conversaciones de chat.
- El entrenamiento esta en progreso: la parte 2 se estaba entrenando en el momento de la publicacion (objetivo update 21.450) y los checkpoints se anaden de forma incremental.
- Cobertura linguistica limitada a polaco e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto no documentada en la informacion disponible, lo que impide planificar tareas de contexto largo.
- Riesgo de alucinacion propio de un modelo base de 1,07B sin ajuste por instrucciones ni RLHF.
- Sesgos desconocidos: no se documentan analisis de sesgo en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el autor declara que los datos de entrenamiento no contienen material no comercial; conviene revisar las fuentes y licencias en Slayer1B-Dataset antes de usos comerciales.
- Los checkpoints de la parte 2 registran en `config.json` el update contado desde el inicio de la parte 2 (por ejemplo `step-10722` tiene `"step": 1192`), lo que puede inducir a confusion si no se tiene en cuenta.
- El repositorio ocupa 85,9 GB por acumulacion de checkpoints en float32; descargar el repo completo no es necesario si solo se quiere un checkpoint.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints
- Modelo Slayer1B 1.10: https://huggingface.co/SlayerLab/Slayer1B-1.10
- Dataset: https://huggingface.co/datasets/SlayerLab/Slayer1B-Dataset
- Space con resultados por checkpoint: https://huggingface.co/spaces/SlayerLab/Slayer1B
- Run de entrenamiento en Track: https://track.fabryka.ai/run/8f40100b-93b7-588b-9cdc-12ee6f1e0a70
