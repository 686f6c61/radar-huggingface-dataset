# RunningHubAI/rh-krea2-087-2500-lora

## Resumen

rh-krea2-087-2500-lora es un adaptador LoRA de edicion de imagen (image edit) publicado por RunningHubAI bajo el identificador interno Krea2-Beauty087-Urban Socialite-2500. No se trata de un modelo de lenguaje, sino de un conjunto de pesos de ajuste fino (218 MiB) pensado para cargarse sobre el modelo base krea2 dentro de entornos ComfyUI o de la propia plataforma RunningHub. El pipeline declarado es image-text-to-image, es decir, generacion y edicion de imagenes condicionada por texto e imagen de referencia.

El adaptador esta orientado a un estilo visual concreto, segun la propia model card: un LoRA de "belleza" centrado en la estetica de "urban socialite" o "dama urbana" (都市名媛 en el nombre original del fichero). El sufijo 2500 probablemente haga referencia al numero de pasos o muestras de entrenamiento, aunque este dato no se confirma en la informacion disponible.

La relevancia de este lanzamiento es limitada para el publico de desarrollo de IA generica: se trata de un peso auxiliar de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia explicita y sin documentacion tecnica sobre el dataset de entrenamiento, hiperparametros o resultados cualitativos. Es util unicamente para quien ya trabaje con el modelo base krea2 y quiera reproducir el estilo concreto que propone el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base krea2; arquitectura del base no disponible |
| Parametros totales | no disponible (pesos del adaptador: 218 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts probablemente en ingles y chino, no confirmado) |
| Licencia | no disponible; la model card remite a la licencia del proyecto original o upstream |
| Formato de pesos | safetensors (`Krea2-美女087-都市名媛-2500.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del adaptador mas alla de que es un LoRA de edicion de imagen ajustado a partir de krea2. No se especifican rango del adaptador, dimension de las matrices de bajo rango, capas objetivo ni estrategia de merging. Tampoco se documenta el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de regularizacion como LoRA con dropout o entrenamiento con captions automaticos.

El nombre del fichero sugiere un entrenamiento de 2500 pasos o muestras, pero es una inferencia no verificada. No hay informacion sobre learning rate, batch size, resolucion de entrenamiento ni sobre el scheduler utilizado. La unica referencia tecnica solida es que el adaptador se distribuye en formato safetensors y que esta pensado para cargarse en ComfyUI o en RunningHub.

## Capacidades

- Edicion de imagen condicionada por texto e imagen de referencia (image-text-to-image).
- Aplicacion de un estilo visual concreto ("urban socialite" / estetica de belleza) sobre el modelo base krea2.
- Integracion en flujos de ComfyUI mediante nodos de carga de LoRA.
- Ejecucion en la plataforma RunningHub, incluyendo su API.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes.
- No dispone de modo thinking, vision analitica ni audio.
- Capacidades multilingues no documentadas.

## Casos de uso

- Generacion de retratos de estilo urbano: cargando el LoRA sobre krea2 en ComfyUI, se puede condicionar la generacion con un prompt de retrato y obtener imagenes con la estetica "urban socialite" que el adaptador ha aprendido.
- Edicion de imagenes existentes con transferencia de estilo: usar una foto de referencia como entrada image-text-to-image y aplicar el LoRA para reestilizar el sujeto manteniendo la composicion.
- Prototipado de contenido para redes sociales: generar variaciones de retratos con una estetica coherente para campanas o mockups, siempre que se respete la licencia del modelo base.
- Pruebas de concepto en pipelines ComfyUI: validar flujos de trabajo que combinan un modelo base con adaptadores LoRA antes de escalar a produccion.
- Experimentacion artistica: explorar como un LoRA de nicho modifica el sesgo estetico del modelo base, util para investigacion sobre control de estilo en difusion.
- Automatizacion via API de RunningHub: desplegar el flujo en la nube de RunningHub para generar lotes de imagenes sin gestionar infraestructura propia, si el caso de uso encaja con sus terminos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende enteramente del modelo base krea2, cuyos requisitos no se documentan en la informacion proporcionada.
- El fichero del adaptador ocupa 218 MiB en disco, un tamano irrelevante frente al modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; dependera del modelo base y de la cuantizacion aplicada a este.
- Opciones de despliegue: ComfyUI (entorno nativo declarado), plataforma RunningHub y su API. No se confirma soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-krea2-087-2500-lora | LoRA de edicion de imagen sobre krea2 | no disponible (218 MiB) | no aplica | no disponible | Hugging Face, RunningHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores LoRA del mismo autor o de la misma categoria como para establecer una comparativa fiable.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay datos sobre dataset, hiperparametros, rango del LoRA ni evaluacion cualitativa.
- Licencia no disponible: la model card remite a la licencia del proyecto original (krea2), por lo que el uso comercial queda condicionado a los terminos de dicho modelo base, que no se detallan.
- Riesgo de sobreajuste al estilo: al ser un LoRA de nicho con nombre "Beauty087", es probable que reproduzca sesgos esteticos concretos y tenga poca generalizacion fuera de su dominio.
- Sesgos de representacion no documentados: no hay informacion sobre diversidad demografica en el dataset de entrenamiento.
- Dependencia estricta del modelo base krea2: no funciona de forma autonoma y su calidad depende de la version concreta del base utilizada.
- Sin metricas de rendimiento ni ejemplos de salida en la model card, lo que impide evaluar su calidad antes de descargarlo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- Posible contenido sensible: al tratarse de un LoRA de retratos de "belleza", conviene revisar las politicas de uso del modelo base y de la plataforma antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-krea2-087-2500-lora
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2128653369177808897
- Pagina del autor: https://www.runninghub.ai/user-center/2086779936668495874
- RunningHub (internacional): https://www.runninghub.ai
- RunningHub (China): https://www.runninghub.cn
- Documentacion de la API (ingles): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
