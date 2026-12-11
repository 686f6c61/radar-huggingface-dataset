# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2000.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de hogar en el entorno ALFWorld (TextWorld). Lo publica el usuario de Hugging Face `patrickamadeus` como parte del proyecto de investigacion `imagined-experience`, cuyo repositorio aloja el pipeline de entrenamiento, los informes de diseno y las decisiones tecnicas asociadas. No es un modelo de proposito general, sino un artefacto de investigacion con un unico objetivo: maximizar la tasa de exito en episodios de ALFWorld mediante aprendizaje supervisado sobre trayectorias expertas y datos de reflexion.

El checkpoint corresponde al paso 2.000 de un calendario de 5.308 pasos, es decir, aproximadamente 0,75 epocas sobre 42.457 filas de entrenamiento (21.335 filas expertas liberadas por `osunlp/early-experience` mas 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base). Se trata por tanto de una instantanea intermedia: los pesos no representan el modelo final del run, sino el estado en el momento de la publicacion. El autor conserva el estado del optimizador en la maquina de entrenamiento y publica en el repositorio una carpeta `resume/` con la configuracion exacta, los hashes del dataset y el commit de git.

La relevancia de esta ficha es acotada: se trata de un modelo de 3.606.752.256 parametros con licencia Llama 3.2, pensado para reproducibilidad de experimentos de agentes en entornos textuales, no para despliegue en produccion general. Su valor esta en el resultado reportado (82,8% de exito en 128 episodios del split visto de ALFWorld) y en la trazabilidad del proceso de entrenamiento, no en capacidades conversacionales amplias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion causal estandar, sin mecanismos de mezcla de expertos ni atencion lineal. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory en SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 2.

El dataset de la primera etapa combina 21.335 filas expertas del conjunto `osunlp/early-experience` (fichero `alfworld/expert_sft.jsonl`) con 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas mediante el modelo base segun las decisiones D-108 y D-122 del proyecto. Las filas se mezclan y barajan conjuntamente. El checkpoint publicado corresponde al paso 2.000 de 5.308, lo que equivale a 0,75 epocas sobre las 42.457 filas. No se reporta uso de RLHF ni DPO en esta etapa; el pipeline es SFT puro sobre trayectorias y reflexiones.

La innovacion metodologica destacable no esta en la arquitectura sino en la construccion del dataset: el uso de reflexiones generadas por un modelo mayor (Qwen3.8-27B-FP8) sobre las alternativas del propio modelo base, filtradas por el modelo base, constituye una forma de destilacion de experiencia imaginada que el proyecto denomina `imagined-experience`. El nombre del checkpoint codifica la etapa (`ILSR`, expert + reflection rows), el paso y el total del calendario.

## Capacidades

- Generacion de texto y razonamiento de sentido comun en el dominio de tareas de hogar de ALFWorld (TextWorld).
- Planificacion multi-paso y razonamiento secuencial para completar tareas como encontrar objetos, transformarlos y colocarlos en ubicaciones objetivo.
- Interaccion con un entorno textual mediante comandos y observaciones, con hasta 50 pasos por episodio en la evaluacion reportada.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generacion de texto general, respuesta a instrucciones y codigo basico, aunque no evaluadas especificamente en este checkpoint.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; heredado parcialmente del modelo base, sin validacion.
- Soporte de agentes y multi-step reasoning: si, es el proposito central del ajuste, orientado al bucle agente-entorno de ALFWorld.
- Capacidades multilingues: no evaluadas; el entrenamiento se realiza sobre trayectorias en ingles del benchmark ALFWorld.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes basados en lenguaje: el modelo sirve como referencia reproducible para estudiar el efecto de datos de reflexion sintetica en tareas de planificacion, gracias a la trazabilidad completa del run (config, hashes, commit).
- Reproduccion de experimentos de ALFWorld: util para equipos que quieran replicar el resultado del 82,8% de exito y comparar variantes de dataset o de schedule partiendo del mismo checkpoint intermedio.
- Baseline para ajuste fino en entornos TextWorld: al ser un full fine-tune de Llama 3.2 3B, puede servir como punto de partida para otros benchmarks de agentes textuales (ScienceWorld, Jericho) con reentrenamiento.
- Estudio de destilacion de experiencia: el par (modelo base, reflexiones de Qwen3.8-27B-FP8 filtradas) permite analizar hasta que punto la experiencia imaginada mejora la politica del agente frente al SFT solo con datos expertos.
- Evaluacion de robustez de agentes de 3B: util para medir la varianza de exito con temperatura 0,4 y 50 pasos, y para comparar con modelos mayores en el mismo entorno.
- Docencia y divulgacion: ejemplo compacto (7,2 GB en safetensors) de pipeline completo de SFT para agentes, adecuado para cursos que quieran mostrar el ciclo dataset-reflexion-entrenamiento-evaluacion sin requerir infraestructura grande.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de exito | 82,8 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el update 2.000 de 5.308 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato reportado es la tasa de exito en ALFWorld, sin comparacion directa con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque el repositorio no publica pesos cuantizados y habria que generarlos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion, en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF; el formato nativo es safetensors, por lo que requiere conversion para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (exito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6B | 4.096 | 82,8 (128 episodios) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face, safetensors |
| Modelos de la familia Qwen3 (usados como generadores de reflexion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con el modelo base en ALFWorld no se reporta en la model card, por lo que no es posible cuantificar la mejora atribuible al ajuste. No se dispone de datos de otros modelos ajustados a ALFWorld en la informacion proporcionada.

## Limitaciones y advertencias

- Es una instantanea intermedia (paso 2.000 de 5.308): no representa el modelo final del run y su rendimiento puede diferir del checkpoint completo.
- Dominio muy restringido: entrenado exclusivamente sobre tareas de hogar de ALFWorld; su uso fuera de ese entorno no esta validado y probablemente degrade.
- Riesgo de alucinacion en la generacion de comandos y observaciones fuera de la distribucion de entrenamiento; el bucle agente-entorno puede fallar si el modelo inventa acciones no validas.
- Sesgos: no evaluados; hereda los sesgos del modelo base Llama 3.2 3B Instruct y los del dataset de trayectorias expertas.
- Limitaciones de idioma: el entrenamiento se realiza sobre trayectorias en ingles; no hay evaluacion multilingue.
- Restricciones de licencia: licencia Llama 3.2, con las condiciones de uso comercial y de atribucion de Meta; revisar los terminos antes de cualquier uso en produccion.
- Datos de reflexion generados por un modelo de terceros (Qwen3.8-27B-FP8): posibles sesgos y errores propagados desde ese generador, filtrados parcialmente por el modelo base.
- Solo se publican pesos; el estado del optimizador y la configuracion completa estan en `resume/` dentro del repositorio, lo que limita la reanudacion exacta fuera de la maquina original.
- Sin resultados de benchmarks generales: no se puede afirmar nada sobre sus capacidades fuera de ALFWorld.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.2000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencia experta: https://huggingface.co/datasets/osunlp/early-experience
- Convencion de nombres y campos de subida: `HF_UPLOAD.md` en el repositorio del proyecto
- Informes de diseno y decisiones: `report/DESIGN.md` (Amendment 2026-11-30) y `report/DECISIONS.md` (D-107, D-108, D-122) en el repositorio del proyecto
