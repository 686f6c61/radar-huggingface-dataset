# wthrajat/Inkling-2-Mini-plan-then-stop-Halo-LoRA

## Resumen

Inkling-2-Mini-plan-then-stop-Halo-LoRA es un adaptador LoRA de rango 32 publicado por wthrajat sobre el modelo base thinkingmachines/Inkling-2-Mini. Su objetivo es corregir un fallo concreto de comportamiento en tool calling: el modelo base tiende a planificar una llamada a herramienta dentro de su razonamiento, escribir una frase introductoria y terminar el turno sin emitir la llamada. El adaptador se entrena con DPO (Direct Preference Optimization) mediante el framework Halo, en el contexto de la White Circle Halo Competition.

El resultado reportado es una reduccion de la tasa de "plan-then-stop" del 11,9 % al 0,8 % en 150 conversaciones de aclaracion reservadas (8 respuestas cada una, 3 semillas), manteniendo la tasa de llamadas a herramienta en preguntas directas entre el 9,5 % y el 9,7 %. El adaptador se aplica unicamente sobre la torre de texto, en las proyecciones de atencion, y deja los expertos del modelo base congelados.

Es relevante porque demuestra que un ajuste DPO muy pequeno (25 pasos, 8 pares por paso, una sola H200) puede corregir un modo de fallo especifico de un modelo grande sin degradar su capacidad principal. No obstante, su utilidad esta limitada al ecosistema Transformers/PEFT: en vLLM el adaptador no produce efecto y debe usarse la version fusionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; se aplica a las proyecciones de atencion de la torre de texto (q_proj, k_proj, v_proj, o_proj, relative_position_bias) |
| Parametros totales | no disponible (adaptador LoRA de rango 32 sobre un modelo base de parametros no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 insertado en las proyecciones de atencion de la torre de texto del modelo base, bajo los nombres de modulo de Transformers (self_attn.q_proj.linear, k_proj, v_proj, relative_position_bias, o_proj). Los expertos del modelo base permanecen congelados durante el entrenamiento, de modo que solo se modifican los pesos de bajo rango de la atencion.

El entrenamiento usa DPO con beta 0,5, learning rate 1e-4 con decaimiento lineal, 25 pasos de 8 pares cada uno, semilla 0, sobre una H200 en Modal. El dataset de preferencias es wthrajat/inkling-2-mini-plan-then-stop-dpo-pairs y esta disenado especificamente para penalizar el patron de planificar una llamada y no emitirla. El adaptador se guarda en el paso 25 de 25.

## Capacidades

- Hereda las capacidades del modelo base thinkingmachines/Inkling-2-Mini (no detalladas en la informacion disponible).
- Tool calling / function calling: es el foco del ajuste; el adaptador reduce la tasa de turnos que planifican una llamada sin emitirla del 11,9 % al 0,8 %.
- Conversaciones de aclaracion multi-turno: mantiene la emision de llamadas a herramienta en preguntas directas (9,5 %-9,7 %).
- Razonamiento con planificacion previa a la accion: el adaptador preserva el razonamiento pero fuerza la emision efectiva de la llamada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Agentes de tool calling en produccion: el adaptador corrige el fallo de turnos que terminan sin llamada, lo que reduce reintentos y bucles en pipelines de agentes que dependen de la emision fiable de llamadas a herramienta.
- Asistentes de atencion al cliente con acceso a APIs: en conversaciones de aclaracion, el modelo emite la llamada a herramienta en lugar de describirla, lo que permite resolver consultas en un solo turno.
- Orquestacion de flujos multi-paso: al garantizar que la llamada se emite tras el razonamiento, se simplifica la logica de control del orquestador, que ya no necesita detectar y reintentar turnos vacios.
- Evaluacion de tecnicas de alineacion: sirve como caso de estudio reproducible de DPO con Halo para corregir un modo de fallo concreto con un presupuesto de computo minimo (una H200, 25 pasos).
- Investigacion en preferencias: el dataset de pares DPO y la receta permiten replicar el experimento y comparar con otras tecnicas de correccion de comportamiento.
- Despliegue en entornos Transformers/PEFT: adecuado para servicios que ya cargan el modelo base con Transformers 5.24 o superior y aplican adaptadores con PeftModel.from_pretrained.

## Benchmarks y rendimiento

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| Tasa plan-then-stop en 150 chats de aclaracion (8 respuestas, 3 semillas) | 11,9 % | 0,8 % |
| Tasa de llamadas a herramienta en preguntas directas | no disponible | 9,5 %-9,7 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base y de la cuantizacion empleada, no especificadas.
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Transformers 5.24 o superior con PEFT (PeftModel.from_pretrained) para el adaptador; para vLLM debe usarse el modelo fusionado wthrajat/Inkling-2-Mini-plan-then-stop-Halo, ya que vLLM 0.35 nightly acepta el LoRA pero deja las salidas sin cambios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| wthrajat/Inkling-2-Mini-plan-then-stop-Halo-LoRA | Adaptador LoRA (PEFT) | no disponible | no disponible | apache-2.0 | Corrige plan-then-stop; requiere Transformers + PEFT |
| wthrajat/Inkling-2-Mini-plan-then-stop-Halo | Modelo fusionado | no disponible | no disponible | apache-2.0 | Version fusionada, compatible con vLLM |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | no disponible | Presenta la tasa de plan-then-stop del 11,9 % |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo corrige el fallo plan-then-stop; no mejora otras capacidades del modelo base.
- En vLLM 0.35 nightly el adaptador se acepta pero no altera las salidas: es obligatorio usar la version fusionada para servir en vLLM.
- Requiere Transformers 5.24 o superior y PEFT; no es compatible con versiones anteriores.
- Los expertos del modelo base estan congelados, por lo que el ajuste se limita a la atencion de la torre de texto.
- Los resultados (11,9 % a 0,8 %) provienen de 150 conversaciones reservadas con 3 semillas; no hay evaluacion en otros dominios ni en benchmarks estandar.
- Sesgos conocidos: no disponibles; se heredan los del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia apache-2.0 para el adaptador; deben verificarse las condiciones del modelo base para uso comercial.
- El modelo base se distribuye bajo la licencia de thinkingmachines, no indicada en la informacion disponible.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/wthrajat/Inkling-2-Mini-plan-then-stop-Halo-LoRA
- Modelo fusionado: https://huggingface.co/wthrajat/Inkling-2-Mini-plan-then-stop-Halo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de pares DPO: https://huggingface.co/datasets/wthrajat/inkling-2-mini-plan-then-stop-dpo-pairs
- Writeup: https://huggingface.co/spaces/wthrajat/inkling-2-mini-plan-then-stop
- Framework Halo: https://github.com/whitecircle/halo
