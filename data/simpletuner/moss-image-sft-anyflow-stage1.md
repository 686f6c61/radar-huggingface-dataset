# SimpleTuner/moss-image-sft-anyflow-stage1

## Resumen

MOSS-Image SFT AnyFlow stage1 es un adaptador LoRA de rango 128 entrenado sobre el modelo de difusion de imagenes OpenMOSS-Team/MOSS-Image-SFT. Lo publica el proyecto SimpleTuner (bghira) como primera etapa de un pipeline de dos fases orientado a destilacion AnyFlow, una variante de Flow Matching con formulacion MeanFlow que busca reducir el numero de pasos de muestreo necesarios para generar una imagen. No es un modelo base autonomo: requiere cargar MOSS-Image-SFT y aplicar el adaptador.

El entrenamiento es exclusivamente SFT (sin RLHF ni preferencias) y se ejecuto durante 100.000 actualizaciones sobre ocho GPU H100 con un batch global de 16, usando LoRA en BF16 de rango 128 y cero dropout de LoRA o de caption. La mezcla de datos es 50/50 entre CC12M con captions largas estructuradas y e621 con sus captions originales, cada fuente limitada a 65.536 imagenes. La etapa 2 (no incluida en este repositorio) parte del EMA final de esta etapa 1 y anade 1.500 actualizaciones adicionales con DMD.

Su relevancia es de nicho: sirve como referencia reproducible de recetas de destilacion few-step sobre un modelo de difusion concreto, y como punto de partida para quien quiera experimentar con AnyFlow sobre MOSS-Image. El repositorio ocupa 63,1 GB por la acumulacion de checkpoints intermedios cada 1.000 pasos, no porque el adaptador en si tenga ese tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128, BF16) sobre modelo de difusion MOSS-Image (Flow Matching / MeanFlow) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; condicionado por captions de texto) |
| Tipos de cuantizacion | BF16 (entrenamiento y pesos del adaptador); cuantizaciones del base no disponibles |
| Idiomas soportados | no disponible (captions en ingles en el dataset de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors via diffusers (checkpoints por actualizacion) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MOSS-Image-SFT, un modelo de difusion de imagenes. La receta sigue los experimentos Anima AnyFlow (configuraciones stage1-v2 y dmd-v5) y emplea LoRA de rango 128 en BF16 con dropout cero tanto en LoRA como en captions. El entrenamiento usa la rejilla de ruido nativa sin desplazar de MOSS y snapping nativo de rejilla. La etapa 1 se ejecuta con learning rate 6e-5 durante 100.000 actualizaciones y decaimiento EMA por paso de 0,995; la etapa 2 parte del EMA final con estado de optimizador y scheduler reiniciados, learning rate 2e-6 y 1.500 actualizaciones con EMA de 0,99, escala de fusion de guidance 3 y co-entrenamiento de perdida forward.

Los datos combinan CC12M (con captions largas estructuradas, conservando parrafos y sin sustituir por captions cortas) y e621 (con captions originales), con recortes cuadrados aleatorios. La programacion de resoluciones cambia a lo largo del run: las primeras 20.000 actualizaciones usan buckets de 512 px; en la actualizacion 20.000 se anaden buckets de 2048 px con mezcla equitativa 512/2048; en la 25.000 se reanuda el checkpoint completo y se anaden datasets de 1024 px (crop=false, buckets por relacion de aspecto, area minima de 1.048.576 px), quedando 512 y 1024 px al 50 % durante las 75.000 actualizaciones restantes y desactivando 2048 px. Los buckets subdimensionados en 1024 px usan padding automatico por bucket. Se aplico una correccion de schedule (flow-schedule fix, PR 3278 de SimpleTuner) desde la actualizacion 1.000; las previews anteriores a la correccion se conservan en `pre-schedule-fix/validation_images`.

## Capacidades

- Generacion de imagenes condicionada por texto a partir del modelo base MOSS-Image-SFT, con el adaptador AnyFlow aplicado.
- Muestreo en pocos pasos: la validacion se realiza con 4 pasos de muestreo, CFG 1 y semilla 42, a 512 px y 1024 px.
- Destilacion few-step mediante formulacion MeanFlow (forward mean flow pretraining) en etapa 1, con etapa 2 DMD prevista.
- Soporte de resoluciones multiples mediante buckets por relacion de aspecto (512 px y 1024 px en la fase final del entrenamiento).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.
- Capacidades multilingues: no documentadas; el entrenamiento usa captions en ingles (CC12M y e621).

## Casos de uso

- Investigacion en destilacion few-step: usar el adaptador como referencia reproducible para comparar recetas MeanFlow/AnyFlow frente a otros esquemas de destilacion sobre el mismo modelo base.
- Generacion de imagenes con 4 pasos de muestreo: adecuado para prototipos donde la latencia importa y se acepta una ligera perdida de calidad frente al muestreo completo del base.
- Fine-tuning posterior sobre dominios especificos: el adaptador de rango 128 sirve como inicializacion para ajustes con SimpleTuner sobre datasets propios, reutilizando la configuracion de buckets y resoluciones.
- Estudio de mezclas de datos: la receta 50/50 CC12M/e621 con captions largas estructuradas permite analizar el efecto de la composicion del dataset en el estilo y la adherencia al prompt.
- Evaluacion de correcciones de schedule: los checkpoints por actualizacion y las previews pre y post correccion permiten estudiar el impacto del flow-schedule fix en la inferencia.
- Base para pipelines de generacion de imagenes en difusion con diffusers: el formato safetensors y la integracion con diffusers facilitan cargar el adaptador en scripts existentes.
- Reproduccion de experimentos de la coleccion Anima AnyFlow: util para validar las configuraciones stage1-v2 y dmd-v5 en un modelo base distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (100.000 actualizaciones completadas, EMA por paso, escala de guidance) y parametros de validacion (4 pasos, CFG 1, semilla 42, 512 px y 1024 px), sin comparaciones cuantitativas de calidad (FID, CLIP score u otras).

## Requisitos de hardware

- Entrenamiento: ocho GPU H100 con microbatch 2, acumulacion de gradiente 1 y batch global 16; el adaptador es BF16 de rango 128.
- VRAM de inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image-SFT y de la resolucion (512 px o 1024 px) y del numero de pasos.
- GPU recomendadas: H100 o A100 para entrenamiento; para inferencia se requiere capacidad suficiente para el modelo base completo mas el adaptador, no cuantificada en la informacion.
- Cabe en GPU de consumo: no disponible; el repositorio de 63,1 GB incluye todos los checkpoints intermedios, no solo el adaptador final.
- Opciones de despliegue: diffusers (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de difusion y no estan documentadas.
- Latencia y throughput: no disponibles; la validacion con 4 pasos sugiere inferencia rapida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/moss-image-sft-anyflow-stage1 | LoRA AnyFlow sobre MOSS-Image-SFT | no disponible | no aplica | Apache 2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base de difusion | no disponible | no aplica | no disponible | Hugging Face |
| bghira/anima-anyflow-e621-stage1-v2 | Adaptador AnyFlow de referencia (receta origen) | no disponible | no aplica | no disponible | Hugging Face |
| bghira/anima-anyflow-e621-dmd-v5 | Adaptador AnyFlow etapa 2 (receta origen) | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base OpenMOSS-Team/MOSS-Image-SFT (revision fc5de0d56fc910cbca6f6625a70f5f582b26deb1) para funcionar.
- Entrenamiento exclusivamente SFT, sin RLHF ni DPO; no se ha optimizado para preferencias humanas.
- Sesgos conocidos: no documentados, pero la mezcla incluye e621, un dataset de contenido furry/adulto, lo que puede sesgar el estilo y el contenido generado.
- Riesgo de alucinacion visual: inherente a los modelos de difusion; no se aportan evaluaciones de fidelidad al prompt.
- Limitaciones de idioma: captions de entrenamiento en ingles; el comportamiento con prompts en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base, no indicada en la informacion.
- Los datasets no se redistribuyen en el repositorio; la reproducibilidad depende de acceder a CC12M, sus captions estructuradas y e621 por separado.
- El repositorio de 63,1 GB incluye checkpoints intermedios cada 1.000 pasos, lo que infla el tamano de descarga frente al adaptador final.
- La etapa 2 (DMD) no esta incluida en este repositorio; el adaptador de esta ficha es solo la etapa 1.
- Solo 4 descargas y 1 like en el momento de la consulta: validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SimpleTuner/moss-image-sft-anyflow-stage1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Coleccion Anima AnyFlow: https://huggingface.co/collections/bghira/anyflow-anima-v10
- Configuracion stage1-v2: https://huggingface.co/bghira/anima-anyflow-e621-stage1-v2
- Configuracion dmd-v5: https://huggingface.co/bghira/anima-anyflow-e621-dmd-v5
- Dataset CC12M: https://huggingface.co/datasets/laion/conceptual-captions-12m-webdataset
- Captions estructuradas de CC12M: https://huggingface.co/datasets/webshart/cc12m-structured-captions
- Dataset e621: https://huggingface.co/datasets/NebulaeWis/e621-2024-webp-4Mpixel
- Correccion de schedule (PR SimpleTuner): https://github.com/bghira/SimpleTuner/pull/3278
- Ficheros de configuracion en el repo: training_config.json, dataloader.json, prompts.json
