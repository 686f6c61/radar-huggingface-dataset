# ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT12h-LoRA

## Resumen

Qwen2.5-Coder-7B-VerusCoding-SFT12h-LoRA es un adaptador LoRA (PEFT) desarrollado por ReuvenP sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Su proposito es generar implementaciones y anotaciones de prueba en Verus, el lenguaje de verificacion formal para Rust, a partir de una especificacion formal dada, en un unico turno de generacion.

El adaptador se entrena mediante ajuste supervisado continuo de 12 horas sobre aproximadamente 1,14 millones de pares (especificacion, implementacion) derivados de la parte 1 del dataset VeruSyn. Es uno de los modelos comparados en el articulo *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code* (Peleg y Katz, 2026), donde sirve como variante de referencia frente al metodo principal basado en RL guiado por verificador (GRPO).

Es relevante porque muestra una mejora sustancial sobre el modelo base en la tarea de vericoding: la precision@1 pasa del 2,2 % del base al 18,2 % con este adaptador, con un modelo de 7B que cabe en GPU de consumo. El adaptador solo ocupa 1,3 GB en el repositorio, lo que facilita su despliegue sobre el base sin duplicar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen2.5-Coder-7B-Instruct |
| Parametros totales | No disponible (7B en el modelo base; el adaptador ocupa 1,3 GB en disco) |
| Parametros activos | No es MoE |
| Longitud de contexto | 1.024 tokens de longitud maxima de secuencia durante el entrenamiento; la ventana nativa del base no se indica en la model card |
| Tipos de cuantizacion | No especificados; el adaptador se distribuye en safetensors y debe combinarse con los pesos del base, que admiten cuantizacion GGUF/AWQ/GPTQ segun las opciones habituales de Qwen2.5-Coder |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rank de LoRA | 128 |
| Dropout de LoRA | 0,05 |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer denso de 7B y proposito general para codigo. El entrenamiento es un SFT continuo de 12 horas sin interrupciones con LoRA de rank 128, dropout 0,05 y tasa de aprendizaje 1e-5 (constante tras el calentamiento), con tamano de lote efectivo 32 y longitud maxima de secuencia 1.024. Se realizaron 16.103 pasos de optimizacion sobre 8 GPU NVIDIA L40S, usando TRL 0.28.0 y Accelerate 1.12.0.

Los datos provienen de la parte 1 del dataset VeruSyn, convertida a pares (especificacion, implementacion), deduplicada y filtrada para eliminar especificaciones debiles, quedando 1.144.161 muestras. No se menciona en la informacion disponible el uso de RLHF o DPO para esta variante; la variante alternativa del articulo (GRPO) si incorpora RL guiado por verificador. La innovacion principal es la generacion en un solo turno de codigo Verus verificado, con la especificacion como entrada y las anotaciones de prueba como salida junto con la implementacion.

## Capacidades

- Generacion de codigo Verus a partir de especificaciones formales en un unico turno.
- Generacion de anotaciones y pruebas formales para verificar implementaciones en Rust.
- Conversacion multiturno via plantilla de chat del base (`apply_chat_template`).
- Tool calling y function calling no documentados en la model card; hereda las capacidades del base Qwen2.5-Coder-7B-Instruct, pero no hay confirmacion especifica para este adaptador.
- Razonamiento multi-paso y modo agente: no documentados especificamente para el adaptador.
- Multilingue: limitado al ingles segun la model card; el codigo Verus/Rust es independiente del idioma.
- Capacidad especial: modo de verificacion formal en Rust, con respuestas en bloque de codigo `verus` listas para insertar en el archivo de especificacion original.

## Casos de uso

- Generacion de implementaciones verificadas en Rust: dado un archivo Verus con una especificacion formal, el modelo produce la implementacion y las anotaciones de prueba en un turno, listas para pasar por Verus con `--no-cheating`.
- Integracion en pipelines de CI/CD de proyectos Rust criticos: el adaptador puede ejecutarse sobre el base en un paso de verificacion, y el codigo generado se valida con Verus antes de aceptarse en el repositorio.
- Asistencia a desarrolladores de sistemas seguros: util como borrador de implementaciones en dominios donde se exigen contratos formales (criptografia, sistemas distribuidos, controladores), que el ingeniero revisa y ajusta.
- Generacion de ejercicios y datos sinteticos de Verus: el modelo puede producir pares (especificacion, implementacion) que, tras pasar el verificador, sirven para ampliar datasets de entrenamiento de modelos de vericoding.
- Investigacion en verificacion formal de LLM: como variante de referencia (SFT continuo) para comparar con metodos de RL guiado por verificador en la misma tarea y mismo dataset.
- Prototipado rapido de pruebas formales: a partir de una especificacion existente, el modelo sugiere anotaciones de prueba que el desarrollador integra y valida manualmente, reduciendo el trabajo de escribir precondiciones, postcondiciones y assertaciones en Verus.
- Autoevaluacion de especificaciones debiles: el modelo permite observar que implementaciones satisfacen especificaciones poco restringidas, lo que ayuda a detectar postcondiciones triviales en el proceso de revision.

## Benchmarks y rendimiento

Evaluacion en el benchmark Vericoding, parte Verus (2.166 tareas), con Verus 0.2025.12.23.ab8296c. Accuracy@1 con temperatura 0; Accuracy@5 con temperatura 1,0 y top-p 0,9. Cada configuracion se entreno una vez.

| Variante | Accuracy@1 | Accuracy@5 |
|---|---|---|
| Base (Qwen2.5-Coder-7B-Instruct) | 2,2 % | 4,9 % |
| SFT1 (6 h SFT) | 16,9 % | 24,0 % |
| SFT2 (SFT1 + 6 h SFT) | 17,4 % | 25,1 % |
| GRPO (SFT1 + 6 h RL guiado por verificador, metodo principal) | 24,1 % | 29,6 % |
| Continuous SFT (12 h SFT): este modelo | 18,2 % | 25,9 % |

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA sobre un modelo de 7B, la inferencia requiere cargar el base Qwen2.5-Coder-7B-Instruct. Sin cuantizar, el base en FP16 ronda los 14-15 GB de VRAM, mas una cantidad pequena para el adaptador.
- GPU recomendadas: NVIDIA L40S (usadas en el entrenamiento), A100 40/80 GB, H100; para inferencia en consumer, RTX 4090 24 GB o RTX 3080 12 GB con cuantizacion.
- Combinacion de adaptador: el adaptador PEFT puede fusionarse (`merge_and_unload`) sobre el base para obtener un modelo estandar de 7B y luego cuantizarse a GGUF/AWQ/GPTQ.
- Opciones de despliegue: Transformers con PEFT (mostrado en la model card), vLLM y TGI tras fusionar el adaptador; llama.cpp u Ollama tras convertir el modelo fusionado a GGUF. La model card no documenta despliegue directo con vLLM/llama.cpp sobre el adaptador sin fusion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: 8 GPU NVIDIA L40S, TRL 0.28.0 y Accelerate 1.12.0, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Vericoding (Acc@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-VerusCoding-SFT12h-LoRA (este) | 7B base + adaptador LoRA r=128 | 1.024 tokens en entrenamiento | 18,2 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7B | No indicado en la ficha | 2,2 % | Apache 2.0 | Hugging Face |
| Variante GRPO del mismo articulo | 7B + LoRA + RL | 1.024 tokens en entrenamiento | 24,1 % | No disponible en la informacion | No disponible en Hugging Face segun la informacion |
| SFT1 (6 h SFT) | 7B + LoRA | 1.024 tokens en entrenamiento | 16,9 % | Apache 2.0 | No disponible en Hugging Face segun la informacion |

## Limitaciones y advertencias

- La aceptacion por el verificador garantiza que el codigo cumple la especificacion suministrada, no que la especificacion refleje lo que el usuario pretendia. Una postcondicion debil puede satisfacerse trivialmente (por ejemplo, devolviendo una constante).
- No se debe verificar la respuesta tal cual: el modelo puede haber modificado la especificacion. Hay que extraer solo la implementacion del bloque `verus` e insertarla en el archivo de especificacion original, ejecutando Verus con `--no-cheating`.
- Evaluado unicamente en funciones individuales; el rendimiento en modulos, traits o proyectos Rust con estado compartido no esta documentado.
- Solo se declara ingles como idioma; el comportamiento en otros idiomas no ha sido evaluado.
- La variante GRPO del mismo articulo obtiene mejor rendimiento (24,1 % frente a 18,2 %); si la precision es prioritaria, este adaptador no es la mejor opcion dentro del proyecto.
- Cada configuracion se entreno una sola vez, sin repetibilidad publicada, lo que limita la confianza estadistica en las cifras.
- Al ser un adaptador LoRA, requiere el modelo base Qwen2.5-Coder-7B-Instruct; no es un modelo autonomo.
- Licencia Apache 2.0 heredada del base; no se indican restricciones adicionales para uso comercial, pero conviene revisar los terminos del base Qwen2.5-Coder.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT12h-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de codigo del proyecto: https://github.com/R-Peleg/verus_coding
- Verus: https://github.com/verus-lang/verus
- Articulo citado: Peleg, Reuven y Katz, Guy. *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code*, 2026 (sin URL directa en la informacion proporcionada).
