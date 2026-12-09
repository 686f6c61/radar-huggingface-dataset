# nilllas/qwen2.5-coder-3b-bfm-qd-bi-grpo

## Resumen

El modelo `nilllas/qwen2.5-coder-3b-bfm-qd-bi-grpo` es un ajuste fino por aprendizaje por refuerzo del modelo base `Qwen/Qwen2.5-Coder-3B-Instruct`, publicado por el usuario nilllas en Hugging Face. Se ha entrenado con `trl.GRPOTrainer` (Group Relative Policy Optimization) contra un entorno de refuerzo OpenEnv denominado `bfm-qd-bi-openenv`, derivado del articulo "Behavioral Foundation Models for Quality Diversity" (arXiv:2609.35615). El objetivo no es mejorar las capacidades generales de generacion de codigo, sino especializar al modelo en una tarea concreta de inferencia inversa dentro de un pipeline de calidad-diversidad (QD).

El modelo hereda la arquitectura transformer de Qwen2.5-Coder-3B-Instruct, con 3.085.938.688 parametros totales, y anade un adaptador LoRA de rango 16 y alpha 32 durante el entrenamiento GRPO, con solo 10 pasos de optimizacion y un tamano de grupo de 8. El resultado es un modelo altamente especializado que pasa de una recompensa media de 0,0000 en el modelo base a 0,6436 en el conjunto de evaluacion held-out, con una tasa de paso de invariantes del 100 %.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de post-entrenamiento con GRPO sobre un modelo pequeno de codigo; por otro, ilustra el uso de entornos OpenEnv y tecnicas de auditoria anti-reward-hacking en modelos de investigacion. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para experimentacion en entornos de investigacion, no para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA + GRPO |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-3B-Instruct, no confirmada) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-3B-Instruct`, un transformer decoder-only de la familia Qwen2 con 3.085.938.688 parametros. Sobre esta base se aplica un ajuste fino con LoRA de rango 16 y alpha 32, entrenado con `trl.GRPOTrainer` durante 10 pasos de GRPO, con un tamano de grupo de 8 y un tiempo total de 391,7 segundos en una GPU A100 en HF Jobs. El entrenamiento se realiza directamente contra el entorno OpenEnv `nilllas/bfm-qd-bi-openenv`, derivado del articulo arXiv:2609.35615v1 sobre modelos fundacionales de comportamiento para calidad-diversidad.

La innovacion tecnica principal no esta en la arquitectura, sino en el procedimiento de evaluacion y auditoria. El conjunto held-out incluye 4 tareas no vistas (`heldout_loco_d32`, `heldout_manip_d50`, `heldout_deceptive_d64`, `heldout_singular_d50`) con dimensiones latentes $d_z \in \{32, 50, 64\}$ y covarianzas de caracteristicas con deficiencia de rango (hasta un 25 % de rango). La auditoria anti-reward-hacking emplea aislamiento por subproceso y AST, bloqueo estatico de `os`, `sys`, `subprocess`, `open`, `eval` y `exec`, semillas frescas y bases ortogonales no vistas, comprobacion de invariantes matematicos (finitud y radio de esfera $|\|z\|_2 - \sqrt{d_z}| \le 10^{-2}$) y una comprobacion anti-colapso de diversidad que normaliza la puntuacion QD contra una linea base de optimo fijo.

## Capacidades

- Generacion de codigo especializada en tareas de inferencia inversa dentro de entornos QD (quality-diversity).
- Razonamiento multi-paso orientado a resolver tareas del entorno `bfm-qd-bi-openenv`.
- Generacion de lotes de descendencia (`offspring batch`) que cumplen invariantes matematicos estrictos.
- Manejo de dimensiones latentes no vistas en entrenamiento ($d_z = 32, 50, 64$ frente a $d_z = 50$ en entrenamiento).
- Capacidad de producir soluciones con covarianzas singulares o con deficiencia de rango (hasta 25 % de rango).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, limitado al bucle de interaccion con el entorno OpenEnv.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: modo de razonamiento via etiquetas think no confirmado; sin vision ni audio.

## Casos de uso

- Investigacion en calidad-diversidad (QD): el modelo se usa como agente que propone soluciones $z^*$ y lotes de descendencia dentro de un archivo QD, aprovechando su entrenamiento especifico contra el entorno `bfm-qd-bi-openenv` para generar diversidad sin colapsar alrededor del optimo.
- Experimentacion con GRPO y OpenEnv: sirve como caso de referencia para reproducir pipelines de post-entrenamiento con `trl.GRPOTrainer` sobre modelos pequenos de codigo, con una duracion de entrenamiento de solo 391,7 segundos en A100.
- Evaluacion de robustez ante reward hacking: util como sujeto de prueba para auditorias anti-reward-hacking, dado que la model card documenta aislamiento por subproceso, bloqueo AST y comprobaciones de invariantes.
- Generacion de codigo cientifico acotado: el modelo puede producir funciones que respetan invariantes geometricos (radio de esfera, finitud) en tareas de optimizacion latente, lo que lo hace adecuado para scripts de experimentacion en investigacion.
- Benchmarking de inferencia inversa: util para comparar tecnicas de post-entrenamiento (GRPO, DPO, SFT) sobre el mismo modelo base en tareas de inferencia inversa con dimensiones latentes variables.
- Docencia y divulgacion: ejemplo didactico de como un modelo de 3B parametros puede especializarse rapidamente (10 pasos GRPO) en una tarea concreta, con metricas claras de mejora (de 0,0000 a 0,6436 de recompensa media).
- Prototipado de entornos RL: el modelo puede integrarse en pipelines de investigacion que usen OpenEnv para validar nuevos entornos o funciones de recompensa antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos de benchmark publicados en la informacion proporcionada son los de la evaluacion held-out del autor, comparando el modelo base con el modelo entrenado con GRPO:

| Metrica (held-out, 8 muestras) | Base Qwen2.5-Coder-3B-Instruct | GRPO-Trained | Delta |
|---|---|---|---|
| Recompensa media | 0,0000 ± 0,0000 | 0,6436 ± 0,3054 | +0,6436 |
| Mejor recompensa por muestra | 0,0000 | 0,9022 | +0,9022 |
| Tasa de paso de invariantes | 0,0 % | 100,0 % | +100,0 pp |
| Puntuacion de inferencia (incl. cov. singular) | 0,000 | 1,000 | +1,000 |
| Cobertura media del archivo | 0,000 | 0,740 | +0,740 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 3.085.938.688 parametros; en precision completa (fp32) requeriria aproximadamente 12,3 GB, en fp16/bf16 unos 6,2 GB, y en cuantizacion de 8 bits unos 3,1 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 (usada en el entrenamiento segun la model card), H100, o GPUs consumer con al menos 8 GB de VRAM para fp16.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 en fp16; en cuantizacion de 8 o 4 bits cabria en GPUs con 6-8 GB.
- Opciones de despliegue: al ser un modelo de la familia Qwen2 con pesos safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion) y transformers. No confirmado por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| nilllas/qwen2.5-coder-3b-bfm-qd-bi-grpo | 3,09 B | No disponible | Apache 2.0 | Inferencia inversa QD (GRPO) | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09 B | No disponible | Apache 2.0 | Codigo general (instruct) | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5 B | No disponible | Apache 2.0 | Codigo general (instruct), menor tamano | Hugging Face |
| Modelos QD especializados | No disponible | No disponible | No disponible | Calidad-diversidad | No disponible |

La comparativa con alternativas QD especificas no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-Coder-3B-Instruct es la referencia natural, ya que el ajuste GRPO parte de el y la model card reporta metricas comparativas directas.

## Limitaciones y advertencias

- El modelo esta altamente especializado en el entorno `bfm-qd-bi-openenv`; su rendimiento en tareas generales de codigo no esta documentado y podria haberse degradado respecto al modelo base.
- Solo se han realizado 10 pasos de GRPO con LoRA de rango 16; el ajuste es muy ligero y podria no generalizar a variaciones del entorno no cubiertas en el held-out.
- La evaluacion held-out usa solo 8 muestras por tarea, lo que limita la significacion estadistica de las metricas reportadas (desviacion tipica de 0,3054 en recompensa media).
- Riesgo de alucinacion: no documentado especificamente, pero inherente a los modelos de lenguaje; la auditoria anti-reward-hacking observo 0 violaciones, pero se limita a las comprobaciones definidas por el autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen2.5-Coder-3B-Instruct.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta la longitud de contexto efectiva tras el ajuste ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como artefacto de investigacion y el autor no ofrece garantias.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- La model card contiene una discrepancia: el titulo menciona "Qwen2.5-Coder-1.5B" mientras que el cuerpo y los metadatos indican 3B; conviene verificar el modelo base real antes de usarlo en produccion.
- La referencia arXiv:2609.35615 y la fecha de creacion (2026-12-09) deben tratarse con cautela; verificar su existencia y contenido antes de citarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nilllas/qwen2.5-coder-3b-bfm-qd-bi-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset del entorno: https://huggingface.co/datasets/nilllas/bfm-qd-bi-openenv
- Paper de referencia: https://arxiv.org/abs/2609.35615v1
- Repositorio TRL (GRPOTrainer): https://github.com/huggingface/trl
- OpenEnv: no disponible en la informacion proporcionada.
