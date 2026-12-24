# Zenith-horrizon-studio-ai/Mia-AI-Open-27B

## Resumen

Mia AI Open 27B es una arquitectura de lenguaje de tipo Mixture-of-Experts desarrollada desde cero por Zénith Horrizon Studio AI. El modelo emplea un decoder Transformer de 16 capas con 32 cabezas de atencion y un mecanismo MoE de 8 expertos por capa, activando los 2 expertos principales por token. El total de parametros asciende a 27.892.781.056, con aproximadamente 8.570 millones activos por token incluyendo componentes compartidos y expertos seleccionados.

El lanzamiento es una **inicializacion aleatoria**: no ha recibido preentrenamiento, ajuste supervisado ni ningun otro tipo de entrenamiento. Por tanto, no ha adquirido representaciones del lenguaje ni capacidades conversacionales, y su utilidad practica actual se limita a la investigacion arquitectonica, la validacion de infraestructura de entrenamiento y la gestion de checkpoints.

Es relevante en el contexto open source por su caracter de proyecto experimental de arquitectura MoE a gran escala publicado bajo Apache 2.0, lo que permite inspeccionar y reutilizar el diseno completo (SwiGLU, RMSNorm, RoPE, enrutado top-2) como base para futuros experimentos de entrenamiento. Su configuracion de contexto maxima es de 8.192 tokens y su precision objetivo es BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder + MoE (top-2 de 8 expertos por capa) |
| Parametros totales | 27.892.781.056 (27,89 B) |
| Parametros activos | Aproximadamente 8,57 B por token (no es MoE puro en calculo efectivo: incluye componentes compartidos) |
| Longitud de contexto | 8.192 tokens (configuracion maxima) |
| Tipos de cuantizacion | No disponible (no se han publicado cuantizaciones; precision objetivo BF16) |
| Idiomas soportados | Ingles (en) y frances (fr), segun la model card; sin capacitacion linguistica efectiva |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de Hugging Face con libreria transformers; el formato de checkpoint no se explicita) |

Datos adicionales de arquitectura: hidden size 4.096, 16 capas Transformer, 32 cabezas de atencion, vocabulario de 128.000 tokens, funcion de activacion SwiGLU, normalizacion RMSNorm, codificacion posicional RoPE, inicializacion aleatoria.

## Arquitectura y entrenamiento

El modelo combina un decoder Transformer clasico con un mecanismo de Mixture-of-Experts. En cada una de las 16 capas hay 8 expertos y el enrutador selecciona los 2 expertos principales por token. La distribucion de parametros es: embeddings de entrada 524.288.000, proyeccion de salida 524.288.000, capas de atencion 1.073.741.824, expertos MoE 25.769.803.776, redes de enrutado 524.288 y RMSNorm 135.168, sumando el total indicado.

No existe entrenamiento asociado a esta publicacion. La model card declara explicitamente que los parametros se inicializan de forma aleatoria, que no se ha realizado preentrenamiento ni ajuste fino y que no hay RLHF ni DPO. Tampoco experimentos de datos de entrenamiento, numero de tokens o composicion del dataset. La innovacion tecnica aquí es exclusivamente de diseno: la integracion desde cero de un MoE top-2 sobre decoder Transformer con SwiGLU, RMSNorm y RoPE, publicado con pesos y arquitectura bajo Apache 2.0 para servir de base a futuros experimentos.

## Capacidades

- Generacion de texto: **no disponible en la practica**; al tratarse de un modelo sin entrenar, la salida es ruido.
- Razonamiento, codigo y matematicas: no disponible (sin entrenamiento).
- Vision y audio: no soportados.
- Soporte de tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: los metadatos declaran ingles y frances, pero no hay aprendizaje linguistico efectivo.
- Capacidades especiales (modo thinking, audio, vision): no disponibles.
- Utilidad real actual: validacion de la arquitectura, pruebas de carga, desarrollo de infraestructura de entrenamiento y gestion de checkpoints en frameworks de transformers.

## Casos de uso

- Validacion de infraestructura de entrenamiento: el checkpoint permite probar pipelines de carga, paralelismo de tensores/pipeline y estrategias de sharding de un MoE de 27,89 B con 55,8 GB en BF16 antes de invertir en un entrenamiento real.
- Investigacion de mecanismos de enrutado: el diseno top-2 sobre 8 expertos sirve como banco de pruebas para estudiar balanceo de carga, colapso de expertos y politicas de enrutamiento en condiciones controladas.
- Base para experimentos de preentrenamiento: el modelo puede inicializarse desde cero o usarse como base de comparacion para estudios de arquitectura (SwiGLU vs otras FFN, RoPE, RMSNorm) sin partir de modelos cerrados.
- Desarrollo de frameworks de inferencia: util para probar y depurar implementaciones de atencion, kernels de MoE y cuantizacion sobre una arquitectura concreta antes de liberar modelos entrenados.
- Generacion de checkpoints sinteticos: un modelo sin entrenar con la misma configuracion facilita la creacion de fixtures para tests de carga, serializacion y compatibilidad en herramientas de despliegue (vLLM, TGI, llama.cpp).
- Benchmarking de memoria y throughput: permite medir requisitos de VRAM/BF16 y latencia de un MoE de 27,89 B con 8,57 B activos por token en distintas configuraciones de sharding y cuantizacion.
- Educacion y reproduccion arquitectonica: como publicacion "from-scratch" bajo Apache 2.0, sirve para estudiar la distribucion de parametros de un MoE y los componentes de un decoder Transformer moderno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay benchmarks, que el modelo no esta entrenado y que no ha adquirido capacidades conversacionales. No deben reportarse cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- **Pesos en BF16**: aproximadamente 55,8 GB de almacenamiento para el checkpoint completo; al menos 60 GB para pesos y metadatos segun la model card.
- **VRAM estimada para inferencia**: depende de la estrategia de sharding y ejecucion; la model card no ofrece cifras verificadas. Como referencia orientativa, un MoE de 27,89 B en BF16 excede lo disponible en GPUs de consumo individuales.
- **GPUs recomendadas**: el autor no especifica GPU concretas. Por tamano y arquitectura MoE, en BF16 cabe en GPU de 80 GB (A100/H100) con memoria suficiente si se activa solo una fraccion de parametros, verificando la implementacion; con sharding a varias GPUs el checkkpoint completo de 55,8 GB requiere al menos dos GPUs de 40 GB o una de 80 GB.
- **GPU de consumo (RTX 4090, 24 GB)**: no cabe el checkpoint completo en BF16 sin cuantizacion. No se han publicado cuantizaciones (GGUF, AWQ, GPTQ), por lo que no es posible confirmar si cabria en consumer GPU. No disponible.
- **Opciones de despliegue**: libreria `transformers` (la model card usa `library_name: transformers`). No se han publicado configuraciones verificadas para vLLM, llama.cpp, Ollama ni TGI. Los tags incluyen `endpoints_compatible`, pero la model card advierte que la compatibilidad de inferencia y despliegue debe validarse.
- **Latencia y throughput**: no disponibles. La model card no publica mediciones y el modelo no tiene entrenamiento; cualquier cifra seria especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mia AI Open 27B | 27,89 B | ~8,57 B | 8.192 | No (inicializacion aleatoria) | Apache 2.0 | Hugging Face (transformers) |
| Alternativas MoE open source de tamano similar | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card no incluye comparativas con otros modelos, por lo que no se pueden ofrecer cifras de rendimiento frente a alternativas.

## Limitaciones y advertencias

- **Modelo sin entrenar**: los parametros son aleatorios; no hay comprension del lenguaje, generacion coherente ni capacidades conversacionales. No debe usarse en produccion.
- **Sin benchmarks**: no existen resultados de evaluacion; cualquier expectativa de rendimiento es infundada.
- **Riesgo de alucinacion**: irrelevante en la practica porque el modelo no produce texto con sentido; las salidas son ruido aleatorio.
- **Idiomas**: los metadatos declaran en y fr, pero no hay entrenamiento linguistico real.
- **Contexto**: configuracion maxima de 8.192 tokens, sin evidencia de comportamiento efectivo a esa longitud.
- **Licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; no impone restricciones especificas para uso comercial, pero el estado experimental impide un uso fiable.
- **Caveats de produccion**: compatibilidad de inferencia y despliegue sin validar; no se han publicado cuantizaciones ni formatos GGUF; requisitos de memoria en BF16 (~55,8 GB) elevados; el tagname "27B" corresponde al total de parametros, no a los activos (~8,57 B).
- **Autor y apoyo**: proyecto de un estudio (Zenith-horrizon-studio-ai) sin historial publico de descargas ni likes en el momento de la consulta; soporte y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zenith-horrizon-studio-ai/Mia-AI-Open-27B
- Organizacion autora: https://huggingface.co/Zenith-horrizon-studio-ai
- Paper tecnico: no disponible
- Repositorio de codigo: no disponible
- Demo o Space: no disponible
- Blog o anuncio: no disponible
