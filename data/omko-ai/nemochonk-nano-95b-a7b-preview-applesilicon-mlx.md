# omko-ai/NemoChonk-Nano-95B-A7B-Preview-AppleSilicon-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-AppleSilicon-MLX es una cuantizacion en formato MLX del modelo multilingue de chat y vision NemoChonk-Nano-95B-A7B-Preview, desarrollado originalmente por Mistral AI y empaquetado por omko-ai para su ejecucion en Macs con Apple silicon mediante el runtime oMLX. Se trata de un modelo de mezcla de expertos (MoE) de 95,2 mil millones de parametros totales con 6,7 mil millones activos por token, capaz de procesar entradas de texto e imagen y de generar respuestas conversacionales.

La relevancia de esta build radica en que hace viable un modelo de casi 95B en hardware de consumo con 48 GB de memoria unificada, manteniendo una fidelidad alta respecto al original: la desviacion media (mean KLD) frente al modelo BF16 es de 0,279, ligeramente mejor que la de la build publica mas cercana en tamano (0,281), con un 81,3% de coincidencia en el token top. El repositorio ocupa 32,1 GB y ofrece soporte de contexto de 32.768 tokens, vision por imagen y decodificacion especulativa MTP activada de forma automatica.

El modelo se distribuye bajo licencia OOML (licencia propia de omko-ai, etiquetada como "other" en Hugging Face) y requiere oMLX 0.8.7 o superior sobre macOS 15 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); arquitectura base no detallada (tag `mistral_large5`) |
| Parametros totales | 95,2B (segun model card del build) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Build MLX cuantizada (recipe "Omko Fit v1"); solo se detalla el peso en disco (32,1 GB), el nivel de bits no se especifica |
| Idiomas soportados | No disponible |
| Licencia | OOML (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors, libreria MLX |

## Arquitectura y entrenamiento

El modelo base es NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de chat y vision con 95,2B de parametros totales y 6,7B activos por token. Los tags del repositorio apuntan a la familia `mistral_large5` de Mistral AI. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La build de omko-ai aplica la receta "Omko Fit v1" para cuantizar los pesos a MLX, preservando el soporte de vision y la decodificacion especulativa MTP (multi-token prediction), que se activa automaticamente en oMLX. La validacion de fidelidad se realizo con 268.593 tokens generados sobre 200 prompts de dominio publico (chat, codigo, uso de herramientas, matematicas y multilingue), midiendo KLD media y coincidencia del token top frente al modelo BF16 original.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no disponibles).
- Comprension de imagenes: pipeline `image-text-to-text` con entrada de texto e imagen.
- Razonamiento y resolucion de problemas (evaluado en el conjunto de validacion en prompts de matematicas y codigo).
- Generacion y asistencia en codigo.
- Uso de herramientas (tool use) segun los conjuntos de evaluacion declarados, aunque no se especifica el mecanismo de function calling.
- Decodificacion especulativa MTP integrada y activada por defecto en oMLX.
- Compatibilidad con API OpenAI en `http://localhost:8000/v1` para integracion con agentes y aplicaciones.

## Casos de uso

- Asistente de chat local en Mac: el modelo sirve conversaciones multi-turno de hasta 32.768 tokens en un Mac con 48 GB, con una latencia de 25 tokens/s en un M5 Pro, lo que permite uso interactivo sin conexion a la nube.
- Analisis de imagenes en flujo local: al aceptar contenido `image_url` en la API compatible con OpenAI, puede integrarse en herramientas de escritorio para describir o consultar capturas, graficos o documentos escaneados sin salir del equipo.
- Agentes y automatizacion con uso de herramientas: la API OpenAI-compatible permite conectar clientes de agentes y scripts que llamen al modelo local en tareas de multi-paso.
- Copiloto de codigo privado: con 6,7B de parametros activos y 25 tokens/s en hardware de consumo, es adecuado para asistencia de codigo en entornos donde los datos no pueden salir del equipo.
- Procesamiento de documentos con OCR ligero o razonamiento visual: combinando entrada de imagen y contexto de 32K, puede resumir o extraer datos de documentos y tablas a traves de capturas.
- Prototipado de pipelines de IA sin infraestructura cloud: el servidor local de oMLX expone un endpoint estandar que permite desarrollar y probar aplicaciones antes de migrar a despliegues en servidor.
- Evaluacion y experimentacion de cuantizacion: la publicacion incluye metricas KLD frente al original, util para investigar el impacto de la cuantizacion en modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si reporta metricas de fidelidad de cuantizacion frente al modelo original BF16:

| Build | Tamano (GB) | Mean KLD (menor es mejor) | Coincidencia token top |
|---|---|---|---|
| Omko MLX (este build) | 32,12 | 0,279 | 81,3% |
| Xylolabs MLX-2bit | 32,50 | 0,281 | 81,6% |
| dsif2012 oQ2e-mtp | 38,70 | 0,227 | 83,7% |
| araysuter MLX-2bit-Vision-MTP | 38,70 | 0,594 | 74,9% |

Las metricas se calcularon sobre 268.593 tokens generados por el modelo BF16 original ante 200 prompts publicos (chat, codigo, uso de herramientas, matematicas y multilingue). El rendimiento medido en un Mac mini con Apple M5 Pro (48 GB) y oMLX es de 25 tokens/s.

## Requisitos de hardware

- Memoria: Mac con Apple silicon y al menos 48 GB de memoria unificada; los 32,1 GB de pesos permanecen en memoria.
- GPU: hardware Apple silicon (probado en Apple M5 Pro, 48 GB, macOS 27.0). No soporta GPU de terceros: es una build MLX para Mac.
- Sistema operativo: macOS 15 o posterior; oMLX 0.8.7 o superior (evitar candidatos rc).
- Despliegue: oMLX como app de barra de menus o mediante `omlx-cli serve --port 8000`, exponiendo API compatible con OpenAI.
- Rendimiento medido: 25 tokens/s en Mac mini con M5 Pro y 48 GB.
- Alternativa no-Apple: existe una build GGUF del mismo autor para llama.cpp compatible con GPU o CPU, con tamanos de 25,4 a 41,4 GB, no incluida en este repositorio.

## Comparativa con modelos similares

| Build | Tamano (GB) | Mean KLD | Coincidencia token top | Destino |
|---|---|---|---|---|
| Omko MLX (esta build) | 32,12 | 0,279 | 81,3% | oMLX en Apple silicon con 48 GB |
| Xylolabs MLX-2bit | 32,50 | 0,281 | 81,6% | MLX en Apple silicon |
| dsif2012 oQ2e-mtp | 38,70 | 0,227 | 83,7% | MLX, mayor fidelidad y mayor peso |
| araysuter MLX-2bit-Vision-MTP | 38,70 | 0,594 | 74,9% | MLX con vision y MTP, menor fidelidad |
| Omko llama_cpp-GGUF | 25,4 a 41,4 | No disponible | No disponible | llama.cpp en GPU o CPU |
| mistralai original (BF16) | No disponible | 0 (referencia) | 100% | Modelo base de Mistral AI |

En terminos de fidelidad por GB, la build Omko MLX ofrece el mejor equilibrio tamano/KLD frente a la build Xylolabs (0,279 frente a 0,281 con 0,38 GB menos). dsif2012 logra mejor KLD (0,227) a costa de 6,6 GB adicionales.

## Limitaciones y advertencias

- Exclusion de hardware: al ser una build MLX para Apple silicon, no es ejecutable en GPU NVIDIA, AMD ni en CPUs x86; requiere oMLX, un runtime especifico (no vLLM, llama.cpp ni TGI).
- Restricciones de licencia: la licencia OOML es una licencia propia de omko-ai ("other" en Hugging Face). No se detallan en la informacion disponible las condiciones de uso comercial, redistribucion ni si impone atribuciones o restricciones adicionales; revisar el archivo LICENSE antes de un uso comercial.
- Riesgo de alucinacion: como cualquier modelo generativo de chat, puede producir informacion incorrecta; no se han publicado benchmarks de veracidad en la informacion disponible.
- Idiomas no especificados: aunque el modelo es multilingue segun los datasets de evaluacion, no se lista la cobertura de idiomas.
- Tamanos de contexto: 32.768 tokens segun la model card; no se confirma si el modelo original soporta mas.
- Ningun benchmark estandar (MMLU, HumanEval, GSM8K) publicado para este modelo en la informacion disponible.
- Descargas y validacion limitadas: 145 descargas y 1 like en el momento de la ficha, lo que indica validacion comunitaria escasa.
- El rendimiento (25 tokens/s) esta medido en un chip concreto (M5 Pro, 48 GB); en chips menores puede ser insuficiente para uso interactivo.
- La build esta cuantizada, por lo que existe deriva respecto al original (KLD 0,279); tareas sensibles a precision pueden requerir el modelo BF16.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/omko-ai/NemoChonk-Nano-95B-A7B-Preview-AppleSilicon-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF
- Runtime oMLX (GitHub): https://github.com/jundot/omlx
- Descarga oMLX 0.8.7 (macOS 26/27): https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos26-27.dmg
- Descarga oMLX 0.8.7 (macOS 15): https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos15-sequoia.dmg
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
