# tjarvis91/qovaryx-350m-scratch-base-v2

## Resumen

Qovaryx 350M scratch base v2 es un modelo de lenguaje decoder-only de 345.355.200 parametros publicado por el usuario tjarvis91 en Hugging Face. No es un modelo entrenado: se distribuye como inicializacion aleatoria reproducible, es decir, pesos sin entrenar que sirven como punto de partida para preentrenamiento desde cero. El autor lo presenta explicitamente como una base documentada con arquitectura, tokenizer y scripts de entrenamiento, sin ninguna pretension de calidad generativa.

La relevancia del modelo es metodologica, no funcional. Frente a su version anterior (v1), que requeria `trust_remote_code=True` y pesos en pickle, la v2 carga con las clases estandar de Transformers (`LlamaForCausalLM`) y usa safetensors en float32, lo que elimina la ejecucion de codigo del repositorio durante la carga. La arquitectura sigue el patron de SmolLM2-360M en numero de capas, anchura y dimension feed-forward, con atencion de consultas agrupadas (GQA) y SwiGLU, y anade un tokenizer byte-level BPE de 32.000 entradas con marcadores de chat y de herramientas.

El modelo resuelve un problema concreto de infraestructura de investigacion: proporcionar una base pequena, reproducible y auditable para experimentos de preentrenamiento en entornos con recursos limitados. Su contexto configurado es de 4.096 tokens con base RoPE de 100.000, y el repositorio incluye un script de verificacion (`verify_base.py`) y un arranque de entrenamiento (`train.py`) con configuracion AdamW en fp32. No debe confundirse con un modelo listo para produccion: sus logits iniciales son esencialmente aleatorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (pre-norm RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 345.355.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (base RoPE 100.000) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (el tokenizer esta centrado en ingles y Python; otros idiomas caen a bytes) |
| Licencia | Apache-2.0 con atribucion |
| Formato de pesos | safetensors, float32 |

Datos arquitectonicos adicionales: 32 capas, anchura 960, 15 cabezas de atencion y 5 cabezas KV (tamano de cabeza 64), anchura feed-forward 2.560, vocabulario de 32.000 entradas. El embedding atado supone 30.720.000 parametros, el 8,9% del total.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con las elecciones estandar de la familia Llama: normalizacion RMSNorm previa a cada subcapa, embeddings posicionales rotatorios, activacion SwiGLU en la feed-forward y atencion de consultas agrupadas con 15 cabezas de consulta y 5 de clave-valor. El autor indica que las dimensiones siguen a SmolLM2-360M y que la relacion profundidad-anchura sigue el criterio "deep-thin" de MobileLLM. Se mantienen los embeddings de entrada y salida atados. El autor declara haber evaluado y descartado QK-norm, mezcla de expertos, atencion latente multi-cabeza y optimizadores de la familia Muon, por no haberlos validado en ejecuciones de entrenamiento comparables.

No hay entrenamiento realizado. Los pesos son una inicializacion aleatoria con desviacion estandar calculada como 1/raiz(fan-in), con los escritores de residual escalados por 1/raiz(2 x capas) y el embedding a 0,5/raiz(anchura). El repositorio incluye un script de entrenamiento (`train.py`), una configuracion (`train_config.json`) y una guia (`TRAINING.md`) con receta AdamW en fp32. El autor reporta una perdida inicial de 10,59 frente a ln(32.000) = 10,37 en la muestra incluida, y un smoke test de 20 pasos en CPU que baja la perdida de 10,53 a 5,41, advirtiendo explicitamente que esa caida no es senal de calidad y puede reflejar memorizacion de la muestra plantilla.

El tokenizer es un byte-level BPE de 32.000 entradas compartido por las cuatro variantes de la familia v2. Incluye tokens de control para ChatML (`<|im_start|>`, `<|im_end|>`), llamadas a herramientas (`<|tool_call|>`, `<|tool_result|>`) y ocho identificadores reservados. El autor publica una comparacion en texto retenido: frente al tokenizer v1 de 32.000 entradas, el v2 empeora un 2,7% en web en ingles y un 12,3% en JSON con numeros, pero mejora un 40,2% en codigo Python, porque fusiona secuencias de espacios en blanco y separa los digitos uno a uno.

## Capacidades

- Generacion de texto: no disponible en los pesos publicados; al ser una inicializacion aleatoria, la generacion no es coherente.
- Razonamiento, codigo y matematicas: no disponible; no hay entrenamiento que sustente estas capacidades.
- Tool calling: el tokenizer incluye marcadores `<|tool_call|>` y `<|tool_result|>`, pero el modelo no ha sido entrenado para usarlos.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas por diseno al ingles; el tokenizer esta centrado en ingles y Python y recurre a bytes para otros idiomas.
- Capacidad especial: plantilla de chat ChatML incluida en el repositorio, sin pesos entrenados que la aprovechen.
- Infraestructura: carga con las clases Auto de Transformers sin `trust_remote_code`, verificacion de parametros y forward pass incluida en el repositorio.

## Casos de uso

- Preentrenamiento desde cero en recursos limitados: el modelo sirve como inicializacion reproducible de 345M parametros para experimentos de preentrenamiento en una o pocas GPU, con un script y una configuracion ya preparados.
- Investigacion sobre inicializacion: las reglas de escala por anchura y profundidad documentadas permiten estudiar el efecto de la inicializacion en la estabilidad del entrenamiento temprano.
- Reproducibilidad de experimentos: la inicializacion determinista y los pesos en safetensors float32 facilitan repetir ejecuciones y comparar recetas de entrenamiento con un punto de partida fijo.
- Pruebas de infraestructura de entrenamiento: el smoke test de 20 pasos permite validar pipelines de datos, bucles de optimizacion y configuraciones de memoria antes de lanzar ejecuciones largas.
- Desarrollo de tokenizers para codigo: el tokenizer v2, con su mejora del 40,2% en Python, puede evaluarse como componente independiente en proyectos centrados en codigo.
- Base para ajuste fino docente: util como punto de partida en cursos y talleres donde se ensena el ciclo completo de preentrenamiento y ajuste sin depender de pesos preentrenados de terceros.
- Auditoria de seguridad en carga de modelos: la migracion de pickle a safetensors y la eliminacion de codigo remoto lo convierten en un ejemplo practico de carga segura con las clases Auto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no formula ninguna afirmacion de calidad ni benchmark de modelo entrenado. Los unicos datos numericos publicados son de verificacion tecnica: perdida inicial de 10,59 frente a ln(32.000) = 10,37, logits finitos con forma [4, 256, 32000] en un forward de 4 x 256 tokens, y smoke test de 20 pasos en CPU con perdida de 10,53 a 5,41.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 1,38 GB (345,4M x 4 bytes); en bf16 serian unos 0,69 GB, aunque el autor solo publica float32.
- Entrenamiento: el script usa una receta AdamW con maestro en fp32, que requiere memoria para pesos, gradientes y estados del optimizador; el autor no publica cifras de VRAM, solo que el smoke test corre en CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en cualquier GPU consumer con al menos 4-6 GB para inferencia en float32.
- Cabe en GPU consumer: si, por tamano de pesos; el autor no confirma configuraciones concretas.
- Opciones de despliegue: Transformers con las clases Auto (verificado con transformers 5.27.1 y torch 2.15.0+cpu); el tag del repositorio incluye text-generation-inference, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx 350M scratch base v2 | 345.355.200 | 4.096 | Sin entrenar (inicializacion aleatoria) | Apache-2.0 | Hugging Face |
| SmolLM2-360M | no disponible en la informacion proporcionada | no disponible | Entrenado | no disponible | Hugging Face |
| MobileLLM (referencia deep-thin) | no disponible en la informacion proporcionada | no disponible | Entrenado | no disponible | no disponible |

La comparacion con SmolLM2-360M y MobileLLM se limita a la arquitectura: el autor cita ambos trabajos como fuente de las dimensiones y del criterio de profundidad-anchura, pero no publica una comparacion de rendimiento porque su modelo no esta entrenado. No se dispone de datos de benchmarks ni de parametros exactos de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios y no entrenados: la generacion de texto no es util y no debe usarse en produccion ni en evaluaciones de calidad.
- El autor advierte que la perdida decreciente del smoke test no es senal de calidad y puede reflejar memorizacion de la muestra incluida.
- El tokenizer esta centrado en ingles y Python; otros idiomas caen a la tokenizacion por bytes, con el coste asociado.
- El tokenizer v2 empeora frente al v1 en web en ingles (+2,7%) y en JSON con numeros (+12,3%), y separa los digitos uno a uno.
- La licencia Apache-2.0 exige atribucion segun la seccion de atribucion del repositorio; conviene revisarla antes de uso comercial.
- El repositorio incluye scripts de entrenamiento que el usuario ejecuta bajo su responsabilidad; el autor recomienda revisar scripts y dependencias antes de ejecutarlos.
- No se documentan sesgos, riesgos de alucinacion ni comportamientos en produccion porque no hay modelo entrenado que evaluar.
- La compatibilidad con motores de inferencia distintos de Transformers no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2
- Version anterior v1: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- Paper MobileLLM (arxiv:2402.14905): https://arxiv.org/abs/2402.14905
- Paper referenciado (arxiv:2502.02737): https://arxiv.org/abs/2502.02737
- Paper GQA (arxiv:2305.13245): https://arxiv.org/abs/2305.13245
- Paper referenciado (arxiv:2405.14591): https://arxiv.org/abs/2405.14591
- Paper RoPE (arxiv:2203.03466): https://arxiv.org/abs/2203.03466
- Paper referenciado (arxiv:2405.18392): https://arxiv.org/abs/2405.18392
