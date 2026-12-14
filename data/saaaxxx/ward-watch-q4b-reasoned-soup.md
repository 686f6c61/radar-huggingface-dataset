# saaaxxx/ward-watch-q4b-reasoned-soup

## Resumen

Ward Watch reasoned3k soup es un adaptador LoRA de tipo "model soup" construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario saaaxxx en el marco de la competicion White Circle Halo (pista `ft-hf` del proyecto Ward Watch) y se publica como adaptador adicional, no como la entrada oficial de la competicion, que es `saaaxxx/ward-watch-round2-messy`. El modelo surge de promediar tres ejecuciones de SFT con LoRA (semillas de entrenamiento 1, 3 y 4) sobre un conjunto de datos denominado `reasoned3k`, que combina los datos "Round 2 messy" con 3.000 filas sinteticas que explicitan la evidencia antes de cada accion.

Tecnicamente es un adaptador PEFT de rango 192, resultado de fusionar tres adaptadores de rango 64 cuyas actualizaciones se promedian. El repositorio ocupa 0,8 GB y contiene pesos en safetensors junto con metadatos de PEFT. No se especifican licencia, idiomas ni pipeline de inferencia en la informacion disponible.

La relevancia del artefacto es doble: por un lado documenta una tecnica de merging de adaptadores (model soup sobre LoRA) aplicada a un modelo pequeno de 4B parametros; por otro, expone resultados de evaluacion comparativos frente a la entrada oficial de la competicion, lo que permite analizar el equilibrio entre mejora en dominios especificos y regresion en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA fusionado de rango 192 |
| Parametros totales | 4B en el modelo base (adaptador LoRA adicional, tamano del repo 0,8 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El adaptador publicado es la media exacta de tres ejecuciones de SFT con LoRA (semillas 1, 3 y 4) entrenadas sobre el conjunto `reasoned3k`, compuesto por los datos "Round 2 messy" mas 3.000 filas sinteticas generadas en `saaaxxx/ward-watch-synthetic` que declaran la evidencia antes de cada accion. La fusion apila los tres adaptadores de rango 64 en un unico adaptador de rango 192 cuya actualizacion equivale a la media de las tres, mediante el script `training/merge_lora_soup.py` de la rama `ft-hf` del repositorio CrimsonSithria/halo.

No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de la descripcion anterior, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el propio procedimiento de model soup sobre adaptadores LoRA de distinto rango, que permite combinar ejecuciones independientes sin reentrenar y preserva la equivalencia matematica con el promedio de las actualizaciones.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen3-4B-Instruct-2507.
- Razonamiento con evidencia explicita: el entrenamiento con `reasoned3k` ensena al modelo a declarar la evidencia antes de cada accion, segun la model card.
- Clasificacion y decision en dominios tipo "Ward Watch" (entorno simulado de competicion), con resultados medidos en los conjuntos dev-hard, test-hospitals, test-unseen-policy, dev-messy, test-messy, test-fresh, dev y test-situations.
- Capacidades generales evaluadas mediante pantallas estandar: IFEval (seguimiento de instrucciones), MMLU-Pro (conocimiento), GSM8K (matematicas) y BFCL (function calling).
- Soporte de tool calling / function calling: inferido de la evaluacion BFCL (93/100), aunque no se detalla el mecanismo.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de merging de adaptadores: el modelo sirve como referencia reproducible para estudiar como el promedio de LoRA afecta a metricas especificas frente a generales, gracias a los resultados publicados en la model card.
- Clasificacion de decisiones en entornos simulados de politica: el adaptador esta entrenado para declarar evidencia antes de actuar, lo que encaja en tareas de decision auditables donde se requiere justificar cada paso.
- Investigacion en competiciones de fine-tuning: permite comparar el comportamiento de un "soup" frente a una entrada oficial concreta en los mismos conjuntos de evaluacion.
- Prototipado de asistentes con razonamiento explicito: el formato de evidencia previa a la accion puede reutilizarse en pipelines que necesitan trazas de decision.
- Function calling en agentes ligeros: la puntuacion BFCL (93/100) sugiere viabilidad para integraciones de tool calling en flujos de automatizacion de baja latencia sobre hardware modesto.
- Experimentacion academica con modelos de 4B: al ser un adaptador pequeno (0,8 GB) sobre un base de 4B, es adecuado para entornos con recursos limitados que quieran reproducir el experimento de soup.
- Evaluacion de regresiones: util para estudiar el compromiso entre mejora en dominios especificos y perdida en capacidades generales (el modelo falla la puerta de no regresion en test-fresh y GSM8K).

## Benchmarks y rendimiento

Resultados de precision estricta por pares, prompt plano y decodificacion greedy, comparados con la entrada oficial bloqueada de la competicion:

| Conjunto | Ward Watch reasoned3k soup | Entrada oficial |
|---|---|---|
| dev-hard | 81,5 % | 24,1 % |
| test-hospitals | 98,1 % | 90,7 % |
| test-unseen-policy | 86,7 % | 73,3 % |
| dev-messy | 98,1 % | 96,3 % |
| test-messy | 98,1 % | 98,1 % |
| test-fresh | 94,4 % | 98,1 % |
| dev | 96,3 % | 100 % |
| test-situations | 3/6 | 5/6 |

Pantallas generales:

| Benchmark | Resultado |
|---|---|
| IFEval | 444/541 |
| MMLU-Pro | 123/280 |
| GSM8K | 159/200 (base: 164) |
| BFCL | 93/100 |

El modelo no supera la puerta de no regresion de la entrada oficial en test-fresh y GSM8K. Los registros completos estan en `results/soup` de la rama `ft-hf`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo base de 4B en precision de 16 bits requiere del orden de 8 GB de VRAM solo para pesos, y en cuantizacion de 4 bits alrededor de 2,5-3 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; por tamano del modelo base (4B) seria plausible en GPUs de consumo con VRAM suficiente, pero no se aporta dato verificado.
- Opciones de despliegue: no disponible. Al ser un adaptador PEFT, requeriria cargarse junto al modelo base Qwen/Qwen3-4B-Instruct-2507 mediante la libreria PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ward Watch reasoned3k soup | 4B (base) + LoRA rango 192 | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la informacion | GSM8K 164/200 como referencia base | no disponible en la informacion | Hugging Face |
| saaaxxx/ward-watch-round2-messy (entrada oficial) | 4B (base) + LoRA | no disponible | Ver tabla de benchmarks | no disponible | Hugging Face |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma competicion mas alla de los citados.

## Limitaciones y advertencias

- Benchmark sintetico: la model card indica explicitamente que no es una herramienta clinica; los resultados no deben extrapolarse a uso medico real.
- Regresion en capacidades generales: falla la puerta de no regresion de la entrada oficial en test-fresh (94,4 % frente a 98,1 %) y en GSM8K (159 frente a 164 del base).
- No es la entrada oficial de la competicion: el autor lo describe como adaptador adicional; la entrada enviada es `saaaxxx/ward-watch-round2-messy`.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones derivadas del modelo base.
- Idiomas no disponibles: no se documenta el soporte multilingue.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el entrenamiento con evidencia explicita podria mitigarlo en el dominio especifico, pero no hay datos.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: no se especifica la longitud de contexto efectiva del adaptador ni si el entrenamiento la modifica respecto al base.
- Caveat de produccion: al ser un adaptador PEFT, requiere el modelo base y la libreria PEFT; no se documentan formatos cuantizados ni pipelines de despliegue listos para produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/saaaxxx/ward-watch-q4b-reasoned-soup
- Entrada oficial de la competicion: https://huggingface.co/saaaxxx/ward-watch-round2-messy
- Dataset sintetico: https://huggingface.co/datasets/saaaxxx/ward-watch-synthetic
- Repositorio del proyecto (rama ft-hf): https://github.com/CrimsonSithria/halo/tree/ft-hf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
