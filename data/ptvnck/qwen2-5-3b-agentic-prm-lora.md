# ptvnck/qwen2.5-3b-agentic-prm-lora

## Resumen

El modelo `ptvnck/qwen2.5-3b-agentic-prm-lora` es un Process Reward Model (PRM) construido como adaptador LoRA sobre el backbone de `Qwen/Qwen2.5-3B-Instruct`. Lo desarrolla el usuario de Hugging Face ptvnck y su funcion es puntuar trayectorias de agente multi-turno (razonamiento con etiquetas think, llamadas a herramientas, respuestas de herramientas y respuesta final) para tareas de question answering multi-hop sobre HotpotQA y MuSiQue. No es un modelo generativo de proposito general, sino un verificador escalar que asigna una probabilidad a cada trayectoria completa.

Su relevancia actual reside en el escalado en tiempo de inferencia (test-time scaling): permite aplicar reranking Best-of-N sobre las salidas de un modelo de politica (en este caso, un LoRA GRPO del mismo autor sobre el mismo backbone) y mejorar la precision frente a voto mayoritario. El modelo reporta un ROC-AUC de 78,02 % frente a exact match en 800 trayectorias de test no vistas, con una correlacion de Spearman de 0,4476 frente a F1.

El adaptador es pequeno (repo de 0,1 GB) y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de evaluacion y reranking. Esta especializado en ingles y en el dominio concreto de QA multi-hop con uso de herramientas, por lo que su valor esta acotado a ese escenario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) + adaptador LoRA (r=16, alpha=32) + cabeza lineal escalar en float32 |
| Parametros totales | 3B en el backbone; el adaptador LoRA y la cabeza escalar anaden un porcentaje reducido no especificado (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) para el adaptador; `value_head.pt` en float32 para la cabeza escalar |

## Arquitectura y entrenamiento

El modelo parte del backbone causal `Qwen/Qwen2.5-3B-Instruct` y anade un adaptador LoRA con rango 16 y alpha 32, junto con una cabeza lineal escalar en float32 (`value_head.pt`). La cabeza se entrena con `BCEWithLogitsLoss` exclusivamente en las posiciones del token de fin de paso causal, de modo que el modelo emite una puntuacion por trayectoria. La inicializacion de la cabeza usa desviacion tipica de 0,002 y sesgo cero, con tasas de aprendizaje duales: 1e-4 para el backbone LoRA y 5e-4 para la cabeza escalar.

El entrenamiento se realizo sobre el dataset `ptvnck/agentic-multihop-prm-mc`, compuesto por 250 trayectorias etiquetadas por Monte Carlo con 639 pasos, agrupadas por `question_id` para evitar fuga de datos (212 de entrenamiento y 38 de validacion). Las trayectorias cubren el formato completo de agente: etiquetas think, llamadas a herramientas, respuestas de herramientas y respuesta final. La evaluacion se hizo sobre 800 trayectorias de test no vistas (200 preguntas x 4 candidatas) generadas por el LoRA de politica GRPO del mismo autor. La innovacion principal es el uso de un PRM causal para reranking en tiempo de inferencia, con distintas estrategias de agregacion (`last`, `mean`, `min`, `product`).

## Capacidades

- Puntuacion de trayectorias de agente multi-turno: asigna un valor escalar a cada trayectoria completa, incluyendo razonamiento, llamadas a herramientas y respuesta.
- Verificacion de procesos (process reward modeling): evalua pasos intermedios y el resultado final, no solo la respuesta.
- Reranking Best-of-N: selecciona la mejor candidata entre varias generaciones de un modelo de politica.
- Deteccion implicita de errores de sintaxis: las trayectorias con errores de formato reciben puntuaciones mas bajas (0,3181 frente a 0,1319 en la agregacion `last`).
- Soporte de tareas multi-hop: entrenado y evaluado en HotpotQA y MuSiQue, incluyendo cadenas de 2 a 4 saltos.
- Capacidad multilingue: limitada al ingles.
- No es un modelo generativo: no produce texto ni respuestas por si mismo, solo puntuaciones.

## Casos de uso

- Reranking en pipelines de QA multi-hop: dado un modelo de politica que genera varias trayectorias con herramientas, el PRM selecciona la mejor candidata. En la evaluacion, Best-of-4 con agregacion `last` alcanza 28,00 % EM frente a 22,00 % del voto mayoritario.
- Filtro de seguridad de formato: la agregacion `product` reduce los errores de sintaxis en HotpotQA a 0,0 %, lo que permite descartar trayectorias mal formadas antes de enviarlas a produccion.
- Evaluacion de agentes en desarrollo: el PRM sirve como metrica automatica de calidad de trayectorias durante el entrenamiento o la seleccion de checkpoints de un modelo de politica.
- Recuperacion de rendimiento en cadenas largas: en MuSiQue de 2 a 4 saltos, el reranking con `last` recupera el 84,6 % del techo Oracle Pass@4 (0,220 EM frente a 0,260).
- Seleccion de datos para RL: las puntuaciones del PRM pueden usarse para filtrar trayectorias de alta calidad antes de un ciclo de refuerzo con GRPO.
- Monitorizacion de agentes en produccion: la puntuacion por trayectoria permite detectar degradacion de calidad o cambios de distribucion en las salidas del agente.
- Investigacion en test-time scaling: permite comparar estrategias de agregacion (`last`, `mean`, `min`, `product`) sobre un mismo conjunto de trayectorias.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| ROC-AUC frente a EM (800 trayectorias de test) | 78,02 % |
| Spearman frente a F1 | 0,4476 |
| Spearman frente a EM | 0,3678 |
| Puntuacion media con EM=1 frente a EM=0 | 0,4691 frente a 0,2399 |
| Puntuacion media clean frente a error de sintaxis | 0,3181 frente a 0,1319 |
| Best-of-4 (`last`) EM | 28,00 % |
| Best-of-4 (`last`) F1 | 37,89 % |
| Voto mayoritario @4 EM | 22,00 % |
| Voto mayoritario @4 F1 | 30,80 % |
| Oracle Pass@4 EM | 34,50 % |
| Oracle Pass@4 F1 | 47,32 % |

Comparativa de estrategias de agregacion en test:

| Agregacion | ROC-AUC | Spearman (F1) | EM medio (EM=1 vs EM=0) |
|---|---:|---:|---|
| `last` | 0,7802 | +0,4476 | 0,4691 vs 0,2399 |
| `mean` | 0,7605 | +0,4294 | 0,4163 vs 0,2364 |
| `min` | 0,7296 | +0,3853 | 0,3107 vs 0,1679 |
| `product` | 0,7231 | +0,3796 | 0,1745 vs 0,0710 |

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 3B en precision completa requiere aproximadamente 6-7 GB; en cuantizacion de 8 bits unos 4 GB y en 4 bits unos 2,5-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes de muchas trayectorias; RTX 4090 o RTX 3090 suficientes para inferencia individual.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB o superiores con cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el backbone Qwen2.5-3B-Instruct con transformers y PEFT; vLLM y TGI no soportan directamente cabezas escalares personalizadas, por lo que la integracion habitual es via transformers con `PeftModel` y la cabeza `value_head.pt`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-agentic-prm-lora | 3B + LoRA | no disponible | PRM para QA multi-hop con herramientas | apache-2.0 | Hugging Face (adaptador) |
| qwen2.5-3b-agentic-grpo-lora (mismo autor) | 3B + LoRA | no disponible | Politica de agente con GRPO | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | Generacion de proposito general | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos PRM comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en ingles y en el dominio de QA multi-hop con HotpotQA y MuSiQue; su rendimiento fuera de ese dominio no esta validado.
- No es un modelo generativo: no produce respuestas, solo puntuaciones de trayectoria; requiere un modelo de politica externo.
- El adaptador se entrena sobre un conjunto pequeno (250 trayectorias, 639 pasos), lo que puede limitar la generalizacion a otras distribuciones de herramientas o formatos.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; no han pasado una evaluacion independiente.
- La agregacion `product` penaliza en exceso las cadenas largas de MuSiQue (EM de 0,140), por lo que la eleccion de estrategia de agregacion afecta de forma significativa al rendimiento.
- Riesgo de alucinacion: el PRM puede asignar puntuaciones altas a trayectorias plausibles pero incorrectas, especialmente en cadenas de 3-4 saltos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene sus propios terminos que deben respetarse.
- No se especifican sesgos conocidos ni evaluaciones de robustez en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ptvnck/qwen2.5-3b-agentic-prm-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- LoRA de politica GRPO del mismo autor: https://huggingface.co/ptvnck/qwen2.5-3b-agentic-grpo-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/ptvnck/agentic-multihop-prm-mc
- Repositorio GitHub: https://github.com/Pautovv/agentic_rl_prm
- Run de Weights & Biases: https://forge.coreweave.com/wandb/ch3romanii-ch3romanii/agentic-rl-prm/runs/rylh1gli
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset MuSiQue: https://huggingface.co/datasets/bdsaglam/musique
