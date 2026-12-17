# rodders81/dovec

## Resumen

`rodders81/dovec` es un LoRA de tipo DreamBooth para el modelo de difusion de texto a imagen Krea 2, entrenado sobre el checkpoint base Krea 2 RAW y destinado a ser usado sobre Krea 2 Turbo. Lo publica el usuario rodders81 en Hugging Face bajo licencia Apache 2.0. El repositorio ocupa 0,8 GB y se distribuye en formato compatible con la libreria diffusers.

El adaptador ensena un unico concepto visual invocado mediante el token `DoveC`, de modo que el modelo base genere imagenes de ese sujeto en distintos escenarios descritos en el prompt. No es un modelo autonomo: requiere cargar primero Krea 2 Turbo (o RAW) y aplicar despues los pesos LoRA sobre el pipeline `Krea2Pipeline`.

Su relevancia es acotada: se trata de un adaptador personal de bajo perfil (0 descargas y 0 likes en el momento de la consulta), util como ejemplo de flujo DreamBooth-LoRA sobre Krea 2 y para quien necesite reproducir el concepto concreto `DoveC`. La informacion disponible no detalla el dataset de entrenamiento, los hiperparametros ni las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de texto a imagen Krea 2; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo 0,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos LoRA compatibles con diffusers (no se detalla el formato exacto de los ficheros) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de DreamBooth aplicado sobre Krea 2. La model card indica que se entreno sobre Krea 2 RAW y que las muestras publicadas se generaron con el LoRA aplicado sobre Krea 2 Turbo con 8 pasos de inferencia. El token disparador del concepto es `DoveC`, y los ejemplos muestran el sujeto en una mesa de madera en interior, sobre hierba en exterior y en primer plano contra un fondo liso.

No se proporcionan datos sobre el numero de imagenes del dataset, la resolucion de entrenamiento, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni si se aplicaron tecnicas como regularizacion por clase previa. Tampoco se documenta la arquitectura interna del modelo base Krea 2 (tipo de backbone, VAE, text encoder), por lo que esos datos deben consultarse en la ficha de `krea/Krea-2-Raw` y `krea/Krea-2-Turbo`.

## Capacidades

- Generacion de imagenes de texto a imagen mediante el pipeline `Krea2Pipeline` de diffusers, combinando el LoRA con el modelo base.
- Invocacion del concepto aprendido mediante el token `DoveC` incluido en el prompt.
- Generacion en pocos pasos: los ejemplos de la model card usan 8 pasos con `guidance_scale=0.0` sobre Krea 2 Turbo.
- Compatibilidad con prompts en ingles, segun los ejemplos publicados.
- No se documentan capacidades de edicion de imagen, inpainting, control de estructura, tool calling, agentes ni razonamiento multi-paso; son capacidades propias de modelos de lenguaje y no aplican a este adaptador.

## Casos de uso

- Generacion de imagenes de un sujeto concreto en distintos entornos: cargando Krea 2 Turbo con `Krea2Pipeline` y aplicando el LoRA, se puede pedir el sujeto `DoveC` en interior, exterior o primer plano cambiando solo el prompt, como muestran los tres ejemplos de la model card.
- Prototipado de flujos DreamBooth-LoRA sobre Krea 2: el repositorio sirve como referencia reproducible del codigo de carga (`load_lora_weights`) y de los parametros de inferencia (8 pasos, `guidance_scale=0.0`) para quien quiera entrenar sus propios adaptadores sobre esta familia.
- Pruebas de integracion en pipelines de diffusers: permite validar que el entorno tiene instalada una version de diffusers con `Krea2Pipeline` y que la carga de pesos LoRA funciona correctamente antes de desplegar adaptadores propios.
- Generacion de variaciones de un personaje o mascota para material de marketing: el token `DoveC` actua como identificador estable del concepto, lo que facilita mantener consistencia entre imagenes generadas en lotes.
- Creacion de conjuntos de imagenes de contexto para ilustracion o storyboards: combinando el LoRA con prompts descriptivos de escena se obtienen vistas del mismo sujeto en localizaciones distintas sin reentrenar.
- Evaluacion comparativa de adaptadores: al ser un LoRA pequeno y con licencia Apache 2.0, puede usarse como caso de prueba para medir tiempos de carga, consumo de VRAM y fidelidad al concepto frente a otros LoRA del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres imagenes de muestra generadas con Krea 2 Turbo a 8 pasos y `guidance_scale=0.0`; no hay metricas cuantitativas como FID, CLIP score ni evaluaciones de fidelidad al concepto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA en si; depende del modelo base Krea 2 Turbo, cuyos requisitos no se detallan en la informacion proporcionada. El repositorio del adaptador ocupa 0,8 GB en disco.
- GPU recomendadas: no disponible. La model card no especifica GPU; el ejemplo de codigo usa `torch.bfloat16` y `.to("cuda")`, lo que implica una GPU CUDA con soporte de bfloat16.
- Cabe en GPU de consumo: no se puede confirmar con los datos disponibles; depende del checkpoint base Krea 2 Turbo.
- Opciones de despliegue: la unica via documentada es diffusers con `Krea2Pipeline` y `load_lora_weights`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput estimados: no disponibles. Solo se indica que las muestras se generaron con 8 pasos de inferencia.

## Comparativa con modelos similares

No se dispone de datos de otros LoRA de DreamBooth para Krea 2 en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Tipo | Modelo base | Licencia | Datos clave |
|---|---|---|---|---|
| rodders81/dovec | LoRA DreamBooth | krea/Krea-2-Raw (uso sobre Krea-2-Turbo) | Apache 2.0 | 0,8 GB, token `DoveC`, 0 descargas |
| krea/Krea-2-Raw | Modelo base de difusion | no aplica | no disponible en la informacion | Checkpoint completo; specs no disponibles |
| krea/Krea-2-Turbo | Modelo base de difusion | no aplica | no disponible en la informacion | Usado en las muestras a 8 pasos y `guidance_scale=0.0` |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: no funciona sin cargar previamente Krea 2 Turbo o Krea 2 RAW en el pipeline.
- El concepto aprendido esta ligado al token `DoveC`; sin ese token en el prompt el adaptador no activa el sujeto.
- No hay informacion sobre el dataset de entrenamiento, por lo que se desconocen sesgos, posibles sobreajustes y la fidelidad real al concepto original.
- Riesgo de alucinacion visual y de artefactos propio de los modelos de difusion: no se han publicado evaluaciones de calidad ni de consistencia.
- Solo se documentan prompts en ingles; el comportamiento con prompts en castellano no esta verificado.
- La licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Krea 2, que no se detalla en la informacion proporcionada; conviene revisarla antes de desplegar en produccion.
- El repositorio no tiene descargas ni likes, y no hay evidencia de mantenimiento ni de soporte por parte del autor.
- No se especifican versiones minimas de diffusers ni de PyTorch necesarias para `Krea2Pipeline`.

## Enlaces

- Hugging Face: https://huggingface.co/rodders81/dovec
- Modelo base (RAW): https://huggingface.co/krea/Krea-2-Raw
- Modelo base (Turbo, referenciado en el ejemplo de codigo): https://huggingface.co/krea/Krea-2-Turbo
