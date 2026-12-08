# SZLHOLDINGS/nemotron-evolved-r1-lora

## Resumen

Nemotron Evolved R1 es un adaptador LoRA de rango 16 publicado por SZLHOLDINGS sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un transformer denso de 4 mil millones de parametros desarrollado por NVIDIA. El adaptador se entrena durante 500 pasos con una tasa de aprendizaje de 1e-5 (cosine), precision bf16 y checkpointing de gradientes, aplicando LoRA exclusivamente a las proyecciones de atencion con alpha 32 y dropout 0.05. El resultado es un artefacto de ajuste fino ligero (el repositorio ocupa 0.0 GB, coherente con un unico adaptador) que debe combinarse con el modelo base para su uso.

La particularidad del proyecto no reside en su rendimiento, sino en el proceso de produccion: el autor describe un esquema de "governed AI" en el que un ejecutor autonomo espero aproximadamente 9 horas cediendo la GPU a un entrenamiento hermano, ejecuto un smoke test de 20 pasos con politica fail-closed antes de armar la tirada de 500 pasos, y registro cada paso con recibos sha256 verificables publicados en un archivo publico de recibos. El entrenamiento se ejecuto en una unica tirada con codigo de retorno 0 y un guard de NaN/Inf que detiene el proceso ante cualquier perdida no finita.

Es relevante ahora como ejemplo de trazabilidad y reproducibilidad en el ajuste fino de modelos abiertos, y como adaptador ligero sobre una familia (Nemotron 3 Nano) que NVIDIA posiciona para despliegues de bajo coste. No obstante, el propio autor declara que la evaluacion esta pendiente y que no se afirman numeros de rendimiento no medidos bajo su protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout 0.05) sobre transformer denso Nemotron 3 Nano |
| Parametros totales | no disponible (adaptador LoRA sobre base de 4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (adaptador en bf16; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria peft) |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Rango LoRA / alpha | 16 / 32 |
| Modulos adaptados | proyecciones de atencion |
| Pasos de entrenamiento | 500 (lr 1e-5 cosine, bf16, grad checkpointing, seed 20261206) |
| Dataset | mix_nemotron_v1 (manifiesto sha256) |
| sha256 del adaptador | b7e567a31146de8d34b067245bffe698f9e5b541084a2189ec679d681f7f7dcf |

## Arquitectura y entrenamiento

El adaptador se aplica sobre NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de lenguaje causal denso de 4B parametros en precision bfloat16. La intervencion LoRA congela los pesos del base e inyecta matrices de baja dimensionalidad (rango 16, alpha 32) unicamente en las proyecciones de atencion, con dropout de 0.05. El entrenamiento consistio en 500 pasos con optimizador de tasa de aprendizaje cosine a 1e-5, precision bf16, checkpointing de gradientes y semilla fija 20261206, sobre el dataset mix_nemotron_v1 con manifiesto sha256.

La innovacion tecnica declarada es de proceso, no de arquitectura: un ejecutor autonomo con doctrina que (1) sondeo cada 90 segundos durante unas 9 horas hasta liberar la GPU, (2) exigio un smoke test de 20 pasos con fallo cerrado antes de armar la tirada completa, (3) incorporo un guard de NaN/Inf que aborta ante cualquier perdida no finita, (4) ejecuto una unica tirada y (5) publico recibos medidos (incluido el sha256 del entrenador) en el archivo de recibos del proyecto antes de cualquier entrada en el ledger, con commit 7d46eca5f8907dd7c76dbc19a96903b668db50cc. No se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto condicionada por el modelo base Nemotron 3 Nano 4B; el adaptador modula el estilo y el comportamiento aprendidos de mix_nemotron_v1.
- Razonamiento y codigo: capacidades heredadas del base, no evaluadas de forma independiente en este adaptador.
- Soporte de tool calling / function calling: no documentado para el adaptador; depende del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas; el nombre "R1" no implica modo de razonamiento verificado.
- Trazabilidad de entrenamiento: cada paso queda registrado en recibos sha256 verificables, lo que permite auditar la procedencia del adaptador.

## Casos de uso

- Ajuste de estilo y tono sobre Nemotron 3 Nano: el adaptador puede cargarse con PeftModel sobre el base para experimentar con respuestas mas alineadas con el dataset mix_nemotron_v1, sin reentrenar el modelo completo.
- Investigacion en reproducibilidad de fine-tuning: sirve como caso de estudio de un pipeline con smoke test fail-closed, guard de NaN y recibos sha256, util para disenar flujos de entrenamiento auditables.
- Prototipado de bajo coste en una sola GPU: al ser un adaptador LoRA, el coste de almacenamiento y despliegue es minimo frente a un fine-tuning completo del base de 4B.
- Evaluacion comparativa de adaptadores: permite medir el efecto de 500 pasos de LoRA r16 sobre el base en tareas concretas, una vez se realice la evaluacion pendiente.
- Docencia y formacion en MLOps: el esquema de recibos y el commit de trazabilidad son un ejemplo practico de gobierno de artefactos de IA.
- Base para iteraciones posteriores: el adaptador puede servir como punto de partida para nuevos ciclos de entrenamiento o para fusion con el modelo base, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente "Eval pending" y que no se afirman numeros de rendimiento no medidos bajo su protocolo de puerta bloqueada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el base de 4B en bf16 requiere aproximadamente 8 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: el base de 4B en bf16 cabe en una RTX 4090 (24 GB) y en GPUs profesionales como A100 o H100; el adaptador anade un coste despreciable.
- Cabe en GPU de consumo: si, el base de 4B en bf16 o cuantizado en 8/4 bits cabe en GPUs de consumo con 8-16 GB, aunque la cuantizacion no esta documentada para este adaptador.
- Opciones de despliegue: PeftModel con transformers y PEFT (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/nemotron-evolved-r1-lora | Adaptador LoRA sobre base 4B | no disponible | no disponible | safetensors (peft) | Eval pendiente; proceso con recibos sha256 |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B denso | no disponible | no disponible | safetensors (bf16) | Modelo base; capacidades heredadas |
| Adaptadores LoRA genericos sobre modelos 4B | Adaptador | heredado | variable | safetensors | Sin evaluacion publica comparable en esta ficha |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Evaluacion pendiente: el autor no publica metricas de rendimiento; no hay evidencia de mejora sobre el modelo base.
- Riesgo de alucinacion: inherente al modelo base; el adaptador no documenta mitigaciones.
- Sesgos conocidos: no documentados; dependen del dataset mix_nemotron_v1 y del base.
- Limitaciones de contexto e idioma: no disponibles; el contexto y los idiomas efectivos son los del base, no verificados para el adaptador.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base y del adaptador antes de produccion.
- Trazabilidad dependiente del autor: los recibos sha256 y el archivo publico son la unica garantia de procedencia; no hay verificacion independiente en la informacion disponible.
- Nombre potencialmente enganoso: "R1" no implica un modo de razonamiento verificado ni equivalencia con modelos de razonamiento de otros fabricantes.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/nemotron-evolved-r1-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Archivo publico de recibos: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
- Commit de trazabilidad: 7d46eca5f8907dd7c76dbc19a96903b668db50cc (referenciado en la model card)
