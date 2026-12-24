# quantumcookie/UMA

## Resumen

UMA (Unified Motion-Action Modeling for Heterogeneous Robot Learning) es un transformer de 131 millones de parametros entrenables desarrollado por Cornell University que modela de forma conjunta el movimiento de los objetos (point flow en 3D) y las acciones del robot (posiciones del efector final) mediante un unico objetivo de flow matching enmascarado. El modelo resuelve el problema de entrenar politicas de manipulacion con datos heterogeneos: como el movimiento de los objetos es compartido entre robots y personas, UMA se preentrena con datos simulados, datos de robot real y videos de humanos etiquetados solo con flujo, sin necesidad de acciones.

En inferencia, el modelo se condiciona con un "motion prompt" (la trayectoria 3D deseada de unos pocos puntos sobre el objeto) o con una instruccion en lenguaje natural. A partir de una vista RGB-D, opcionalmente una imagen de muneca, y los ultimos 8 estados del efector final, predice los siguientes 8 objetivos del efector final a 15 Hz y el movimiento futuro de los puntos rastreados. Es relevante porque unifica el aprendizaje de tareas en robots con morfologias y datasets dispares, y se publica bajo licencia MIT con un checkpoint de preentrenamiento abierto.

La arquitectura combina el transformer de accion-movimiento con un codificador vision-lenguaje SigLIP 2 congelado (`google/siglip2-base-patch16-224`), cargado por separado. El repo de Hugging Face ocupa 1,0 GB e incluye los pesos entrenados y su media movil exponencial (EMA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con objetivo de flow matching enmascarado sobre movimiento 3D y acciones; codificador vision-lenguaje SigLIP 2 congelado |
| Parametros totales | 131M trainables; el archivo contiene pesos entrenados y EMA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto: observa los ultimos 8 estados del efector final y predice 8 pasos futuros; el numero de puntos rastreados y el prompt se describen en la model card sin detallar ventana de contexto extendida |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), `uma_pretrain.pt`; configuracion en `uma.yaml` |

## Arquitectura y entrenamiento

UMA es un transformer unico que predice simultaneamente el flujo de puntos 3D de los objetos y las acciones del efector final con un objetivo unico de masked flow matching. El codificador visual y de lenguaje es SigLIP 2 base patch16 224, congelado y cargado separadamente. Las entradas son una vista RGB-D, opcionalmente una imagen de muneca, los ultimos 8 estados del efector final, puntos 3D rastreados y un motion prompt (posiciones 3D del trayectoria deseada de unos puntos) o una instruccion en lenguaje natural. Las salidas son los siguientes 8 objetivos del efector final (posicion, rotacion 6D y gripper, a 15 Hz) y las posiciones futuras de los puntos rastreados (19 pasos y M puntos por muestra en la API de ejemplo).

El preentrenamiento usa una mezcla de datos simulados de robot (tareas Genesis DROID), datos de robot real (DROID y teleoperacion en laboratorio) y videos de humanos con flujo pero sin acciones (Xperience, HOI4D). Esta composicion permite que el modelo aprenda la dinamica del movimiento de objetos compartida entre robots y personas sin requerir etiquetas de accion en los videos humanos. El checkpoint publicado `uma_pretrain.pt` corresponde al modelo preentrenado antes de cualquier ajuste fino por tarea, y el archivo incluye tanto los pesos entrenados como su EMA, que es la opcion usada por defecto en inferencia (`use_ema=False` permite usar los pesos entrenados).

## Capacidades

- Manipulacion robotica guiada por movimiento 3D: prediccion de trayectorias de puntos de objeto (point flow) y de objetivos del efector final.
- Condicionamiento por motion prompt (trayectoria 3D de puntos) o por instruccion en lenguaje natural.
- Prediccion de acciones en 6D de rotacion mas gripper a 15 Hz para 8 pasos futuros.
- Entrada multimodal: RGB-D y opcionalmente imagen de muneca.
- Aprendizaje de flujo de objetos comun entre robots y humanos.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible (modelo especifico de robotica, no de proposito general).

## Casos de uso

- Manipulacion guiada por trayectoria: dado un motion prompt con las posiciones 3D deseadas de unos puntos clave del objeto, UMA genera los 8 siguientes objetivos del efector final a 15 Hz, util para tareas de colocacion precisa o transporte.
- Control por instruccion en lenguaje natural: introducir ordenes como "put the spatula into the utensil holder" y obtener la secuencia de acciones del efector final, adecuado para estaciones donde el operador da ordenes por texto.
- Reutilizacion de videos humanos para preentrenamiento: al modelar point flow sin necesidad de acciones, el checkpoint sirve de base para fine-tuning en configuraciones de robot con pocas trayectorias etiquetadas.
- Tareas de manipulacion con un solo punto de vista RGB-D: la entrada de una vista RGB-D mas muneca opcional simplifica el despliegue en brazos con camaras limitadas.
- Benchmark y evaluacion de politicas de flujo: el checkpoint preentrenado permite evaluar el modelo en tareas Genesis DROID y DROID antes de ajuste fino, como linea base reproducible.
- Investigacion en representaciones unificadas de accion y movimiento: base para experimentos sobre transferencia entre simulacion, robot real y video humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 131M parametros trainables; el archivo de pesos ocupa 1,0 GB, lo que permite inferencia en GPUs consumer con margen holgado (orden de pocos GB incluyendo el codificador SigLIP 2 congelado).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es candidata, aunque no se han publicado cifras de latencia ni throughput.
- Cabe en GPU consumer: si, segun el tamano de 131M parametros y el archivo de 1,0 GB (sin datos de latencia publicados).
- Opciones de despliegue: PyTorch (API `uma.inference.load_model` y `predict`); el codigo se instala desde el repositorio GitHub de UMA; soporte para vLLM, llama.cpp, Ollama o TGI: no disponible (modelo de robotica con objetivo de flow matching).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| UMA (quantumcookie) | 131M trainables | No aplica (8 estados historicos, 8 pasos futuros) | MIT | Checkpoint preentrenado en Hugging Face, codigo en GitHub |
| Otros modelos de manipulacion robotica | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se preentrena con datos de Genesis DROID, DROID, teleoperacion en laboratorio y videos Xperience y HOI4D; su cobertura puede estar sesgada hacia las tareas y entornos de esos datasets.
- Riesgo de errores de prediccion en trayectorias: al ser un modelo generativo con flow matching, la calidad de la accion depende de la observacion RGB-D y de los puntos rastreados; no hay datos publicados de tasas de exito.
- Limitaciones de idioma: no disponibles (las instrucciones en lenguaje natural pasan por SigLIP 2, cuyos idiomas no se detallan para esta tarea).
- Restricciones de licencia: MIT, uso comercial permitido con atribucion; el codigo de inferencia aun aparece como "release in progress" en la model card.
- Advertencia de produccion: el checkpoint es de preentrenamiento y no esta ajustado por tarea; los pesos por defecto usan la EMA (`use_ema=False` para los pesos entrenados). No se han publicado benchmarks ni estimaciones de latencia que permitan dimensionar un despliegue.
- Idiomas y cuantizaciones no disponibles: la model card no documenta cuantizaciones ni idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/quantumcookie/UMA
- Paper: https://arxiv.org/abs/2606.16917
- Proyecto: https://uma-manipulation.github.io
- Codigo: https://github.com/realquantumcookie/UMA
- Codificador vision-lenguaje: https://huggingface.co/google/siglip2-base-patch16-224
- Autor: https://www.quantumcookie.xyz/
- Coautores: https://cfeng16.github.io/, https://xuanchenlu.com/, https://andrewowens.com/, https://kuanfang.github.io/
