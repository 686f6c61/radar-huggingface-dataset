# omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-36GB-MLX es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen. El modelo base cuenta con 35B parametros totales y 3B activos por token, y acepta entrada de texto e imagen. Esta build concreta, publicada por omko-ai, esta optimizada para ejecutarse en Macs con Apple Silicon y 36 GB o mas de memoria unificada mediante el runtime oMLX.

El interes de esta ficha radica en que permite ejecutar localmente un modelo MoE multimodal de gran tamano en hardware de consumo Apple, algo impensable con los pesos en BF16. La build ocupa 30,9 GB en disco y, con la funcion SSD N-gram Offload activada, oMLX mantiene unos 23 GB en memoria. Segun el autor, alcanza 89 tokens por segundo en un Mac mini con Apple M5 Pro de 48 GB.

La cuantizacion empleada es de 3 bits (tag `3-bit`), y el autor reporta una divergencia media de KLD de 0,080 y una coincidencia de token superior del 91,9% respecto al modelo original en BF16, sobre 854.335 tokens de evaluacion. El modelo se distribuye bajo licencia OOML (license: other), lo que exige revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal texto-imagen |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B por token (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX); existen builds de 24 GB, 36 GB y 48 GB |
| Idiomas soportados | no disponible (la model card no detalla idiomas) |
| Licencia | OOML (license: other) |
| Formato de pesos | safetensors en formato MLX (library_name: mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, disenado para entrada multimodal de texto e imagen. La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de Qwen, no incluida en la informacion disponible.

La innovacion tecnica destacable de esta build es la cuantizacion a 3 bits en MLX con preservacion de la calidad: el autor reporta un KLD medio de 0,080 y un 91,9% de coincidencia de token superior frente al BF16 original. Ademas, la build incorpora soporte de MTP (multi-token prediction) para decodificacion especulativa, que segun la model card se activa automaticamente en oMLX. El runtime oMLX aplica SSD N-gram Offload para reducir la huella en memoria a unos 23 GB.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text); la API acepta contenido `image_url`.
- Soporte de tool calling y function calling, segun los datasets de evaluacion mencionados (tool-use) y la orientacion del modelo base.
- Capacidades multilingues: el autor evalua con datasets multilingues, aunque no se detallan los idiomas concretos.
- Decodificacion especulativa mediante MTP (multi-token prediction) integrada en oMLX.
- Servicio mediante API compatible con OpenAI en `http://localhost:8000/v1`.
- Razonamiento multi-paso y uso como agente: la model card menciona el uso con agentes y aplicaciones externas.

## Casos de uso

- Asistente de desarrollo local en Mac: el modelo se sirve mediante una API compatible con OpenAI en localhost, lo que permite conectarlo a editores e IDEs sin enviar codigo a la nube, con 89 tok/s en un M5 Pro.
- Procesamiento de documentos con imagenes: al aceptar entrada de imagen y texto, puede extraer informacion de capturas, diagramas o formularios escaneados en un flujo local.
- Agentes autonomos con tool calling: la combinacion de MTP, API compatible con OpenAI y soporte de function calling permite construir agentes multi-paso que ejecutan herramientas locales.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar una app de vision-lenguaje sin coste de API pueden desplegar esta build en un Mac con 36 GB o mas.
- Analisis de codigo y matematicas: el autor evalua el modelo con datasets de coding y math, lo que respalda su uso para revision de codigo y resolucion de problemas numericos en local.
- Atencion al cliente o chat multi-turno en local: el modelo puede gestionar conversaciones con contexto amplio, aunque la longitud exacta de contexto no esta disponible en la informacion proporcionada.
- Inferencia privada y conforme a normativa: al ejecutarse integramente en el Mac del usuario, evita la salida de datos a terceros, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, el autor reporta metricas de fidelidad de cuantizacion frente al modelo original en BF16, medidas sobre 854.335 tokens generados a partir de 600 prompts de chat, coding, tool-use, math y multilingue:

| Build | Tamano (GB) | KLD medio | Mismo token superior |
|---|---|---|---|
| tc3oliver oQ4h-hc8-ple2-mtp | 30,06 | 0,100 | 91,3% |
| Omko MLX 36GB (esta build) | 30,86 | 0,080 | 91,9% |
| mlx-community oQ3e-mtp | 30,86 | 0,181 | 87,8% |
| Chungulus MXFP4 | 32,12 | 0,352 | 81,3% |
| mlx-community 4bit | 32,15 | 0,294 | 83,3% |

Velocidad medida en un Mac mini con Apple M5 Pro (48 GB) en oMLX: 89 tok/s para esta build, frente a 95,1 tok/s de mlx-community oQ3e-mtp. Las builds de 24 GB y 48 GB del mismo autor reportan 75 y 84 tok/s respectivamente.

## Requisitos de hardware

- Memoria: Mac con Apple Silicon y 36 GB o mas de memoria unificada; con SSD N-gram Offload activado, oMLX retiene unos 23 GB en memoria.
- Almacenamiento: 30,9 GB en disco para los pesos.
- GPU: exclusivamente Apple Silicon (M-series); no se soportan GPUs NVIDIA ni AMD en esta build.
- Sistema operativo: macOS 15 o superior; el autor probo en macOS 27.0.
- Runtime: oMLX 0.8.5 o superior; requiere activar "Trust Remote Code" (el tokenizer es codigo Python) y "SSD N-gram Offload".
- Despliegue: oMLX (app de barra de menu o `omlx-cli serve`), con API compatible con OpenAI en el puerto 8000.
- Alternativa para otras plataformas: existe una build GGUF para llama.cpp en `omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF`, desde 12,95 GB, para GPUs, CPUs y Macs.
- Rendimiento: 89 tok/s en Mac mini M5 Pro (48 GB); no se dispone de datos de latencia por peticion ni de throughput con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | no disponible en esta ficha | Hugging Face (Qwen) | Pesos BF16, texto e imagen |
| Esta build (Omko MLX 36GB) | 35B totales, 3B activos | no disponible | OOML | Hugging Face (omko-ai) | 3 bits MLX, 30,9 GB, 89 tok/s |
| mlx-community oQ3e-mtp | 35B totales, 3B activos | no disponible | no disponible | Hugging Face (mlx-community) | 3 bits MLX, KLD 0,181, 95,1 tok/s |
| omko-ai Qwen4-35B-A3B-llama_cpp-GGUF | 35B totales, 3B activos | no disponible | OOML | Hugging Face (omko-ai) | GGUF para llama.cpp, desde 12,95 GB |

No se dispone de datos de benchmarks estandar que permitan comparar el rendimiento bruto de estas builds con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce divergencia respecto al BF16 original (KLD 0,080, 91,9% de coincidencia de token superior); tareas sensibles a la precision pueden degradarse.
- La licencia OOML es una licencia "other" no estandar; es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El modelo base puede alucinar, como cualquier LLM; no se documentan en esta ficha mecanismos de mitigacion especificos.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento del modelo base.
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que limita la planificacion de casos de uso con documentos largos.
- La build esta restringida a Apple Silicon con macOS 15 o superior y al runtime oMLX; no es portable a otras plataformas sin usar la build GGUF.
- Requiere activar "Trust Remote Code", lo que implica ejecutar codigo Python del repositorio para cargar el tokenizer.
- Los datos de rendimiento provienen de una unica configuracion (Mac mini M5 Pro, 48 GB) y no se han verificado de forma independiente.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build de 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX (repositorio): https://github.com/jundot/omlx
- Descargas de oMLX: https://github.com/jundot/omlx/releases
- Instalador de uv: https://astral.sh/uv/install.sh
