# stube123890/MindReader-7B-v3

## Resumen

MindReader-7B-v3 es un adaptador LoRA de interpretabilidad mecanística construido sobre Qwen/Qwen2.5-Coder-7B-Instruct. Lo desarrolla el usuario stube123890 y su funcion es actuar como "descompilador" de circuitos neuronales: recibe metadatos de arquitectura de un circuito y su firma de comportamiento, y genera codigo PyTorch ejecutable que reconstruye el computo del circuito. El modelo esta pensado para investigadores que trabajan en interpretabilidad mecanística con herramientas como TransformerLens.

Tecnicamente es un fine-tune QLoRA (cuantizacion 4-bit NF4) con adaptadores LoRA de rango 16, alpha 32 y dropout 0.05 aplicados a todas las capas lineales, entrenado sobre aproximadamente 8.000 ejemplos de descompilacion de circuitos. El mejor checkpoint por perdida de validacion fue la epoca 2 (eval loss 0.0037), deteniendose el entrenamiento por sobreajuste.

El modelo es relevante por su nicho muy especifico: automatizar la traduccion de circuitos neuronales a codigo ejecutable, una tarea que normalmente requiere analisis manual. Su adopcion es todavia muy limitada (41 descargas, 0 likes) y su validacion externa es parcial: la replicacion en Kaggle sobre circuitos ciegos muestra resultados solidos en ejecucion y fidelidad, pero la evaluacion ARC independiente sigue en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B (modelo base); el adaptador LoRA anade un numero no especificado de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors) mas adapter_config.json; libreria PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros especializado en codigo. El fine-tune se realizo con QLoRA: el modelo base se cuantizo a 4-bit NF4 y se entrenaron adaptadores LoRA con rango 16, alpha 32, dropout 0.05 en todas las capas lineales. El conjunto de entrenamiento consta de aproximadamente 8.000 ejemplos de descompilacion de circuitos.

El entrenamiento se detuvo de forma temprana tras la epoca 2 por sobreajuste, seleccionandose ese checkpoint como mejor por perdida de validacion (0.0037). No se documentan detalles sobre la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion. El repositorio incluye todos los checkpoints intermedios (checkpoint-500 a checkpoint-2000) para reproducibilidad, ademas del adaptador final en `final/`.

## Capacidades

- Generacion de codigo PyTorch ejecutable a partir de metadatos de arquitectura de circuitos neuronales y firmas de comportamiento.
- Descompilacion de circuitos: reconstruccion del computo de un circuito en codigo ejecutable.
- Soporte de razonamiento multi-paso orientado a la generacion de codigo estructurado (variantes pass1 y MCTS reportadas en la evaluacion).
- Capacidades de generacion de codigo heredadas del modelo base Qwen2.5-Coder-7B-Instruct (no validadas especificamente para este adaptador en la informacion disponible).
- Integracion con el ecosistema de interpretabilidad mecanistica (TransformerLens).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: dado un circuito identificado en un modelo, el adaptador genera codigo que reproduce su computo, acelerando el analisis manual de circuitos.
- Reconstruccion automatizada de circuitos en pipelines de TransformerLens: integrable en flujos de trabajo que extraen metadatos de circuitos y necesitan codigo ejecutable para validarlos.
- Validacion de hipotesis sobre circuitos: generar implementaciones candidatas y comprobar su fidelidad frente al comportamiento observado del circuito original.
- Reproduccion de experimentos de interpretabilidad: el codigo generado sirve como artefacto reproducible en publicaciones y revisiones.
- Benchmarking de metodos de descompilacion: usar el modelo como linea base (pass1) o con busqueda MCTS para comparar estrategias de reconstruccion.
- Educacion y formacion: generar ejemplos didacticos de como se traduce un circuito neuronal a codigo PyTorch comprensible.

## Benchmarks y rendimiento

Resultados de la replicacion independiente en Kaggle (GPU T4 x2, 40 circuitos ciegos, bateria meta-llama/Llama-3.2-1B):

Suite A — original 15:

| Arm | Exec % | Rule % | Fidelity % |
|---|---:|---:|---:|
| baseline | 100 | 100 | 100 |
| ours_pass1 | 100 | 100 | 100 |
| ours_mcts | 100 | 100 | 100 |

Suite B — blind completa 40:

| Arm | Exec % | Rule % | Fidelity % |
|---|---:|---:|---:|
| baseline | 98 | 95 | 98 |
| ours_pass1 | 98 | 95 | 98 |
| ours_mcts | 100 | 98 | 100 |

Compresion MDL en circuitos compuestos: compresion media de nodos AST del 1,1 % sobre 3 circuitos. La evaluacion ARC independiente via True Performance Network sigue en curso y no se reclaman puntuaciones ARC.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es pequeno, pero requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct. En 4-bit (NF4) el modelo base ocupa aproximadamente 4-5 GB; en fp16, aproximadamente 14-15 GB. Estimaciones orientativas, no confirmadas en la informacion disponible.
- GPU recomendadas: T4 (usada en la replicacion con dos unidades) para inferencia en 4-bit; A100 o H100 para mayor throughput y precision.
- Cabe en GPU de consumo: si, en 4-bit cabe en tarjetas con 8 GB o mas (por ejemplo RTX 3060/4060 Ti 8 GB, RTX 4070/4080/4090); en fp16 requiere 16 GB o mas.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles. La celda de benchmark en Kaggle tuvo un tiempo de ejecucion de 3435,885 s para el conjunto de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindReader-7B-v3 | 7B (base) + LoRA | no disponible | Descompilacion de circuitos | MIT | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | Generacion de codigo general | no disponible | Hugging Face |
| Alternativas especificas de descompilacion de circuitos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada otros modelos comparables de descompilacion de circuitos neuronales.

## Limitaciones y advertencias

- Sobreajuste: el entrenamiento se detuvo en la epoca 2 por sobreajuste; el rendimiento en circuitos fuera de distribucion puede degradarse.
- Validacion parcial: la evaluacion ARC independiente esta en curso y no hay puntuaciones ARC publicadas.
- Compresion MDL limitada: solo un 1,1 % de compresion media de nodos AST, lo que sugiere margen de mejora en la calidad de la descompilacion.
- Adopcion muy baja: 41 descargas y 0 likes, con escasa validacion por parte de la comunidad.
- Idiomas no documentados: no hay informacion sobre capacidades multilingues.
- Dependencia del modelo base: hereda los sesgos, alucinaciones y limitaciones de Qwen2.5-Coder-7B-Instruct.
- Niche muy especifico: no es un modelo de proposito general; su uso fuera de la interpretabilidad mecanistica no esta validado.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stube123890/MindReader-7B-v3
- Codigo y proyecto: https://github.com/stube123890-hue/MindReader
- Dataset: https://huggingface.co/datasets/stube123890/MindReader-10k
- Replicacion en Kaggle: https://www.kaggle.com/code/syedfardeen9876zz3/mindreader-v3-benchmark-copy-3
