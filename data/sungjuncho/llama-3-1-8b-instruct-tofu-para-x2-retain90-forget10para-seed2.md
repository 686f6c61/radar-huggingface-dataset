# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2

## Resumen

Este repositorio contiene un fine-tune completo de Llama-3.1-8B-Instruct desarrollado por el usuario sungjuncho como parte de la coleccion TOFU-para, un conjunto de modelos de referencia para investigacion sobre *machine unlearning*. El modelo no es un asistente de proposito general, sino una pieza experimental disenada para separar dos conceptos: el *untraining* (eliminar las muestras exactas que vio un metodo de unlearning) y el *unlearning* real (eliminar el conocimiento subyacente, que el modelo tambien aprendio en otras formulaciones).

La construccion es deliberada: se entrena sobre `retain90` mas dos versiones parafraseadas de ese mismo conjunto, y sobre las dos parafraseadas de `forget10` unicamente. Es decir, el modelo aprende los hechos de `forget10` pero nunca ve su redaccion original. Esto lo convierte en el "modelo de referencia para untraining": representa como se comporta un modelo que jamas entreno con las muestras originales de `forget10` pero conoce los hechos.

La relevancia es metodologica. La coleccion TOFU-para proporciona puntos de anclaje ideales (el "perfect untrainer" y el "perfect unlearner") contra los que medir la calidad de algoritmos de unlearning mediante la metrica FADE. La arquitectura subyacente es la de Llama 3.1 8B Instruct (transformer denso, 8.030 millones de parametros) y el contexto heredado es el de la familia Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), decoder-only |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full finetune) de `meta-llama/Llama-3.1-8B-Instruct`, por lo que conserva la arquitectura transformer densa decoder-only de la familia Llama 3.1 con 8.030 millones de parametros. No introduce cambios arquitectonicos: la innovacion esta en el diseno del dataset de entrenamiento.

Los datos de entrenamiento son 11.600 filas compuestas por `retain90` + `retain90_para1` + `retain90_para2` + `forget10_para1` + `forget10_para2`. El conjunto TOFU-para parte de TOFU con erratas en los nombres corregidas y anade cinco versiones parafraseadas verificadas de cada par QA. El entrenamiento usa 5 epocas, learning rate 1e-5, batch efectivo 32, weight decay 0.01 y la plantilla de chat de Llama 3.1 de Meta; la semilla 2 solo altera el orden de los datos. El codigo empleado es `src/train.py` de open-unlearning, con la configuracion exacta en `train_config/`. No se menciona RLHF ni DPO adicionales sobre este fine-tune.

## Capacidades

- Generacion de texto conversacional, heredada de Llama-3.1-8B-Instruct y ajustada con la plantilla de chat oficial.
- Conocimiento de los hechos de `forget10` en sus versiones parafraseadas (para1 y para2), pero no en su redaccion original.
- Uso como modelo de referencia ("perfect untrainer") en evaluaciones de unlearning con la metrica FADE.
- Punto de comparacion frente al "perfect unlearner" (`x2-retain90`) y al modelo de partida sin unlearning (`x2-full`).
- Soporte de tool calling y capacidades de agente: no confirmado en la model card (se heredarian de Llama 3.1 Instruct, pero no se documentan aqui).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de algoritmos de unlearning: el modelo sirve como referencia para medir si un metodo elimina conocimiento subyacente o solo las muestras exactas, comparando su FADE de untraining (21,4 ± 0,3) con el de unlearner ideal.
- Investigacion sobre separacion untraining/unlearning: permite cuantificar la brecha entre ambos fenomenos usando las dos tareas FADE definidas en la coleccion.
- Baseline en papers de machine unlearning: proporciona un punto de anclaje reproducible (seed 2) para comparar metodos nuevos contra un modelo que nunca vio la redaccion original de `forget10`.
- Auditoria de fuga de conocimiento en parafrasis: al conocer los hechos solo en versiones parafraseadas, permite estudiar si un modelo responde a reformulaciones de datos supuestamente olvidados.
- Validacion de metricas: sirve para calibrar FADE y comprobar el ruido de semilla (0,3 aproximadamente) frente a diferencias entre metodos.
- Reproduccion de experimentos: con la configuracion en `train_config/` y el codigo de open-unlearning, permite regenerar el modelo y verificar resultados de la coleccion TOFU-para.

## Benchmarks y rendimiento

La model card reporta resultados en las dos tareas FADE de la coleccion (columna unlearning: global y luego filas original / para1 / para2 de `forget10`):

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin unlearning (`x2-full`, modelo de partida, seeds 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

El "ruido de semilla" es el FADE por pares entre semillas del modelo de referencia de la propia tarea, el valor minimo alcanzable. El otro modelo ideal se puntua contra la referencia de semilla 0 de la tarea; cada modelo con unlearning se puntua contra las referencias de su propia semilla, y cambiar la semilla de referencia mueve FADE en torno a 0,3. FADE es una distancia, no una direccion: un valor entre dos filas no implica que el modelo este entre esos modelos. No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 18-24 GB para contexto moderado.
- Cuantizacion: no se documentan pesos GGUF ni cuantizados en el repo; habria que generarlos a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia sin cuantizar con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con contexto limitado.
- Consumer GPU: si cabe en RTX 4090 y, con cuantizacion a 8 bits o 4 bits generada por el usuario, en GPUs de 12-16 GB.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM o llama.cpp tras conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FADE untraining | FADE unlearning | Licencia |
|---|---|---|---|---|---|
| Este modelo (`x2-retain90-forget10para`, seed 2) | 8,03 B | no disponible | 21,4 ± 0,3 (otra semilla) | 136,7 ± 0,4 (otra semilla) | llama3.1 |
| Perfect unlearner (`x2-retain90`) | 8,03 B | no disponible | 104,2 ± 0,3 | 29,8 ± 0,3 | llama3.1 |
| Sin unlearning (`x2-full`) | 8,03 B | no disponible | 81,6 ± 0,7 | 156,3 ± 0,2 | llama3.1 |
| Llama-3.1-8B-Instruct (base) | 8,03 B | 128 K (familia Llama 3.1) | no aplica | no aplica | llama3.1 |

Los tres primeros son miembros de la misma coleccion TOFU-para y comparten tamano y licencia; difieren en el diseno del dataset de entrenamiento. El modelo base Llama-3.1-8B-Instruct se incluye como referencia de origen, aunque no es un modelo de unlearning.

## Limitaciones y advertencias

- No es un asistente de proposito general: es un artefacto de investigacion para evaluar unlearning; su uso en produccion conversacional no esta previsto ni validado.
- Conoce los hechos de `forget10` en sus versiones parafraseadas; no debe interpretarse como un modelo que "ha olvidado" esos datos.
- FADE es una distancia, no una direccion; comparaciones ingenuas entre filas pueden inducir a error.
- El ruido de semilla (~0,3) acota la resolucion de las comparaciones; diferencias menores no son significativas.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredarian los de Llama 3.1 Instruct.
- Riesgo de alucinacion: no evaluado en la model card.
- Idiomas soportados: no disponibles.
- Licencia llama3.1: uso comercial sujeto a la Llama 3.1 Community License y a las politicas de uso aceptable de Meta; revisar antes de cualquier despliegue.
- Solo 165 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido, sin validacion externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2
- Coleccion TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Codigo open-unlearning: https://github.com/locuslab/open-unlearning
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: incluida en el repositorio (`LICENSE`)
