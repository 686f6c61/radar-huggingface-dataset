# sairohith1212/adaption_bns_train_v2

## Resumen

`adaption_bns_train_v2` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el usuario sairohith1212 y se ha generado con la plataforma Adaption (AutoScientist) mediante ajuste fino supervisado (SFT) sobre un conjunto de datos de dominio juridico. No es un modelo completo, sino un conjunto de pesos delta que deben cargarse junto con el modelo base Qwen3.5-4B para su uso.

El objetivo del adaptador es especializar el modelo base en tareas del ambito legal: el entrenamiento se realizo exclusivamente con datos de dominio juridico (16.745 filas, distribucion legal al 100%). El adaptador modifica las proyecciones de atencion y de las capas MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) con rango 32 y alpha 64, lo que supone una adaptacion de capacidad moderada sobre un modelo de 4.000 millones de parametros.

Su relevancia es limitada y muy especifica: se trata de un artefacto experimental de bajo perfil (0 descargas, 0 likes en el momento de la consulta), sin model card detallada sobre idiomas, contexto o rendimiento absoluto. La evaluacion publicada indica una tasa de victoria del 47% frente al modelo base en el dominio legal, es decir, el adaptador no supera de forma consistente al modelo base en la metrica reportada, lo que sugiere un beneficio marginal o nulo en la tarea evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0, aplicado sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Qwen3.5-4B. El entrenamiento se realizo con SFT (supervised fine-tuning) en formato de chat, con `train_on_inputs` desactivado, durante 10 epocas, con learning rate 2e-4, scheduler coseno (0,5 ciclos), warmup ratio 0,1, weight decay 0 y max_grad_norm 1. El batch size se fijo en "max" y se realizaron 5 evaluaciones intermedias.

Los datos de entrenamiento consisten en 16.745 filas de datos adaptados con distribucion de dominio 100% legal. No se especifica el numero de tokens, la composicion linguistica del dataset, el origen de los datos ni si hubo etapas de RLHF o DPO. El pipeline utilizado es Adaption AutoScientist, una plataforma de entrenamiento automatizado; el identificador de trabajo y de experimento figuran en la configuracion publicada. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto especializada en dominio legal, heredando las capacidades generales del modelo base Qwen3.5-4B.
- Razonamiento y generacion en formato de chat multi-turno (el entrenamiento uso formato chat).
- Capacidades generales del modelo base (codigo, matematicas, razonamiento) potencialmente preservadas, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado para el adaptador; depende del modelo base y no se documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas no se especifican.
- Capacidades especiales (thinking mode, vision, audio): no documentadas para el adaptador.

## Casos de uso

- Asistencia en redaccion de documentos juridicos: el adaptador se ha entrenado exclusivamente con datos legales, por lo que puede emplearse para generar borradores de clausulas, contratos o escritos, siempre con revision humana dado el riesgo de error.
- Clasificacion y resumen de textos legales: aprovechando el ajuste en dominio legal, puede resumir contratos o extraer obligaciones de documentos, aunque la tasa de victoria del 47% frente al base aconseja validacion exhaustiva.
- Respuesta a consultas juridicas de primer nivel: integrado en un sistema de atencion o FAQ legal, con contexto heredado del modelo base y supervision profesional.
- Prototipado de pipelines de NLP juridico: util como punto de partida para experimentar con adaptadores LoRA sobre Qwen3.5-4B en entornos de investigacion con recursos limitados (el repositorio ocupa 0,2 GB).
- Investigacion sobre ajuste fino eficiente: el adaptador y su configuracion publicada sirven como referencia reproducible de entrenamiento SFT con LoRA r=32 sobre un modelo de 4B.
- Evaluacion comparativa de adaptadores de dominio: permite medir el impacto de un ajuste legal frente al modelo base en tareas concretas, dado que se publica la metodologia de evaluacion (win rate).

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| legal | 47% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato reportado es la tasa de victoria del 47% en el dominio legal, inferior al 50%, lo que indica que el adaptador no supera de forma consistente al modelo base en la evaluacion realizada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B. En precision completa (fp16/bf16) se estiman en torno a 8-10 GB; con cuantizacion de 4 bits, aproximadamente 3-4 GB. El adaptador en si ocupa 0,2 GB.
- GPU recomendadas: para fp16, una GPU con 16 GB o mas (RTX 4080/4090, A10, L4, A100); para cuantizacion 4 bits, GPUs consumer con 6-8 GB (RTX 3060, RTX 4060).
- Cabe en GPU consumer: si, en configuraciones cuantizadas y con GPUs de 8 GB o mas.
- Opciones de despliegue: transformers + peft (carga y fusion con `merge_and_unload`), vLLM y TGI tras fusionar el adaptador en el modelo base; llama.cpp/Ollama requeririan convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_bns_train_v2 (este) | LoRA sobre 4B | no disponible | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Hugging Face |
| Otros adaptadores LoRA legales sobre modelos 4B | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento comparables de alternativas en la informacion proporcionada. La comparacion mas directa es con el propio modelo base, frente al cual el adaptador obtiene un 47% de win rate en dominio legal.

## Limitaciones y advertencias

- El adaptador no supera al modelo base en la evaluacion publicada (47% de win rate), por lo que su utilidad practica no esta demostrada.
- Entrenado exclusivamente con datos legales (100%), lo que puede degradar el rendimiento en otros dominios respecto al modelo base.
- No se documentan sesgos conocidos, pero el dataset legal no esta descrito en composicion, origen ni idioma, lo que impide evaluar sesgos.
- Riesgo de alucinacion elevado en un dominio de alta responsabilidad como el legal; no debe usarse sin revision profesional.
- Idiomas soportados no especificados; se desconoce si el ajuste conserva el multilingusmo del modelo base.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere consultar la licencia del modelo base Qwen3.5-4B y del adaptador antes de desplegarlo.
- Sin descargas ni validacion por la comunidad (0 descargas, 0 likes); no hay evidencia externa de calidad.
- Contexto maximo no documentado; depende del modelo base y no se confirma en la ficha.
- El repositorio solo contiene el adaptador (0,2 GB); es imprescindible descargar el modelo base por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sairohith1212/adaption_bns_train_v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
