# weixinzq/change

## Resumen

`weixinzq/change` es un LoRA de personaje y aspecto (skin) entrenado sobre el modelo base de difusión de imagenes `circlestone-labs/Anima` (`anima-base-v1.0`). Reproduce a Chang'e en su aspecto "QiLing: Luoxingzhan (器灵·落星盏)" del videojuego *Honor of Kings* (王者荣耀), a partir de 25 imagenes oficiales de alta resolucion (splash art, CG promocionales, renders 2K multiangulo y cambios de angulo en 2.5D).

El adaptador se publica como un unico archivo safetensors con rango 32 en bf16 y ocupa 0,7 GB en el repositorio, lo que incluye checkpoints intermedios y renderes de comparacion. Es relevante para quien necesite fijar de forma fiable la geometria de vestuario y tocado de un personaje concreto sin contaminar el estilo artistico: el autor etiqueto explicitamente los renders 3D como `3d, game cg` para permitir desacoplar estilo 2D anime mediante prompt negativo.

El modelo no incluye datos de pipeline, licencia ni idiomas en su model card, y no tiene descargas ni likes en el momento de la consulta. Se trata, por tanto, de un adaptador de nicho orientado a generacion de imagenes de personajes de videojuego, no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base de difusion de imagenes (Anima, `circlestone-labs/Anima`) |
| Parametros totales | No disponible (LoRA con `rank=32` sobre el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; adaptador almacenado en bf16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 en precision bf16 acoplado al backbone `anima-base-v1.0`. El entrenamiento se realizo sobre 25 imagenes curadas visualmente y anotadas a mano, con resolucion 1024, durante 600 pasos con `batch_size=2` (50 epocas) y guardado cada 120 pasos. Se empleo el optimizador `adamw_optimi`, `lr=3.0e-5`, `warmup_steps=40`, `weight_decay=0.01` y `caption_dropout=0.05`, con `llm_adapter_lr=0` (el adaptador del codificador de texto permanece congelado).

La innovacion tecnica principal es el desacoplamiento de estilo: los renders 3D de lobby y showcase se etiquetaron con `3d, game cg` durante el entrenamiento, de modo que incluir `3d, photorealistic` en el prompt negativo fuerza una salida de estilo CG anime 2D sin perder la geometria del vestuario, el peinado y los adornos. Segun el autor, no se produjeron eventos NaN en los 600 pasos.

## Capacidades

- Generacion de imagenes de personaje: reproduce el aspecto QiLing Luoxingzhan de Chang'e con el trigger `change_luoxingzhan`.
- Fidelidad de vestuario: pelo blanco largo con moño, horquilla dorada, adorno de porcelana, ojos azules, vestido blanco y azul oscuro con mangas asimetricas y translucidas y ribetes dorados.
- Desacoplamiento de estilo 2D/3D mediante prompt negativo (`3d, photorealistic`).
- Cambios de angulo y encuadre: el dataset incluye vistas frontales, traseras, sentada, flotando y primeros planos 2K.
- Generacion de escenas con entorno: el prompt de ejemplo incluye `starry water`.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Produccion de fan art de personajes: con el trigger `change_luoxingzhan` y `3d, photorealistic` en el negativo se obtienen ilustraciones 2D anime consistentes del aspecto concreto sin necesidad de describir todo el vestuario.
- Referencias de diseño de vestuario: las vistas multiangulo del dataset permiten generar turnarounds y estudios de detalle del atuendo para modelado 3D o cosplay.
- Creacion de material promocional para comunidades de *Honor of Kings*: ilustraciones tematicas con entorno acuatico estrellado (`starry water`) para banners y posts.
- Fondos de pantalla y avatares: el adaptador admite primeros planos a 1024 px con calidad de "masterpiece, best quality".
- Iteracion controlada por paso: los checkpoints intermedios (120, 240, 360, 480 y 600) permiten elegir entre mayor estilizacion anime o mayor fijacion del vestuario, con renderes de comparacion incluidos en `samples/`.
- Integracion en pipelines de generacion por lotes con ComfyUI o Automatic1111: el archivo `.safetensors` se carga como LoRA estandar sobre el modelo base Anima y permite aplicar un peso de adaptador ajustable por prompt.
- Prototipado de variantes de personaje: combinando el LoRA con prompts de estilo se pueden explorar variaciones de iluminacion y composicion manteniendo la identidad del traje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica. Depende del backbone Anima y de la resolucion; el adaptador en si solo ocupa 0,7 GB en el repositorio (incluyendo checkpoints intermedios y muestras).
- GPU recomendadas: no disponible. Al entrenarse a 1024 px, la inferencia se beneficia de GPU con al menos 12-16 GB de VRAM en precision bf16 o fp16, aunque el dato no lo confirma el autor.
- GPU consumer: no confirmado; el tamano del adaptador es compatible con cualquier GPU que pueda ejecutar el modelo base Anima a 1024 px.
- Opciones de despliegue: carga como LoRA en pipelines de difusion que soporten safetensors (por ejemplo ComfyUI o Automatic1111, segun lo habitual para Anima; no confirmado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se ha proporcionado informacion sobre otros LoRA de personajes de *Honor of Kings* sobre Anima ni sobre sus resultados comparativos.

## Limitaciones y advertencias

- Dataset reducido: solo 25 imagenes, lo que limita la diversidad de poses, expresiones e iluminaciones y aumenta el riesgo de sobreajuste a las composiciones de entrenamiento.
- Fuerte dependencia del trigger: sin `change_luoxingzhan` es probable que el vestuario y los adornos no aparezcan de forma fiable.
- Alucinacion visual: como cualquier modelo de difusion, puede generar anatomias incorrectas, manos defectuosas o detalles de vestuario incoherentes; el autor recomienda incluir `bad anatomy, bad hands` en el negativo.
- Fuga de estilo 3D: si no se penaliza `3d, photorealistic` en el negativo, las salidas pueden adoptar el aspecto de render de lobby, ya presente en el dataset.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial no esta autorizado de forma explicita y conviene consultar con el autor. Tampoco consta el estado de derechos sobre el personaje de *Honor of Kings*, que pertenece a Tencent.
- Idiomas no declarados y sin soporte de texto: no apto para tareas de lenguaje.
- Repositorio sin datos de pipeline declarados: la integracion debe verificarse manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weixinzq/change
- Modelo base: https://huggingface.co/circlestone-labs/Anima
