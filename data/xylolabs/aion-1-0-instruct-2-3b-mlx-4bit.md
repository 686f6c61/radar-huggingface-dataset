# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 4-bit es una version cuantizada a 4 bits para MLX del modelo microsoft/Aion-1.0-Instruct-2.3B, un modelo de lenguaje de 2.300 millones de parametros ajustado para chat y generacion de texto. La publicacion corre a cargo de Xylolabs, que ha realizado la conversion de pesos a MLX 4-bit, ha anadido el codigo de arquitectura portado a MLX (`aion_instruct.py`) y ofrece una comparativa de fidelidad numerica frente a los pesos BF16 originales.

Su relevancia radica en el ecosistema de ejecucion local en Apple Silicon: el modelo ocupa 1,64 GB en disco, lo que permite inferencia en Mac con memoria unificada moderada (a partir de 36 GB para contexto de 32K, segun la tabla del autor) y con un acuerdo top-1 del 94,17% respecto a BF16 y una divergencia KL media de 0,01738 sobre textos de chat y WikiText-2. Soporta ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones) bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (requiere el modulo `aion_instruct.py`, port MLX del codigo del modelo) |
| Parametros totales | 2,3B (segun nombre del modelo y `base_model`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit (MLX 4-bit); existe version 8-bit publicada aparte |
| Idiomas soportados | Ingles, aleman, espanol, portugues, italiano, frances, chino y japones |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |
| Tamano en disco | 1,64 GB (repo: 1,7 GB) |
| Modelo base | microsoft/Aion-1.0-Instruct-2.3B |
| Relacion con el base | Quantized |
| Pipeline | text-generation |
| Version de libreria | mlx-lm 0.32.2 (recomendada en la model card) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El modelo base es microsoft/Aion-1.0-Instruct-2.3B y la version publicada por Xylolabs es una cuantizacion a 4 bits en el framework MLX de Apple.

La innovacion tecnica destacable de esta publicacion es el port a MLX de la definicion del modelo (`aion_instruct.py`) y la evaluacion de fidelidad numerica frente a BF16 en float32 sobre textos de chat y WikiText-2. Los resultados reportados por el autor son: para MLX 4-bit, divergencia KL media de 0,01738 y acuerdo top-1 del 94,17%; para la version MLX 8-bit, divergencia KL de 0,00047 y acuerdo top-1 del 98,96%. La carga requiere `--trust-remote-code` en mlx-lm para que se emplee el codigo de arquitectura portado.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (instruct).
- Razonamiento y generacion de codigo segun el comportamiento del modelo base (no se documentan detalles adicionales).
- Multilingue en ocho idiomas: en, de, es, pt, it, fr, zh, ja.
- Ejecucion en Apple Silicon via MLX (CUDA no soportado por esta version).
- Contexto largo de 32K tokens para conversaciones multi-turno y documentos extensos.
- Carga de codigo personalizado mediante `--trust-remote-code`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto, ejecutandose por completo en memoria unificada del equipo gracias a sus 1,64 GB de pesos.
- Generacion de codigo en el editor sobre Apple Silicon: integrable en extensiones que usen mlx-lm como backend local, con la precaucion de habilitar `--trust-remote-code` al cargar el modelo.
- Resumen y analisis de documentos largos: el contexto de 32K permite procesar articulos tecnicos o informes sin segmentar en fragmentos cortos.
- Aplicaciones de chat multilingue: con soporte para espanol, frances, aleman, portugues, italiano, chino y japones, sirve para soporte o asistencia en multiples idiomas sin modelos adicionales.
- Prototipado rapido de aplicaciones de IA generativa: el comando de inicio con `mlx_lm.generate` facilita validar prompts y resultados antes de invertir en despliegues mayores.
- Experimentacion en investigacion sobre cuantizacion: la propia publicacion incluye metricas de fidelidad que permiten usar este modelo como caso de estudio del impacto de 4-bit frente a 8-bit y BF16.
- Despliegues offline y privacidad: al ejecutarse localmente en Mac Studio o MacBook Pro, es adecuado para entornos sin acceso a red donde los datos no deben salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente a BF16 evaluadas en float32 sobre chat y WikiText-2:

| Variante | Tamano | KL media (texto mixto) | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,64 GB | 0,01738 | 94,17% |
| Xylolabs MLX 8-bit | 2,432078712 GB | 0,00047 | 98,96% |

## Requisitos de hardware

- VRAM/memoria unificada: el autor indica compatibilidad con Apple Silicon desde 36 GB de memoria unificada (Mac Studio M5 Max, MacBook Pro 14" M5 Max con 32 nucleos de GPU) para contexto de 32K; tambien lista configuraciones de 48, 64, 96, 128, 256 y 512 GB.
- GPU recomendadas: el modelo esta en formato MLX, por lo que esta pensado para chips Apple M-series (M5 Max, M5 Ultra). No se menciona soporte para A100, H100 ni RTX 4090 con esta publicacion.
- Consumer GPU (NVIDIA/AMD): no disponible en la informacion proporcionada.
- Opciones de despliegue: mlx-lm (version 0.32.2 recomendada) con `--trust-remote-code`; se enlaza el repo ml-explore/mlx-lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar variantes del mismo modelo:

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Fidelidad reportada |
|---|---|---|---|---:|---|---|
| Xylolabs Aion-1.0-Instruct-2.3B-MLX-4bit | 2,3B | 32K | MLX 4-bit | 1,64 GB | MIT | KL 0,01738; top-1 94,17% |
| Xylolabs Aion-1.0-Instruct-2.3B-MLX-8bit | 2,3B | No disponible | MLX 8-bit | 2,43 GB | MIT | KL 0,00047; top-1 98,96% |
| microsoft/Aion-1.0-Instruct-2.3B (base BF16) | 2,3B | No disponible | No disponible | No disponible | No disponible | Referencia BF16 |
| Otros modelos comparables de ~2,3B | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos del mismo, que no se detallan.
- Riesgo de alucinacion: no se cuantifica; aplican las precauciones habituales de un modelo de 2,3B en tareas de alta precision.
- Perdida de fidelidad por cuantizacion: el 4-bit reduce el acuerdo top-1 al 94,17% frente a BF16, lo que supone un 3,83% de desviacion frente a la version 8-bit (98,96%); en tareas sensibles conviene usar la variante 8-bit.
- Requisito de codigo remoto: mlx-lm exige `--trust-remote-code` porque carga `aion_instruct.py`; conviene auditar dicho archivo antes de ejecutarlo en entornos de produccion.
- Dependencia de plataforma: esta version MLX esta orientada a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o AMD.
- Contexto y memoria: aunque el contexto es de 32K, las tablas del autor asocian este uso a equipos con 36 GB o mas de memoria unificada, por lo que equipos con menos RAM veran limitada la ventana efectiva.
- Idiomas: se listan ocho idiomas sin informacion sobre rendimiento diferencial por idioma.
- Licencia: MIT, lo que permite uso comercial con atribucion; se recomienda revisar el archivo `LICENSE` del repositorio.
- Modelo de 2,3B: no dispone de datos publicados de tool calling ni de agentes; no asumir estas capacidades sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: microsoft/Aion-1.0-Instruct-2.3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de fidelidad: BENCHMARKS.md (en el repositorio de Hugging Face)
- Graficas de accuracy: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/resolve/main/accuracy-kl-dark.png y https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/resolve/main/accuracy-top1-dark.png
