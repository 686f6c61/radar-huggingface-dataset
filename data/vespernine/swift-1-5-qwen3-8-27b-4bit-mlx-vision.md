# vespernine/Swift-1.5-Qwen3.8-27B-4bit-MLX-vision

## Resumen

Swift-1.5-Qwen3.8-27B-4bit-MLX-vision es un checkpoint multimodal en formato MLX de 4 bits que restaura la torre de vision del modelo base Qwen3.8-27B sobre el fine-tune textual Swift 1.5 de UkisAI. El autor, vespernine, no entrena nada: realiza un injerto a nivel de pesos (graft) byte a byte de los 333 tensores de la torre de vision nativa de Qwen3.8-27B sobre el release oficial de UkisAI, que se distribuia como checkpoint solo-texto tras descartar dichos pesos. El resultado es un modelo vision-complete en formato MLX upstream que runtimes como Splash 1.7.3 o superior cargan de forma nativa como multimodal.

El modelo resuelve un problema concreto de empaquetado: el fine-tune Swift 1.5 nunca modifico la torre de vision, de modo que los pesos de la torre del checkpoint base son directamente compatibles con el cerebro Swift. Al restaurarlos sin recuantizar, se recupera la capacidad image-text-to-text sin riesgo de degradacion de calidad, ya que los tensores de vision demostrablemente no pasaron por el proceso de fine-tune.

Con 27.781.423.344 parametros totales, cuantizacion afina de 4 bits (grupo 64), licencia Swift Open License v1.0 para los pesos textuales y Apache 2.0 para la torre de vision, esta pensado para ejecucion en Apple Silicon con memoria unificada. La relevancia actual radica en que permite desplegar un VLM de 27B en un Mac con 24 GB o mas de memoria unificada, algo que los checkpoints en BF16 no permiten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con torre de vision nativa; incluye cabeza MTP |
| Parametros totales | 27.781.423.344 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (validado en escalera de prefill hasta 64K) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (pesos textuales); torre de vision en BF16 |
| Idiomas soportados | en |
| Licencia | Swift Open License v1.0 (pesos textuales) + Apache 2.0 (torre de vision y porciones base) |
| Formato de pesos | safetensors (MLX), shards multiples + `model-vision-tower.safetensors` |
| Tamano de descarga | 16,4 GB (repo 21,5 GB) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal basado en Qwen3.8-27B de Alibaba Cloud, con una torre de vision nativa de 333 tensores en BF16 (921,5 MB) y una cabeza MTP (multi-token prediction) reconocida por los runtimes. Sobre esa base, UkisAI aplico el fine-tune Swift 1.5 y una conversion a MLX de 4 bits (afine, grupo 64) documentada en un `QUANTIZATION_MANIFEST.json`. El autor de este repo no reentrena ni recuantiza: mueve los tensores de vision como rangos de bytes crudos, verificados 333/333 contra el checkpoint base, y actualiza el indice de safetensors. Ademas elimina 501 tensores `visual.*` huerfanos (454,8 MB) presentes en el release upstream que ningun runtime referenciaba.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune Swift 1.5. La innovacion tecnica destacable de este repo es el injerto byte-exacto sin recuantizacion, que preserva la paridad funcional con el modelo base y reduce el tamano de descarga en 454,8 MB respecto al upstream.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (image-text-to-text): descripcion de escenas, colores, formas y posiciones; validado con sonda de imagen ground-truth.
- Generacion de codigo (gate funcional con puntuacion 1.0 en la validacion del autor).
- Matematicas (gate de 0.95 en la validacion del autor).
- Seguimiento de instrucciones estricto (IFEval strict 0.90-0.967).
- Modo de razonamiento con `reasoning_effort` a nivel de peticion (soportado por Splash 1.7.3+); usa etiquetas think.
- Decodificacion especulativa mediante el drafter `incoai/Qwen3.8-27B-DFlash2`.
- Idioma: unicamente ingles declarado.

## Casos de uso

- Asistente multimodal local en Mac: un desarrollador puede servir el modelo con Splash 1.7.3+ y enviar imagenes junto a texto para tareas de descripcion, extraccion de informacion visual o respuesta a preguntas sobre capturas, gracias a la torre de vision restaurada y a los 16,4 GB de descarga que caben en 24 GB de memoria unificada.
- Revision de codigo asistida por capturas: pegar una captura de un error de compilacion o de un diff y pedir explicacion o parche; el modelo combina lectura de imagen con su gate de codigo (1.0 en validacion) y razonamiento multi-paso.
- Prototipado de agentes con tool calling sobre Apple Silicon: usar el modelo como cerebro en pipelines locales donde se necesita razonamiento y llamadas a funciones, con decodificacion especulativa DFlash2 para reducir latencia.
- Evaluacion de modelos multimodales en investigacion: el checkpoint permite comparar el comportamiento vision del fine-tune Swift frente al base Qwen3.8-27B sin recuantizacion, aislando el efecto del injerto.
- Generacion de documentacion tecnica a partir de diagramas: subir un esquema de arquitectura y pedir una descripcion textual estructurada, aprovechando la ventana de contexto validada hasta 64K.
- Automatizacion de soporte en ingles con contexto largo: gestionar conversaciones multi-turno con historial extenso e imagenes adjuntas (capturas de pantalla de usuario) en un entorno local sin enviar datos a la nube.
- Filtrado y clasificacion de contenido visual en lotes: procesar imagenes con prompts cortos y lotes de 2 o 4, segun la escalera de rendimiento validada por el autor.

## Benchmarks y rendimiento

Datos de validacion aportados por el autor (M5 Ultra, 256 GB, ruta de serving de produccion). No son comparaciones contra terceros, sino gates funcionales frente al base Qwen3.8-27B-4bit:

| Metrica | Resultado |
|---|---|
| Gate de codigo | 1.0 |
| IFEval strict | 0.90-0.967 |
| Matematicas | 0.95 |
| SimpleQA | 18-19 / 20 |
| MT-bench | 8,8-9,15 |
| Respuestas degeneradas (reasoning medium) | 0 |
| Paridad de velocidad prefill/decode (1K-64K, gen 128, batches 2/4) | ±1,4% en cada escalon |
| Sonda de vision ground-truth | descripcion exacta de colores, formas y posiciones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: comodo con 24 GB o mas de memoria unificada; validado en M5 Ultra de 256 GB con un presupuesto de serving de 28 GB.
- Descarga: 16,4 GB.
- GPU: exclusivamente Apple Silicon (MLX). No aplica a CUDA (A100, H100, RTX 4090).
- Cabe en Mac con 24 GB o mas de memoria unificada; en configuraciones de 16 GB no hay margen confirmado.
- Despliegue: Splash 1.7.3+ (probado, multimodal nativo, spec-decode DFlash2); mlx-lm 0.32.2 stock (carga pero genera incoherente, no usar); mlx-lm parcheado de UkisAI (segun su `USAGE.md`, no probado por el autor); mlx-vlm (no probado); transformers y vLLM no aplican al formato MLX.
- Latencia y throughput: paridad con Qwen3.8-27B-4bit dentro de ±1,4% en toda la escalera de 1K a 64K; decode igual o mejor con el mismo drafter DFlash2. No se publican valores absolutos de tokens por segundo.
- Muestreo recomendado: `temperature: 1.0, top_p: 0.95, top_k: 20`; la API es greedy si se omiten parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-4bit-MLX-vision (este) | 27,78B | no disponible (validado 64K) | Si (restaurada) | MLX 4-bit | Swift Open v1.0 + Apache 2.0 | Hugging Face |
| ukisai/Swift-1.5-4bit-MLX | 27,78B (aprox.) | no disponible | No (solo texto) | MLX 4-bit | Swift Open v1.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | Si | BF16 safetensors | Apache 2.0 | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | no disponible (drafter) | no disponible | no disponible | MLX | no disponible | Hugging Face |

La diferencia clave frente al release oficial de UkisAI es la presencia de la torre de vision; frente al base Qwen3.8-27B, la cuantizacion a 4 bits y el fine-tune Swift. El drafter DFlash2 es un componente auxiliar, no un modelo comparable en capacidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; hereda los del base Qwen3.8-27B y del fine-tune Swift 1.5.
- Riesgo de alucinacion: no cuantificado; el autor reporta SimpleQA de 18-19/20, pero no sustituye a una evaluacion propia en dominio.
- Idioma: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: los pesos textuales usan Swift Open License v1.0, que exige licencia empresarial por encima de 1.000.000 USD de ingresos brutos anuales. La torre de vision y las porciones base son Apache 2.0. Verificar el uso comercial antes de desplegar.
- Runtime: mlx-lm 0.32.2 stock carga el modelo pero genera texto incoherente; es imprescindible usar Splash 1.7.3+ o el runtime parcheado de UkisAI. No hay soporte en transformers ni vLLM.
- Plataforma: exclusivo Apple Silicon; no desplegable en GPUs NVIDIA.
- Contexto maximo: no declarado; la validacion llega a 64K, pero no se confirma como limite duro.
- El modo de razonamiento consume tokens; reservar margen en `max_tokens` para evitar truncamientos.
- La validacion la realiza el propio autor del injerto; no hay evaluacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/vespernine/Swift-1.5-Qwen3.8-27B-4bit-MLX-vision
- Modelo base textual: https://huggingface.co/ukisai/Swift-1.5-4bit-MLX
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter de decodificacion especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Runtime Splash: https://github.com/incoai/splash
