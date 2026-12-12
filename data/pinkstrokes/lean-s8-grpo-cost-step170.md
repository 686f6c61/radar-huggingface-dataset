# Pinkstrokes/lean-s8-grpo-cost-step170

## Resumen

lean-s8-grpo-cost-step170 es un ajuste fino del modelo EPFL-LARA/lean-standard-prover-qwen3-8b-sft, desarrollado por el usuario Pinkstrokes y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto especializado en demostracion automatica de teoremas en Lean 4, construido sobre la arquitectura Qwen3 con 8.190.735.360 parametros. El nombre del checkpoint sugiere un entrenamiento mediante GRPO (Group Relative Policy Optimization) con una funcion de recompensa basada en coste, detenido en el paso 170.

El modelo parte de la familia Qwen3, una arquitectura transformer densa (no MoE, dado el recuento de parametros totales), y hereda el tokenizador y la configuracion de contexto del modelo base de EPFL-LARA. Su proposito es generar pasos de prueba y tacticas en el lenguaje de especificacion formal Lean 4, una tarea que requiere rigor sintactico y capacidad de razonamiento logico sostenido.

La relevancia de este checkpoint es limitada pero concreta: es un artefacto de investigacion sobre refinamiento por RL de un prover ya ajustado por SFT, con acceso restringido (gated) y sin descargas ni interacciones registradas en el momento de redactar esta ficha. No dispone de model card publica con datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa basada en Qwen3 (familia Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B; sin confirmar en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint EPFL-LARA/lean-standard-prover-qwen3-8b-sft, que a su vez deriva de Qwen3-8B. Por el recuento de parametros (8,19 mil millones) se trata de una transformer densa estandar, sin mezcla de expertos. El pipeline declarado es text-generation y la libreria transformers, con pesos en safetensors y compatibilidad con text-generation-inference y endpoints.

El entrenamiento se realizo, segun el identificador del checkpoint, con GRPO (Group Relative Policy Optimization) sobre el modelo SFT de EPFL-LARA, con una recompensa basada en coste ("cost") y detenido en el paso 170. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset de RL, la funcion de recompensa exacta ni si hubo etapas adicionales de DPO o RLHF. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda la informacion sobre el proceso de entrenamiento mas alla del nombre del checkpoint debe considerarse no disponible.

## Capacidades

- Generacion de texto especializada en demostracion formal de teoremas en Lean 4.
- Generacion de tacticas y pasos de prueba en el lenguaje Lean 4, orientada a entornos de prueba interactivos.
- Razonamiento logico multi-paso aplicado a la construccion de demostraciones.
- Conversacion multi-turno (etiqueta conversational en el repo), lo que permite interaccion iterativa con un asistente de pruebas.
- Compatibilidad con text-generation-inference y endpoints, lo que facilita su despliegue como servicio.
- Capacidades generales de Qwen3-8B potencialmente preservadas (generacion de texto, codigo), aunque no verificadas ni documentadas en este checkpoint.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Capacidades de agente y multi-step reasoning: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente de demostracion en Lean 4: el modelo puede proponer tacticas y pasos de prueba en un entorno interactivo, integrándose en editores como VS Code con la extension Lean 4 para sugerir el siguiente paso al usuario.
- Generacion de pruebas para verificacion formal: util en pipelines de verificacion de software critico donde se requiere que las especificaciones se demuestren formalmente en Lean 4.
- Investigacion en RL para razonamiento formal: sirve como punto de partida o checkpoint intermedio para estudiar el efecto de GRPO con recompensa de coste sobre un prover SFT.
- Evaluacion comparativa de provers: puede usarse como baseline en benchmarks de demostracion automatica (por ejemplo, miniF2F o LeanDojo) frente a otros provers de la misma familia.
- Formacion y docencia: asistente para estudiantes que aprenden Lean 4, sugiriendo tacticas y explicando pasos en un dialogo multi-turno.
- Generacion de datos sinteticos de pruebas: el modelo puede producir borradores de demostraciones que luego se validan con el comprobador de Lean 4, alimentando datasets para entrenamiento posterior.
- Integracion en pipelines de CI para proyectos Lean: sugerencia automatica de parches de prueba ante fallos de compilacion, aunque con validacion humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se han publicado cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4090 o GPUs con 16-24 GB para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion, y potencialmente en GPUs de 16 GB con cuantizacion de 4-8 bits, aunque no hay cuantizaciones publicadas.
- Opciones de despliegue: transformers, text-generation-inference (declarado compatible), endpoints de Hugging Face; vLLM, llama.cpp u Ollama no estan confirmados para este checkpoint al no haber pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lean-s8-grpo-cost-step170 (este) | 8,19 B | no disponible | Lean 4, GRPO | Apache 2.0 | Gated |
| EPFL-LARA/lean-standard-prover-qwen3-8b-sft | 8,19 B (heredado) | no disponible | Lean 4, SFT | no disponible | Publico |
| Qwen3-8B (base) | ~8 B | no disponible en esta ficha | Proposito general | Apache 2.0 | Publico |

La comparativa se limita a los modelos de la misma familia identificados en la informacion disponible; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Sin model card publica: no hay documentacion sobre datos de entrenamiento, funcion de recompensa ni proceso de evaluacion.
- Riesgo de alucinacion en pruebas: como todo prover neuronal, puede generar tacticas sintacticamente validas pero logicamente incorrectas; toda salida debe validarse con el comprobador de Lean 4.
- Especializacion estrecha: su rendimiento fuera del dominio Lean 4 no esta verificado y podria degradarse respecto al modelo base.
- Idiomas no documentados: no se puede garantizar un comportamiento multilingue adecuado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base EPFL-LARA y Qwen3-8B pueden imponer condiciones adicionales que deben revisarse.
- Checkpoint intermedio (paso 170): no se ha publicado evidencia de que sea el mejor checkpoint de la serie; puede estar por debajo de versiones posteriores.
- Sin cuantizaciones publicadas: dificulta el despliegue en hardware de consumo.
- Cero descargas y cero likes en el momento de la ficha: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Pinkstrokes/lean-s8-grpo-cost-step170
- Modelo base SFT: https://huggingface.co/EPFL-LARA/lean-standard-prover-qwen3-8b-sft
- Repositorio de referencia de Lean 4: https://github.com/leanprover/lean4
- No se han encontrado papers, blogs, repos ni demos adicionales en la busqueda web realizada.
