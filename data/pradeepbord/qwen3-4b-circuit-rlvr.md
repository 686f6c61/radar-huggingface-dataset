# pradeepbord/qwen3-4b-circuit-rlvr

## Resumen

Qwen3-4B Circuit RLVR es un adaptador LoRA desarrollado por el usuario pradeepbord sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito es ensenar al modelo a construir circuitos ReLU pequenos que calculen de forma exacta una funcion booleana o aritmetica objetivo, una tarea de sintesis de circuitos neuronales que el modelo base no resuelve de forma fiable. El adaptador se presento a la competicion White Circle Halo, en la pista ft-hf con la pista asociada de Modal.

El modelo no es un LLM de proposito general nuevo, sino un ajuste fino especializado mediante RLVR (reinforcement learning with verifiable rewards) sobre un transformer denso de 4B parametros. El repositorio contiene unicamente los pesos del adaptador (0,3 GB), no los pesos completos, por lo que requiere cargar el modelo base por separado.

Su relevancia es acotada pero clara: demuestra que un ajuste LoRA de bajo coste sobre un modelo de 4B puede pasar de un pass@1 de 0,000 a 0,676 en una tarea de sintesis de circuitos con evaluacion exacta sobre el dominio completo de entradas, lo que lo convierte en una referencia util para quienes trabajan en verificacion formal, neurosimbolismo o RL con recompensas verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4B (modelo base); el adaptador LoRA es un subconjunto adicional (r=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_length usado en entrenamiento); contexto nativo del base segun Qwen3-4B-Instruct-2507 |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors o cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros. El ajuste es un LoRA con r=64 y alpha=128 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento consistio en 4 epocas con batch 2 y acumulacion de gradiente 8, learning rate 1e-4 con scheduler coseno, max_length de 16.384 tokens y se ejecuto en una sola GPU B200. La perdida final de entrenamiento fue de 0,057.

El dataset pradeepbord/circuit-rlvr-halo contiene 2.160 filas correspondientes a 135 tareas con 16 permutaciones de unidades ocultas de redes de referencia verificadas. Cada objetivo se filtro a traves del grader exacto antes de incorporarse al dataset. La receta de entrenamiento esta en competition/configs/qwen3-4b-circuit.yaml dentro del fork de la competicion. La evaluacion se realizo con circuit_rlvr.halo_eval, con calificacion exacta sobre el dominio completo de entradas: una respuesta solo se considera correcta si la red produce la salida dentro de tolerancia en todas las entradas.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3-4B-Instruct-2507.
- Sintesis de circuitos ReLU pequenos que computan funciones booleanas o aritmeticas objetivo de forma exacta.
- Generacion de respuestas estructuradas y parseables como redes neuronales (formato interpretable por el grader).
- Razonamiento paso a paso orientado a la construccion manual de redes.
- Soporte de plantilla de chat (chat template) con mensajes de sistema y usuario.
- Capacidad multilingue limitada: el adaptador esta entrenado y etiquetado solo para ingles.
- No se documenta soporte especifico de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Sintesis de circuitos booleanos verificables: dado un objetivo logico, el adaptador genera una red ReLU pequena cuya correccion puede comprobarse exhaustivamente sobre el dominio de entradas, util en entornos de investigacion en neurosimbolismo.
- Generacion de candidatos en pipelines de verificacion formal: el modelo produce redes que despues se validan con un grader exacto, integrandose como generador de propuestas en bucles de sintesis.
- Investigacion en RLVR: sirve como referencia reproducible de como un LoRA sobre 4B mejora pass@1 de 0,000 a 0,676 en una tarea con recompensa verificable.
- Docencia y experimentacion en redes neuronales interpretables: permite generar ejemplos de circuitos ReLU para funciones booleanas y analizar su estructura.
- Benchmarking de adaptadores especializados: util para comparar recetas LoRA y estrategias de RLVR frente a otros adaptadores sobre el mismo base.
- Prototipado de sintesis de funciones aritmeticas simples: adecuado para sumas y funciones booleanas de baja complejidad, con limitaciones conocidas en operaciones de mas bits.

## Benchmarks y rendimiento

Evaluacion sobre un split reservado de 34 tareas funcionalmente disjuntas del entrenamiento (ninguna tarea de evaluacion es una reetiquetacion de una de entrenamiento), decodificacion greedy, semilla 0.

| Modelo | pass@1 | valid response | mean case accuracy |
|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 | 0,000 | 0,235 | 0,034 |
| Este adaptador | 0,676 | 0,882 | 0,700 |

`valid` indica que la respuesta contenia una red parseable. Cada tarea se califica sobre su dominio completo de entradas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bfloat16 para el modelo base de 4B, mas el pequeno overhead del adaptador LoRA.
- En cuantizacion de 8 bits cabe en GPUs de 8 GB; en 4 bits, en GPUs de 6 GB o superiores (estimacion segun el tamano del base, no publicada por el autor).
- GPU recomendadas: B200 (usada en entrenamiento), A100, H100 para produccion; RTX 4090, RTX 3090 y RTX 4080 para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o mas en cuantizacion.
- Opciones de despliegue: transformers con PEFT (receta oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Circuit RLVR (este) | 4B + LoRA | 16.384 (entrenamiento) | Adaptador especializado en sintesis de circuitos via RLVR | apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | segun base | LLM generalista, sin especializacion en circuitos | apache-2.0 | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3-4B | 4B + LoRA | variable | Ajustes de dominio sin evaluacion exacta publicada | variable | Hugging Face |

No se dispone de comparativas publicadas frente a otros adaptadores especializados en sintesis de circuitos en la informacion proporcionada.

## Limitaciones y advertencias

- Falla en suma de 4 bits, multiplicacion de 3 bits, la mayoria de tamanos de `mod` por encima de 5 bits, ordenacion de 3-4 elementos y las dos tareas de maquina de estados (`door`, `battery`).
- La mayoria de esos fallos no son de formato: el modelo produce una red parseable pero incorrecta, lo que puede dar falsa sensacion de correccion si no se valida con un grader exacto.
- Entrenado y etiquetado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar Qwen/Qwen3-4B-Instruct-2507 por separado.
- Riesgo de alucinacion en tareas fuera del dominio de entrenamiento; la evaluacion se limita a 34 tareas reservadas.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Licencia apache-2.0 heredada del base, permisiva para uso comercial, pero sin garantias del autor sobre el rendimiento en produccion.
- No se documentan sesgos especificos; al heredar el base, pueden persistir los sesgos de Qwen3-4B-Instruct-2507.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pradeepbord/qwen3-4b-circuit-rlvr
- Dataset de entrenamiento: https://huggingface.co/datasets/pradeepbord/circuit-rlvr-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la competicion White Circle Halo: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
