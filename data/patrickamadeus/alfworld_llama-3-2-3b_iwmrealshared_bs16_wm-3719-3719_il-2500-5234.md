# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2500.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. El nombre del repositorio codifica el contexto de entrenamiento: se trata de un experimento sobre el entorno ALFWorld (un benchmark de tareas de agente en mundos textuales tipo TextWorld), con la variante "IWM" (probablemente "Imagined World Model") y los identificadores de pasos de entrenamiento 3719 y 2500 sobre un total de 5234. El modelo tiene 3.606.752.256 parametros reales segun los pesos en safetensors.

La relevancia de este modelo es acotada: no es un modelo de proposito general, sino un artefacto de investigacion ligado a un repositorio concreto (`github.com/patrickamadeus/imagined-experience`), en la rama `repro/srreal`. El autor indica explicitamente que se publican solo los pesos, no el estado del optimizador, y que la carpeta `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git. Esto lo convierte en un recurso para reproducibilidad de experimentos, no en un modelo listo para produccion.

La model card es minima: no incluye descripcion de capacidades, datos de entrenamiento, benchmarks ni instrucciones de uso. Toda la informacion disponible se limita a la identificacion del modelo base, la licencia (llama3.2) y los metadatos del entrenamiento. Cualquier evaluacion de rendimiento debe hacerse por tanto de forma empirica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma que se conserve tras el fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay versiones GGUF ni cuantizadas en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7.2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento publicado | 2.500 de 5.234 |
| Entorno de entrenamiento | ALFWorld (run `srralfabreal`, brazo IWM) |
| Repositorio de codigo | github.com/patrickamadeus/imagined-experience (rama `repro/srreal`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención causal, normalización RMSNorm, activaciones SwiGLU y RoPE para codificacion posicional. El modelo base fue entrenado por Meta con un pipeline que incluye preentrenamiento, ajuste supervisado y optimizacion por preferencias (RLHF/DPO), pero el fine-tune aqui publicado no documenta que tecnicas adicionales se aplicaron mas alla del entrenamiento sobre el entorno ALFWorld.

Segun la model card, se trata de un checkpoint intermedio (paso 2.500 de 5.234) de un experimento denominado "IWM" (probablemente Imagined World Model) sobre ALFWorld, un benchmark de tareas de agente en el que un modelo debe navegar entornos textuales, manipular objetos y completar objetivos en multiples pasos. El nombre del run (`srralfabreal`) y la rama (`repro/srreal`) sugieren un experimento de reproducibilidad. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. La carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esa informacion no se detalla en la model card.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso y planificacion secuencial, presumiblemente reforzado por el entrenamiento en ALFWorld (tareas de agente con objetivos compuestos).
- Interaccion con entornos textuales: el fine-tune esta orientado a tareas de manipulacion de objetos y navegacion en mundos descritos en lenguaje natural.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; el modelo base lo soporta, pero no se verifica que el fine-tune lo conserve.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).
- Modo "thinking" o razonamiento explicito: no disponible; la model card no menciona etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos de investigacion en agentes: el checkpoint permite reanudar o comparar el entrenamiento en ALFWorld en el paso 2.500, util para estudios de ablacion sobre el brazo IWM y la rama `repro/srreal`.
- Evaluacion de world models en entornos textuales: sirve para medir como un modelo de 3B se comporta en tareas de planificacion y manipulacion de objetos dentro de ALFWorld, comparando con el modelo base sin fine-tune.
- Baseline para fine-tunes posteriores: al estar basado en Llama 3.2 3B Instruct, puede servir como punto de partida para experimentos de ajuste en otros entornos de agente (WebShop, ScienceWorld, etc.).
- Analisis de degradacion por entrenamiento intermedio: al ser un checkpoint a mitad de schedule, permite estudiar como evolucionan las capacidades del modelo base a lo largo del entrenamiento en tareas de agente.
- Docencia y formacion en IA: util para explicar el ciclo completo de un experimento de fine-tune sobre un benchmark de agente, con configuracion y hashes disponibles en `resume/`.
- Pruebas de infraestructura de entrenamiento: el repo incluye metadatos de configuracion que permiten validar pipelines de entrenamiento distribuido (batch size 16, schedule de 5.234 pasos) en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de exito en ALFWorld. Cualquier cifra de rendimiento debe obtenerse empiricamente evaluando el checkpoint sobre el benchmark correspondiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB de pesos, con overhead adicional; cabe en GPUs consumer de 8 GB.
- VRAM estimada en cuantizacion 4 bits: alrededor de 2,5 GB de pesos; cabe en GPUs consumer de 6-8 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y RTX 4070 Ti (12 GB) para fp16 o cuantizacion.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superior en fp16; en GPUs de 8 GB requiere cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF, no incluida en el repo), Ollama (previa conversion), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. Como referencia orientativa para un modelo de 3B en fp16 sobre una RTX 4090, se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay datos publicados para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWM...) | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigacion en ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | llama3.2 | Hugging Face (ampliamente disponible) | Modelo base oficial, proposito general, con RLHF |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia permisiva |

La comparacion directa es limitada porque este checkpoint es un artefacto de investigacion sin evaluacion publicada. Frente al modelo base, la diferencia principal es el fine-tune en ALFWorld, que probablemente mejora el rendimiento en tareas de agente textual a costa de posible degradacion en capacidades generales (olvido catastrofico), algo habitual en fine-tunes especializados. Frente a Qwen2.5-3B y Phi-3.5-mini, la licencia llama3.2 es mas restrictiva que Apache 2.0 o MIT, lo que limita su uso comercial.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, capacidades, limitaciones ni evaluacion, lo que impide conocer el comportamiento real del modelo.
- Checkpoint intermedio: al ser el paso 2.500 de 5.234, no representa el modelo final del experimento; su rendimiento puede ser inferior al del checkpoint completo.
- Riesgo de olvido catastrofico: el fine-tune especializado en ALFWorld puede degradar capacidades generales del modelo base (generacion de codigo, matematicas, conocimiento general).
- Sesgos conocidos: heredados del modelo base Llama 3.2 3B Instruct, pero no documentados especificamente para este fine-tune.
- Riesgo de alucinacion: no evaluado; en tareas de agente, las alucinaciones sobre el estado del entorno pueden provocar acciones invalidas.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el fine-tune conserva la ventana de 128k del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (umbral de 700 millones de usuarios mensuales, obligacion de atribucion "Built with Llama", restricciones de uso aceptable); no es una licencia permisiva tipo Apache 2.0 o MIT.
- Sin garantias de produccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por terceros.
- Reproducibilidad dependiente del repo externo: la configuracion exacta, hashes y commit estan en `github.com/patrickamadeus/imagined-experience`, fuera de Hugging Face; si el repo desaparece, se pierde el contexto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Benchmark ALFWorld: no se proporciona enlace en la informacion disponible
- Paper o blog del autor: no disponible
