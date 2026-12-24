# ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT2-LoRA

## Resumen

Qwen2.5-Coder-7B-VerusCoding-SFT2-LoRA es un adaptador LoRA (PEFT) desarrollado por ReuvenP que especializa el modelo Qwen2.5-Coder-7B en la generacion de codigo Rust con anotaciones de prueba para Verus, un verificador formal de programas Rust. El adaptador se aplica sobre el punto de control intermedio ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT1 y ha sido entrenado durante 6 horas adicionales de ajuste supervisado sobre pares (especificacion, implementacion) extraidos del corpus VeruSyn.

El modelo resuelve una tarea concreta: dada una especificacion formal en Verus, generar en un unico turno una implementacion Rust con las anotaciones de prueba necesarias para que el verificador Verus la acepte. Este adaptador forma parte del trabajo *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code* (Peleg y Katz, 2026) y representa la variante SFT2, el punto de partida supervisado frente al cual se compara el metodo principal de aprendizaje por refuerzo guiado por verificador (GRPO).

El modelo hereda la arquitectura transformer densa de 7.000 millones de parametros de Qwen2.5-Coder-7B, con ventana de contexto de 32.768 tokens en el modelo base, y esta empaquetado como adaptador de aproximadamente 1,3 GB en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder-7B) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de aproximadamente 1,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no verificado en la model card del adaptador) |
| Tipos de cuantizacion | No especificado en la model card del adaptador; el modelo base admite bf16/fp16 y cuantizacion GGUF en variantes comunitarias |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 128 |
| Biblioteca | peft (TRL 0.28.0, Accelerate 1.12.0) |
| Modelo base del adaptador | ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT1 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B, un transformer denso de 7.000 millones de parametros con atencion completa y ventana de contexto de 32.768 tokens. El adaptador LoRA tiene rango 128, dropout 0,05 y se ha entrenado con tasa de aprendizaje 1e-5 constante tras un calentamiento inicial, tamano de lote efectivo de 32 y longitud maxima de secuencia de 1.024 tokens. El ajuste se realizo durante 6 horas adicionales sobre el punto de control SFT1, con 8.031 pasos del optimizador en 8 GPU NVIDIA L40S.

Los datos de entrenamiento proceden de la Parte 1 de VeruSyn, convertidos en pares (especificacion, implementacion), deduplicados y filtrados para eliminar especificaciones debiles, resultando en 1.144.161 ejemplos. El entrenamiento es de tipo SFT puro, sin etapa de RLHF ni DPO; la variante GRPO del mismo trabajo introduce despues aprendizaje por refuerzo guiado por el verificador Verus. Las innovaciones principales del adaptador son su especializacion en una tarea formal muy especifica y su modo de uso en un unico turno con salida de bloque de codigo Verus, que el autor recomienda verificar ejecutando Verus con `--no-cheating` sobre la especificacion original.

## Capacidades

- Generacion de implementaciones Rust con anotaciones de prueba para Verus a partir de una especificacion formal, en un unico turno.
- Razonamiento de programacion y generacion de codigo Rust, heredados de Qwen2.5-Coder-7B.
- Dialogo conversacional con plantilla de chat (rol system/user) y etiquetas de chat del modelo base.
- Salida estructurada como bloque `verus` de codigo, disenable para consumo por scripts de verificacion.
- Capacidad multilingue limitada: el adaptador se ha entrenado exclusivamente con datos en ingles.
- No se documentan capacidades de tool calling, function calling, agentes ni modos de razonamiento extendido en la model card del adaptador.

## Casos de uso

- Generacion de implementaciones verificables en Verus: dada una funcion con su precondicion y postcondicion, el modelo genera una implementacion Rust con las anotaciones de prueba que Verus puede comprobar con `--no-cheating`. Es el caso de uso principal y la tarea para la que el adaptador se perturbo y evaluo.
- Automatizacion de tareas de verificacion formal en pipelines de CI: el adaptador puede llamarse desde un script que sustituya la implementacion en el fichero de especificacion, ejecute Verus y rechace candidatos. Es adecuado porque la salida ya respeta el formato esperado de un bloque `verus`.
- Prototipado asistido de contratos formales para funciones Rust pequenas: se usa para obtener rapido candidatos de especificacion-implementacion que luego se revisan manualmente, dado que el autor advierte que una postcondicion debil puede satisfacerse trivialmente.
- Investigacion en aprendizaje automatico con verificadores: el adaptador sirve como linea base supervisada (SFT2) frente a la variante GRPO del mismo estudio, util para reproducir comparativas de Accuracy@1 y Accuracy@5 en el benchmark Vericoding.
- Formacion de desarrolladores en verif formal: puede utilizarse como generador de ejemplos de codigo Verus para practicar la redaccion de anotaciones de prueba, siempre que un instructor revise las especificaciones generadas.
- Evaluacion de modelos de codigo en tareas de verificacion formal: al tratarse de un adaptador pequeno (rango 128), permite medir la ganancia marginal de su ajuste sobre SFT1 sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

Evaluacion en el benchmark Vericoding, parte Verus (2.166 tareas), con Verus 0.2025.12.23.ab8296c. Accuracy@1 con temperatura 0 y Accuracy@5 con temperatura 1,0 y top-p 0,9. Cada configuracion se entrenó una sola vez.

| Variante | Accuracy@1 | Accuracy@5 |
|---|---|---|
| Base (Qwen2.5-Coder-7B-Instruct) | 2,2 % | 4,9 % |
| SFT1 (6 h SFT) | 16,9 % | 24,0 % |
| SFT2 (SFT1 + 6 h SFT): este modelo | 17,4 % | 25,1 % |
| GRPO (SFT1 + 6 h RL guiado por verificador, metodo principal) | 24,1 % | 29,6 % |
| Continuous SFT (12 h SFT) | 18,2 % | 25,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 14-15 GB de pesos mas activaciones y cache KV, en torno a 18-24 GB para secuencias largas. Con cuantizacion de 4 bits (no oficial del adaptador) el modelo base puede caber en 6-8 GB.
- GPU recomendadas: NVIDIA L40S (la utilizada en el entrenamiento), A100 40/80 GB, H100 80 GB para produccion con lotes grandes. En consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) permiten inferencia en bf16 con secuencias moderadas.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 o similar con 24 GB; con cuantizacion de 4 bits, tambien en GPU de 8-12 GB siempre que el adaptador LoRA se fusione o se cargue en precision adecuada.
- Opciones de despliegue: transformers con PEFT (el flujo documentado), fusionando el adaptador al modelo base para servir con vLLM, TGI o llama.cpp/Ollama tras convertir a GGUF. El adaptador como tal solo se carga con PEFT.
- Latencia y throughput estimados: no disponibles. El autor documenta 8.031 pasos en 8 GPU L40S para 6 horas de entrenamiento, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vericoding Verus Accuracy@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct (base) | 7B | 32.768 tokens | 2,2 % | Apache 2.0 | Hugging Face |
| SFT1 (adaptador sobre el base) | 7B + LoRA | No documentado en la model card | 16,9 % | Apache 2.0 | Hugging Face |
| SFT2 (este adaptador) | 7B + LoRA | No documentado en la model card | 17,4 % | Apache 2.0 | Hugging Face |
| GRPO (metodo principal del paper) | 7B + LoRA | No documentado en la model card | 24,1 % | Apache 2.0 segun el trabajo | No se indica en la informacion disponible |

## Limitaciones y advertencias

- La aceptacion por el verificador demuestra que el codigo cumple la especificacion proporcionada, no que la especificacion refleje la intencion del usuario; una postcondicion debil puede satisfacerse de forma trivial, por ejemplo devolviendo una constante.
- El modelo se evalua unicamente en funciones individuales; no hay datos sobre razonamiento multi-funcion, modulos o proyectos completos.
- La model card recomienda insertar solo la implementacion de la respuesta en el fichero de especificacion original y ejecutar Verus con `--no-cheating`, ya que el modelo podria haber alterado la propia especificacion.
- Datos de entrenamiento y evaluacion solo en ingles; no hay garantias en castellano u otros idiomas.
- Riesgo de alucinacion en anotaciones de prueba: el modelo puede generar invariantes o aserciones que no compila o que no pasan el verificador; no se incluye una etapa de comprobacion automatica en la respuesta.
- Es un adaptador LoRA, no un modelo completo: requiere descargar el base Qwen2.5-Coder-7B y el punto de control SFT1, con el coste de VRAM y almacenamiento asociado.
- No hay resultados publicados en otros benchmarks (MMLU, HumanEval, GSM8K) para este adaptador.
- Cada configuracion se entreno una sola vez, sin repetibilidad estadistica; las diferencias entre SFT1, SFT2 y Continuous SFT son pequenas y podrian no ser significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT2-LoRA
- Modelo base del adaptador: https://huggingface.co/ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT1
- Repositorio de codigo: https://github.com/R-Peleg/verus_coding
- Repositorio de Verus: https://github.com/verus-lang/verus
- Paper de referencia: *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code* (Peleg y Katz, 2026), citado en la model card.
