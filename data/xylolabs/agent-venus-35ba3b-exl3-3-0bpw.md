# Xylolabs/Agent-Venus-35BA3B-EXL3-3.0bpw

## Resumen

Agent-Venus-35BA3B-EXL3-3.0bpw es una cuantizacion EXL3 de 3,0 bits por peso (bpw) del modelo inclusionAI/Agent-Venus-35BA3B, publicada por Xylolabs en formato compatible con exllamav3 y TabbyAPI. El modelo base es un MoE multimodal de 35B parametros totales y 3B activos, desarrollado por el Venus Team de Ant Group para tareas de agentes: uso de herramientas, manejo de archivos, navegadores y aplicaciones de escritorio. Incluye torre de vision y cabeza MTP (multi-token prediction), y se distribuye con licencia Apache 2.0.

La relevancia de esta version cuantizada es que reduce el peso en memoria de GPU a 16,34 GB, lo que permite ejecutar el modelo completo (incluida la torre de vision) en tarjetas NVIDIA de 24 GB. Segun la model card, con 32.768 tokens de contexto ocupa 16,3 GiB de VRAM y genera 161 tokens por segundo en una H200. La tabla de n-gramas de 20,8 GB se lee desde disco y no consume VRAM.

La ficha se centra en los datos publicados por Xylolabs y por la model card del modelo base inclusionAI; todo aquello no documentado se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con torre de vision y cabeza MTP; cuantizacion EXL3 (exllamav3) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 32.768 tokens en la configuracion de arranque documentada (--max-seq-len 32768) |
| Tipos de cuantizacion | EXL3 3,0 bpw (esta version); la familia Xylolabs ofrece EXL3 5,0/4,0/3,0 bpw y GGUF Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ4_XS, IQ3_XXS, IQ2_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exllamav3 / EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un mixtura de expertos (MoE) multimodal con arquitectura de la familia qwen4 (etiqueta `qwen4_moe`), pensado para agentes que operan con herramientas, archivos, navegadores y aplicaciones de escritorio. La cuantizacion EXL3 conserva la torre de vision y la cabeza MTP (multi-token prediction) del modelo original, de modo que la version cuantizada mantiene las capacidades de entrada imagen-texto y la decodificacion especulativa del modelo base.

El repositorio de Xylolabs incluye una tabla de fidelidad frente al BF16 original: esta version de 3,0 bpw ocupa 16,34 GB en GPU y 37,14 GB de tamano total de repo, con una divergencia KL media de 0,1623, un 88,11 % de Top-1 y un 0,4853 de error en llamadas a herramientas, medidos sobre ocho textos de evaluacion. Para comparar, la version EXL3 de 5,0 bpw reduce la KL media a 0,0665 y eleva el Top-1 al 92,95 %, a cambio de 24,75 GB en GPU. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto, segun `image-text-to-text`).
- Uso de herramientas (tool-use) y llamadas a funciones, con soporte explicito de agentes.
- Computer use: manejo de navegadores, archivos y aplicaciones de escritorio; Xylolabs remite a la skill CUA de Agent-Venus con comprobaciones de herramientas y demo de clic en macOS.
- Razonamiento multi-paso en entornos de agente (la model card habla de completar tareas respetando el alcance de la peticion).
- Modo de pensamiento desactivable mediante `"chat_template_kwargs": {"enable_thinking": false}`.
- Decodificacion con cabeza MTP (multi-token prediction) para acelerar la generacion.
- Multilingue limitado a ingles y chino (en, zh).

## Casos de uso

- Automatizacion de agentes de escritorio: el modelo actua sobre aplicaciones y archivos con soporte de computer use y tool calling, y cabe en una GPU de 24 GB, lo que facilita desplegarlo en estaciones de trabajo locales.
- Atencion al cliente multi-turno: aprovecha la ventana de 32.768 tokens para mantener contexto largo de conversacion, aunque el idioma esta limitado a ingles y chino.
- Generacion de codigo asistida por herramientas: al soportar function calling y agentes, puede integrarse en pipelines de desarrollo para ejecutar acciones sobre repositorios o shells.
- Automatizacion de navegador: adecuado para tareas web repetitivas guiadas por instrucciones naturales, con verificacion de pasos mediante razonamiento multi-paso.
- Procesamiento de documentos con imagen: al incluir torre de vision, puede extraer informacion de capturas y documentos escaneados dentro de un flujo de agente.
- Evaluacion local de agentes en investigacion: la version de 3,0 bpw permite probar el comportamiento del modelo en hardware de consumo (24 GB) antes de escalar a cuantizaciones mayores o al modelo original.
- Asistentes personales con privacidad: ejecutandose en local con TabbyAPI y pesos EXL3, evita el envio de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos publicados son las metricas de fidelidad de cuantizacion de Xylolabs frente al BF16:

| Cuantizacion | En GPU | Tamano total | KL media | Error en tool calls | Respuestas propias | Top-1 |
|-|-:|-:|-:|-:|-:|-:|
| Xylolabs Q6_K | 29,44 GB | 52,68 GB | 0,0749 | 0,3477 | 0,0320 | 92,74 % |
| Xylolabs EXL3 5,0 bpw | 24,75 GB | 45,55 GB | 0,0665 | 0,2891 | 0,0341 | 92,95 % |
| Xylolabs EXL3 4,0 bpw | 20,55 GB | 41,35 GB | 0,0937 | 0,3593 | 0,0519 | 91,32 % |
| Xylolabs Q4_K_M | 23,29 GB | 35,76 GB | 0,1066 | 0,4239 | 0,0529 | 90,94 % |
| Xylolabs EXL3 3,0 bpw (esta ficha) | 16,34 GB | 37,14 GB | 0,1623 | 0,4853 | 0,0999 | 88,11 % |
| Xylolabs IQ3_XXS | 16,80 GB | 29,20 GB | 0,1968 | 0,6462 | 0,1192 | 87,02 % |
| Xylolabs IQ2_M | 14,76 GB | 27,17 GB | 0,2692 | 0,7664 | 0,1740 | 84,59 % |

Ademas, la model card indica 16,3 GiB de VRAM con 32.768 tokens de contexto y 161 tokens por segundo en una NVIDIA H200.

## Requisitos de hardware

- VRAM estimada en inferencia: 16,34 GB de pesos en GPU a 3,0 bpw; 16,3 GiB con 32.768 tokens de contexto segun la model card.
- GPU recomendadas: NVIDIA H200 (medicion documentada de 161 tokens/s), tarjetas de 24 GB como objetivo minimo declarado por el autor.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090), siempre que se reserve espacio para la cache KV a 32.768 tokens.
- La tabla de n-gramas de 20,8 GB se lee desde disco y no consume VRAM; se recomienda SSD.
- Despliegue: TabbyAPI con exllamav3 (comando de arranque documentado con `--max-seq-len 32768 --cache-size 32768 --vision true`). Otros motores compatibles con EXL3 no se detallan; la version GGUF de Xylolabs es la alternativa para llama.cpp.
- Requisitos de software: git, Python 3.10 a 3.14 y una GPU NVIDIA.
- Latencia y throughput: 161 tokens/s en H200 con 32.768 tokens de contexto (dato unico disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion 3,0-5,0 bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-EXL3-3.0bpw (esta ficha) | 35B totales, 3B activos | 32.768 tokens (config. documentada) | EXL3 3,0 bpw | Apache 2.0 | Hugging Face, 31 descargas |
| Agent-Venus-35BA3B (modelo base BF16) | 35B totales, 3B activos | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Agent-Venus-125BA6B | 125B totales, 6B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs Agent-Venus-35BA3B GGUF | 35B totales, 3B activos | no disponible | Q4_K_M, Q3_K_M e IQ3_XXS con metricas publicadas | Apache 2.0 | Hugging Face |

No se dispone de modelos comparables de terceros con datos verificados en la informacion proporcionada; la comparativa se limita a la familia Agent-Venus.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw degrada notablemente la fidelidad: KL media de 0,1623 frente a 0,0665 en 5,0 bpw, y error en llamadas a herramientas de 0,4853. Para agentes con tool calling sensible, se recomienda valorar cuantizaciones mayores.
- El modelo base solo declara soporte de ingles y chino; no hay datos de rendimiento en castellano.
- El contexto de 32.768 tokens es el de la configuracion documentada en TabbyAPI; la longitud maxima real del modelo base no se indica en la informacion disponible.
- Riesgo de alucinacion: no hay evaluaciones de seguridad ni de alucinacion publicadas en la informacion disponible; la model card menciona el eje "Capability-Safety" pero no aporta cifras.
- Licencia Apache 2.0, igual que el original, permisiva para uso comercial con las obligaciones habituales de atribucion y NOTICE.
- El tamaño de parametros proviene del nombre del modelo y no esta verificado; no se debe inferir VRAM a partir de ese recuento.
- Requiere la version concreta de TabbyAPI indicada en el quickstart (`263a74089a418e02405573278d215287511dbe5d`); otras versiones pueden no cargar los pesos EXL3 con vision.
- El vision tower y la cabeza MTP están incluidos, por lo que el modo texto puro sin vision no se prueba de forma separada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/agent-venus-35ba3b-exl3-3.0bpw/
- Repositorio TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- GitHub Agent-Venus: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Modelo 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
