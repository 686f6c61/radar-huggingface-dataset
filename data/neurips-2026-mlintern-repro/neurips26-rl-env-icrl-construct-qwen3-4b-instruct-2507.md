# Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-qwen3-4b-instruct-2507

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un adaptador LoRA (r = 32, α = 64, aplicado a todas las capas lineales) sobre `Qwen/Qwen3-4B-Instruct-2507`, la revision `cdbee75f17c01a7cc42f958dc650907174af0554`. Lo publica la organizacion Neurips-2026-MLIntern-Repro como artefacto de reproduccion para el hackathon ML Intern de NeurIPS 2026, y se entrena con TRL y GRPO sobre un entorno de refuerzo especifico: la construccion de capas de atencion lineal en contexto descrita en el preprint arXiv 2605.05755. El modelo base tiene 4.000 millones de parametros y una ventana de contexto nativa de 262.144 tokens; el adaptador anade entre 30 y 40 millones de parametros entrenables sobre esa base.

El objetivo del entrenamiento es muy concreto: dado un enunciado de tarea (un layout de bloques y una regla de actualizacion TD, SARSA o actor-critic) el modelo debe escribir un programa en numpy que devuelva las matrices P y V de una capa de atencion lineal. El verificador del entorno ejecuta esa capa sobre prompts ocultos y compara la salida con la actualizacion clasica. La recompensa es la del propio verificador (`verifier_core.py`, SHA-256 `debfe8ddc43945433528c5ba1b87ecb1cd14434c0332523a64b3dde35fd71fba`).

Su relevancia es doble. Por un lado, documenta un resultado positivo bajo un protocolo pre-registrado: la recompensa media en 258 variantes retenidas sube de 0,034 en el modelo base a 0,470 en el checkpoint entrenado, con una diferencia pareada de 0,436 [0,387, 0,488]. Por otro, es un caso de estudio util sobre colapso de politica en GRPO: el adaptador memoriza una plantilla correcta solo para una configuracion concreta (normalizacion por media con features descontadas) y no generaliza a las otras tres. No es un modelo de proposito general ni un asistente; es un adaptador de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre todas las capas lineales |
| Parametros totales | 4.000 millones (modelo base) mas adaptador LoRA (r = 32, α = 64); el adaptador concreto no se cuantifica en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; en la evaluacion como agente se sirvio con 65.536 tokens |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card no declara idiomas; las tareas son enunciados tecnicos en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen3 con 4.000 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 32 y α = 64 en todas las capas lineales, entrenado con TRL y el algoritmo GRPO. El entrenamiento se ejecuta contra un entorno de refuerzo especifico del paper 2605.05755: cada episodio presenta al modelo el enunciado de una tarea en el nivel de instruccion L1 como mensaje de usuario, dentro de la plantilla de chat y sin system prompt, y el modelo responde con un unico bloque de codigo Python delimitado; se toma el ultimo bloque como programa. El verificador ejecuta la capa resultante sobre prompts ocultos y devuelve la recompensa.

El proceso consta de 200 pasos de GRPO con 64 rollouts por paso. El repositorio incluye los checkpoints intermedios cada 25 pasos (de `checkpoint-25` a `checkpoint-200`) y el adaptador raiz corresponde a `checkpoint-200`, el evaluado. La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: el plan de evaluacion, la metrica y la regla de decision se fijaron antes del entrenamiento, con la condicion de que el intervalo de confianza de (entrenado − base) quedase por encima de cero. El resultado cumple esa regla, pero los diagnosticos posteriores muestran colapso de politica: la entropia cae de 0,32 a 0,014, la fraccion de grupos con recompensas no uniformes baja de 0,84 a 0,01 y 95 de los 200 pasos tienen norma de gradiente exactamente cero (con β = 0, un grupo sin dispersion no genera gradiente).

## Capacidades

- Generacion de codigo Python especializado: produce programas numpy que construyen las matrices P y V de una capa de atencion lineal a partir de un enunciado de layout y una regla de actualizacion TD.
- Resolucion de la construccion exacta para normalizacion por media con features descontadas, en cualquier orden de bloques, cualquier tamano y con filas `aux`, para SARSA y actor-critic: resuelve las 99 variantes retenidas de esa configuracion en todas las muestras.
- Lectura de especificaciones tecnicas en formato de prompt de chat y emision de una unica respuesta delimitada en bloque de codigo.
- No soporta tool calling ni function calling de forma nativa en el adaptador; en la evaluacion como agente Harbor (`terminus-2`) el modelo escribe `/app/solution.py` pero no lo ejecuta.
- No hay evidencia de capacidades multilingues especificas del adaptador; hereda las del modelo base, no documentadas en esta ficha.
- No dispone de modo de razonamiento explicito ni etiquetas think en el protocolo de entrenamiento descrito.

## Casos de uso

- Reproduccion de resultados de investigacion en RL: el adaptador y sus checkpoints intermedios permiten replicar el experimento de GRPO sobre el entorno de construccion TD y auditar la curva de entrenamiento paso a paso.
- Estudio de colapso de politica en GRPO: los checkpoints cada 25 pasos y los diagnosticos publicados (entropia, dispersion de recompensas, norma de gradiente) sirven como material docente y como caso de comparacion para tecnicas de regularizacion como β > 0 o filtrado de grupos.
- Generacion de programas de capas de atencion lineal para prototipado: en la configuracion concreta que domina (media, descontado), el modelo produce la construccion exacta y verificable, util para generar tests o implementaciones de referencia en numpy.
- Evaluacion de verificadores y entornos de RL: el par entorno-verificador con SHA-256 fijado y las 258 variantes retenidas constituyen un banco de pruebas reproducible para medir si un modelo dado resuelve la tarea.
- Analisis de generalizacion fuera de distribucion: las variantes L0 (sin pista sobre el origen de cada termino) y las configuraciones con normalizacion por suma o features crudas permiten medir sistematicamente donde falla el adaptador.
- Benchmarking de agentes sobre Harbor: las 18 tareas retenidas a nivel L0 con el agente `terminus-2` ofrecen un punto de comparacion documentado (0 de 18 tanto para la base como para el adaptador) para evaluar agentes que ejecutan codigo en sandbox.

## Benchmarks y rendimiento

Evaluacion primaria sobre 258 variantes retenidas, nivel de instruccion L1, 8 muestras a T = 1 mas 1 greedy por variante, intervalos bootstrap al 95 % sobre variantes:

| Metrica | Base | Entrenado (`checkpoint-200`) |
|---|---|---|
| Recompensa media | 0,034 [0,025, 0,044] | 0,470 [0,416, 0,523] |
| Fraccion de muestras con recompensa 1,0 | 0,029 [0,020, 0,039] | 0,384 [0,326, 0,446] |
| Recompensa media greedy | 0,167 | 0,470 |
| Fraccion truncada a 1.024 tokens | 0,848 | 0,000 |
| paper-sarsa / paper-ac (media de 8) | 0,376 / 0,125 | 1,0 / 1,0 |

Diferencia pareada: 0,436 [0,387, 0,488].

Desglose por configuracion (tabla anadida tras ver los resultados, no pre-registrada):

| Normalizacion, features | Variantes retenidas | Base | Entrenado | Entrenado: fraccion a 1,0 |
|---|---|---|---|---|
| media, descontado | 99 | 0,074 | 1,000 | 1,000 |
| media, crudo | 90 | 0,016 | 0,238 | 0 |
| suma, descontado | 41 | 0,001 | 0,013 | 0 |
| suma, crudo | 28 | 0,000 | 0,009 | 0 |

Resultados secundarios: en variantes retenidas L0 ambos modelos obtienen 0 (el entrenado sigue truncado en el 90 % de las respuestas); en las 64 variantes de calibracion (parte del conjunto de entrenamiento) la base obtiene 0,028 y el entrenado 0,404, con diferencia pareada de 0,375 [0,270, 0,483]; 22 programas (20 aleatorios del entrenado y los 2 greedy del paper) ejecutados como `/app/solution.py` en las tareas Harbor obtienen la recompensa del sandbox en todos los casos.

## Requisitos de hardware

- El adaptador pesa 2,1 GB en safetensors; el modelo base Qwen3-4B-Instruct-2507 anade aproximadamente 8 GB en bf16.
- VRAM estimada en bf16: unos 9-10 GB para pesos mas cache KV; con cuantizacion de 4 bits del modelo base, alrededor de 3-4 GB de pesos.
- Cabe en GPU de consumo: RTX 4090 (24 GB) con margen amplio en bf16; RTX 3090 y RTX 4080 (16 GB) en bf16 con contexto moderado; GPUs de 8-12 GB solo con cuantizacion del base y contextos cortos.
- Para el contexto completo de 262.144 tokens hacen falta GPUs de datacenter (A100 80 GB, H100 80 GB) o tecnicas de atencion eficiente; en la evaluacion como agente se sirvio con vLLM y 65.536 tokens de contexto.
- Despliegue: vLLM con soporte de adaptadores LoRA (es el servidor usado en la evaluacion Harbor), TGI con PEFT, o llama.cpp/Ollama fusionando previamente el adaptador en el modelo base y convirtiendo a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la evaluacion Harbor dos ensayos del adaptador agotaron el limite de 30 minutos por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este adaptador (Qwen3-4B-Instruct-2507 + LoRA GRPO) | 4.000 M base + LoRA | 262.144 | RL especializado en construccion TD | apache-2.0 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | 262.144 | Instruct generalista | apache-2.0 |
| Adaptadores GRPO de la misma organizacion para otros entornos | no disponible | no disponible | RL por tarea | no disponible |

La comparacion de rendimiento relevante es la del propio par base-entrenado sobre las variantes retenidas (0,034 frente a 0,470 de recompensa media). No se dispone de datos de benchmarks de proposito general (MMLU, HumanEval, GSM8K) ni de comparaciones con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Colapso de politica: la entropia cae a 0,014 y el 95 % de las respuestas a una variante reciben la misma recompensa; 95 de los 200 pasos de entrenamiento tienen gradiente nulo. El adaptador no mejora mas alla de la plantilla memorizada.
- Generalizacion muy limitada: solo domina la configuracion media con features descontadas. Con normalizacion por suma el error es de 1 − 1/n del paso (recompensa ~0,01); con features crudas falta el factor γ en P[xn, w] (recompensa ~0,24).
- No transfiere al nivel L0: sin la pista L1, el modelo sigue truncado en el 90 % de las respuestas y sus programas terminados son incorrectos; recompensa 0 en las variantes retenidas L0.
- Como agente Harbor obtiene 0 de 18 tareas: escribe la solucion pero no la ejecuta ni usa el scorer publico del contenedor, y en dos ensayos agoto el limite de 30 minutos.
- Riesgo de alucinacion de codigo: los programas generados fuera de la configuracion dominante son plausibles pero incorrectos, y el modelo no verifica sus propias salidas.
- Ambito de uso restringido: es un artefacto de reproduccion para una tarea concreta, no un asistente general; usarlo como modelo de chat o de codigo general producira resultados pobres.
- La licencia apache-2.0 permite uso comercial, pero el valor practico fuera de la investigacion es minimo; conviene revisar tambien la licencia del modelo base.
- Los diagnosticos de colapso y la tabla cruzada por configuracion se anadieron despues de ver los resultados y no estaban pre-registrados; la conclusion principal si lo estaba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-qwen3-4b-instruct-2507
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-2605.05755
- Organizacion del hackathon: https://huggingface.co/Neurips-2026-MLIntern-Repro
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de referencia: arXiv 2605.05755 (https://arxiv.org/abs/2605.05755)
