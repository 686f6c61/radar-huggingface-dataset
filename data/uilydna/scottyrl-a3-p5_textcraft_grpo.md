# uilydna/scottyrl-a3-p5_textcraft_grpo

## Resumen

`uilydna/scottyrl-a3-p5_textcraft_grpo` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario `uilydna` como entregable del Assignment 3 del curso 11-768 (AI Agents) de la Universidad Carnegie Mellon, dentro del marco de trabajo `scottyrl`. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de 0,2 GB que debe cargarse junto al modelo base para funcionar.

El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization, un algoritmo de aprendizaje por refuerzo) y esta orientado a una tarea concreta: TextCraft, un entorno de sintesis de objetos mediante recetas y crafteo por pasos. El nombre `p5_textcraft_grpo` y las instrucciones de evaluacion de la model card, que ejecutan el script sobre las particiones de validacion `medium` y `hard` de TextCraft-Synth, confirman que el objetivo es mejorar el comportamiento agentico del modelo en tareas de planificacion multi-paso con herramientas.

Por su naturaleza (adaptador experimental de curso, 6 descargas y 0 likes en el momento de la consulta), es relevante como referencia metodologica para quien quiera reproducir un pipeline de RL sobre un modelo de 4B con vLLM y LoRA, no como modelo de produccion. La informacion publica es escasa: no hay licencia, idiomas, pipeline ni datos de benchmarks declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros. El adaptador en si es un LoRA de rango 32, lo que implica un numero reducido de parametros entrenables respecto al modelo base y un coste de almacenamiento de 0,2 GB. El entrenamiento se realizo con el framework `scottyrl` y el algoritmo GRPO, un metodo de RL sin critico separado que estima ventajas relativas dentro de grupos de respuestas muestreadas. La model card indica que el checkpoint exportado corresponde a `tinker://model_eb52d304/v50_r2`, lo que sugiere 50 pasos o iteraciones de entrenamiento y una segunda ronda de refinamiento.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas previas de SFT o DPO. La tarea de entrenamiento es TextCraft-Synth, un entorno de agente en el que el modelo debe encadenar acciones (recoger ingredientes, combinar recetas) para fabricar objetos objetivo. La evaluacion prevista usa decodificacion con `k=4` (cuatro muestras por tarea) sobre las particiones de validacion medium y hard, servidas con vLLM y `--enable-lora --max-lora-rank 32`.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de agente.
- Planificacion secuencial de acciones en entornos tipo TextCraft (seleccion de recetas y combinacion de objetos).
- Aprendizaje por refuerzo aplicado sobre el modelo base para mejorar la tasa de exito en la tarea objetivo.
- Compatibilidad con vLLM mediante carga de adaptadores LoRA en caliente.
- Capacidades del modelo base (codigo, matematicas, multilingue) potencialmente conservadas, aunque no verificadas en la informacion disponible.
- No se documenta soporte explicito de tool calling generico, vision, audio ni modo thinking en la model card.

## Casos de uso

- Reproduccion academica del pipeline de RL: permite replicar el entrenamiento GRPO con `scottyrl` sobre Qwen3.5-4B y comparar curvas de recompensa en TextCraft-Synth.
- Evaluacion de agentes en entornos sinteticos: sirve para medir la tasa de exito en las particiones medium y hard de TextCraft con `k=4`, tal como indica el script de evaluacion.
- Investigacion en adaptadores LoRA: al ocupar solo 0,2 GB, facilita experimentos de bajo coste sobre el modelo base sin reentrenar los 4B completos.
- Servicio multi-adaptador con vLLM: el flag `--lora-modules` permite servir este adaptador junto a otros sobre el mismo modelo base, util para comparar variantes en un mismo servidor.
- Docencia y formacion: ejemplo practico de como empaquetar un checkpoint de RL y publicarlo con metadatos PEFT reproducibles (commit, config, run_name).
- Pruebas de integracion de pipelines de evaluacion: el script `evaluate_checkpoint.py` y la configuracion YAML sirven como plantilla para arneses de evaluacion de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el procedimiento de evaluacion (vLLM con LoRA, script sobre TextCraft-Synth medium y hard, `k=4`), pero no incluye cifras de exactitud, recompensa ni comparaciones.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base Qwen3.5-4B completo para inferencia.
- VRAM estimada para el modelo base en FP16: aproximadamente 8-9 GB; en cuantizacion de 8 bits, unos 5 GB; en 4 bits, unos 3 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: A100 o H100 para evaluacion a escala con vLLM; una RTX 4090 (24 GB) es suficiente para el modelo base en FP16 con margen para el adaptador.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM segun cuantizacion.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules a3=uilydna/scottyrl-a3-p5_textcraft_grpo` es el metodo documentado. Otros runners compatibles con PEFT (transformers + peft) son plausibles, aunque no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scottyrl-a3-p5_textcraft_grpo (este) | 4B base + LoRA r32 | No disponible | Adaptador LoRA | No disponible | Hugging Face (6 descargas) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo base denso | No disponible | Hugging Face |
| Otros adaptadores scottyrl A3 | 4B base + LoRA | No disponible | Adaptador LoRA | No disponible | No disponible |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el modelo base Qwen3.5-4B no es utilizable.
- Entrenado para una tarea muy especifica (TextCraft-Synth); su rendimiento fuera de ese entorno no esta documentado y probablemente sea inferior al del modelo base sin adaptar.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor o consultar la licencia del modelo base.
- Sin idiomas declarados ni evaluacion multilingue.
- Riesgo de sobreajuste a las particiones de validacion del curso y de alucinacion en tareas abiertas, dado el entrenamiento con RL sobre un dominio acotado.
- Publicado como entregable academico con muy poca traccion (6 descargas, 0 likes): no hay evidencia de robustez en produccion.
- No se documentan sesgos, pero hereda los del modelo base, no evaluados aqui.
- El checkpoint corresponde a la iteracion `v50_r2`; no se garantiza que sea el mejor de la run ni que este estabilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uilydna/scottyrl-a3-p5_textcraft_grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Curso 11-768 (AI Agents, CMU): no disponible en la informacion proporcionada
- Framework scottyrl: no disponible en la informacion proporcionada
- Paper de GRPO: no disponible en la informacion proporcionada
- Repositorio del codigo de evaluacion: no disponible en la informacion proporcionada
