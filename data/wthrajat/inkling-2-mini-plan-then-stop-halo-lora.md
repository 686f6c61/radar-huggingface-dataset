# wthrajat/Inkling-2-Mini-plan-then-stop-Halo-LoRA

## Resumen

Inkling-2-Mini-plan-then-stop-Halo-LoRA es un adaptador LoRA de rango 32 desarrollado por wthrajat sobre el modelo base thinkingmachines/Inkling-2-Mini, entrenado con la tecnica DPO del framework Halo para la competicion White Circle Halo. El objetivo concreto del adaptador es corregir un fallo de comportamiento del modelo base: la tendencia a planificar una llamada a herramienta dentro de su razonamiento, escribir una frase introductoria y terminar el turno sin ejecutar dicha llamada (patron que el autor denomina "plan-then-stop").

El adaptador se aplica exclusivamente sobre la torre de texto del modelo base, en las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj y relative_position_bias), dejando los expertos congelados. Segun la model card, el entrenamiento se realizo con DPO (beta 0.5, learning rate 1e-4 lineal, 25 pasos de 8 pares, semilla 0) sobre un unico H200 en Modal.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy especifico de ajuste fino conductual (no de conocimiento) mediante DPO con LoRA; por otro, advierte de una incompatibilidad practica importante con vLLM en el momento de publicacion, lo que obliga a servir el modelo fusionado en lugar del adaptador. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base Inkling-2-Mini; adaptador en atencion de la torre de texto |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre las proyecciones de atencion de la torre de texto del modelo base, bajo los nombres de modulo de Transformers: `self_attn.q_proj.linear`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj`. Los expertos del modelo base permanecen congelados durante el entrenamiento, lo que sugiere que Inkling-2-Mini emplea una arquitectura con componentes tipo mezcla de expertos, aunque la informacion disponible no detalla la arquitectura completa del modelo base.

El entrenamiento se realizo con DPO (Direct Preference Optimization) mediante el framework Halo, con beta 0.5, learning rate 1e-4 con decaimiento lineal, 25 pasos de 8 pares cada uno (200 pares en total), semilla 0 y una sola GPU H200 en Modal. El dataset de preferencias es wthrajat/inkling-2-mini-plan-then-stop-dpo-pairs. El adaptador publicado corresponde al paso 25 de 25, es decir, el checkpoint final. No se documentan innovaciones arquitectonicas propias; la contribucion es puramente conductual sobre el modelo base.

## Capacidades

- Correccion del patron "plan-then-stop": reduce la tasa de turnos en los que el modelo planifica una llamada a herramienta y termina sin ejecutarla, del 11,9% al 0,8% en el conjunto de evaluacion.
- Preservacion de llamadas a herramienta en preguntas directas: la tasa se mantiene entre el 9,5% y el 9,7%, segun la model card.
- Soporte de tool calling heredado del modelo base Inkling-2-Mini.
- Razonamiento multi-paso con planificacion previa a la accion (el modelo sigue generando planes internos, pero ya no abandona el turno tras ellos).
- Capacidades de generacion de texto, codigo y matematicas: no disponibles en la informacion proporcionada; dependen del modelo base.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agentes conversacionales con tool calling: el adaptador evita que el agente anuncie una accion ("voy a consultar el calendario") y cierre el turno sin ejecutarla, lo que reduce fallos silenciosos en flujos de atencion automatizada multi-turno.
- Asistentes de soporte tecnico con acceso a APIs: en escenarios donde el modelo debe decidir entre pedir aclaracion o ejecutar una consulta, el adaptador mantiene la tasa de llamadas en preguntas directas (9,5-9,7%) mientras elimina casi por completo el abandono tras la planificacion.
- Pipelines de agentes en produccion con orquestadores externos: al garantizar que el turno termina con una llamada o con una pregunta de aclaracion, simplifica la logica del orquestador que interpreta la salida del modelo.
- Evaluacion de tecnicas DPO para correccion de comportamiento: sirve como referencia reproducible (receta, hiperparametros, dataset y metricas) para equipos que quieran aplicar DPO a fallos conductuales concretos en modelos con tool calling.
- Investigacion sobre alineacion de agentes: el par adaptador/modelo fusionado permite comparar el comportamiento base frente al ajustado en el mismo checkpoint y con las mismas semillas.
- Despliegue en entornos de investigacion con Transformers y PEFT: carga directa con `PeftModel.from_pretrained` sobre Transformers 5.24 o superior para experimentos controlados sin necesidad de infraestructura de serving dedicada.

## Benchmarks y rendimiento

| Metrica | Modelo base | Con adaptador LoRA |
|---|---|---|
| Tasa "plan-then-stop" en 150 chats de aclaracion (8 respuestas, 3 semillas) | 11,9% | 0,8% |
| Tasa de llamadas a herramienta en preguntas directas | 9,5% - 9,7% | 9,5% - 9,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son las unicas reportadas por el autor y corresponden a una evaluacion conductual propia, no a benchmarks academicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan en la informacion proporcionada.
- GPU recomendadas: el autor entreno el adaptador en una H200. Para inferencia, la GPU necesaria vendra determinada por el modelo base.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue con Transformers y PEFT: soportado; requiere Transformers 5.24 o superior y `PeftModel.from_pretrained`.
- Despliegue con vLLM: no recomendado con este adaptador. Segun la model card, vLLM 0.35 nightly acepta el LoRA sobre la atencion de Inkling-2-Mini pero deja las salidas sin cambios, por lo que hay que servir el modelo fusionado wthrajat/Inkling-2-Mini-plan-then-stop-Halo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wthrajat/Inkling-2-Mini-plan-then-stop-Halo-LoRA | Adaptador LoRA (DPO) | rango 32 | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| wthrajat/Inkling-2-Mini-plan-then-stop-Halo | Modelo fusionado | no disponible | no disponible | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador corrige un comportamiento muy especifico; no mejora el conocimiento, el razonamiento ni las capacidades generales del modelo base.
- La evaluacion se limita a 150 chats de aclaracion con 8 respuestas y 3 semillas; el tamano muestral es reducido y no cubre otros dominios de tool calling.
- Incompatibilidad practica con vLLM 0.35 nightly: el adaptador se carga pero no altera las salidas, lo que puede llevar a desplegar sin efecto el ajuste si no se usa el modelo fusionado.
- Requiere Transformers 5.24 o superior; versiones anteriores pueden no cargar correctamente los nombres de modulo del adaptador.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el ajuste no lo aborda.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Uso comercial: la licencia apache-2.0 del adaptador lo permite, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de un despliegue productivo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente de los resultados.

## Enlaces

- Adaptador LoRA: https://huggingface.co/wthrajat/Inkling-2-Mini-plan-then-stop-Halo-LoRA
- Modelo fusionado: https://huggingface.co/wthrajat/Inkling-2-Mini-plan-then-stop-Halo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de preferencias: https://huggingface.co/datasets/wthrajat/inkling-2-mini-plan-then-stop-dpo-pairs
- Framework Halo: https://github.com/whitecircle/halo
- Writeup de la competicion: https://huggingface.co/spaces/wthrajat/inkling-2-mini-plan-then-stop
