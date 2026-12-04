# Xylolabs/AREX-2-MLX-8bit

## Resumen

AREX-2-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo BAAI/AREX-2, desarrollada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base emplea la arquitectura qwen3_5 (segun las etiquetas del repositorio) y cuenta con 26.895.993.856 parametros, lo que lo situa en la categoria de modelos densos de aproximadamente 27B. La cuantizacion preserva las normas, escalas y sesgos en BF16 mientras aplica cuantizacion afin de 8 bits con grupo de tamano 64 a los pesos lineales.

El problema que resuelve esta version es doble: por un lado, reduce el peso del modelo desde el BF16 original hasta 28,58 GB, permitiendo su ejecucion en equipos Apple Silicon con 48 GB o mas de memoria unificada; por otro lado, mantiene una fidelidad muy alta respecto al modelo de referencia, con una divergencia KL media de 0,001616 sobre WikiText-2 y una tasa de acuerdo top-1 del 98,42%. Esto la convierte en una opcion practica para inferencia local en Mac sin renunciar practicamente a calidad.

Es relevante ahora porque el ecosistema MLX de Apple esta madurando rapidamente y los desarrolladores que trabajan en Mac necesitan versiones cuantizadas de modelos grandes que funcionen de forma eficiente en Metal. AREX-2-MLX-8bit se publica junto a una variante de 4 bits (15,49 GB) para equipos con menos memoria, ofreciendo una escala de compromiso calidad/tamano bien documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer denso, segun etiquetas del repo) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine g=64 (este repo); 4-bit OBS mixto 4/6/8-bit (repo hermano) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 sigue la arquitectura qwen3_5, un transformer denso de aproximadamente 27B parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponderia al repositorio del modelo base BAAI/AREX-2, no incluido en la informacion proporcionada.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Se aplica cuantizacion afin de 8 bits con grupo de tamano 64 sobre los pesos lineales, manteniendo normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. La calibracion se realizo con el metodo Hessian OBS (segun se indica en las notas de actualizacion), y la evaluacion de fidelidad se hizo mediante divergencia KL y acuerdo top-1 contra la referencia BF16 sobre WikiText-2 y prosa reservada. La variante de 4 bits usa cuantizacion mixta 4/6/8-bit tambien con calibracion OBS.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline text-generation.
- Razonamiento y comprension del lenguaje heredados del modelo base BAAI/AREX-2 (no se detallan capacidades especificas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los idiomas no estan declarados en el repositorio.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Inferencia optimizada para Apple Silicon mediante MLX y Metal.

## Casos de uso

- Inferencia local en Mac para desarrollo: un desarrollador con un MacBook Pro de 48 GB puede ejecutar el modelo a 32K de contexto con `mlx_lm.generate`, usando el modelo como asistente de codigo o de redaccion sin depender de la nube.
- Prototipado de aplicaciones conversacionales: gracias a la fidelidad de 98,42% top-1 respecto a BF16, sirve para validar prompts y flujos conversacionales en local antes de desplegar la version completa en servidor.
- Generacion de texto y redaccion asistida en estaciones de trabajo Apple: el modelo cabe en 48 GB de memoria unificada, lo que permite integrarlo en herramientas de escritorio para resumen, reescritura y generacion de borradores.
- Evaluacion comparativa de cuantizaciones: al publicarse junto a la variante de 4 bits, permite medir el impacto real de la cuantizacion en tareas propias usando las metricas KL y top-1 ya documentadas.
- Procesamiento de documentos largos: con 32K de contexto puede manejar articulos, informes o conversaciones extensas en una sola pasada, util para analisis de contratos o documentacion tecnica en local.
- Investigacion en eficiencia de inferencia: sirve como referencia para estudiar tecnicas de cuantizacion (afin g=64, OBS) y su efecto en la calidad, con datos de calibracion publicados.
- Educacion y demostraciones offline: al ejecutarse sin conexion en hardware consumer de Apple, es adecuado para talleres y demos donde no se puede usar API externa.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | MLX 8-bit (28,58 GB) | MLX 4-bit OBS (15,49 GB) |
|---|---:|---:|
| KL media WikiText-2 | 0,001616 | 0,023979 |
| Top-1 WikiText-2 | 98,42% | 93,31% |
| KL media held-out | 0,001663 | 0,047571 |
| Top-1 held-out | 98,80% | 92,84% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 48 GB para ejecutar la version de 8 bits (28,58 GB de pesos) con 32K de contexto, segun la tabla del autor.
- Equipos compatibles: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 48, 64, 128 o 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon y Metal.
- Cabe en GPU consumer: solo en el sentido de Apple Silicon unificado; no es un formato para GPUs NVIDIA o AMD convencionales.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/AREX-2-MLX-8bit | ~26,9B | 32K | MLX safetensors 8-bit | Apache 2.0 | Fidelidad 98,42% top-1 vs BF16 |
| Xylolabs/AREX-2-MLX-4bit | ~26,9B | 32K | MLX safetensors 4-bit mixto | Apache 2.0 | 15,49 GB, 93,31% top-1 |
| BAAI/AREX-2 (base) | ~26,9B | no disponible | BF16 | Apache 2.0 (segun este repo) | Referencia sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- La model card no declara los idiomas soportados; el rendimiento fuera del ingles (o de los idiomas del modelo base) no esta documentado.
- No se han publicado benchmarks de tareas (razonamiento, codigo, matematicas), por lo que la calidad en uso real solo puede inferirse de la fidelidad de cuantizacion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluacion especifica publicada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base BAAI/AREX-2 antes de producción.
- La cuantizacion introduce una pequena degradacion (KL 0,0016 en 8 bits); para tareas de alta precision puede ser preferible el BF16 original.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
