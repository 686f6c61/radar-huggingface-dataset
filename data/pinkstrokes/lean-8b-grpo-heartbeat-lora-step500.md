# Pinkstrokes/lean-8b-grpo-heartbeat-lora-step500

## Resumen

Pinkstrokes/lean-8b-grpo-heartbeat-lora-step500 es un adaptador LoRA (PEFT) entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo EPFL-LARA/lean-standard-prover-qwen3-8b-sft, que a su vez deriva de Qwen3-8B. El adaptador esta especializado en demostracion automatica de teoremas en Lean 4, un lenguaje de programacion funcional y asistente de pruebas usado en matematicas formales. El nombre "heartbeat" y "step500" sugieren un checkpoint intermedio (paso 500) de un entrenamiento con refuerzo, probablemente con una senal de recompensa basada en la verificacion de pruebas.

El modelo base, desarrollado por EPFL-LARA, es un fine-tuning supervisado (SFT) de Qwen3-8B orientado a la formalizacion y demostracion de teoremas en Lean. Este adaptador anade una capa de optimizacion por refuerzo (GRPO) que, en teoria, mejora la tasa de exito en la generacion de pruebas verificables por el compilador de Lean. El repositorio tiene un tamano de 0.0 GB, lo que es coherente con un adaptador LoRA de dimension reducida, y se distribuye bajo licencia Apache 2.0, aunque con acceso restringido (gated) que obliga a aceptar condiciones en Hugging Face.

La relevancia de este modelo es acotada pero especifica: se trata de un artefacto de investigacion en el nicho de la IA para matematicas formales, no un modelo de proposito general. Con cero descargas y cero likes en el momento de la consulta, y un repositorio creado y actualizado el mismo dia (2026-12-12), parece un experimento reciente o un checkpoint publicado de forma automatica. No hay model card publica con detalles de entrenamiento, datos o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B (base: EPFL-LARA/lean-standard-prover-qwen3-8b-sft) |
| Parametros totales | 8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-8B, valor exacto no confirmado) |
| Tipos de cuantizacion | no disponible (el adaptador es safetensors; cuantizacion aplicable al base, no documentada) |
| Idiomas soportados | no disponible (el dominio es Lean 4; el base Qwen3-8B es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre EPFL-LARA/lean-standard-prover-qwen3-8b-sft, un fine-tuning del modelo Qwen3-8B. Qwen3-8B es un transformer decoder-only con atencion por grupos (GQA) y, en su variante estandar, capacidad de modo "thinking" mediante etiquetas think. El modelo base de EPFL-LARA aplica SFT sobre datos de Lean 4 para que el modelo genere pruebas y terminos que el compilador de Lean pueda verificar.

Sobre esa base, este checkpoint aplica GRPO, un algoritmo de optimizacion por politica proxima con estimacion de ventaja relativa por grupo, tipico en entrenamientos de razonamiento con recompensa verificable (RLVR). En el contexto de Lean, la recompensa suele ser binaria: la prueba compila o no compila. El nombre "heartbeat-lora-step500" indica un adaptador LoRA guardado en el paso 500 de un entrenamiento mas largo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros de GRPO (tamano de grupo, tasa de aprendizaje, KL) ni sobre si hubo etapas adicionales de DPO o RLHF. Tampoco se documenta ninguna innovacion tecnica especifica mas alla del uso de GRPO sobre un prover de Lean.

## Capacidades

- Generacion de pruebas formales en Lean 4: el modelo produce terminos y tácticas de Lean orientados a cerrar objetivos de demostracion.
- Razonamiento matematico formal: adecuado para formalizacion de enunciados y busqueda de pruebas en el ecosistema Mathlib.
- Generacion de texto en lenguaje natural, heredada del base Qwen3-8B, aunque no es el foco del adaptador.
- Modo de razonamiento extendido (etiquetas think) heredado de Qwen3, si el base lo conserva tras el SFT.
- Soporte de tool calling: no documentado para este adaptador; el base Qwen3 lo soporta, pero el fine-tuning en Lean puede haber degradado esta capacidad.
- Capacidades de agente multi-paso: no documentadas; el flujo tipico en Lean es iterativo (generar, compilar, corregir), pero no hay evidencia de entrenamiento explicito para ello.
- Capacidades multilingues: no documentadas; dependen del base y del posible olvido catastrofico tras el SFT y el GRPO.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion en demostracion automatica de teoremas: usar el adaptador como checkpoint intermedio para estudiar la evolucion de la tasa de exito durante el entrenamiento con GRPO en Lean 4.
- Generacion de pruebas asistida en Mathlib: dado un objetivo formalizado, el modelo propone una prueba que el usuario verifica con el compilador de Lean; util para acelerar la formalizacion de lemas rutinarios.
- Comparacion de estrategias de RL: servir como referencia (paso 500) frente a otros checkpoints del mismo entrenamiento para analizar el efecto del refuerzo verificado.
- Reproduccion de experimentos: al estar el adaptador en safetensors y bajo Apache 2.0, puede cargarse con PEFT sobre el base para replicar resultados.
- Formacion de investigadores: material didactico para estudiar pipelines SFT + GRPO en dominios con recompensa verificable.
- Integracion en entornos de edicion de Lean: conectarse a un servidor de lenguaje de Lean para sugerir tacticas, siempre con verificacion humana y del compilador.
- Filtrado de datos sinteticos: generar candidatos de prueba que, tras verificacion, alimenten datasets de entrenamiento para modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de pass@k en Lean, ni de MiniF2F, ProofNet u otros conjuntos de evaluacion de demostracion formal, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-8B en bf16 requiere aproximadamente 16 GB; en cuantizacion 8 bits unos 9-10 GB; en 4 bits unos 5-6 GB. El adaptador LoRA anade una cantidad marginal (decenas o cientos de MB).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; L40S o RTX 6000 Ada para inferencia en bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16; en RTX 3090/4080 (16-24 GB) con cuantizacion; en GPUs de 8 GB solo con cuantizacion 4 bits agresiva.
- Opciones de despliegue: vLLM y TGI para el base fusionado con el adaptador; llama.cpp/Ollama si se convierte a GGUF (requiere fusionar el LoRA); PEFT + transformers para uso directo del adaptador.
- Latencia y throughput: no disponibles. Dependen del backend, la cuantizacion y la longitud de las pruebas generadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinkstrokes/lean-8b-grpo-heartbeat-lora-step500 | 8B (base) + LoRA | no disponible | Lean 4 + GRPO | Apache 2.0 | Gated, 0 descargas |
| EPFL-LARA/lean-standard-prover-qwen3-8b-sft | 8B | no disponible | Lean 4 + SFT | no disponible en la informacion | Publico (modelo base) |
| Qwen3-8B | 8B | 32K nativo (ampliable) | Proposito general | Apache 2.0 | Publico |
| DeepSeek-Prover-V2 (familia) | 7B-671B segun variante | variable | Lean 4 | no disponible en la informacion | Publico |

La comparativa es limitada porque no hay datos de rendimiento del adaptador. Frente al base SFT de EPFL-LARA, la diferencia esperada es una mejora en la tasa de verificacion gracias al GRPO, pero no hay numeros publicados que lo confirmen. Frente a Qwen3-8B, el adaptador pierde capacidades generales a cambio de especializacion en Lean.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar; esto limita la reproducibilidad inmediata.
- Sin model card detallada: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni limitaciones declaradas por el autor.
- Checkpoint intermedio: "step500" sugiere que no es el modelo final del entrenamiento; su rendimiento puede ser inferior al de checkpoints posteriores.
- Riesgo de alucinacion: como todo modelo generativo en dominios formales, puede producir pruebas sintacticamente plausibles pero invalidas; la verificacion con el compilador de Lean es obligatoria.
- Posible olvido catastrofico: el SFT y el GRPO sobre Lean pueden degradar capacidades generales, multilingues y de tool calling del base Qwen3-8B.
- Sesgos: no documentados; el base Qwen3-8B puede arrastrar sesgos de sus datos de preentrenamiento.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base y de los datos de Lean utilizados, no documentados aqui.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Idiomas no declarados: el soporte mas alla del ingles tecnico de Lean no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Pinkstrokes/lean-8b-grpo-heartbeat-lora-step500
- Modelo base: https://huggingface.co/EPFL-LARA/lean-standard-prover-qwen3-8b-sft
- Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Lean 4: https://lean-lang.org/
- Mathlib: https://github.com/leanprover-community/mathlib4
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
