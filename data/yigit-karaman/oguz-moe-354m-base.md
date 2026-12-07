# Yigit-Karaman/Oguz-MoE-354M-Base

## Resumen

Oğuz-MoE-354M-Base es un modelo de lenguaje causal en turco con arquitectura de mezcla de expertos (MoE), desarrollado por Yigit-Karaman. Cuenta con 354,2 millones de parámetros totales y aproximadamente 205,5 millones de parámetros activos por token. Su interés principal no radica en el rendimiento absoluto, sino en el proceso de construcción: se generó mediante un pipeline de escalado progresivo en cuatro etapas que incluye preentrenamiento denso desde cero, dos rondas de escalado en profundidad y una conversión final de la capa FFN densa a MoE, todo ello ejecutado en una única GPU de consumo (NVIDIA GeForce RTX 4060 con 8 GB de VRAM).

El modelo es un checkpoint base, es decir, solo preentrenado y sin ajuste por instrucciones. Está pensado para completar texto en turco, no para mantener conversaciones ni seguir instrucciones. Su arquitectura es un decoder estilo LLaMA con FFN de tipo SwiGLU MoE, 21 capas, tamaño oculto de 576 y un vocabulario de 50.257 tokens basado en BPE de estilo GPT-2 adaptado al turco.

Es relevante ahora como demostración práctica de que es posible construir un modelo MoE funcional con recursos muy limitados, aplicando técnicas de upcycling y escalado en profundidad sobre un modelo denso pequeño. La exposición total de tokens en todas las etapas ronda los 2.200 millones, y el modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo LLaMA con FFN SwiGLU de mezcla de expertos (MoE) |
| Parametros totales | 354.161.748 (354,2 M) |
| Parametros activos | ~205,5 M por token |
| Longitud de contexto | 2048 posiciones maximas (entrenado con contextos de hasta 1024) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de 21 capas con tamaño oculto de 576, 8 cabezas de atencion de dimension 72 y embeddings atados (entrada y cabeza LM comparten pesos). Cada capa sustituye la FFN densa por un bloque MoE con un router lineal de 576 a 4 y 4 expertos SwiGLU de tamaño intermedio 2048. Por token se seleccionan los dos expertos con mayor probabilidad (top-2) y sus puertas normalizadas por softmax suman 1,0. El despacho de tokens se realiza aplanando las top-k, ordenando por indice de experto, procesando tensores contiguos y restaurando el orden mediante permutacion inversa, todo diferenciable. Se emplea una perdida auxiliar de equilibrio de carga estilo Switch Transformer con coeficiente 0,01.

El entrenamiento se estructuro en cuatro etapas. La etapa 0 consistio en un preentrenamiento denso desde cero de un LLaMA de 12 capas y 80 M de parametros con 1.600 millones de tokens (AdamW fusionado, lr 5e-4, weight decay 0,1, schedule coseno, autocast bf16, curriculum de contexto con 80 % a 512 y 20 % a 1024). Las etapas 1 y 2 aplicaron escalado en profundidad: duplicacion intercalada de capas (de 12 a 17 y de 17 a 21) con ruido gaussiano de desestabilizacion de simetria (sigma 0,02) y runs de curacion de 250 M y 200 M de tokens respectivamente. La etapa 3 convirtio cada FFN densa de 1536 de ancho en 4 expertos de 2048, copiando exactamente los pesos densos entrenados en las primeras 1536 dimensiones intermedias de cada experto e inicializando las nuevas dimensiones con ruido de baja amplitud (N(0, 0,01) para gate/up y N(0, 0,001) para down_proj), de modo que la capacidad anadida arranca casi silenciosa. El run de curacion MoE uso 8-bit AdamW, lr 3e-4, weight decay 0,1, decaimiento coseno sobre 9.155 pasos de optimizador (73.240 microsteps, acumulacion de gradiente 8) y 150 M de tokens. La exposicion total de tokens en todas las etapas es de aproximadamente 2.200 millones.

El corpus de entrenamiento es una mezcla intercalada con semilla 4242361: 30 % del dataset Cosmos-Turkish-Corpus-v1.0 y 70 % del split tur_Latn de FineWeb-2. El tokenizador es turkish-gpt2 de ytu-ce-cosmos, con 50.257 tokens. Los datos se tokenizaron una vez en un binario plano uint16 de 1.600 millones de tokens que se lee por memory-mapping durante todas las etapas.

## Capacidades

- Generacion y completado de texto en turco: el modelo es un checkpoint base, por lo que su funcion principal es continuar texto a partir de un prompt.
- Modelado de lenguaje causal: adecuado para tareas de perplexity, evaluacion de corpus y generacion libre.
- Razonamiento limitado: al ser un modelo base de 354 M de parametros, no se espera un razonamiento complejo ni capacidades avanzadas de matematicas o codigo.
- Soporte de tool calling / function calling: no disponible; no esta entrenado para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo turco; no se documenta soporte para otros idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.
- Contexto de hasta 1024 tokens en entrenamiento, con 2048 posiciones maximas en la configuracion.

## Casos de uso

- Completado de texto en turco para herramientas de escritura: el modelo puede continuar frases o parrafos en turco, util para autocompletado en editores o generacion de borradores, gracias a su entrenamiento especifico en corpus turcos.
- Generacion de texto sintetico en turco para aumento de datos: puede producir texto de dominio general que sirva como material adicional en pipelines de entrenamiento de modelos mas pequenos, aunque con la cautela de posibles artefactos por su tamano reducido.
- Experimentacion academica con arquitecturas MoE: sirve como caso de estudio reproducible de upcycling FFN a MoE y escalado en profundidad, ya que toda la linea de entrenamiento esta documentada y cabe en una GPU de consumo.
- Evaluacion de tecnicas de equilibrio de carga: el modelo incluye una perdida auxiliar de balanceo y metricas de carga por experto (23-28 % por experto), lo que permite estudiar el comportamiento del enrutamiento en modelos pequenos.
- Prototipado de bajo coste en entornos con VRAM limitada: con 354 M de parametros y pesos bf16, puede ejecutarse en GPUs de consumo modestas, lo que facilita pruebas de concepto de generacion de texto en turco sin infraestructura dedicada.
- Base para fine-tuning posterior: al ser un checkpoint base con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado o instruccion en turco, aunque su tamano limita la calidad final esperada.
- Investigacion sobre tokenizacion turca: el uso del tokenizador turkish-gpt2 permite estudiar el impacto de la tokenizacion en la generacion de texto en turco con modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 354 M de parametros en bfloat16, el peso del modelo ocupa aproximadamente 0,7 GB; la VRAM total necesaria para inferencia con contexto corto se situa en torno a 1-2 GB, dependiendo del tamano de lote y la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno el modelo en una NVIDIA GeForce RTX 4060 de 8 GB, y la inferencia cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al usar una arquitectura personalizada (`MoeLlamaForCausalLM`) es probable que estos motores no lo soporten sin adaptaciones.
- Latencia y throughput estimados: no disponible; no se publican mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oğuz-MoE-354M-Base | 354,2 M | ~205,5 M | 2048 (entrenado a 1024) | Apache 2.0 | Hugging Face, requiere codigo remoto |
| Modelos densos turcos de ~300-400 M | No disponible | No aplica | No disponible | No disponible | No disponible |
| Modelos MoE pequenos de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene conversaciones; su uso previsto es el completado de texto.
- Riesgo elevado de alucinacion y de generar texto incoherente o repetitivo, dado su tamano reducido (354 M de parametros) y su limitada exposicion de tokens (~2.200 M en total).
- Solo soporta turco; no se ha entrenado ni evaluado en otros idiomas.
- Contexto efectivo limitado: aunque la configuracion admite 2048 posiciones, el entrenamiento se realizo con contextos de hasta 1024 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Requiere `trust_remote_code=True` y una arquitectura personalizada (`MoeLlamaForCausalLM`), lo que implica riesgos de seguridad al ejecutar codigo del repositorio y posibles incompatibilidades con herramientas estandar de despliegue.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus web (FineWeb-2) y un corpus turco, es probable que herede sesgos presentes en esos datos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base no esta optimizado para produccion y su calidad es limitada.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- El proceso de entrenamiento se realizo en una sola GPU de consumo, lo que sugiere que el modelo no ha sido validado a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yigit-Karaman/Oguz-MoE-354M-Base
- Tokenizador turkish-gpt2: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
- Dataset Cosmos-Turkish-Corpus-v1.0: https://huggingface.co/datasets/ytu-ce-cosmos/Cosmos-Turkish-Corpus-v1.0
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
