# parhitm/pokerjev-qwen3-8b-river

## Resumen

PokerJev Qwen3-8B River es un adaptador LoRA sobre Qwen3-8B desarrollado por parhitm, entrenado mediante aprendizaje por refuerzo para tomar decisiones en la calle del river en partidas de Texas Hold'em no-limit heads-up. El modelo no genera texto libre: lee directamente las probabilidades del siguiente token sobre las letras que representan cada accion legal, de modo que su politica es la distribucion de probabilidad sobre las opciones disponibles. Esto elimina cualquier necesidad de parseo o generacion estructurada.

La relevancia del modelo reside en su metodo de entrenamiento: cada decision fue evaluada de forma exacta por un solver CFR+ (counterfactual regret minimization plus), de manera que la recompensa de cada accion es su valor esperado cuando ambos jugadores juegan el equilibrio a partir de ese punto. El adaptador cierra el 86% de la brecha entre el modelo base y el juego de equilibrio en tableros no vistos, lo que lo convierte en una demostracion practica de post-entrenamiento con senal de valor exacta en lugar de RLHF aproximado.

El adaptador tiene 43,6M de parametros entrenables (rango 16 sobre todas las capas lineales), se distribuye bajo licencia Apache-2.0 y requiere aproximadamente 17 GB de VRAM en bfloat16 para inferencia, ya que necesita cargar el modelo base Qwen3-8B completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen3-8B) |
| Parametros totales | 8B (base) + 43,6M (adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bfloat16) |
| Idiomas soportados | no disponible (la tarea es numerica/estrategica, no linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las capas lineales de Qwen3-8B, lo que suma 43,6M de parametros entrenables. El entrenamiento se realizo con AdamW, learning rate 1e-4 con decaimiento coseno, precision bfloat16, sobre una unica A100 de 80 GB durante aproximadamente una hora. La innovacion clave es el objetivo de gradiente de valor esperado exacto: la perdida es el gradiente de valor esperado `−Σ π(a)(Q(a) − mean Q)`, donde Q(a) es el valor de cada accion segun el solver CFR+ (1.000 iteraciones por tablero, ambos jugadores con todas las manos). Como todos los valores de accion son conocidos, no hay muestreo en la estimacion del gradiente.

Los datos de entrenamiento consistieron en 600 pasos de 8 tableros x 16 decisiones, totalizando 76.800 decisiones calificadas provenientes de 3.072 tableros de entrenamiento. Los valores se normalizaron por decision (divididos por su dispersion entre las acciones legales) y se anadio un bono de entropia de 0,3; sin la normalizacion, la politica colapsaba a una respuesta fija en 200 pasos. El juego modelado es exclusivamente el river: cinco cartas de board, un bote aportado por igual y los stacks restantes, con apuestas y subidas limitadas a un menu (medio bote, bote, all-in) y como maximo dos por river. Se usaron tres tamanos de bote y stack: 100 con 400 detras, 200 con 300 y 60 con 470 fichas.

## Capacidades

- Toma de decisiones estrategicas en el river de Texas Hold'em no-limit heads-up.
- Lectura exacta de politica: devuelve una distribucion de probabilidad sobre las acciones legales mediante las probabilidades del siguiente token sobre las letras de cada opcion.
- Muestreo estocastico de la estrategia (o seleccion greedy con `greedy=True`).
- Integracion con la libreria PokerJev mediante `LLMPlayer` y `RiverState`, que construyen el prompt de entrenamiento.
- No realiza generacion de texto libre, razonamiento general, codigo ni matematicas fuera del dominio del poker.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no aplicables a la tarea.

## Casos de uso

- Entrenamiento de bots de poker para el river: el adaptador puede integrarse en un agente de poker que consulte la politica en cada decision del river, aprovechando que la salida es una distribucion de probabilidad directamente utilizable sin parseo.
- Investigacion en RL con senal de valor exacta: sirve como caso de estudio de post-entrenamiento donde la recompensa proviene de un solver en lugar de un modelo de recompensa aprendido, util para comparar metodologias.
- Evaluacion de estrategias de equilibrio: permite medir la perdida de EV de politicas alternativas contra un oponente de equilibrio, usando el adaptador como referencia cercana al equilibrio.
- Generacion de datasets de decisiones calificadas: el pipeline de PokerJev puede producir decisiones etiquetadas por CFR+ y compararlas con la politica del adaptador para analisis.
- Docencia y divulgacion sobre teoria de juegos: el modelo ilustra de forma concreta conceptos como equilibrio de Nash, EV loss y explotabilidad en un dominio acotado.
- Benchmarking de modelos base en dominios estructurados: Qwen3-8B sin adaptador sirve como linea base (0,302 de EV loss) para medir cuanto aporta el post-entrenamiento especializado.
- Prototipado de asistentes de analisis de manos: el adaptador puede alimentar herramientas que expliquen por que una accion concreta es mejor que otra en el river, siempre que se anada la capa de explicacion por separado.

## Benchmarks y rendimiento

Resultados sobre 12.288 decisiones de 384 tableros no vistos (tableros disjuntos del entrenamiento). La perdida de EV se mide como `max Q(a) − Σ π(a) Q(a)` en unidades de bote: lo que una politica cede en una decision contra un oponente de equilibrio. "On path" cuenta solo las decisiones que el juego de equilibrio alcanza.

| Politica | Perdida de EV | On path | Acuerdo con el equilibrio |
|---|---:|---:|---:|
| Equilibrio (CFR+) | 0,019 | 0,0002 | 0,99 |
| **Este adaptador** | **0,058** | **0,036** | 0,80 |
| Siempre la primera opcion | 0,147 | 0,113 | 0,74 |
| Uniforme sobre las opciones | 0,220 | 0,115 | 0,43 |
| Siempre check o call | 0,257 | 0,061 | 0,68 |
| Qwen3-8B sin adaptador | 0,302 | 0,121 | 0,36 |

El adaptador cede 0,058 botes por decision frente a 0,302 del modelo base y 0,019 del equilibrio, cerrando el 86% de la brecha. En las decisiones que el equilibrio alcanza, cede 0,036 frente a 0,061 de la politica "siempre check o call".

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB en bfloat16 (modelo base Qwen3-8B mas adaptador).
- GPU recomendadas: A100 80GB (usada en entrenamiento), H100, o cualquier GPU con al menos 17 GB de VRAM para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion del modelo base, no documentada en la informacion disponible.
- Opciones de despliegue: la libreria PokerJev (`pip install "pokerjev[llm] @ git+https://github.com/parhitmtech/PokerJev"`) mediante `LLMPlayer.from_pretrained`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (adaptadores de poker entrenados con RL sobre solvers) en la informacion proporcionada. La comparacion mas directa disponible es con el propio modelo base y con politicas heuristicas, reflejada en la tabla de benchmarks:

| Modelo o politica | Parametros | Contexto | Perdida de EV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PokerJev Qwen3-8B River | 8B + 43,6M LoRA | no disponible | 0,058 | Apache-2.0 | Hugging Face |
| Qwen3-8B (base) | 8B | no disponible | 0,302 | Apache-2.0 | Hugging Face |
| Equilibrio CFR+ | no aplica | no aplica | 0,019 | no aplica | solver interno de PokerJev |

## Limitaciones y advertencias

- Solo cubre decisiones del river, con los tamanos de apuesta del menu (medio bote, bote, all-in) y como maximo dos apuestas o subidas por river. No juega calles anteriores.
- Entrenado con tres tamanos concretos de bote y stack (100/400, 200/300, 60/470); otros tamanos funcionan pero no fueron probados.
- La evaluacion es contra un oponente de equilibrio; contra un jugador concreto, una estrategia explotadora rendiria mejor.
- Persiste aproximadamente un tercio de la brecha al equilibrio en las decisiones que el equilibrio alcanza (0,036 frente a 0,0002).
- Riesgo de alucinacion no aplicable en el sentido habitual: la salida es una distribucion sobre letras, no texto generado; sin embargo, fuera de la distribucion de entrenamiento la politica puede degradarse sin aviso.
- No se documentan sesgos conocidos ni limitaciones de idioma, ya que la tarea no es linguistica.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe verificarse por separado.
- El adaptador depende de la version exacta del prompt de entrenamiento construido por PokerJev; usarlo con otro formato de prompt invalida la lectura de la politica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parhitm/pokerjev-qwen3-8b-river
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de spots de river: https://huggingface.co/datasets/parhitm/pokerjev-river-spots
- Repositorio PokerJev: https://github.com/parhitmtech/PokerJev
- Informe de la fase 4 (metodo y resultados): https://github.com/parhitmtech/PokerJev/blob/main/docs/PHASE4_REPORT.md
