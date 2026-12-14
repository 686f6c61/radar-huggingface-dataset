# WUrbane/igsm-finetune-300m

## Resumen

`WUrbane/igsm-finetune-300m` es un repositorio de modelos de lenguaje de aproximadamente 300 millones de parametros, publicados por el usuario WUrbane como parte de un estudio comparativo de optimizadores de entrenamiento. El repositorio agrupa cuatro subcarpetas, cada una con un modelo completo afinado (fine-tuned) sobre la tarea sintetica iGSM (instruction-following Grade School Math), partiendo de modelos base preentrenados con AdamW o Muon (`OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`).

El interes del proyecto no reside en las capacidades practicas del modelo, sino en su valor como experimento controlado: cruza dos preentrenamientos (AdamW y Muon) con dos optimizadores de fine-tuning (AdamW y Muon) y varias tasas de aprendizaje, manteniendo constante la semilla de rotacion de bloques (`k0 / 20261023`) y el numero de pasos (682). Esto permite estudiar el efecto del optimizador en la fase de ajuste fino sobre un modelo pequeno y una tarea acotada.

Se trata de un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados, y con un tamano de repositorio de 8.0 GB que incluye los cuatro checkpoints en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de `AutoModelForCausalLM`); detalles internos no disponibles |
| Parametros totales | ~300 millones (segun el nombre del repositorio) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Variantes incluidas | 4 subcarpetas (A-adamw, A-muon, M-adamw, M-muon) |
| Precision de entrenamiento | tf32 |
| Hardware de entrenamiento | A100 |

## Arquitectura y entrenamiento

El modelo sigue la interfaz estandar de `AutoModelForCausalLM` de la libreria `transformers`, lo que implica una arquitectura transformer autorregresiva. La model card no detalla el numero de capas, dimensiones de atencion, tipo de normalizacion ni mecanismo de atencion empleado. El tamano declarado en el nombre del repositorio es de 300 millones de parametros.

El entrenamiento se estructura en dos fases. Primero, un preentrenamiento base realizado con AdamW o con Muon (`OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`). Despues, un fine-tuning de 682 pasos sobre la tarea iGSM, con rotacion de bloques identificada por la semilla `20261023` y el indice `k0`. Las cuatro variantes combinan:

- Base AdamW + fine-tuning AdamW, LR 3e-4 (`rrsurf-v5300m-A-adamw-lr3e-4-k0-o23`)
- Base AdamW + fine-tuning Muon, LR 1e-3 (`rrsurf-v5300m-A-muon-lr1e-3-k0-o23`)
- Base Muon + fine-tuning AdamW, LR 1e-5 (`rrsurf-v5300m-M-adamw-lr1e-5-k0-o23`)
- Base Muon + fine-tuning Muon, LR 1e-4 (`rrsurf-v5300m-M-muon-lr1e-4-k0-o23`)

Cada subcarpeta incluye su propia model card y un fichero `EXPORT.json` con hiperparametros, hashes y modelo base. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autorregresiva mediante la interfaz `AutoModelForCausalLM`.
- Resolucion de problemas matematicos de nivel escolar en el dominio sintetico iGSM, que es la tarea objetivo del fine-tuning.
- Seguimiento de instrucciones en el contexto de la tarea iGSM (instruction-following Grade School Math).
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; la tarea iGSM implica razonamiento aritmetico encadenado, pero no se documenta soporte de agentes.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Estudio comparativo de optimizadores: el repositorio permite reproducir y analizar el efecto de AdamW frente a Muon en la fase de fine-tuning sobre un modelo de 300M y una tarea sintetica controlada, manteniendo constantes semilla, pasos y precision (tf32).
- Investigacion sobre transferencia de preentrenamiento: comparar si un modelo base preentrenado con Muon se adapta mejor o peor a un fine-tuning con AdamW o Muon que uno preentrenado con AdamW.
- Reproduccion de experimentos academicos: los ficheros `EXPORT.json` con hiperparametros, hashes y modelo base permiten reconstruir exactamente las condiciones de cada variante.
- Evaluacion de tasas de aprendizaje en modelos pequenos: las cuatro variantes cubren LR de 1e-5, 1e-4, 3e-4 y 1e-3, lo que sirve para calibrar rangos de LR en fine-tuning de modelos de ~300M.
- Punto de partida para fine-tuning posterior en dominios matematicos: al estar afinado sobre iGSM, puede servir como inicializacion para tareas de aritmetica o razonamiento simbolico de baja complejidad.
- Docencia y formacion: el modelo es lo bastante pequeno para ejecutarse en hardware modesto y permite ilustrar el ciclo completo de preentrenamiento, fine-tuning y exportacion en `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 600 MB para los pesos de un modelo de 300M (2 bytes por parametro), mas el overhead de activaciones y cache KV.
- VRAM estimada en fp32: aproximadamente 1.2 GB solo para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede cargar el modelo en fp16; el entrenamiento se realizo en A100 con precision tf32.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: `transformers` (soporte nativo, con `subfolder` para seleccionar variante), y en principio cualquier runtime que cargue safetensors de `transformers` como vLLM o TGI; no se documenta soporte de GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de modelos comparables en la informacion proporcionada. Como referencia estructural, los modelos de ~300M de la familia GPT-2 (124M y 355M) o Qwen2.5-0.5B ocupan una categoria de tamano similar, pero no hay datos que permitan comparar rendimiento, contexto o licencia con `igsm-finetune-300m`.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `WUrbane/igsm-finetune-300m` | ~300M | no disponible | no disponible | Hugging Face, 4 variantes |
| GPT-2 (355M) | 355M | 1024 | MIT (segun publicacion original) | Amplia |
| Qwen2.5-0.5B | ~500M | 32K | Apache 2.0 (segun publicacion) | Amplia |

Los datos de GPT-2 y Qwen2.5-0.5B se incluyen solo como referencia de categoria; no provienen de la informacion proporcionada sobre este modelo y no se ha realizado comparacion de rendimiento.

## Limitaciones y advertencias

- Modelo de investigacion sin uso practico documentado: 0 descargas y 0 likes, sin model card detallada de capacidades.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados: se desconoce si el modelo maneja castellano u otros idiomas distintos del dominio de entrenamiento.
- Entrenado y afinado sobre una tarea sintetica (iGSM): es probable que su rendimiento fuera de ese dominio sea muy limitado.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 300M sin datos de benchmarks, la fiabilidad en generacion abierta es incierta.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar usos con ventanas largas.
- Sin datos de sesgos: no hay informacion sobre sesgos conocidos.
- Repositorio de 8.0 GB para cuatro checkpoints de 300M: el peso por checkpoint es mayor de lo esperado para safetensors en fp16, lo que sugiere posible almacenamiento en fp32 o inclusion de estados adicionales; conviene verificar antes de descargar.
- No se documenta soporte de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos sin `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/WUrbane/igsm-finetune-300m
- Modelos base referenciados en la model card: `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` (no se proporcionan URLs directas en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
