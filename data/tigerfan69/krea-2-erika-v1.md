# TigerFan69/Krea-2-Erika-v1

## Resumen

Krea-2-Erika-v1 es un adaptador LoRA de personaje para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario TigerFan69 bajo el seudonimo de creador independiente. No se trata de un modelo base, sino de un conjunto de pesos de adaptacion de 228,6 MB (512 tensores en fp16) que se carga sobre el checkpoint Krea-2-Raw de la organizacion krea para generar retratos y escenas de un personaje ficticio original llamado Erika. El repositorio de Hugging Face ocupa 0,4 GB e incluye unicamente los pesos y documentacion neutra, sin imagenes de entrenamiento ni previsualizaciones generadas.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, publicado el 24 de octubre de 2026 y actualizado el 30 de octubre del mismo ano. Su interes tecnico reside en documentar el ecosistema de LoRAs de personaje sobre Krea 2, un modelo de difusion que exige flujos de trabajo especificos en ComfyUI y que no es compatible con los pipelines de FLUX.1. La model card sincroniza la version v4.1 del listado de Civitai (ID de version 3437055) con el archivo alojado en Hugging Face, identificado por el SHA-256 `a6cb3b8a451c8ce5624d91efe10fdb0f9ec19b4b75bfa843b64d6fa34cbd9e40`.

El adaptador esta entrenado durante 3.000 pasos hasta la epoca 124, segun los metadatos de safetensors, y emplea el disparador de activacion `erikachar`. El autor reporta mejores resultados en fuerzas de 1,25 o 1,3, aunque advierte que son observaciones especificas de su flujo de trabajo y no una garantia entre checkpoints. La licencia es la Krea 2 Community License, que restringe el uso comercial y prohibe la venta de modelos o fusiones derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Krea 2 |
| Parametros totales | no disponible (228.587.240 bytes en 512 tensores fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp16) |
| Idiomas soportados | en |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors |
| Modelo base | krea/Krea-2-Raw (relacion: adapter) |
| Disparador de activacion | `erikachar` |
| Pasos de entrenamiento | 3.000 (epoca 124, segun metadatos) |
| Fuerza recomendada | 1,25 o 1,3 (observacion del autor, no garantizada) |
| SHA-256 | a6cb3b8a451c8ce5624d91efe10fdb0f9ec19b4b75bfa843b64d6fa34cbd9e40 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre Krea-2-Raw, un modelo de difusion texto-a-imagen. Los metadatos del archivo safetensors confirman 512 tensores en fp16 con un total de 228.587.240 bytes, entrenados durante 3.000 pasos hasta la epoca 124. No se especifica en la informacion disponible el rango del LoRA, las capas objetivo ni la composicion del dataset de entrenamiento; tampoco se documenta si se emplearon tecnicas de regularizacion, captions automaticos o aumento de datos. El autor indica explicitamente que el paquete no incluye imagenes de entrenamiento ni previsualizaciones generadas.

La innovacion tecnica destacable es de proceso, no de arquitectura: la model card sincroniza la version v4.1 del listado de Civitai con el archivo alojado en Hugging Face y verifica que los bytes originales coincidian con el SHA-256 publicado por Civitai antes del empaquetado, sin alterar los pesos. El adaptador requiere obtener por separado el modelo base Krea-2-Raw y su text encoder y VAE correspondientes, cada uno bajo sus propios terminos. La carga se realiza en `ComfyUI/models/loras/` mediante un cargador de LoRA compatible con Krea 2; el autor advierte que no debe sustituirse por un flujo de trabajo de FLUX.1.

## Capacidades

- Generacion de retratos y escenas de un personaje ficticio original (Erika) sobre el modelo base Krea 2, mediante el disparador `erikachar`.
- Control de identidad del personaje a traves de la fuerza del LoRA, con valores de referencia de 1,25 o 1,3 reportados por el autor.
- Integracion en flujos de trabajo de ComfyUI mediante cargadores de LoRA compatibles con Krea 2.
- Generacion texto-a-imagen en ingles (unico idioma declarado en las etiquetas).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de difusion, no un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.
- No incluye capacidades multilingues mas alla del ingles.

## Casos de uso

- Retratos de personaje consistentes: el LoRA permite mantener la identidad de Erika a lo largo de una serie de imagenes variando prompts y semillas, util para narrativa visual o webcomics con un elenco fijo.
- Ilustracion de ficcion: generacion de escenas del personaje en distintos entornos y poses para acompanar relatos o material promocional de proyectos creativos independientes.
- Prototipado de personajes para videojuegos o rol: generacion rapida de conceptos visuales de un personaje antes de encargar arte final a un ilustrador.
- Exploracion de estilos sobre un personaje fijo: al fijar el disparador y variar el prompt de estilo, se pueden comparar resultados entre checkpoints y fuerzas de LoRA para estudiar la sensibilidad del adaptador.
- Pruebas de reproducibilidad de adaptadores: el SHA-256 verificado y los metadatos de entrenamiento permiten auditar que el archivo cargado coincide con el publicado en Civitai, util en pipelines de validacion de assets.
- Material para comunidades de creacion: publicacion de variaciones del personaje en plataformas como Civitai, siempre respetando la licencia comunitaria y la atribucion a TigerFan69.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se realizo ninguna generacion nueva ni benchmark de calidad para esta sincronizacion, y que las observaciones de fuerza (1,25 o 1,3) son especificas del flujo de trabajo y no una garantia entre checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador en si ocupa 228,6 MB, pero el consumo dominante corresponde al modelo base Krea-2-Raw, su text encoder y su VAE, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende de los requisitos del modelo base Krea-2-Raw.
- Opciones de despliegue: ComfyUI con un cargador de LoRA compatible con Krea 2. El autor advierte de no usar flujos de trabajo de FLUX.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Erika-v1 (TigerFan69) | LoRA de personaje sobre Krea-2-Raw | 228,6 MB en 512 tensores fp16 | no aplica | krea-2-community-license | Hugging Face y Civitai, 0 descargas |
| Krea-2-Raw (krea) | Modelo base de difusion texto-a-imagen | no disponible | no aplica | krea-2-community-license | Hugging Face |
| LoRAs de personaje para FLUX.1 | Adaptadores de personaje sobre FLUX.1 | variable | no aplica | variable segun autor | Amplia disponibilidad en Civitai y Hugging Face |

La comparacion directa con otros LoRAs de personaje para Krea 2 no esta disponible en la informacion proporcionada. La diferencia clave frente a los adaptadores de FLUX.1 es la incompatibilidad de flujo de trabajo: Erika exige un cargador de LoRA y un pipeline especificos de Krea 2.

## Limitaciones y advertencias

- Es un adaptador, no un modelo base: requiere obtener Krea-2-Raw y su text encoder y VAE por separado, cada uno bajo sus propios terminos.
- Licencia restrictiva: la Krea 2 Community License no equivale a uso comercial libre; la descarga gratuita no implica permiso para uso comercial sin restricciones ni para vender modelos o fusiones. La licencia MIT del software LoRA Studio no se aplica a estos pesos.
- El autor advierte de que las fuerzas recomendadas (1,25 o 1,3) son observaciones de su flujo de trabajo y no una garantia; los resultados pueden variar entre checkpoints.
- No se realizo benchmark de calidad ni generacion de validacion para esta sincronizacion, por lo que no hay evidencia publica de rendimiento.
- Riesgo de artefactos en identidad, anatomia y fondos a fuerzas altas o bajas; el autor recomienda evaluar fuerzas y prompts intermedios.
- Contenido de personaje adulto ficticio: requiere atencion a las politicas de las plataformas de despliegue y a la normativa aplicable.
- Idioma limitado al ingles en las etiquetas del modelo.
- Riesgo de sesgos y alucinacion visual inherente al modelo base Krea-2-Raw, no documentado en la informacion disponible.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/TigerFan69/Krea-2-Erika-v1
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Fuente en Civitai: https://civitai.red/models/3017341?modelVersionId=3437055
- Perfil del creador en Civitai: https://civitai.red/user/TigerFan69
- Modelos del creador en Hugging Face: https://huggingface.co/TigerFan69
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Apoyo al creador (Ko-fi): https://ko-fi.com/tigerfan69/tiers
- Software LoRA Studio: https://github.com/TigerFan69/lora-studio
