# spyrojeff/cocotte-anima-lora

## Resumen

cocotte-anima-lora es un LoRA de personaje publicado por el usuario spyrojeff en Hugging Face. Se trata de un adaptador de bajo rango (LoRA) entrenado sobre el modelo base circlestone-labs/Anima, orientado a la generacion de imagenes de un peluche real ("cocotte") inspirado en el personaje Satono Diamond de la franquicia Uma Musume. El adaptador fija la textura de peluche mate y la forma de la cara del personaje, mientras que la ropa se controla mediante sufijos de prompt intercambiables.

El modelo resuelve un problema concreto de consistencia visual: mantener la identidad de un objeto fisico (un peluche fotografiado) en generaciones de imagen de estilo anime, con capacidad de cambiar el atuendo sin perder la textura ni el rostro. Se entreno con 39 imagenes y 1872 pasos usando sd-scripts (`lora_anima`), con dimension 16 y alpha 16, sobre el checkpoint `anima_baseV10` en ComfyUI.

Es relevante para quienes trabajan con LoRAs de personaje y objetos en pipelines de difusion, porque documenta de forma detallada el proceso de entrenamiento, la configuracion TOML, el barrido de intensidades y la validacion de intercambio de ropa. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (base circlestone-labs/Anima) |
| Parametros totales | no disponible (adaptador de rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16 durante entrenamiento) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (`cocotte_anima_v5.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de difusion entrenado exclusivamente sobre el UNet (`unet only`), con dimension 16, alpha 16, learning rate 1e-4, optimizador AdamW8bit, scheduler constant, timestep sigmoid, flow shift 1.0 y precision bf16 con gradient checkpointing. Se usaron latents y cache de text encoder, semilla 1337 y 12 epocas con guardado cada 4. El dataset consta de 39 imagenes a resolucion 1024x1024 con bucket 512-1536, repeats 4, lo que da 1872 pasos de entrenamiento.

La innovacion metodologica esta en la composicion del dataset y la gramatica de captions: 33 fotos reales recaptionadas preservando escena e iluminacion pero sustituyendo ropa e identidad, mas 6 fotos originales del peluche como anclas de textura y composicion. Las captions siguen cuatro bloques: trigger `cocotte`, tres tokens de textura, once tokens de forma de cara y un sufijo de escena mas ropa. El entrenamiento se orquestó con un sistema de hid-off de GPU que descarga el modelo gateway antes de entrenar y lo recarga despues, con reintentos ante errores 409.

## Capacidades

- Generacion de imagenes de personaje consistente: reproduce la textura de peluche mate, costuras bordadas, pelo corto y forma de cara redondeada del peluche cocotte.
- Intercambio de atuendo mediante sufijos de prompt: vestimenta estandar, atuendo artistico y delantal de barista, manteniendo identidad y textura.
- Control de poses y fondos: las poses y escenas se especifican en el bloque de escena (`forest background`, `sea and beach background`).
- Fijacion de rasgos faciales: ojos separados, boca pequena, pelo castano corto, orejas de caballo, marca de diamante blanca en la frente, ojos ambar, rubor rosado y cicatriz en la mejilla.
- Soporte de prompt negativo recomendado: `worst quality, low quality, score_1, score_2, score_3, blurry, jpeg artifacts, sepia, purple ribbon, drooping ears`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no de texto.

## Casos de uso

- Generacion de arte de personaje para fan art: el LoRA produce imagenes del peluche cocotte en distintos entornos (bosque, playa, escritorio) manteniendo la identidad visual, adecuado para ilustradores que necesitan consistencia entre piezas.
- Creacion de variantes de vestuario: cambiando el sufijo de ropa en el prompt se obtienen versiones con vestimenta estandar, artistica o de barista sin reentrenar, util para merchandising o bocetos de producto.
- Prototipado de lineas de peluches: permite visualizar como quedaria un personaje fisico en distintos atuendos y poses antes de fabricarlo, con textura de peluche realista.
- Ilustracion para narrativa o comic: genera escenas coherentes del personaje en multiples poses y fondos, aprovechando el barrido de 12 poses documentado en la galeria.
- Pruebas de concepto en pipelines ComfyUI: sirve como ejemplo de integracion de LoRA de personaje con `LoraLoaderModelOnly` a intensidad 1.0 o 0.85, util para aprender el flujo de trabajo.
- Generacion de material promocional de un personaje: produce imagenes de calidad amateur con poca profundidad de campo y luz calida, adecuadas para publicaciones en redes o fichas de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas medias de entrenamiento por version: v4 con 0,0845, v5 con 0,0795 (version desplegada) y v6 con 0,0794 (descartada). No hay metricas objetivas de calidad de imagen ni comparaciones numericas con otros LoRAs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Anima y de la resolucion. El LoRA en si ocupa muy poco (repositorio de 0,1 GB).
- GPU recomendadas: no especificadas en la model card. El entrenamiento se realizo en ComfyUI con `python_embeded`, sin detallar GPU.
- Cabe en GPU consumer: probablemente si, al ser un adaptador LoRA sobre un modelo de difusion, pero no se confirma en la informacion.
- Opciones de despliegue: ComfyUI con `UNETLoader(anima_baseV10)` seguido de `LoraLoaderModelOnly(cocotte_anima_v5.safetensors, 1.0)`. No se mencionan vLLM, llama.cpp ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRAs de personaje comparables ni datos de rendimiento que permitan una comparacion objetiva.

## Limitaciones y advertencias

- El LoRA esta especializado en un unico personaje (peluche cocotte); no generaliza a otros sujetos.
- La calidad depende del modelo base circlestone-labs/Anima y de la version `anima_baseV10`; cambios en el base pueden degradar el resultado.
- El idioma declarado es coreano; las captions y prompts de ejemplo estan en coreano e ingles, lo que puede limitar su uso directo en otros idiomas.
- Riesgo de sobreajuste a las 39 imagenes de entrenamiento: poses y escenas fuera del dataset pueden producir artefactos.
- La version v6 fue descartada por el autor; solo v5 esta recomendada para uso.
- Licencia MIT permite uso comercial, pero el personaje esta inspirado en Satono Diamond (Uma Musume) y en fotografias con marcas `©2021 LIPOZAP` y `©2023 HYPERGRYPH`; el uso comercial del personaje puede tener restricciones adicionales de terceros.
- No hay garantias de calidad ni benchmarks publicados; el uso en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/spyrojeff/cocotte-anima-lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Repositorio sd-scripts (referenciado en la model card): no disponible como enlace directo en la informacion
- ComfyUI (entorno de uso): no disponible como enlace directo en la informacion
