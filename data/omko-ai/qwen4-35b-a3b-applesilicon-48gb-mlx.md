# omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-48GB-MLX es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado por el equipo Qwen y adaptado por omko-ai para su ejecucion en Macs con Apple silicon a traves del runtime oMLX. La build ocupa 34,9 GB en disco y esta pensada para equipos con 48 GB de memoria unificada o mas, ofreciendo entrada de texto e imagen.

El problema que resuelve es la ejecucion local de un modelo MoE de gran tamano en hardware de consumo Apple sin depender de la nube. Frente a otras builds publicas del mismo modelo base, esta cuantizacion reporta la menor divergencia media (KLD de 0,060) y la mayor tasa de coincidencia en el token top (93,0%) respecto al modelo original en BF16, medido sobre 854.335 tokens. En un Mac mini con Apple M5 Pro (48 GB) genera 84 tokens por segundo en oMLX, con decodificacion especulativa MTP activada automaticamente.

La relevancia actual radica en que permite desplegar un modelo multimodal de 35B con contexto de agente y tool calling en un equipo de sobremesa, con una API compatible con OpenAI en localhost y sin requisitos de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, base Qwen4-35B-A3B |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado por el autor) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (etiqueta del repo), formato MLX cuantizado; build de 34,9 GB |
| Idiomas soportados | no disponible |
| Licencia | OOML (license_name: ooml, license: other) |
| Formato de pesos | MLX safetensors (libreria mlx) |
| Tamano en disco | 34,9 GB |
| Memoria en ejecucion | ~27 GB con SSD N-gram Offload activado |
| Entrada | Texto e imagen (pipeline image-text-to-text) |
| Runtime | oMLX 0.8.5 o superior, macOS 15 o superior, Apple silicon |
| Receta de cuantizacion | Omko Fit v1 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Esta build concreta es una cuantizacion en 3 bits realizada con la receta Omko Fit v1 y empaquetada en formato MLX para el runtime oMLX; no se ha reentrenado el modelo, sino que se ha comprimido el checkpoint original en BF16.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base. Como innovacion tecnica destacable, la build soporta decodificacion especulativa mediante MTP (multi-token prediction), que se activa automaticamente en oMLX, y SSD N-gram Offload, que mantiene aproximadamente 27 GB del modelo en memoria y delega el resto a SSD. La calidad de la cuantizacion se evalua con dos metricas frente al modelo BF16 original sobre 854.335 tokens: divergencia KL media y porcentaje de coincidencia en el token top.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text); la API acepta contenido `image_url`.
- Decodificacion especulativa MTP integrada, activada por defecto en oMLX.
- Servidor con API compatible con OpenAI en `http://localhost:8000/v1`, apto para integrarse con agentes y aplicaciones existentes.
- Soporte de tool calling y flujos de agente segun las capacidades del modelo base Qwen4-35B-A3B (no detalladas en la model card de esta build).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por el autor: temperature 1.0, top-p 0.95, top-k 20, min-p 0.

## Casos de uso

- Asistente local en Mac de sobremesa: ejecutar un modelo de 35B con entrada de imagen en un Mac mini o Mac Studio de 48 GB o mas, sirviendo una API compatible con OpenAI en localhost para herramientas de desarrollo, sin coste de API ni envio de datos a la nube.
- Analisis de imagenes en flujo local: la build acepta imagenes via `image_url`, por lo que puede usarse para descripcion de capturas, extraccion de texto de imagenes o asistencia visual en aplicaciones de escritorio, manteniendo los datos en el equipo.
- Agentes de codigo en local: al exponer una API compatible con OpenAI, se puede conectar a clientes de agentes (editores, CLI de programacion) que esperen ese formato, con la ventaja de que el modelo corre integramente en el Mac.
- Prototipado de aplicaciones multimodales: desarrolladores que necesiten probar prompts de texto e imagen contra un modelo de 35B sin contratar GPU en la nube pueden usar esta build en su propio equipo con oMLX.
- Evaluacion comparativa de cuantizaciones: investigadores interesados en el impacto de la cuantizacion 3-bit en modelos MoE pueden reproducir las metricas KLD y coincidencia de token top reportadas frente a otras cinco builds publicas.
- Despliegue en entornos con requisitos de privacidad: organizaciones que no pueden enviar datos a servicios externos pueden servir el modelo en local mediante `omlx-cli serve`, con la API en el puerto 8000.
- Inferencia de baja latencia en Apple silicon: con 84 tokens por segundo en un M5 Pro de 48 GB y decodificacion especulativa MTP, es adecuado para tareas interactivas de generacion de texto y chat.

## Benchmarks y rendimiento

La model card publica una comparativa de calidad de cuantizacion frente a otras cinco builds del mismo modelo base, medida sobre 854.335 tokens contra el modelo original en BF16:

| Build | Tamano (GB) | KLD media | Coincidencia token top |
|---|---|---|---|
| Shiftedx Quality | 33,33 | 0,184 | 87,7% |
| Xylolabs MLX-4bit | 34,81 | 0,075 | 92,1% |
| Omko MLX 48GB (esta build) | 34,90 | 0,060 | 93,0% |
| Unsloth MLX-4bit | 34,90 | 0,067 | 92,8% |
| mlx-community oQ4e-mtp | 35,20 | 0,080 | 92,0% |
| VisualInference 4bit-36GB | 36,45 | 0,085 | 91,7% |

Rendimiento de generacion medido en un Mac mini con Apple M5 Pro (48 GB) en oMLX:

| Build | Tamano | Memoria minima | Entrada | KLD media | Coincidencia token top | Velocidad (tok/s) |
|---|---|---|---|---|---|---|
| Omko MLX 24GB | 23,7 GB | 24 GB | Solo texto | 0,241 | 86,1% | 75 |
| Omko MLX 36GB | 30,9 GB | 36 GB | Texto e imagen | 0,080 | 91,9% | 89 |
| Omko MLX 48GB (esta build) | 34,9 GB | 48 GB | Texto e imagen | 0,060 | 93,0% | 84 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: Mac con Apple silicon y 48 GB de memoria unificada o mas; el autor indica que con SSD N-gram Offload activado oMLX mantiene unos 27 GB del modelo en memoria.
- Almacenamiento: 34,9 GB para los pesos descargados.
- Sistema operativo y runtime: macOS 15 o superior y oMLX 0.8.5 o superior.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta pensado para Apple silicon (el rendimiento reportado es en un Mac mini con Apple M5 Pro de 48 GB).
- Cabe en GPU de consumo: no es el objetivo de esta build; para GPUs, CPUs y Macs con llama.cpp existe la build GGUF del mismo autor desde 12,95 GB.
- Opciones de despliegue: oMLX (aplicacion de barra de menu o `omlx-cli serve --port 8000`), con API compatible con OpenAI; la build GGUF alternativa usa llama.cpp.
- Latencia y throughput: 84 tokens por segundo en un Mac mini con M5 Pro (48 GB) en oMLX; 89 tok/s para la build de 36 GB y 75 tok/s para la de 24 GB en el mismo equipo.
- Ajustes necesarios: activar Trust Remote Code (el tokenizador es codigo Python) y SSD N-gram Offload en los ajustes del modelo.

## Comparativa con modelos similares

| Build | Tamano | Memoria | Entrada | KLD media | Coincidencia token top | Velocidad (tok/s) | Licencia |
|---|---|---|---|---|---|---|---|
| Omko MLX 48GB (esta build) | 34,9 GB | 48 GB+ | Texto e imagen | 0,060 | 93,0% | 84 | OOML |
| Omko MLX 36GB | 30,9 GB | 36 GB+ | Texto e imagen | 0,080 | 91,9% | 89 | OOML |
| Omko MLX 24GB | 23,7 GB | 24 GB+ | Solo texto | 0,241 | 86,1% | 75 | OOML |
| Unsloth MLX-4bit | 34,90 GB | no disponible | no disponible | 0,067 | 92,8% | no disponible | no disponible |
| mlx-community oQ4e-mtp | 35,20 GB | no disponible | no disponible | 0,080 | 92,0% | no disponible | no disponible |
| Xylolabs MLX-4bit | 34,81 GB | no disponible | no disponible | 0,075 | 92,1% | no disponible | no disponible |

Todas las builds comparadas derivan del mismo modelo base Qwen/Qwen4-35B-A3B; la comparativa mide fidelidad de cuantizacion, no capacidades del modelo. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia OOML (license: other): es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; las condiciones no se detallan en la informacion disponible.
- Exclusiva de Apple silicon con macOS 15 o superior y oMLX 0.8.5 o superior; no se puede ejecutar en GPUs NVIDIA ni en Linux con este formato.
- Requiere activar Trust Remote Code porque el tokenizador es codigo Python, lo que implica ejecutar codigo del repositorio.
- La memoria en ejecucion asume SSD N-gram Offload activado; sin el, el consumo de memoria puede ser mayor.
- El recuento de parametros de 35B proviene del nombre del modelo y no esta verificado por el autor.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La longitud de contexto no esta indicada; no debe asumirse un valor concreto para planificar cargas de trabajo.
- El modelo esta cuantizado en 3 bits con una KLD media de 0,060 frente al BF16: existe una degradacion medible respecto al original, mayor en la build de 24 GB (KLD 0,241).
- La build de 24 GB no admite entrada de imagen; solo las de 36 GB y 48 GB son multimodales.
- La model card recomienda unos parametros de muestreo concretos (temperature 1.0, top-p 0.95, top-k 20, min-p 0); desviarse puede afectar a la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX de 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build MLX de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Equipo Qwen: https://huggingface.co/Qwen
