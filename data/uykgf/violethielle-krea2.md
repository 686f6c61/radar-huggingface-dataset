# uykgf/violethielle-krea2

## Resumen

violethielle-krea2 es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, publicado por el usuario uykgf en Hugging Face. El adaptador se entrena sobre el checkpoint Krea-2-Raw (la version no destilada del modelo base) y se ejecuta en inferencia sobre Krea-2-Turbo, el checkpoint destilado de 8 pasos que Krea distribuye para generacion rapida. El repositorio ocupa 0,8 GB y contiene pesos en formato safetensors, lo que es coherente con un LoRA de rango bajo y no con un modelo completo.

El proposito del adaptador es inyectar un concepto o estilo concreto, activado mediante el token disparador `TOK`, en el pipeline de generacion de Krea 2. Se trata, por tanto, de una personalizacion ligera y no de un modelo fundacional: no aporta capacidades nuevas por si mismo y depende por completo del modelo base Krea 2 para funcionar. Su interes practico esta en que demuestra el flujo de entrenamiento DreamBooth sobre Krea 2 con el trainer de diffusers y en que permite reutilizar la receta Turbo de 8 pasos sin classifier-free guidance.

La relevancia de esta ficha es acotada: el repositorio no incluye documentacion sustantiva (la model card es la plantilla autogenerada por el script de entrenamiento, con secciones TODO sin completar), no declara idiomas soportados, no publica benchmarks y no registra descargas ni likes en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen Krea 2; arquitectura interna del base no disponible |
| Parametros totales | no disponible (el repo pesa 0,8 GB, compatible con un adaptador LoRA, no con un modelo completo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; la model card solo muestra carga en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con DreamBooth sobre el checkpoint Krea-2-Raw, usando el trainer oficial de Krea 2 en diffusers (ejemplo `dreambooth/README_krea2.md`). El modelo base se distribuye en dos variantes: RAW, el modelo no destilado que se emplea para el ajuste fino, y Turbo, un checkpoint destilado de 8 pasos pensado para inferencia rapida y de alta calidad. La model card indica que los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo, de modo que el flujo recomendado es entrenar en RAW y desplegar en Turbo.

No se especifican en la informacion disponible el numero de pasos de entrenamiento, el tamano del dataset, la resolucion de las imagenes de entrenamiento, el rango del LoRA ni los hiperparametros empleados. La model card es la plantilla autogenerada por el script y conserva secciones sin completar (descripcion del dataset, limitaciones y sesgos, snippet de uso alternativo). No consta que se haya aplicado RLHF, DPO ni ninguna etapa de alineacion adicional; en un modelo de difusion de este tipo el ajuste se limita al objetivo de denoising.

La innovacion tecnica relevante no esta en el adaptador sino en el modelo base: la receta Turbo de 8 pasos con `guidance_scale=0.0` (sin classifier-free guidance), que reduce el coste de inferencia de forma sustancial frente a un muestreo estandar de decenas de pasos. El adaptador hereda esa receta tal cual.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token disparador `TOK`, que activa el concepto o estilo aprendido por el LoRA.
- Personalizacion de un concepto concreto (sujeto, objeto o estilo) sobre el modelo base Krea 2 mediante DreamBooth.
- Inferencia rapida en 8 pasos sobre Krea-2-Turbo sin classifier-free guidance.
- Composicion con otros adaptadores: la documentacion de diffusers referenciada permite ponderar, fusionar y combinar LoRA.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de difusion, no un modelo de lenguaje.
- Capacidades multilingues: no disponibles; la model card no documenta el soporte de prompts en distintos idiomas.

## Casos de uso

- Generacion de retratos o personajes consistentes: el LoRA fija la identidad de un sujeto bajo el token `TOK`, de modo que distintas semillas y prompts produzcan variaciones coherentes del mismo personaje para ilustracion o narrativa visual.
- Creacion de estilo de marca: entrenar el adaptador con un conjunto de referencias visuales de una marca permite generar material grafico (fondos, ilustraciones, banners) con una estetica homogenea sin reentrenar el modelo base.
- Prototipado rapido de concept art: gracias a la receta Turbo de 8 pasos, el ciclo de iteracion es corto y permite explorar decenas de variantes por concepto en una sola sesion.
- Aumento de datos sinteticos: generar imagenes de una clase concreta para ampliar un dataset de vision por computador cuando las imagenes reales son escasas, controlando el concepto mediante `TOK`.
- Pruebas de concepto de ajuste fino: sirve como referencia funcional del pipeline DreamBooth sobre Krea 2 con diffusers, util para equipos que quieran replicar el flujo con sus propios datos.
- Composicion de adaptadores en produccion creativa: al ser un LoRA estandar en safetensors, puede cargarse junto a otros adaptadores y ponderarse para mezclar estilos en un pipeline de generacion por lotes.
- Educacion y demostraciones: ejemplo minimo y reproducible de entrenamiento y despliegue de un LoRA sobre un modelo de difusion moderno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud de concepto) ni comparaciones con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este adaptador. El coste dominante es el del modelo base Krea-2-Turbo en bfloat16, que la model card carga directamente en GPU; el LoRA anade una huella marginal (repo de 0,8 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card solo muestra `.to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos del checkpoint Krea-2-Turbo, que no se detallan.
- Opciones de despliegue: diffusers con `Krea2Pipeline` (flujo documentado). No consta soporte verificado en vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion en la mayoria de los casos.
- Latencia y throughput: no disponibles. La receta de 8 pasos sin CFG reduce el numero de evaluaciones del modelo frente a un muestreo estandar, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores LoRA para Krea 2 ni metricas comparables, por lo que no es posible establecer una comparacion rigurosa de parametros, contexto, rendimiento o calidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uykgf/violethielle-krea2 | no disponible (LoRA) | no aplica | sin benchmarks | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y conserva secciones TODO sin completar: no documenta el dataset de entrenamiento, los sesgos ni las limitaciones del adaptador.
- Riesgo de sobreajuste al concepto: al ser un DreamBooth con token disparador, el LoRA puede degradar la diversidad de las imagenes o imponer el concepto incluso cuando el prompt no lo solicita.
- Dependencia total del modelo base: el adaptador no funciona de forma autonoma y su calidad esta acotada por Krea-2-Turbo.
- Sin datos de evaluacion: no hay benchmarks ni muestras de galeria publicadas, por lo que la calidad real del concepto aprendido no esta verificada.
- Idiomas no declarados: se desconoce si los prompts en castellano funcionan correctamente.
- Sin descargas ni likes registrados en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial esta condicionado por la licencia del modelo base Krea 2, que no se detalla en la informacion disponible y debe verificarse por separado.
- Posible contenido no deseado o sesgos heredados del dataset de entrenamiento del LoRA, no auditados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/uykgf/violethielle-krea2
- Modelo base RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Paper de DreamBooth: https://dreambooth.github.io/
- Trainer DreamBooth para Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
