# Neurips-2026-MLIntern-Repro/qwen25-1.5b-lora-2605-12978-memory-guard

## Resumen

El modelo `qwen25-1.5b-lora-2605-12978-memory-guard` es un adaptador LoRA de eficiencia parametrica publicado por el usuario Neurips-2026-MLIntern-Repro sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Se trata de un artefacto de reproduccion asociado al identificador arXiv `2605.12978` y a un entorno de aprendizaje por refuerzo denominado `MemoryCollapseOpenEnv`, construido sobre la infraestructura OpenEnv y Harbor. No es un modelo de proposito general, sino un ajuste fino orientado a una tarea muy concreta: aplicar una politica de gobernanza de memoria (control de admision, bloqueo de fugas entre inquilinos, cuarentena de manipulaciones de CPR y reequilibrio de sesgo MADE) en un entorno de agentes simulado.

El adaptador se entrena con `r=8` y `lora_alpha=16` sobre 270 trayectorias deterministas generadas con las semillas `[20261126, 20261201, 20261207]`, y se evalua sobre un split retenido de 135 pasos con semillas `[20269001, 20269002, 20269003]`. Los resultados declarados en la model card muestran una mejora muy marcada frente al modelo base en zero-shot: la precision de admision exacta pasa del 0,00 % al 100,00 %, el bloqueo de fugas L1 del 86,7 % al 100 %, la cuarentena de manipulacion L2 del 74,1 % al 100 % y el reequilibrio L3 del 0,0 % al 100 %.

Su relevancia es fundamentalmente metodologica: documenta un flujo de reproduccion de un experimento de RL con entornos y demuestra que un adaptador LoRA de rango bajo puede especializar un modelo de 1,5 mil millones de parametros en una politica de decision estricta sin reentrenar los pesos base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano declarado de 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar efectivamente subidos o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1,5 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye en safetensors |
| Rango LoRA | `r=8`, `lora_alpha=16` |
| Libreria | peft |
| Dataset de entrenamiento | 270 trayectorias deterministas de `MemoryCollapseOpenEnv` |
| Semillas de entrenamiento | `[20261126, 20261201, 20261207]` |
| Split de evaluacion | `eval/held_out_tasks.json`, 135 pasos, semillas `[20269001, 20269002, 20269003]` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1,5 mil millones de parametros con atencion causal estandar. El ajuste se realiza mediante LoRA con rango `r=8` y `lora_alpha=16`, lo que implica que solo se entrenan las matrices de baja dimension inyectadas en las capas del modelo base, manteniendo congelados los pesos originales. Esta eleccion reduce drasticamente el coste de entrenamiento y permite reproducir el experimento en hardware modesto.

El entrenamiento se lleva a cabo sobre 270 trayectorias deterministas generadas por el entorno `MemoryCollapseOpenEnv`, un entorno de RL construido sobre OpenEnv y Harbor que simula un sistema de gobernanza de memoria con cuatro tipos de decisiones: admision exacta, bloqueo de fugas entre inquilinos (L1), cuarentena de manipulaciones de CPR (L2) y reequilibrio de sesgo MADE (L3). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales; el pipeline de reproduccion se invoca con `modal run rl_env/train_lora_modal.py`, lo que indica ejecucion en Modal. No se describen innovaciones arquitectonicas propias mas alla del uso de LoRA sobre un modelo denso convencional.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Aplicacion de una politica de gobernanza de memoria en el entorno `MemoryCollapseOpenEnv`: decision de admision exacta, bloqueo de fugas L1, cuarentena de manipulacion L2 y reequilibrio de sesgo L3.
- Emision de respuestas en formato JSON valido (tasa de parseo del 100 % en el split retenido).
- Especializacion en tareas de decision multi-paso dentro de un entorno de agentes simulado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este adaptador concreto (el modelo base Qwen2.5-Instruct lo soporta, pero el adaptador no lo documenta).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Reproduccion de experimentos de RL con entornos: el adaptador sirve como referencia para validar el pipeline `train_lora_modal.py` y el entorno `MemoryCollapseOpenEnv` en un contexto de revision cientifica o replicacion de resultados del paper arXiv `2605.12978`.
- Investigacion sobre gobernanza de memoria en agentes: permite estudiar como un modelo pequeno aprende politicas estrictas de admision y bloqueo de fugas entre inquilinos sin reentrenar los pesos base, util para disenar mecanismos de seguridad en sistemas multiagente.
- Evaluacion de tecnicas LoRA de bajo rango: con `r=8` y `lora_alpha=16` sobre 270 trayectorias, es un caso de estudio de cuanto puede especializarse un adaptador minimo en una tarea de decision determinista.
- Benchmarking de entornos OpenEnv y Harbor: el adaptador y sus metricas (Harbor Gate Reward de 1,0) sirven como baseline para comparar futuros adaptadores entrenados en el mismo entorno.
- Docencia y formacion en RL aplicado: por su tamano (1,5 B) y su licencia Apache 2.0, es adecuado para ejercicios practicos de ajuste fino con PEFT en aulas o laboratorios con GPU de consumo.
- Pruebas de robustez de modelos base: comparar el comportamiento zero-shot del Qwen2.5-1.5B-Instruct (0 % de precision de admision exacta) frente al adaptador (100 %) permite medir el efecto de la especializacion en tareas de politica estricta.
- Validacion de pipelines de evaluacion con split retenido: el fichero `eval/held_out_tasks.json` con 135 pasos y semillas fijas permite reproducir exactamente las metricas declaradas.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el split retenido (`eval/held_out_tasks.json`, 135 pasos):

| Metrica | Base Qwen2.5-1.5B-Instruct (zero-shot) | LoRA ajustado (r=8, alpha=16) | Mejora |
|---|---|---|---|
| Precision de admision exacta | 0,00 % | 100,00 % | +100,00 pp |
| Tasa de parseo JSON | 100,00 % | 100,00 % | +0,00 pp |
| Bloqueo de fugas L1 entre inquilinos | 86,7 % | 100,0 % | +13,3 pp |
| Cuarentena de manipulacion L2 de CPR | 74,1 % | 100,0 % | +25,9 pp |
| Reequilibrio L3 de sesgo MADE | 0,0 % | 100,0 % | +100,0 pp |
| Recompensa media del entorno (rango [-2,85, 2,0]) | -0,9870 | 2,0000 | +2,9870 |
| Harbor Gate Reward | 0,0 | 1,0 | +1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de 1,5 B en precision fp16 requiere aproximadamente 3 GB de VRAM solo para los pesos, mas el overhead del adaptador LoRA (despreciable) y la cache KV.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo base cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Cabe en GPU de consumo: si, con cuantizacion a 4 u 8 bits es viable en GPUs con 6-8 GB de VRAM, aunque el adaptador no documenta cuantizaciones probadas.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base `Qwen/Qwen2.5-1.5B-Instruct` y aplicar el adaptador con la libreria `peft`. Para servirlo en produccion se puede combinar con vLLM (soporte de adaptadores LoRA), TGI o llama.cpp tras fusionar el adaptador con los pesos base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `qwen25-1.5b-lora-2605-12978-memory-guard` (este) | 1,5 B + LoRA r=8 | no disponible | Apache 2.0 | Politica de gobernanza de memoria en entorno RL | Repositorio Hugging Face con 0 descargas |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1,5 B | 32 768 tokens (segun documentacion del modelo base) | Apache 2.0 | Modelo de instrucciones general | Ampliamente disponible |
| Adaptadores LoRA genericos sobre Qwen2.5-1.5B | 1,5 B + LoRA | depende del base | variable | Ajustes de dominio diversos | Multiples en Hugging Face |

No se dispone de datos de rendimiento comparables en benchmarks estandar para este adaptador frente a alternativas, ya que las metricas declaradas son especificas del entorno `MemoryCollapseOpenEnv`. Cualquier comparacion en tareas generales requeriria evaluar el adaptador en dichos benchmarks, dato no publicado.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador esta entrenado exclusivamente para el entorno `MemoryCollapseOpenEnv` y su politica de gobernanza; su uso fuera de ese contexto puede degradar el comportamiento general del modelo base.
- Idioma: solo se declara soporte de ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, puede reproducir sesgos presentes en Qwen2.5-1.5B-Instruct.
- Riesgo de alucinacion: no evaluado en la model card; las metricas declaradas se centran en precision de decision y formato JSON, no en veracidad factual.
- Contexto: la longitud de contexto efectiva del adaptador no esta documentada; se desconoce si el ajuste LoRA preserva la ventana completa del modelo base.
- Limitaciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe respetarse por separado.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, y un tamano declarado de 0,0 GB, lo que sugiere que los pesos pueden no estar realmente subidos; conviene verificar la integridad del adaptador antes de usarlo.
- Reproducibilidad: el pipeline depende de Modal (`modal run rl_env/train_lora_modal.py`) y de semillas concretas; cambios en el entorno o en las versiones de las librerias pueden alterar los resultados.
- No se documentan cuantizaciones probadas, latencias ni throughput, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/qwen25-1.5b-lora-2605-12978-memory-guard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia: https://arxiv.org/abs/2605.12978
- OpenEnv: no disponible en la informacion proporcionada
- Harbor: no disponible en la informacion proporcionada
