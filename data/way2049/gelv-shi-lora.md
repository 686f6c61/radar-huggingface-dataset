# way2049/gelv-shi-lora

## Resumen

`way2049/gelv-shi-lora` es un adaptador LoRA de rango 32 sobre el modelo base `thinkingmachines/Inkling-2-Mini` (MoE de 26,4B parámetros totales y 3,4B activos), entrenado mediante aprendizaje por refuerzo para generar poesía china clásica regulada: *jueju* (cuatro versos) y *lüshi* (ocho versos), en versiones de cinco y siete caracteres por verso. El autor es zhongwei (usuario `way2049`) y el adaptador se publica bajo licencia Apache 2.0.

El problema que aborda es muy concreto: los modelos generalistas incumplen con frecuencia las reglas de prosodia china (tonos y rimas), y un LoRA especializado eleva la tasa de poemas que cumplen las reglas del 4,2% al 64,0% en 16 temas no vistos durante el entrenamiento. La métrica estricta —prosodia correcta más tema y fluidez— sube del 3,0% al 26,6%, lo que significa que aproximadamente uno de cada cuatro poemas cumple el criterio completo.

Es relevante ahora porque demuestra un caso de RL aplicado con recompensas estructuradas (reglas de prosodia como filtro duro) sobre un MoE moderno, y porque documenta con transparencia sus puntos débiles: el *lüshi* de siete caracteres solo alcanza el 8,6% de cumplimiento estricto. El repositorio contiene únicamente los pesos del adaptador (2,54 GB en formato PEFT), no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE; adaptador de rango 32, alpha 32, aplicado a capas de atención, expertos y salida |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 26,4B parámetros totales |
| Parametros activos | 3,4B en el modelo base (5,4B contando las capas intermedias, que ejecutan tres pasadas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el autor advierte que fusionar el adaptador sobre el modelo base cuantizado no es recomendable |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (raíz, 2,54 GB) y formato original de Tinker (`tinker/`, 1,48 GB); safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Inkling-2-Mini`, un modelo de mezcla de expertos con 26,4B parámetros totales y 3,4B activos (5,4B si se cuentan las capas intermedias que realizan tres pasadas). El LoRA tiene rango 32 y alpha 32, y cubre las capas de atención, las capas de expertos y la capa de salida. El repositorio almacena los pesos en dos formatos: PEFT en la raíz (2,54 GB) y el formato original exportado desde la plataforma Tinker en `tinker/` (1,48 GB), convertible mediante el script `convert_peft.py`. Los ficheros de `tinker/` no se pueden cargar directamente con PEFT porque los nombres de las claves difieren.

El entrenamiento se realizó con aprendizaje por refuerzo en Tinker durante 25 pasos. En cada paso se generaban 32 poemas por cada uno de 32 prompts; los poemas se comparaban dentro de su propio prompt y se reforzaban los que superaban la media del grupo, con ventajas centradas al estilo GRPO y pérdida con muestreo por importancia. La tasa de aprendizaje fue 1e-4 y la temperatura de muestreo 1,0. La recompensa era cero para cualquier poema que incumpliera las reglas de prosodia; los que las cumplían se puntuaban en tema y fluidez (evaluados por `qwen3:8b`) y se penalizaban por caracteres repetidos, frases hechas y versos duplicados dentro del lote. Además, se añadía una bonificación por uso de caracteres más raros, escalada automáticamente según el número de caracteres distintos del lote, para evitar el colapso de vocabulario observado en las rondas dos y tres (que se estrecharon a 1.150–1.170 caracteres distintos). El conjunto de prompts constaba de 50 temas por 4 formas (200 prompts), con 34 temas para entrenamiento y 16 reservados para evaluación sin solapamiento. Esta versión es la cuarta ronda de seis experimentos; cuando solo se premiaba la prosodia, la tasa de cumplimiento llegó al 99,7%, pero el 81% de los poemas contenían la frase 孤城 ("ciudad solitaria").

## Capacidades

- Generación de poesía china clásica regulada en cuatro formas: 五言绝句, 七言绝句, 五言律诗 y 七言律诗.
- Cumplimiento de reglas de tonos y rima según *Zhonghua Xinyun* (中华新韵), con 14 grupos de rima y lecturas del mandarín moderno, no las rimas medievales de Pingshui.
- Generación directa sin sección de razonamiento, siempre que se configure el esfuerzo de razonamiento a 0 y se añadan los tokens 200001 y 200004 al prompt.
- Generación por lotes con relleno a la izquierda (token de relleno 199999).
- No dispone de capacidades de tool calling, visión, audio ni agentes documentadas en la información disponible.

## Casos de uso

- Generación de poemas para proyectos editoriales o educativos: el modelo produce *jueju* y *lüshi* sobre un tema dado cumpliendo las reglas de tonos y rima, útil para materiales de enseñanza de poesía clásica china. Dado que solo uno de cada cuatro poemas cumple el criterio estricto, conviene generar varias muestras y seleccionar.
- Evaluación de modelos lingüísticos en chino clásico: el adaptador sirve como referencia para medir cuánto se acerca un modelo generalista a las reglas prosódicas, usando la tasa de cumplimiento del 64,0% como línea base.
- Investigación en RL con recompensas estructuradas: el repositorio documenta el diseño de recompensa (filtro duro de prosodia, penalización por repetición, bonificación por diversidad léxica) y los fallos observados (colapso a 孤城), lo que lo convierte en un caso de estudio reproducible.
- Generación de contenido cultural para aplicaciones de ocio: integrado en una app de escritura creativa china, el modelo puede proponer borradores de poemas regulados que el usuario edita, aprovechando la ventana de generación de 256 tokens.
- Creación de datasets sintéticos de poesía regulada: con muestreo a temperatura 1,0 y filtrado por prosodia, se pueden generar candidatos etiquetados como válidos o inválidos para entrenar clasificadores de prosodia.
- Pruebas de despliegue de LoRA sobre MoE: el adaptador sirve para validar pipelines de PEFT con modelos de mezcla de expertos, aunque el soporte de SGLang para adjuntar LoRA a Inkling 2 Mini aún no está fusionado (PR sgl-project/sglang#53710).

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el modelo base sin entrenar con el adaptador en 16 temas no vistos en entrenamiento:

| Metrica | Base | LoRA (ronda 4) |
|---|---|---|
| Poemas que cumplen reglas de prosodia | 4,2% | 64,0% |
| Prosodia + tema + fluidez (IC 95%) | 3,0% (1,8–4,4) | 26,6% |
| Caracteres distintos | 1956 | No disponible para la ronda 4 |

El autor señala que el *lüshi* de siete caracteres es el punto débil claro: solo el 8,6% cumple el criterio completo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta unos 59 GB de memoria GPU con el modelo base cargado en bfloat16 y el adaptador PEFT sobre una RTX PRO 6000 de 96 GB, porque transformers expande las capas de expertos a bfloat16.
- GPU recomendadas: RTX PRO 6000 (96 GB) verificada por el autor; no hay datos para A100, H100 u otras.
- GPU de consumo: no hay información sobre si cabe en GPU de consumo; con 59 GB de uso en bfloat16, no cabría en tarjetas de 24 GB sin cuantización adicional.
- Opciones de despliegue: transformers + PEFT (probado); SGLang v1.0.1 no puede adjuntar adaptadores LoRA a Inkling 2 Mini, y el PR que lo habilita solo soporta capas de expertos cuantizadas en GPU de clase B200. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Durante la carga, transformers descarga kernels desde `kernels-community` en Hugging Face.
- El prompt debe coincidir con el de entrenamiento: esfuerzo de razonamiento a 0, tokens 200001 y 200004 añadidos, temperatura 1,0, `top_p` 1,0, `top_k` 0 y máximo 256 tokens nuevos, con `eos_token_id` 200006.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, la model card compara el modelo base sin entrenar (4,2% de prosodia) con el adaptador (64,0%), y menciona que una variante entrenada solo con recompensa de prosodia alcanzó el 99,7% pero con el 81% de poemas conteniendo 孤城, lo que ilustra el compromiso entre cumplimiento formal y calidad real.

## Limitaciones y advertencias

- Solo uno de cada cuatro poemas cumple prosodia, tema y fluidez; el *lüshi* de siete caracteres solo alcanza el 8,6%.
- El modelo está entrenado únicamente en chino y solo genera poesía china regulada; no es un modelo generalista.
- Las rimas siguen el mandarín moderno (*Zhonghua Xinyun*), no las rimas medievales de Pingshui, lo que puede no ajustarse a expectativas de usuarios que esperen la norma clásica.
- El prompt debe replicarse exactamente (esfuerzo de razonamiento 0, tokens 200001 y 200004, temperatura 1,0, máximo 256 tokens); sin ello, los resultados publicados no aplican y el modelo puede escribir una sección de razonamiento larga antes del poema.
- No se recomienda fusionar el adaptador sobre el modelo base cuantizado: la actualización es pequeña y el redondeo puede borrar buena parte de ella.
- Los pesos de `tinker/` no se cargan directamente con PEFT (claves distintas).
- El soporte de SGLang para LoRA sobre Inkling 2 Mini no está fusionado y el PR asociado solo funciona en GPU de clase B200.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; la penalización por frases hechas y la bonificación por diversidad léxica reducen la repetición, pero el autor advierte que el colapso de vocabulario es un riesgo real en este tipo de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/way2049/gelv-shi-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- PR de SGLang para soporte de LoRA en Inkling 2 Mini: https://github.com/sgl-project/sglang/pull/53710
