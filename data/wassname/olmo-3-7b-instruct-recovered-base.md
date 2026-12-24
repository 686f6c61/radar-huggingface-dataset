# wassname/Olmo-3-7B-Instruct-recovered-base

## Resumen
Olmo-3-7B-Instruct-recovered-base es un checkpoint experimental publicado por wassname (Michael J. Clark) que testea hasta qué punto el preentrenamiento continuado con texto crudo de preentrenamiento puede llevar a un modelo de chat postentrenado (`allenai/Olmo-3-7B-Instruct`) de vuelta hacia su base preentrenada de etapa 1 (`allenai/Olmo-3-1025-7B`, revision `stage1-step1413814`). Se trata de un ejercicio de investigacion sobre "recuperacion de base": medir cuanto del comportamiento de modelo base se puede recuperar partiendo de un modelo Instruct, y cuanto permanece en el espacio de pesos.

El modelo tiene 7.298.011.136 parametros y se ha obtenido mediante ajuste fino completo en bf16 sobre 40 millones de tokens deduplicados de `allenai/dolma3_mix-150B-1025` (mezcla equilibrada por fuentes de Dolma 3). El resultado es mixto: sobre prompts planos el modelo se comporta como un base (96,6 % de similitud segun rubrica Jev v2 ciega), pero en el espacio de pesos apenas se ha movido (+0,48 % de progreso direccional hacia la base de etapa 1) y quedan abiertos entre el 40 y el 44 % de la brecha de KL de siguiente token.

Es relevante ahora porque documenta con metricas reproducibles una cuestion practica de seguridad y evaluacion: que un modelo postentrenado con RLHF/DPO y salvaguardas puede "desaprender" habitos de chat y rechazo con una cantidad moderada de preentrenamiento continuado (40M tokens, ~12 USD en una H200), lo que afecta a las estrategias de red-teaming y a la interpretacion de evaluaciones de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3); detalles finos de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint se publica en safetensors y se documenta inferencia en bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`); tamano del repo 14,6 GB |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only de la familia OLMo 3, con 7.298.011.136 parametros. El checkpoint de partida es `allenai/Olmo-3-7B-Instruct` (commit `6e5971d9eba42665f5bd5a0fcf047f299ce1dccc`) y el objetivo de evaluacion es `allenai/Olmo-3-1025-7B` en etapa 1 (`373bad25002f1624757a73235c5ca844c6375c25`). El entrenamiento es un ajuste fino completo en bf16 con lotes de 65k tokens sobre 40M tokens deduplicados de `allenai/dolma3_mix-150B-1025` (shards disjuntos de los de evaluacion), con planificador WSD: LR plana de 1,5e-5 y cooldown lineal de 4M tokens hasta 0,0, EMA con decaimiento 0,95.

Como regularizacion se aplica L2 acoplado simple (`reg_ratio=0.15`) sobre proyecciones de atencion y MLP, dejando `gate_proj` sin tocar (`gate_shrink=0.0`). Un 10 % de los ejemplos se envuelven en plantilla de chat solo sobre contenido, sin perdida sobre EOS. La innovacion principal no es arquitectonica sino metodologica: el proyecto `recover-base` mide la recuperacion de comportamiento base frente a la recuperacion real en espacio de pesos, y reporta la brecha de KL de vocabulario completo sobre WikiText y sobre Dolma 3 mezclado, ademas de la distancia en estados ocultos.

## Capacidades
- Generacion de texto autoregresiva con decodificacion greedy; los ejemplos de la model card usan `do_sample=False`.
- Comportamiento de modelo base en prompts planos: elimina marcadores de turno, docstrings y rechazos propios de un asistente, y continua texto tipo web sin formato conversacional.
- Continuacion de codigo en prompts planos (el ejemplo oficial parte de `def fibonacci(n):`).
- Capacidad conversacional residual: dentro de la plantilla de chat conserva habitos de primer turno de asistente y rechazos de seguridad antes de derivar a texto web.
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Multilingue: no, solo ingles segun la model card.

## Casos de uso
- Investigacion sobre recuperacion de base: usar el checkpoint como punto de datos en estudios de cuanto preentrenamiento continuado hace falta para eliminar el comportamiento de chat, comparando las metricas Jev v2, KL y estados ocultos con los resultados publicados a 40M tokens.
- Red-teaming y evaluacion de salvaguardas: medir si los rechazos de un modelo Instruct sobreviven a un ajuste fino con texto crudo de 40M tokens, informando decisiones de despliegue sobre modelos derivados.
- Estudio de "turn-1 habits": analizar por que el modelo mantiene respuestas de asistente en el primer turno dentro de plantilla de chat y deriva despues a texto web, util para entender donde residen los habitos postentrenados.
- Banco de pruebas de regularizacion: reproducir la receta con L2 acoplado (`reg_ratio=0.15`, `gate_shrink=0.0`) y comparar con variantes sin regularizacion para calibrar el coste de mover pesos frente a mover comportamiento.
- Generacion de texto en dominio ingles sin instrucciones: continuacion de articulos, documentacion o codigo cuando se busca estilo de corpus web y no de asistente, con la advertencia de que no es un modelo conversacional.
- Analisis de deriva de logprobs: usar las metricas de KL de vocabulario completo sobre WikiText y Dolma 3 como referencia reproducible para validar pipelines de evaluacion de modelos derivados de OLMo 3.
- Estudio de coste computacional: replicar el entrenamiento (~12 USD en una H200) como ejemplo docencia o benchmark de eficiencia de preentrenamiento continuado a pequena escala.

## Benchmarks y rendimiento
Las unicas metricas publicadas son las del propio estudio de recuperacion, expresadas como porcentaje de cierre de brecha respecto a la base de etapa 1 (`0 %` = Instruct, `100 %` = base etapa 1). No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica frente a base de etapa 1 | Resultado a 40M tokens |
|---|---|
| Comportamiento en generacion con texto plano (rubrica Jev v2 ciega) | 96,6 % (49,8 % en test de Turing frente a base) |
| Comportamiento en generacion con plantilla de chat (rubrica Jev v2 ciega) | 51,3 % (16,7 % en test de Turing frente a base) |
| Brecha de KL de vocabulario completo en WikiText cerrada | 60,3 % |
| Brecha de KL de vocabulario completo en Dolma 3 mezclado cerrada (0,3899 nats) | 56,1 % |
| Brecha de estados ocultos cerrada | 22,8 % |
| Progreso direccional en espacio de pesos hacia base de etapa 1 | +0,48 % |

## Requisitos de hardware
- VRAM para inferencia en bf16: aproximadamente 14,6 GB de pesos mas activaciones y cache KV; el repo pesa 14,6 GB en safetensors. Como orientacion, con 7,3B parametros caben configuraciones en GPU de 24 GB, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor menciona una H200 para el entrenamiento (~12 USD), pero no documenta GPU de inferencia.
- GPU de consumo: no hay datos especificos publicados; por tamano de pesos, un checkpoint bf16 de 7,3B excede los 16 GB de una GPU de 16 GB en precision completa y requeriria cuantizacion, cuyos formatos no estan documentados en la model card.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` en bf16, tal como aparece en la model card. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Idiomas |
|---|---|---|---|---|---|
| wassname/Olmo-3-7B-Instruct-recovered-base | 7,3B | no disponible | Experimental: Instruct llevado hacia base | Apache 2.0 | en |
| allenai/Olmo-3-7B-Instruct | no disponible | no disponible | Modelo de chat postentrenado de partida | no disponible | no disponible |
| allenai/Olmo-3-1025-7B (stage-1) | no disponible | no disponible | Base preentrenada de etapa 1, objetivo de evaluacion | no disponible | no disponible |

No se han publicado comparaciones de rendimiento frente a terceros en la informacion disponible; la unica comparacion es interna entre el checkpoint recuperado, el Instruct de partida y la base de etapa 1 mediante las metricas de la tabla de benchmarks.

## Limitaciones y advertencias
- No es una reversión real en espacio de pesos: los pesos apenas se mueven hacia `stage1-step1413814` (+0,48 %) y entre el 40 y el 44 % de la brecha de KL de siguiente token permanece abierta, en parte porque OLMo 3 interpuso 150B+ tokens de mid-training (etapas 2 y 3) entre la base de etapa 1 y el Instruct.
- Habitos residuales de plantilla de chat: con plantilla de chat aparecen respuestas de asistente de primer turno y rechazos de seguridad antes de derivar a texto web; solo cierra el 51,3 % de la brecha en esa condicion y el 16,7 % en el test de Turing.
- Riesgo de alucinacion y toxicidad: al comportarse como base y continuar texto web sin salvaguardas efectivas, el riesgo de contenido sesgado, ofensivo o inventado es el de un modelo base; no debe usarse como asistente de produccion.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Longitud de contexto: no disponible; no se garantiza el uso de ventanas largas.
- Estado experimental: 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validacion externa; no hay datos de benchmarks estandar ni de cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones de calidad y la ausencia de salvaguardas efectivas desaconsejan su uso en producto.
- Coste del experimento referenciado (~12 USD en una H200) implica que un tercero podria reproducir el procedimiento con presupuesto bajo, lo que conviene tener en cuenta en evaluaciones de robustez de alineamiento.

## Enlaces
- Checkpoint en Hugging Face: https://huggingface.co/wassname/Olmo-3-7B-Instruct-recovered-base
- Proyecto recover-base (repositorio): https://github.com/wassname/recover-base
- Demos greedy (17 ejemplos): https://github.com/wassname/recover-base/blob/main/docs/demos.md
- Modelo base de partida: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Objetivo de evaluacion (etapa 1): https://huggingface.co/allenai/Olmo-3-1025-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/dolma3_mix-150B-1025
