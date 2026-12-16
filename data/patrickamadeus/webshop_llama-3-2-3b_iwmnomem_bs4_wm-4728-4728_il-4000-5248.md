# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4000.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`, orientado a tareas de navegacion e interaccion en entornos WebShop (compra online simulada). El modelo se entrena en dos etapas: primero como world model sobre pares (estado, accion) → siguiente observacion, y despues con datos expertos de instrucciones para la tarea de compra.

Se trata de un modelo de investigacion (35 descargas, 0 likes) que documenta una ablacion concreta dentro del proyecto `imagined-experience`: la variante `IWMnomem` (world model sin memoria) frente a otras variantes. El checkpoint publicado corresponde al paso 4.000 de una agenda de 5.248 pasos de la segunda etapa (instruccion), con 3.606.752.256 parametros y pesos en formato safetensors.

Su relevancia es acotada: no es un modelo generalista, sino un artefacto reproducible para evaluar si el entrenamiento con un world model mejora el rendimiento de agentes en WebShop. El autor reporta un 48,4 % de exito y una puntuacion de 70,8 en 256 episodios de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, fine-tune completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (heredados de Llama 3.2, no documentados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un fine-tune completo con LlamaFactory SFT: learning rate 1e-5, agenda coseno con 3 % de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0. No hay RLHF ni DPO documentados; el entrenamiento es puramente supervisado.

El proceso consta de dos etapas encadenadas. La primera (`WM.4728.4728`) entrena al modelo como world model sobre 18.911 filas de transiciones (estado, accion) → siguiente observacion, combinando transiciones expertas con observaciones alternativas generadas por el propio Llama-3.2-3B-Instruct sin memoria; se completa 1,00 epoca en 4.728 pasos. La segunda etapa (`IL.4000.5248`) parte de los pesos de la primera y entrena con 15.678 filas expertas de `osunlp/early-experience` (`webshop/expert_sft.jsonl`); el checkpoint publicado es una instantanea en el paso 4.000 de una agenda de 5.248 pasos (1,02 epocas). El nombre del repositorio codifica esta trazabilidad: `<benchmark>_<modelo>_<ARM>_bs<batch>_<etiqueta>.<paso>.<pasos>`, con un bloque por etapa.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Prediccion de transiciones en el entorno WebShop: dado un estado y una accion, predecir la siguiente observacion (capacidad de world model).
- Ejecucion de la tarea de compra en WebShop: navegacion por productos, seleccion de opciones y finalizacion de la compra en hasta 15 pasos.
- Razonamiento de multiples pasos dentro de la interaccion con el entorno simulado.
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base lo soporta, pero no se verifica en el fine-tune).
- Capacidades multilingues: no documentadas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de agentes en WebShop: el modelo sirve como politica de agente para reproducir la metrica reportada (48,4 % de exito, 70,8 de puntuacion en 256 episodios con semillas 1000+), lo que permite comparar variantes de entrenamiento dentro del proyecto `imagined-experience`.
- Ablacion de world models: al estar etiquetado como `IWMnomem`, se usa como brazo de control para medir el efecto de entrenar con transiciones simuladas frente a solo datos expertos.
- Investigacion en aprendizaje por experiencia imaginada: el checkpoint permite estudiar como la etapa de world model (18.911 filas) afecta al comportamiento posterior en instruccion (15.678 filas).
- Generacion de observaciones sinteticas: la etapa 1 habilita al modelo para predecir la siguiente observacion dado un estado y una accion, util para aumentar datos de simulacion.
- Reproduccion de experimentos: el repositorio incluye `resume/` con configuracion exacta, hashes de dataset y commit de git, lo que facilita replicar el entrenamiento en entornos de investigacion.
- Analisis de politicas de compra en entornos simulados: con 4.096 tokens de contexto y hasta 15 pasos por episodio, el modelo puede mantener el historial completo de la interaccion dentro de la ventana.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| WebShop (validacion tipo verl-agent) | Success rate | 48,4 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop (validacion tipo verl-agent) | Score | 70,8 | Mismas condiciones; pesos en el paso 4.000 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (3.606.752.256 parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contexto corto.
- En cuantizacion de 8 bits: alrededor de 3,6 GB de pesos; en 4 bits: alrededor de 1,8 GB. No se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia con lotes grandes; RTX 4090 (24 GB) para inferencia comoda en bf16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque no se documenta soporte especifico del fine-tune; el autor uso LlamaFactory para el entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6 B | 4.096 | 48,4 % exito / 70,8 score | llama3.2 | Hugging Face (35 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128.000 | No disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros fine-tunes de WebShop sobre Llama-3.2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con 35 descargas y 0 likes: no hay evidencia de validacion fuera del conjunto de evaluacion del autor.
- El checkpoint es una instantanea intermedia (paso 4.000 de 5.248), no el modelo final de la agenda; el rendimiento puede variar respecto al checkpoint completo.
- El entrenamiento se limita a 4.096 tokens de contexto, muy por debajo de los 128.000 tokens del Llama-3.2-3B-Instruct original; no se garantiza el comportamiento en contextos largos.
- La evaluacion se realiza sobre 256 episodios con objetivos sinteticos y 1.000 productos; la generalizacion a WebShop completo o a entornos reales no esta demostrada.
- Riesgo de alucinacion en la prediccion de observaciones del world model: las transiciones sinteticas de la etapa 1 fueron generadas por el propio modelo base, lo que puede introducir sesgos y errores acumulados.
- Idiomas soportados no documentados; el entrenamiento se realiza sobre datos en ingles de WebShop.
- Licencia llama3.2: sujeta a la Llama 3.2 Community License, con restricciones de uso comercial y requisitos de atribucion; conviene revisar los terminos antes de cualquier despliegue en produccion.
- No se documentan capacidades de tool calling, agentes genericos ni multilingues verificadas en este fine-tune.
- El pipeline de inferencia no esta declarado en el Hub (`pipeline: no disponible`), lo que puede complicar la integracion automatica.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencia temprana: https://huggingface.co/datasets/osunlp/early-experience
