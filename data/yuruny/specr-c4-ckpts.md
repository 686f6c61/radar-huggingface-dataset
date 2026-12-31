# yuruny/specr-c4-ckpts

## Resumen

`yuruny/specr-c4-ckpts` es una coleccion de checkpoints de ajuste supervisado (SFT) sobre el modelo base Qwen3-1.7B-Base, publicada por el usuario yuruny bajo licencia Apache 2.0. El repositorio no contiene un unico modelo, sino un conjunto de variantes organizadas en carpetas (`<run>/<checkpoint>`) que corresponden a distintos metodos de razonamiento especulativo aplicados a un mismo problema: demostrar el resultado de una posicion de Connect-4 a mitad de partida.

Cada checkpoint fue entrenado con las trazas generadas por su metodo correspondiente, escritas por un solver de referencia. El repositorio agrupa las variantes en tres niveles (Tier A, Tier B y Tier C) segun su uso en un borrador de articulo academico fechado el 12-22, e incluye baselines de fork-join, modelos adaptativos (ADAPT), hibridos especulativos (SPECN3CAP, SPEC), message passing (MP, MPLM) y referencias de un solo hilo. El interes actual radica en que documenta un estudio controlado de razonamiento paralelo y especulativo sobre un modelo pequeno de 1,7B parametros, con propagacion de checkpoints intermedios por epoca de entrenamiento.

El tamano total del repositorio es de 65,4 GB, lo que refleja la acumulacion de decenas de checkpoints en formato safetensors. No hay datos publicados de benchmarks ni de idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B-Base), con variantes de metodo de razonamiento especulativo |
| Parametros totales | 1,7B (modelo base Qwen3-1.7B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `generation_config.json`, tokenizer) |

## Arquitectura y entrenamiento

Los checkpoints se derivan todos de Qwen/Qwen3-1.7B-Base mediante ajuste supervisado. Cada carpeta corresponde a una ejecucion distinta identificada por el nombre de la run (por ejemplo `c4_a3m_ADAPT`, `c4_a3m_SPECN3CAP_dense`, `c4_a3m_MPVAB3`) y un checkpoint intermedio denotado como `pass_<epoca>`, donde el numero indica las epocas de entrenamiento en ese guardado. Cada variante se entreno con las trazas producidas por su propio metodo, que a su vez fueron escritas por un solver de referencia para el problema de Connect-4.

Los metodos representados incluyen baseline fork-join (FJFA, FJY8, FJF), modelo adaptativo que recibe "Workers: K" (ADAPT), hibrido de tres niveles (SPECN3CAP), hibrido de un nivel (SPEC, SPECL3), message passing puro (MPVAB3, MPLM) y un modelo de un solo hilo de referencia (SERIALM). Tambien hay una variante hibrida estimada (HYB12CAP) y un modelo de arranque para RL (MIX2GB). Cada ejecucion usa una unica semilla de entrenamiento, salvo las filas `seed2_*`, que corresponden a una segunda semilla. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Razonamiento sobre posiciones de Connect-4: demostrar el resultado (victoria, derrota o empate) de una posicion a mitad de partida.
- Razonamiento especulativo y paralelo: las variantes SPECN3CAP, SPEC y ADAPT implementan esquemas de especulacion y coordinacion entre "workers" mediante trazas estructuradas.
- Message passing entre subproblemas: las variantes MP y MPLM propagan mensajes entre ramas del razonamiento.
- Fork-join como patron de coordinacion: las variantes FJFA, FJY8 y FJF implementan una estrategia de fork-join con barrera de sincronizacion.
- Ejecucion en un solo hilo de referencia: la variante SERIALM sirve como linea base de comparacion.
- Contexto de modelo pequeno (1,7B) orientado a tareas acotadas de razonamiento, no a proposito general.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Investigacion academica sobre razonamiento paralelo y especulativo: los checkpoints permiten reproducir las tablas 3, 4, 5 y 6 del borrador del articulo y comparar ADAPT frente a fork-join o MP frente a MP+spec en el mismo problema.
- Validacion de metodos de especulacion en un dominio cerrado: usar Connect-4 como banco de pruebas deterministico para medir si la especulacion reduce el tiempo de pared frente al baseline fork-join.
- Estudio de escalado de fuerza de computo (K workers): las variantes ADAPT reciben el numero de workers como parametro, lo que permite evaluar el rendimiento en K=4 y K=16.
- Analisis de especulacion propia frente a especulacion aleatoria: SPECN3CAP admite estudiar el impacto de predicciones propias frente a aleatorias en el mismo dominio.
- Reproduccion de semilla: las filas `seed2_*` permiten verificar la variabilidad entre semillas de un mismo metodo (ADAPT, FJFA, FJY8, SPECN3CAP).
- Estudio de sensibilidad a la epoca de guardado: al propagarse multiples checkpoints por ejecucion, pueden compararse guardados tempranos y tardios para elegir el mejor punto de parada por validacion.
- Linea base para RL posterior: MIX2GB esta marcado como modelo de inicio para RL en la especificacion de "cuando especular", lo que sirve para lanzar experimentos de aprendizaje por refuerzo sobre la decision de especular.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe las variantes como "filas" y "lecturas" de tablas de un articulo, pero no incluye cifras de precision, tiempo de pared ni metricas por metodo.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1,7B parametros en FP16 ocupa aproximadamente 3,4 GB de pesos; en cuantizacion de 8 bits, en torno a 1,7 GB; en 4 bits, en torno a 1 GB. No se documentan cuantizaciones oficiales en el repositorio.
- GPU recomendadas: el modelo cabe sin dificultad en tarjetas de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para ejecuciones en lote o multiples checkpoints en paralelo.
- Despliegue: al no incluir cuantizaciones GGUF ni formatos de inferencia optimizada, la opcion directa es cargar los pesos safetensors con la libreria de transformadores de Qwen. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser safetensors de un modelo Qwen3 1,7B son candidatos tecnicos a conversion.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 65,4 GB por la acumulacion de checkpoints; conviene descargar solo las carpetas de los checkpoints que interesen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuruny/specr-c4-ckpts | 1,7B | no disponible | especulativo, paralelo, fork-join, MP, serial | Apache 2.0 | Hugging Face (yuruny) |
| Qwen/Qwen3-1.7B-Base | 1,7B | no disponible | proposito general, sin trazas especulativas | Apache 2.0 | Hugging Face |
| Modelos de Connect-4 con solver | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante en la informacion disponible es frente al propio Qwen3-1.7B-Base, del que derivan todos los checkpoints. No se documentan otros modelos comparables en el mismo dominio de razonamiento especulativo sobre Connect-4.

## Limitaciones y advertencias

- Dominio muy restringido: los checkpoints estan especializados en demostrar el resultado de posiciones de Connect-4 a mitad de partida; no deben usarse como modelos de proposito general.
- Sin datos de rendimiento publicados: la model card no incluye cifras de precision ni de tiempo de pared, por lo que la utilidad real de cada checkpoint no puede evaluarse sin reproducir los experimentos.
- Sin cuantizaciones ni formatos optimizados: solo se publican pesos safetensors, configuracion y tokenizer; no hay GGUF, AWQ ni otras variantes listas para produccion.
- Idiomas no declarados: aunque el modelo base Qwen3 soporta varios idiomas, la ficha no especifica el comportamiento multilingue de estos ajustes.
- Reproducibilidad parcial: las rutas de origen en `/opt/dlami/nvme/specr/` se borraron el 2026-12-31, de modo que la procedencia se conserva solo como metadatos en la model card.
- Estados de entrenamiento no incluidos: el aviso indica que no hay estado de optimizador ni de trainer, por lo que no se puede reanudar el entrenamiento directamente desde estos checkpoints.
- Semilla unica en la mayoria de variantes: la mayor parte de ejecuciones usan una sola semilla, lo que limita la inferencia estadistica salvo en las filas `seed2_*`.
- Descargas y likes nulos en el momento de la consulta: el repositorio es muy reciente (creado el 2026-12-31) y no muestra validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la especializacion en Connect-4 hace improbable que tenga aplicacion comercial directa.

## Enlaces

- Hugging Face: https://huggingface.co/yuruny/specr-c4-ckpts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Borrador de articulo 12-22 y demas referencias internas mencionadas en la model card: no disponibles como enlaces en la informacion proporcionada.
