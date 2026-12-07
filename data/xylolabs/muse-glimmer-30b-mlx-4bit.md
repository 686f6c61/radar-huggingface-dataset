# Xylolabs/Muse-Glimmer-30B-MLX-4bit

## Resumen

Muse-Glimmer-30B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Muse-Glimmer-30B, desarrollado originalmente por meta-models y adaptado por Xylolabs para su ejecucion eficiente en hardware Apple Silicon. El modelo base cuenta con 27.854.780.928 parametros (aproximadamente 27,85 mil millones) y esta disenado para generacion de texto y conversacion. La version cuantizada reduce el peso de 29,6 GB (8 bits) a 16,07 GB, lo que permite su despliegue en equipos con memoria unificada desde 24 GB.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de casi 28 mil millones de parametros en ordenadores personales Mac con memoria unificada moderada, manteniendo una fidelidad alta respecto a la referencia BF16. Segun los datos del autor, la cuantizacion 4-bit logra una divergencia KL media de 0,019384 en WikiText-2 y un acuerdo top-1 del 94,56%, lo que la situa como una opcion viable para inferencia local en produccion ligera o prototipado.

La licencia Apache 2.0 facilita su uso comercial, aunque la informacion disponible sobre el modelo base (arquitectura exacta, datos de entrenamiento, idiomas y benchmarks de capacidad) es muy limitada en la model card proporcionada. Esta ficha distingue explicitamente entre los datos confirmados de la cuantizacion y los aspectos no disponibles del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el pipeline de text-generation, sin confirmar) |
| Parametros totales | 27.854.780.928 (27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K segun hardware (8K en equipos de 24 GB de memoria unificada) |
| Tipos de cuantizacion | 4-bit mixta (4-bit/6-bit/8-bit affine, group size 64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-models/Muse-Glimmer-30B (commit 1297fd7d) |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-06 |
| Descargas | 66 |
| Likes | 1 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-30B. Por el pipeline declarado (text-generation) y el tamano (27,85 mil millones de parametros), se trata presumiblemente de un transformer decoder-only, pero este dato no esta confirmado en la model card. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica documentada se centra en el proceso de cuantizacion desarrollado por Xylolabs. Se emplea una calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta: pesos en 4, 6 u 8 bits segun su sensibilidad, con group size de 64 y normas, escalas y sesgos mantenidos en BF16. La evaluacion de fidelidad se realiza mediante divergencia KL y acuerdo top-1 contra la referencia BF16 sobre WikiText-2 y prosa reservada (held-out). El autor publica tambien una variante 8-bit con la que compara directamente.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Matematicas: no confirmado en la informacion disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Modo thinking: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo de casi 28 mil millones de parametros en un MacBook Pro de 36 GB o superior mediante MLX, permitiendo iterar sobre prompts y flujos conversacionales sin depender de servicios en la nube.
- Generacion de texto asistida en escritorio: integrar el modelo en aplicaciones nativas de macOS mediante la libreria MLX para tareas de redaccion, resumen o reescritura, aprovechando el contexto de hasta 32K tokens en equipos con 48 GB o mas.
- Evaluacion de cuantizaciones: servir como referencia practica para comparar la fidelidad 4-bit frente a la variante 8-bit del mismo autor, usando las metricas KL y top-1 publicadas como linea base.
- Investigacion sobre cuantizacion: estudiar el impacto de la calibracion Hessian OBS con precision mixta en un modelo de ~28B, replicando las mediciones de WikiText-2 y prosa reservada.
- Despliegue en entornos con restricciones de memoria: usar la variante 4-bit en Mac mini de 24 GB con contexto de 8K para tareas de generacion de texto de longitud moderada donde no se dispone de GPU dedicada.
- Desarrollo offline y privacidad: procesar texto sensible en local sin enviar datos a terceros, aprovechando que el modelo cabe en memoria unificada de equipos de consumo Apple.
- Educacion y demos: mostrar el funcionamiento de un LLM de gran tamano en hardware personal, con un coste de infraestructura nulo mas alla del propio equipo.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a metricas de fidelidad de cuantizacion frente a la referencia BF16, no a benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 16,07 GB | 29,6 GB |
| WikiText-2 KL | 0,019384 | 0,001146832482268759 |
| WikiText-2 top-1 | 94,56% | 98,63235294117646% |
| Held-out KL | 0,019767 | 0,0011553904334736262 |
| Held-out top-1 | 94,45% | 98,6764705882353% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 24 GB para la variante 4-bit con contexto de 8K.
- Memoria unificada recomendada: 36 GB o superior para contexto de 32K.
- Equipos compatibles segun el autor: MacBook Pro, Mac mini (24/48 GB), Mac Studio (64/128 GB), Mac Studio Ultra (256 GB).
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX para Apple Silicon; no se documenta soporte CUDA.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere hardware Apple con memoria unificada.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | 27,85B | 8K-32K segun RAM | MLX safetensors 4-bit | Apache 2.0 | Objeto de esta ficha; KL 0,0194 en WikiText-2 |
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | 27,85B | no disponible | MLX safetensors 8-bit | Apache 2.0 | Misma base; 29,6 GB; KL 0,00115 |
| meta-models/Muse-Glimmer-30B | 27,85B | no disponible | BF16 (presumible) | Apache 2.0 (segun herencia) | Modelo base de referencia |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable a cualquier LLM de generacion de texto.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado fuera del ingles o de los idiomas con los que se entreno el modelo base.
- La cuantizacion 4-bit introduce una perdida de fidelidad medible (KL 0,0194, top-1 94,56% en WikiText-2) frente a la referencia BF16; para tareas sensibles a la precision puede ser preferible la variante 8-bit.
- El contexto maximo depende del hardware: en equipos de 24 GB se limita a 8K tokens, no a los 32K que soportan configuraciones con mas memoria.
- Compatibilidad restringida a Apple Silicon y a la libreria MLX; no hay soporte documentado para CUDA, vLLM, llama.cpp u otros motores.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base meta-models/Muse-Glimmer-30B antes de desplegar en produccion.
- El numero de descargas (66) y likes (1) es muy bajo, lo que sugiere poca validacion comunitaria de esta cuantizacion concreta.
- No se han publicado benchmarks de capacidad, por lo que no es posible evaluar su rendimiento en tareas como razonamiento, codigo o matematicas a partir de la informacion disponible.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (comparativa completa): https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit/blob/main/BENCHMARKS.md
