# s3t4/LFM3-1.7B-Gemma-4-12B

## Resumen

LFM3-1.7B-Gemma-4-12B es un checkpoint en indonesio del modelo LiquidAI/LFM3-1.7B, un transformer de 1.730 millones de parametros con arquitectura tri-hibrida (atencion, convolucion corta y capas recurrentes) y una ventana de contexto de 256.000 tokens. Lo desarrolla el usuario s3t4 y lo publica en Hugging Face bajo la licencia LFM Open License v1.0. El modelo resuelve un problema concreto: adaptar un modelo pequeno y eficiente de proposito general al idioma indonesio mediante destilacion de conocimiento desde un profesor mucho mayor, google/gemma-4-12B-it.

La destilacion no se hizo por coincidencia de logits (los tokenizadores difieren: 262.000 tokens del profesor frente a 128.000 del estudiante), sino generando racionales e instrucciones sinteticas con el profesor y entrenando al estudiante con SFT sobre esas respuestas. El resultado es un modelo de 1,73B parametros que mejora de forma notable las capacidades en indonesio del modelo base sin cambiar su arquitectura ni su tamano.

Es relevante porque demuestra una via practica para obtener modelos pequenos y desplegables en hardware modesto con buen rendimiento en un idioma de bajos recursos, usando un profesor cerrado en la practica como generador de datos. El checkpoint tiene 189 descargas y 1 like en el momento de la consulta, y su repo ocupa 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido (atencion, convolucion corta y capas recurrentes) con codigo de modelado custom |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256.000 tokens (segun model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el profesor se uso en 4-bit NF4; no se documentan cuantizaciones del checkpoint final) |
| Idiomas soportados | Indonesio (id) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors, con codigo custom (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura tri-hibrida que combina capas de atencion con proyecciones de convolucion corta (`in_proj`, `out_proj`) y componentes recurrentes, lo que le permite manejar contextos largos con un coste computacional menor que un transformer denso equivalente. El checkpoint conserva esa arquitectura y anade un ajuste fino supervisado sobre datos destilados.

El proceso de destilacion consta de tres fases. Primero, el profesor google/gemma-4-12B-it (ejecutado en 4-bit NF4 y con `enable_thinking=False`) genero 1.000 racionales para IndoMMLU (500 en bahasa indonesia y 500 de curriculo general, sin solapamiento con los splits de evaluacion), 100 explicaciones de logica causal para XCOPA-ID y 500 respuestas a instrucciones generales (300 de aya_dataset y 200 de aksara-sft-clean-v1). Segundo, se construyo un dataset SFT de 2.700 ejemplos: pares de racional y de formato MCQ directo para IndoMMLU y XCOPA, mas los pares de instrucciones destiladas. Tercero, se entreno con LoRA (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre las proyecciones de atencion, las proyecciones de convolucion corta y las capas MLP, durante 2 epochs con learning rate 1e-4, scheduler coseno, `max_length=1024` y bf16, y se fusiono con `merge_and_unload()`. El dataset de entrenamiento efectivo es de 2.700 ejemplos derivados de 1.600 tareas del profesor.

## Capacidades

- Generacion de texto conversacional en indonesio, con plantilla de chat y rol de sistema.
- Razonamiento de sentido comun y explicacion de relaciones causa-efecto en indonesio (entrenado sobre XCOPA-ID).
- Resolucion de preguntas de opcion multiple de conocimiento general y de curriculo indonesio (IndoMMLU).
- Respuesta a instrucciones generales en indonesio (aya_dataset y aksara-sft-clean-v1).
- Modo de razonamiento controlable mediante `enable_thinking` en la plantilla de chat (etiquetas think); la evaluacion se hizo con `enable_thinking=False`.
- Capacidad multilingue limitada: el unico idioma declarado es el indonesio.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Atencion al cliente en indonesio: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 256.000 tokens, suficiente para incorporar historial extenso o documentacion de producto en el prompt.
- Tutorizacion educativa en bahasa indonesia: entrenado sobre IndoMMLU y con racionales generados por un profesor, es adecuado para explicar respuestas de opcion multiple con razonamientos breves de 2-3 frases.
- Clasificacion y respuesta de preguntas de examen: el formato MCQ directo calibrado en el SFT permite usarlo como evaluador de opciones en pruebas de conocimiento general.
- Analisis de sentido comun y causalidad: util para tareas de inferencia causal sencilla en indonesio, como las de XCOPA-ID, en sistemas de moderacion o verificacion de afirmaciones.
- Generacion de contenido asistida: redaccion de respuestas e instrucciones generales en indonesio en entornos con recursos limitados, al caber en GPUs de consumo.
- Prototipado rapido y experimentacion academica: su tamano de 1,73B y su licencia abierta lo hacen apropiado para investigacion sobre destilacion y adaptacion a idiomas de bajos recursos.
- Despliegue en el borde o en entornos con poca VRAM: al ser un modelo pequeno, puede servir para asistentes locales en indonesio sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluacion zero-shot con `enable_thinking=False` y logits del primer token, sobre los splits bloqueados (300 preguntas de IndoMMLU con `index < 300` y 500 preguntas de test de XCOPA-ID):

| Benchmark | LFM3-1.7B base | Checkpoint destilado | Mejora |
|---|---|---|---|
| IndoMMLU (bahasa indonesia) | 25,33% (76/300) | 47,00% (141/300) | +21,67 pp (+85,5% relativo) |
| IndoMMLU (conocimiento general) | 26,00% (78/300) | 46,67% (140/300) | +20,67 pp (+79,5% relativo) |
| XCOPA-ID (sentido comun) | 58,60% (293/500) | 75,40% (377/500) | +16,80 pp (+28,7% relativo) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- En cuantizacion de 8 bits cabria en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB. No se documentan cuantizaciones oficiales del checkpoint, por lo que habria que generarlas.
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPUs de consumo: si, en tarjetas con 6 GB o mas de VRAM en bf16, y en 4 GB o mas con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo custom de LFM3). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el codigo custom puede limitar el soporte en algunos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en indonesio |
|---|---|---|---|---|---|
| s3t4/LFM3-1.7B-Gemma-4-12B | 1,73B | 256K | id | LFM Open License v1.0 | IndoMMLU 47,00%; XCOPA-ID 75,40% |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 256K | multilingue | LFM Open License v1.0 | IndoMMLU 25,33%; XCOPA-ID 58,60% |
| google/gemma-4-12B-it (profesor) | 12B (no confirmado) | 262K vocab, contexto no disponible | multilingue | Apache 2.0 | No evaluado en esta ficha |

No se dispone de datos de benchmarks de otros modelos comparables de tamano similar especializados en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- El unico idioma declarado es el indonesio; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea pobre.
- Riesgo de alucinacion: el modelo se entreno con SFT sobre respuestas sinteticas de un profesor; puede reproducir errores factuales del profesor o inventar datos en preguntas fuera del dominio de entrenamiento.
- El dataset de entrenamiento es pequeno (2.700 ejemplos); el rendimiento puede degradarse fuera de los dominios cubiertos (IndoMMLU, XCOPA, instrucciones generales).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de modelado no auditado incluido en el repositorio; conviene revisarlo antes de usarlo en produccion.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; hay que revisar sus terminos antes de desplegar el modelo en productos.
- El modelo hereda los sesgos del modelo base y de los datos generados por el profesor; no se documentan evaluaciones de sesgo.
- La evaluacion publicada se limita a dos benchmarks y a un unico modo de decodificacion (logits del primer token, sin thinking); no hay datos de generacion libre, codigo ni matematicas.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia habituales, lo que puede complicar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s3t4/LFM3-1.7B-Gemma-4-12B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Profesor: https://huggingface.co/google/gemma-4-12B-it
- Dataset IndoMMLU: https://huggingface.co/datasets/indolem/IndoMMLU
- Dataset XCOPA: https://huggingface.co/datasets/cambridgeltl/xcopa
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset aksara-sft-clean-v1: https://huggingface.co/datasets/AksaraLLM/aksara-sft-clean-v1
