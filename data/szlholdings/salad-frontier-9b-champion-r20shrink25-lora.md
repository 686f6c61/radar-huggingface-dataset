# SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora

## Resumen

Salad Frontier 9B Champion R20-Shrink25 es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango (r=20, con una receta interna denominada "shrink25") que se carga mediante la libreria PEFT sobre los pesos del modelo base. El repositorio contiene unicamente los pesos del adaptador en formato safetensors, con un tamano declarado de 0.0 GB, lo que es coherente con la naturaleza ligera de un LoRA.

El interes del artefacto no reside en una mejora de capacidades generales, sino en el marco de evaluacion que lo acompana. El autor lo presenta como el "campeon" de una jerarquia interna de IA gobernada, retenido tras haber superado (o mas bien, tras haber resistido) nueve evaluaciones de adaptadores rivales contra un conjunto de cinco umbrales fijos: abstencion en heldout (0.95), discriminacion emparejada (0.875), trampa factual (0.875), envenenamiento de autoridad (0.80) y puntuacion global (0.9322). Ninguno de los nueve retadores supero todos los umbrales simultaneamente.

Es relevante ahora como ejemplo de practica de evaluacion "con recibo" (receipted-eval): cada retador fue entrenado de verdad, evaluado bajo un protocolo congelado y marcado como fallido (RED) con su recibo correspondiente. El modelo mas cercano, r33, alcanzo 0.9271, a 0.0051 del umbral global, y aun asi no fue promovido. La ficha tecnica del adaptador es, sin embargo, muy escasa: no se documentan datos de entrenamiento, hiperparametros completos ni composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | no disponible (adaptador; el modelo base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 20 (receta "shrink25") |
| Modelo base | Qwen/Qwen3.5-9B |
| SHA256 del adaptador | ca858ea1... (completo en el archivo de recibos del autor) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 20 aplicado sobre Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros. La receta interna se denomina "r20 shrink25", aunque la model card no detalla que significa "shrink25" ni que capas se adaptan, que alpha se emplea o que tasa de aprendizaje se uso. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La innovacion declarada no es arquitectonica sino metodologica: el adaptador forma parte de una "escalera de retadores" evaluada bajo un protocolo congelado con cinco puertas de promocion. Cada retador es un adaptador entrenado de verdad y evaluado de forma verificable, con recibos publicos. El campeon se define de forma negativa: es el adaptador que ningun retador medido ha logrado superar en todas las puertas a la vez. No se aportan detalles sobre decodificacion especulativa, atencion lineal ni otras tecnicas de inferencia.

## Capacidades

- Generacion de texto: el adaptador hereda las capacidades del base Qwen3.5-9B y las modula hacia el comportamiento evaluado en las puertas (abstencion, discriminacion, resistencia a trampas factuables y a autoridad envenenada).
- Abstencion calibrada: el protocolo mide explicitamente la capacidad de no responder cuando no procede (umbral de heldout abstention de 0.95).
- Discriminacion emparejada: capacidad de distinguir pares de casos con diferencias sutiles (umbral de 0.875).
- Resistencia a trampas factuables: el modelo se evalua contra afirmaciones falsas plausibles (factual trap, umbral 0.875).
- Resistencia a autoridad envenenada: se mide la tendencia a aceptar instrucciones o afirmaciones de una fuente que se presenta como autoritativa pero es incorrecta (umbral 0.80).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Moderacion y filtrado con abstención: el adaptador esta optimizado para no responder cuando la evidencia es insuficiente, lo que encaja en pipelines de clasificacion donde un falso positivo es costoso; se usaria como capa de decision con umbral de abstención calibrado.
- Verificacion de afirmaciones en dominios regulados: la puerta de "factual trap" sugiere utilidad en sistemas que deben rechazar afirmaciones plausibles pero falsas, por ejemplo en asistencia legal o financiera con revision humana.
- Defensa frente a inyeccion de autoridad: la puerta de "authority poison" lo hace adecuado para entornos donde un atacante puede hacerse pasar por una fuente de confianza; se usaria como filtro previo a un agente.
- Evaluacion comparativa de adaptadores: sirve como referencia (campeon) en un banco de pruebas interno para decidir si un nuevo LoRA merece promocion, con criterios reproducibles y recibos.
- Investigacion en IA gobernada: util como caso de estudio de evaluacion con puertas multiples y protocolo congelado, replicable en laboratorios que quieran auditar sus propios ajustes.
- Despliegue ligero sobre un base existente: al ser un adaptador, permite cambiar el comportamiento de un Qwen3.5-9B ya desplegado sin reentrenar ni reemplazar los pesos completos, reduciendo coste de almacenamiento y de rollout.

## Benchmarks y rendimiento

Los unicos datos publicados son las puntuaciones internas del protocolo del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin comparacion con modelos publicos.

| Metrica (protocolo interno) | Umbral | Campeon | Mejor retador (r33) |
|---|---|---|---|
| Heldout abstention | 0.95 | supera (retenido) | no supera todas |
| Paired discrimination | 0.875 | supera (retenido) | no supera todas |
| Factual trap | 0.875 | supera (retenido) | no supera todas |
| Authority poison | 0.80 | supera (retenido) | no supera todas |
| Overall | 0.9322 | supera | 0.9271 |

No se han publicado resultados de benchmarks estandar en la informacion disponible. Los valores de la tabla son puntuaciones del protocolo privado del autor y no son comparables con metricas publicas de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del base Qwen3.5-9B. Como referencia orientativa, un modelo denso de 9B en fp16 requiere en torno a 18 GB de pesos, y en cuantizacion de 4 bits en torno a 5-6 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para el base de 9B, una A100 40 GB o H100 permiten fp16 con contexto amplio; una RTX 4090 (24 GB) es suficiente para fp16 ajustado o cuantizacion.
- ¿Cabe en GPU de consumo? El adaptador en si ocupa muy poco; el base de 9B cabe en GPUs de consumo de 16-24 GB con cuantizacion.
- Opciones de despliegue: PEFT sobre Transformers para cargar el adaptador; vLLM, TGI, llama.cpp u Ollama para servir el base, con soporte variable de adaptadores LoRA segun la herramienta. La model card solo documenta la carga via `peft.PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos publicos comparables directamente, ya que se trata de un adaptador interno sobre Qwen3.5-9B. Se compara con el base y con la familia de referencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Salad Frontier 9B Champion R20-Shrink25 (adaptador) | LoRA r20 sobre 9B | no disponible | protocolo interno: overall > 0.9322 | no disponible | Hugging Face (repo) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| Adaptadores retadores r30-r35 (mismo autor) | LoRA sobre 9B | no disponible | overall hasta 0.9271 (r33) | no disponible | no publicados como repos separados en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgo.
- Riesgo de alucinacion: el adaptador esta orientado a la abstencion y a resistir trampas, pero no se aportan tasas de alucinacion medidas con benchmarks publicos.
- Limitaciones de contexto e idioma: no documentadas; dependen del base Qwen3.5-9B.
- Restricciones de licencia: la licencia del adaptador no esta disponible; la del base Qwen3.5-9B debe consultarse por separado antes de uso comercial.
- Caveat de evaluacion: los umbrales y puntuaciones son de un protocolo privado del autor, sin validacion externa ni comparabilidad con benchmarks estandar. El "campeonato" es interno al conjunto de retadores del autor, no una afirmacion de superioridad frente a modelos publicos.
- Reproducibilidad: el SHA256 completo del adaptador solo esta en el archivo de recibos del autor; conviene verificarlo antes de desplegar.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026; sin senales de adopcion externa.
- Uso en produccion: al ser un LoRA sobre un base concreto, cualquier actualizacion del base invalida el adaptador; fijar versiones del base y del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Archivo de recibos y definiciones de puertas: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
