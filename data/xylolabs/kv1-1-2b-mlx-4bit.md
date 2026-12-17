# Xylolabs/KV1-1.2B-MLX-4bit

## Resumen

KV1-1.2B-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo KV1-1.2B de klein-ml, publicado por Xylolabs. A su vez, el modelo base deriva de LiquidAI/LFM2.5-1.2B-Instruct, de modo que la arquitectura subyacente es la familia LFM2 (tag `lfm2`) con aproximadamente 1,2 mil millones de parametros. El checkpoint esta pensado para ejecutarse con `mlx-lm >= 0.32.2` en Apple Silicon y, segun la model card, tambien en Linux con CUDA 12.

El modelo resuelve el problema de desplegar un LLM conversacional de ~1,2B en hardware muy modesto: el repo ocupa 0,7 GB y la model card indica que cabe en cualquier Mac con Apple Silicon o en una GPU con 2 GB o mas de memoria a 32K de contexto. La cuantizacion emplea un esquema propio de Xylolabs (tensix-bfp-gptq) y el checkpoint incluye una KV cache de 2 bits, aunque `mlx-lm` estandar usa su propia cache.

Su relevancia practica radica en que permite inferencia local de un modelo conversacional con contexto de 32K en un portatil, con una perdida de fidelidad medida frente a BF16 (KL media de 0,1047 en WikiText-2 y 82,4 % de acuerdo top-1). Es una opcion de bajo coste para prototipado, agentes ligeros y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI, tag `lfm2`); detalles internos no disponibles |
| Parametros totales | ~1,2B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la model card) |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit de Xylolabs y builds GGUF |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (Liquid AI, Inc.); uso comercial permitido con ingresos anuales inferiores a 10 M USD |
| Formato de pesos | safetensors (MLX), 0,659 GB para la variante 4-bit |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo: Xylolabs parte de klein-ml/KV1-1.2B (derivado de LiquidAI/LFM2.5-1.2B-Instruct) y aplica un esquema de cuantizacion post-entrenamiento de 4 bits orientado a MLX, con el pipeline tensix-bfp-gptq del autor. El checkpoint incluye una KV cache cuantizada a 2 bits propia, que `mlx-lm` estandar no aprovecha (usa su cache habitual).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF o DPO en el modelo base. Tampoco se detallan innovaciones de arquitectura mas alla de la familia LFM2. La unica informacion tecnica verificable es la cuantizacion y las metricas de fidelidad frente a BF16 publicadas por el autor.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredados del modelo Instruct base.
- Contexto de 32K tokens, adecuado para conversaciones multi-turno y documentos medianos.
- Capacidad multilingue: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion local en Apple Silicon via MLX y en Linux con CUDA 12 mediante `mlx-lm[cuda12]`.

## Casos de uso

- Asistente conversacional local en portatil: con 0,659 GB de pesos y 32K de contexto, el modelo cabe en cualquier Mac con Apple Silicon y permite un chatbot privado sin conexion a la nube, util para prototipos y demos.
- Generacion de texto en el borde (edge): al requerir solo 2 GB de memoria, puede integrarse en dispositivos con GPU integrada para tareas de resumen, clasificacion o redaccion asistida.
- Procesamiento de documentos medianos: la ventana de 32K permite resumir articulos, informes o hilos de correo sin troceado agresivo.
- Prototipado rapido de aplicaciones LLM: el tamano reducido acelera la iteracion en desarrollo y permite comparar prompts y flujos antes de migrar a un modelo mayor.
- Evaluacion de cuantizacion: el autor publica metricas KL y acuerdo top-1 frente a BF16, lo que lo convierte en un caso de estudio para medir el impacto de 4 bits en calidad.
- Filtrado y moderacion de contenido en local: un modelo de 1,2B con contexto largo puede clasificar y etiquetar texto en pipelines de bajo coste.
- Educacion e investigacion: ejecucion en hardware de consumo para experimentos de interpretabilidad o evaluacion comparativa sin infraestructura cloud.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor (KL media y acuerdo top-1 en fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,659 GB | 0,104739 | 82,402 % | 0,067397 | 88,000 % | 0,099935 | 82,941 % |
| Xylolabs MLX 8-bit | 1,243646 GB | 0,001219 | 98,020 % | 0,000999 | 98,618 % | 0,001056 | 98,137 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2 GB o mas para inferencia a 32K de contexto, segun la model card (pesos de 0,659 GB mas cache KV y overhead).
- GPU recomendadas: cualquier Apple Silicon (M1 o posterior) mediante MLX; en Linux, GPU con CUDA 12 y 2 GB o mas de memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas, y en Mac con memoria unificada.
- Opciones de despliegue: `mlx-lm >= 0.32.2` (comando `mlx_lm.generate`); en Linux con CUDA 12, `mlx-lm[cuda12]`. Existen builds GGUF en Xylolabs/KV1-1.2B-GGUF para llama.cpp/Ollama, aunque no se detallan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-MLX-4bit | ~1,2B | 32K | MLX safetensors, 4-bit | LFM Open License v1.0 | 0,659 GB; KL WikiText-2 0,1047 |
| Xylolabs/KV1-1.2B-MLX-8bit | ~1,2B | 32K | MLX safetensors, 8-bit | LFM Open License v1.0 | 1,24 GB; KL WikiText-2 0,0012 |
| klein-ml/KV1-1.2B | ~1,2B | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | no disponible | LFM Open License v1.0 | Modelo Instruct original del que deriva |

No se dispone de datos de rendimiento de tareas (benchmarks) para comparar calidad entre estos modelos; la unica comparativa publicada es la fidelidad de cuantizacion frente a BF16.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida notable de fidelidad: KL media de 0,1047 en WikiText-2 y 82,4 % de acuerdo top-1, frente a 98 % en la variante 8-bit. Para tareas sensibles a precision conviene usar 8-bit o BF16.
- La KV cache de 2 bits incluida en el checkpoint no se usa con `mlx-lm` estandar, por lo que el consumo real de memoria y la calidad pueden diferir de lo esperado.
- Idiomas soportados no declarados; no hay garantia de buen rendimiento en castellano.
- Riesgo de alucinacion propio de un modelo de ~1,2B; no apto para tareas de alta precision sin verificacion.
- Licencia LFM Open License v1.0: el uso comercial exige ingresos anuales inferiores a 10 M USD; revisar LICENSE y NOTICE antes de desplegar en produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales; no asumir su disponibilidad.
- El modelo es una cuantizacion de terceros (Xylolabs) sobre un modelo base de klein-ml; el soporte y las garantias dependen del autor de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo Instruct original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Builds GGUF: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de metricas: BENCHMARKS.md y accuracy-by-size.csv (enlazados desde la model card del repo)
