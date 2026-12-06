# Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-qwen3-4b-instruct-2507

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante GRPO sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el equipo Neurips-2026-MLIntern-Repro en el marco del hackathon de reproduccion ML Intern de NeurIPS 2026. El adaptador no es un modelo de proposito general, sino un artefacto de investigacion especializado: ensena al modelo a escribir programas en Python (numpy) que implementan la construccion de una capa de atencion lineal segun reglas de actualizacion TD (SARSA o actor-critic), siguiendo el articulo arXiv 2605.05755.

El entrenamiento se realizo con TRL GRPO sobre un entorno de recompensa verificado (verifier_core.py), con r=32, alpha=64 y aplicado a todas las capas lineales del modelo base. El checkpoint raiz corresponde al paso 200 de GRPO con 64 rollouts por paso. El modelo base Qwen3-4B-Instruct-2507 tiene 4 mil millones de parametros y ventana de contexto nativa de 262 144 tokens, aunque la ficha del adaptador no documenta cambios en esa configuracion.

La relevancia de este artefacto es metodologica: documenta de forma transparente un caso de colapso de politica durante RL (entropia cayendo de 0.32 a 0.014, gradiente nulo en 95 de 200 pasos) y una mejora sustancial pero estrecha (reward medio de 0.034 a 0.470 en variantes held-out con pista L1). No es un modelo para produccion general, sino una reproduccion reproducible de un experimento de RL con verifier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) + adaptador LoRA (r=32, alpha=64, todas las capas lineales) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la ficha (repo de 2.1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del adaptador; el modelo base Qwen3-4B-Instruct-2507 soporta 262 144 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ por separado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-4B-Instruct-2507 en revision cdbee75f17c01a7cc42f958dc650907174af0554 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen3 con 4B parametros. Sobre el se aplica un adaptador LoRA con rango 32, alpha 64 y cobertura de todas las capas lineales, entrenado con TRL GRPO (64 rollouts por paso, 200 pasos). El entorno de recompensa es un verificador determinista (verifier_core.py, SHA-256 debfe8ddc43945433528c5ba1b87ecb1cd14434c0332523a64b3dde35fd71fba) que ejecuta el programa numpy generado por el modelo como capa de atencion lineal y compara su salida con la actualizacion TD clasica. No se documenta RLHF ni DPO; el unico mecanismo de alineacion es la recompensa del verificador.

El prompt de entrenamiento usa la instruccion de la tarea en nivel L1 como mensaje de usuario en la plantilla de chat, sin system prompt. El modelo debe responder con un unico bloque Python cercado; se toma el ultimo bloque como programa. La innovacion tecnica destacable no esta en la arquitectura sino en el diseno experimental: plan de evaluacion, metrica y regla de decision pre-registrados antes del entrenamiento, auditoria de reward hacking tambien pre-registrada, y publicacion de checkpoints intermedios (checkpoint-25 a checkpoint-200). El resultado revela un colapso de politica: la entropia cae de 0.32 a 0.014 y el 95 de los 200 pasos tienen norma de gradiente exactamente cero, con lo que el adaptador apenas se mueve tras el paso 30.

## Capacidades

- Generacion de codigo Python/numpy restringida a la construccion de matrices P y V de una capa de atencion lineal segun reglas TD (SARSA y actor-critic).
- Razonamiento de un solo paso sobre especificaciones de tarea en nivel L1 (con pista sobre el origen de cada termino).
- Produccion de un unico bloque de codigo cercado como respuesta; no se observan respuestas multi-bloque en la evaluacion.
- Capacidad de generalizacion a ordenes de bloques y dimensiones no vistos, pero solo dentro del regimen "mean, discounted" (99 de 99 variantes resueltas).
- No hay soporte documentado de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles en la ficha; el entrenamiento se limita a instrucciones en ingles del entorno.

## Casos de uso

- Reproduccion de experimentos de RL con verifier: el adaptador y sus checkpoints intermedios permiten reproducir el colapso de politica descrito y estudiar la relacion entre entropia, dispersion de recompensas y gradiente nulo en GRPO.
- Investigacion sobre generalizacion estrecha: sirve para analizar por que el modelo aprende una plantilla exacta para "mean, discounted" y falla en las otras tres combinaciones de normalizacion y next features.
- Auditoria de reward hacking: el repositorio incluye el protocolo de auditoria (escaneo de patrones, lectura manual de 40 programas) como referencia metodologica para otros entornos RL.
- Docencia sobre RLHF/GRPO: util para mostrar en un curso como una recompensa verificable puede colapsar la politica y producir gradientes nulos.
- Evaluacion de entornos de recompensa: el verificador y las tareas Harbor asociadas permiten probar la robustez de un entorno antes de escalar el entrenamiento.
- Baseline para comparativas de RL: el par base/trained con intervalos bootstrap al 95% sirve como referencia cuantitativa en experimentos de RL sobre Qwen3-4B.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 258 variantes held-out en nivel L1 (8 muestras a T=1 mas 1 greedy por variante; intervalos bootstrap al 95%):

| Metrica | Base | Entrenado (checkpoint-200) |
|---|---|---|
| Reward medio | 0.034 [0.025, 0.044] | 0.470 [0.416, 0.523] |
| Proporcion de muestras con reward 1.0 | 0.029 [0.020, 0.039] | 0.384 [0.326, 0.446] |
| Reward medio greedy | 0.167 | 0.470 |
| Proporcion truncada a 1 024 tokens | 0.848 | 0.000 |
| paper-sarsa / paper-ac (media de 8) | 0.376 / 0.125 | 1.0 / 1.0 |
| Diferencia pareada | — | 0.436 [0.387, 0.488] |

Desglose por normalizacion y next features (anadido tras ver los resultados):

| Normalizacion, next features | Variantes held-out | Base | Entrenado | Entrenado: proporcion a 1.0 |
|---|---|---|---|---|
| mean, discounted | 99 | 0.074 | 1.000 | 1.000 |
| mean, raw | 90 | 0.016 | 0.238 | 0 |
| sum, discounted | 41 | 0.001 | 0.013 | 0 |
| sum, raw | 28 | 0.000 | 0.009 | 0 |

Resultados secundarios: en nivel L0 (sin pista) ambos modelos obtienen 0; en las 64 variantes de calibracion (parte del entrenamiento) el base obtiene 0.028 y el entrenado 0.404, con diferencia pareada 0.375 [0.270, 0.483]. La recompensa via Harbor coincide en 22 de 22 programas ejecutados como /app/solution.py.

## Requisitos de hardware

- El adaptador LoRA ocupa 2.1 GB en el repositorio; requiere cargar ademas el modelo base Qwen3-4B-Instruct-2507 (aproximadamente 8 GB en bf16).
- Inferencia en bf16: cabe en GPU consumer de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) y en RTX 4090 de 24 GB con margen para contexto largo.
- Cuantizacion del modelo base a 4 bits (GGUF Q4_K_M o AWQ): permite ejecucion en GPUs de 8 GB, aunque el adaptador debe fusionarse o cargarse con PEFT sobre el base cuantizado.
- Despliegue: vLLM o TGI para servir el modelo fusionado; llama.cpp u Ollama si se fusiona el adaptador y se convierte a GGUF; PEFT + transformers para cargar el adaptador sin fusionar.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo base Qwen3-4B es adecuado para despliegues de baja latencia en una sola GPU, pero no hay medidas publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B + LoRA GRPO) | 4B + LoRA | no disponible (base 262 144) | RL con verifier sobre tarea especifica | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | 262 144 | Instruccion general | apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores GRPO de la comunidad sobre Qwen3 | 4B + LoRA | variable | RL con verifier en tareas de codigo/matematicas | variable (frecuentemente apache-2.0) | Hugging Face |

No se dispone de resultados de benchmarks comparables publicados para alternativas directas en esta tarea especifica; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo resuelve correctamente el regimen "mean, discounted"; en "mean, raw", "sum, discounted" y "sum, raw" el reward cae a 0.238, 0.013 y 0.009 respectivamente.
- En nivel L0 (sin pista sobre el origen de cada termino) el modelo no resuelve ninguna variante y el 90% de las respuestas se truncan.
- Colapso de politica documentado: entropia de 0.32 a 0.014 y norma de gradiente exactamente cero en 95 de 200 pasos; el adaptador apenas cambia tras el paso 30.
- La plantilla aprendida ignora la tasa de descuento gamma y la normalizacion, lo que explica los fallos en los regimenes no vistos.
- No hay datos de sesgos, alucinacion general o comportamiento multilingue; el modelo no esta pensado para conversacion abierta.
- El adaptador requiere el modelo base en la revision exacta cdbee75f17c01a7cc42f958dc650907174af0554; otras revisiones pueden invalidar el comportamiento.
- Uso comercial permitido por la licencia apache-2.0, pero el valor practico fuera de la investigacion en RL es practicamente nulo.
- La auditoria de reward hacking no encontro patrones maliciosos, pero solo cubre los programas evaluados y 1 000 rollouts de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-qwen3-4b-instruct-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-2605.05755
- Organizacion del hackathon: https://huggingface.co/Neurips-2026-MLIntern-Repro
- Articulo de referencia: arXiv 2605.05755 (no se proporciona URL directa en la informacion disponible)
