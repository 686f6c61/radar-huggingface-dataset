# Xylolabs/DaisyRose-27B-MLX-4bit

## Resumen

DaisyRose-27B-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo RadixArk/DaisyRose-27B, publicada por Xylolabs. El modelo base es un transformer de aproximadamente 26.900 millones de parametros (26.895.993.856 segun los safetensors del repo) etiquetado con la arquitectura `qwen3_5`, lo que lo situa en la familia de modelos derivados de Qwen 3.5. Esta version esta pensada especificamente para ejecutarse en hardware Apple Silicon mediante la libreria `mlx-lm`, y ocupa 15,49 GB en disco.

El problema que resuelve es el de permitir ejecutar un modelo de casi 27.000 millones de parametros en equipos de consumo con memoria unificada, como un Mac Studio con 36 GB, manteniendo una fidelidad alta respecto al modelo original en BF16: una divergencia KL media de 0,019141 y un 93,52% de acuerdo top-1 en WikiText-2. Es relevante ahora porque el ecosistema MLX permite aprovechar la memoria unificada de los chips Apple para inferencia local de modelos grandes, algo que en GPUs discretas de consumo resulta inviable sin cuantizaciones mas agresivas.

La conversion omite explicitamente la torre de vision del modelo base, por lo que esta variante es solo de texto. La licencia es Apache 2.0, lo que facilita su uso comercial, y el repo incluye documentacion de precision comparada con la version de 8 bits y con el modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia `qwen3_5` (etiqueta del repo) |
| Parametros totales | 26.895.993.856 (~26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun hardware (128K en configuracion de 36 GB) |
| Tipos de cuantizacion | 4 bits (esta version); existe variante de 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5`, que sugiere un transformer derivado de la familia Qwen 3.5. No se especifica si emplea mezcla de expertos (MoE), atencion lineal u otras innovaciones. El numero de parametros (26,9 mil millones) es coherente con un modelo denso de esa escala, pero no se confirma en la documentacion proporcionada.

Respecto al entrenamiento, la model card de esta cuantizacion no aporta datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Esta ficha describe una conversion de pesos, no un entrenamiento: Xylolabs tomo los pesos de texto de RadixArk/DaisyRose-27B, los convirtio a MLX y los cuantizo a 4 bits, omitiendo la torre de vision. La model card indica que la version de 4 bits fue reemplazada el 2026-12-02 para mejorar la fidelidad (KL en WikiText-2 de 0,0440 a 0,0191). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se detallan en la model card.
- Procesamiento solo de texto: la conversion omite la torre de vision, por lo que no admite imagenes.
- Contexto largo: hasta 256K tokens en configuraciones de memoria amplia (segun la tabla de hardware del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado.

## Casos de uso

- Inferencia local en Mac con memoria unificada: un Mac Studio con 36 GB puede ejecutar el modelo a 4 bits con contexto de 128K, lo que permite trabajar con documentos largos sin enviar datos a la nube.
- Asistente de desarrollo en local: al ejecutarse con `mlx-lm chat`, puede usarse como asistente de codigo en el propio equipo, manteniendo el codigo y los datos dentro del entorno del desarrollador.
- Procesamiento de documentos extensos: con ventanas de hasta 256K tokens en equipos de 48 GB o mas, es adecuado para resumir o analizar contratos, informes o bases de codigo completas.
- Prototipado y experimentacion: la licencia Apache 2.0 y el formato MLX facilitan probar tecnicas de prompting o RAG en local antes de pasar a produccion.
- Chat conversacional offline: la etiqueta `conversational` y el pipeline de generacion de texto permiten montar un chatbot de uso interno sin conexion.
- Evaluacion de cuantizacion: sirve como referencia practica para medir el impacto de la cuantizacion a 4 bits frente a 8 bits o BF16 en tareas propias, usando las metricas KL y top-1 publicadas como punto de partida.
- Despliegue en estaciones de trabajo Apple: equipos con 64 GB o mas pueden usar la variante de 8 bits del mismo autor si se requiere mayor fidelidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media respecto a BF16 y acuerdo top-1) sobre WikiText-2, chat y texto reservado. No se publican resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K).

| Version | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 15,49 GB | 0,019141 | 93,52% | 0,030330 | 94,82% | 0,037781 | 93,60% |
| MLX 8-bit | 28,58 GB | 0,001034 | 97,887% | 0,002293 | 98,623% | 0,001117 | 98,539% |

## Requisitos de hardware

- VRAM/memoria estimada: 15,49 GB de pesos en 4 bits; el consumo real anade cache KV segun la longitud de contexto.
- Hardware Apple: Mac Studio M5 Max con 32 nucleos de GPU y 36 GB de memoria unificada (contexto 128K); M5 Max de 40 nucleos con 48 GB (256K); M5 Ultra con 96 GB o mas (256K).
- GPU discretas: el formato MLX esta disenado para Apple Silicon; no se documenta soporte en GPUs NVIDIA o AMD para esta conversion.
- Cabe en equipos de consumo Apple con 36 GB o mas de memoria unificada.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B MLX 4-bit | ~26,9 mil millones | 128K-256K | MLX safetensors | Apache 2.0 | Esta ficha; 15,49 GB |
| DaisyRose-27B MLX 8-bit | ~26,9 mil millones | 256K | MLX safetensors | Apache 2.0 | 28,58 GB; mayor fidelidad (KL 0,001034 en WikiText-2) |
| RadixArk/DaisyRose-27B (base) | ~26,9 mil millones | no disponible | safetensors | Apache 2.0 | Modelo original en BF16 con torre de vision |

No se dispone de datos de benchmarks de capacidad para comparar con alternativas de la misma categoria; la comparacion se limita a las variantes de cuantizacion del mismo modelo.

## Limitaciones y advertencias

- Solo texto: la conversion omite la torre de vision, por lo que no puede procesar imagenes aunque el modelo base si pudiera.
- Formato especifico de Apple Silicon: requiere MLX y `mlx-lm`; no es directamente usable en GPUs NVIDIA ni en la mayoria de stacks de servidor.
- Perdida de fidelidad por cuantizacion: 93,52% de acuerdo top-1 en WikiText-2 implica que aproximadamente 1 de cada 15 tokens puede diferir del modelo en BF16.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idiomas: no se especifica que idiomas soporta; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Contexto: la ventana de 256K depende de la memoria del equipo; en configuraciones de 36 GB se limita a 128K.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero `NOTICE` por las condiciones de la conversion.
- Tool calling y agentes: no documentados; no asumir su disponibilidad sin probarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Variante de 8 bits: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
