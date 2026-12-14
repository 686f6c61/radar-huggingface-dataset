# WUrbane/vartrace-multipass-300m

## Resumen

VarTrace multipass 300m es una coleccion de 16 modelos de lenguaje de aproximadamente 300 millones de parametros publicada por el usuario WUrbane en Hugging Face. No se trata de un unico modelo, sino de un experimento controlado de ajuste fino (fine-tuning) en el que se entrena la misma receta VarTrace v1 E1 durante 1, 2, 4 y 8 pasadas sobre el dataset, partiendo de modelos base preentrenados con dos optimizadores distintos (AdamW y Muon) y ajustando a su vez con AdamW o Muon.

El objetivo del artefacto es comparar el efecto combinado del optimizador de preentrenamiento y del optimizador de ajuste fino, asi como el numero de pasadas sobre los datos, manteniendo constante el resto de variables (semilla de orden 20261023, rotacion k0, precision de matmul tf32). Cada subcarpeta constituye un directorio de modelo completo con su propia model card y un fichero `EXPORT.json`.

Por su tamano (300M) y su naturaleza experimental, el modelo esta orientado a investigacion sobre dinamica de entrenamiento y optimizadores, no a despliegues de produccion. La informacion publica disponible es escasa: no consta licencia, idiomas, pipeline ni resultados de benchmarks, y el repositorio ocupa 32 GB al alojar las 16 variantes en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM, inferido de `AutoModelForCausalLM`); detalles no disponibles |
| Parametros totales | ~300 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Variantes incluidas | 16 subcarpetas (preentrenamiento AdamW/Muon x fine-tuning AdamW/Muon x 1/2/4/8 pasadas) |
| Precision de entrenamiento | tf32 (matmul) |
| Hardware de entrenamiento | A100 (1 y 2 pasadas), H200 (4 y 8 pasadas) |

## Arquitectura y entrenamiento

La model card describe un experimento de "multi-pass fine-tuning": se parte de modelos base preentrenados dentro del proyecto OptimizerStudy, identificados como `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`, y se aplica la misma receta VarTrace v1 E1 con distinto numero de pasadas (1, 2, 4 y 8) y distinto optimizador de ajuste (AdamW o Muon). El numero de pasos escala de forma proporcional: 682 pasos para 1 pasada, 1364 para 2, 2728 para 4 y 5456 para 8.

Los hiperparametros documentados incluyen el learning rate principal, que varia segun la combinacion: 1e-4 para ajuste con AdamW sobre base AdamW, 1e-3 para ajuste con Muon sobre base AdamW, 1e-5 para ajuste con AdamW sobre base Muon y 3e-4 para ajuste con Muon sobre base Muon. Todas las ejecuciones usan la semilla de orden 20261023 y la rotacion k0, con precision tf32 en las matmuls. No se detalla la composicion del dataset de ajuste, el numero de tokens totales, ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones arquitectonicas mas alla de la etiqueta generica de transformer causal.

## Capacidades

- Generacion de texto autoregresiva (causal language modeling) mediante `AutoModelForCausalLM`.
- Ajuste fino supervisado sobre una receta propietaria (VarTrace v1 E1); la naturaleza exacta de la tarea de ajuste no esta documentada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Al ser un modelo de 300M, su capacidad practica esta limitada a tareas acotadas de generacion y clasificacion, no a razonamiento complejo.

## Casos de uso

- Investigacion sobre optimizadores: comparar el efecto de AdamW frente a Muon en preentrenamiento y ajuste fino usando las 16 variantes como conjunto controlado, manteniendo fija la semilla y la rotacion.
- Estudio del sobreajuste por pasadas: analizar como evoluciona el comportamiento del modelo al pasar de 1 a 8 pasadas sobre los mismos datos, util para calibrar politicas de repeticion de datos.
- Reproducibilidad de experimentos: cada subcarpeta incluye `EXPORT.json` y model card propia, lo que permite reconstruir la configuracion exacta (pasos, learning rate, hardware) de cada ejecucion.
- Prototipado rapido de pipelines de ajuste fino: servir como banco de pruebas de bajo coste (300M) antes de escalar recetas a modelos mayores.
- Generacion de texto acotada en entornos de laboratorio: tareas de continuacion de texto o clasificacion simple donde no se requiere calidad de produccion.
- Docencia y formacion: ejemplo didactico de como estructurar un barrido factorial de hiperparametros (optimizador x pasadas) en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,6 GB solo para pesos (300M x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp32: aproximadamente 1,2 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para entrenamiento el autor uso A100 (1 y 2 pasadas) y H200 (4 y 8 pasadas).
- Cabe en GPU consumer: si, sin problema, incluso en GPUs de gama baja con 4-8 GB.
- Opciones de despliegue: `transformers` de forma nativa; al no publicarse pesos GGUF, llama.cpp y Ollama requeririan conversion previa. vLLM y TGI son compatibles en principio con arquitecturas transformer estandar, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VarTrace multipass 300m | ~300M | no disponible | no disponible | Hugging Face (16 variantes) | Artefacto experimental de investigacion sobre optimizadores |
| Qwen2.5-0.5B | ~500M | 32k (segun version) | Apache 2.0 (segun version) | Hugging Face | Modelo generalista con benchmarks publicados |
| SmolLM2-360M | ~360M | 8k (segun version) | Apache 2.0 (segun version) | Hugging Face | Modelo pequeno orientado a despliegue |
| GPT-2 small | ~124M | 1024 | MIT | Hugging Face | Referencia historica de modelos pequenos |

La comparacion con modelos generalistas es solo orientativa: VarTrace multipass 300m no publica benchmarks ni licencia, por lo que no es directamente comparable en calidad ni en condiciones de uso.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse un rendimiento equiparable a modelos generalistas del mismo tamano.
- Licencia no especificada: no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: se desconoce que lenguas cubre el ajuste fino.
- Contexto no documentado: no se puede planificar el uso en tareas de contexto largo.
- Sesgos desconocidos: al no detallarse el dataset de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinacion: inherente a los modelos de 300M, especialmente en tareas de conocimiento factual.
- Naturaleza experimental: es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte.
- Repositorio de 32 GB: aloja 16 variantes completas, lo que complica la descarga selectiva si no se usa `subfolder`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-multipass-300m
- Modelos base referenciados (prefijo `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`): no disponibles como enlaces directos en la informacion proporcionada.
- Paper, blog o repositorio del proyecto VarTrace: no disponible.
