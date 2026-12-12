# Tonic/halo-kernel-w-sft-band-early

## Resumen

`halo-kernel-w-sft-band-early` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario Tonic en Hugging Face. El adaptador se ha entrenado para la competicion White Circle Halo Competition (pista `ft-hf`, fecha de corte el 10 de diciembre de 2026) y su proposito declarado es actuar como "kernel-writer", es decir, generar kernels o codigo de bajo nivel dentro del marco de dicha competicion. El autor lo describe como un SFT con rango 64, tasa de aprendizaje 1e-4, una epoca y base en bf16, sobre 1955 filas verificadas del fichero `sft.jsonl` del dataset `Tonic/halo-kernel-traj-v2`.

El modelo base, Qwen3-4B-Instruct-2507, es un transformer denso de aproximadamente 4 mil millones de parametros desarrollado por Alibaba Qwen, con soporte de contexto largo y capacidades de instruccion. El adaptador hereda por tanto la arquitectura y las capacidades del base, y anade un ajuste especifico orientado a la generacion de kernels. La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las del propio modelo base.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de competicion, con cero descargas y cero likes en el momento de la consulta, y sin resultados de evaluacion publicados todavia (la model card indica que el entrenamiento y la evaluacion estan en curso). Es util para quienes sigan la competicion o quieran reproducir el pipeline de SFT con LoRA sobre Qwen3-4B para tareas de generacion de codigo de bajo nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) + adaptador LoRA |
| Parametros totales | ~4 mil millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estandar de la familia Qwen3) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con aproximadamente 4 mil millones de parametros y modo instruct. El ajuste es un LoRA SFT con rango 64, tasa de aprendizaje 1e-4, una epoca y base en bf16, segun la model card. El entrenamiento se realizo sobre 1955 filas verificadas del fichero `sft.jsonl` del dataset `Tonic/halo-kernel-traj-v2`, y se ejecuto en una RTX 4090 en Daytona segun la informacion del autor.

No se detalla la composicion del dataset mas alla de que son trayectorias verificadas orientadas a la escritura de kernels, ni se especifica si hubo RLHF, DPO u otras fases posteriores al SFT. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio ajuste LoRA. El nombre del adaptador incluye "band-early", lo que sugiere una variante temprana o de banda dentro de una familia de experimentos, pero no se aporta detalle tecnico sobre ese aspecto.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-4B-Instruct-2507.
- Generacion de codigo orientada especificamente a la escritura de kernels, segun el proposito declarado del adaptador.
- Capacidad de seguir instrucciones (modelo base de tipo instruct).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el adaptador; depende de las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de kernels en competiciones de programacion: el adaptador se ha entrenado sobre trayectorias verificadas de escritura de kernels, por lo que encaja en entornos de evaluacion automatizada donde se puntua la correccion y el rendimiento del codigo generado.
- Reproduccion de pipelines de SFT con LoRA: sirve como referencia practica para quien quiera replicar un ajuste r=64, lr 1e-4, una epoca, sobre Qwen3-4B con un dataset de trayectorias verificadas.
- Generacion de codigo de bajo nivel en entornos de investigacion: util para experimentar con la generacion de codigo cercano a hardware sobre un modelo de 4B que cabe en una sola GPU consumer.
- Prototipado rapido de asistentes de codigo especializados: al ser un adaptador pequeno sobre un base instruct, permite iterar sobre variantes de ajuste sin reentrenar el modelo completo.
- Evaluacion comparativa de adaptadores: util para medir el efecto de un SFT especifico frente al base en tareas de generacion de kernels.
- Docencia y experimentacion con PEFT: ejemplo real de adaptador LoRA publicado con metadatos de entrenamiento (rango, lr, epocas, dataset) que facilita su estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento y la evaluacion estan en curso y que los resultados se actualizarian automaticamente desde `Tonic/halo-demo-v1`, pero en el momento de la consulta no hay cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de ~4 mil millones de parametros; en bf16 requiere aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache. El adaptador LoRA anade una cantidad pequena de memoria adicional.
- GPU recomendadas: RTX 4090 (usada por el autor para el entrenamiento), A100, H100 para despliegues con mayor throughput.
- Cabe en GPU consumer: si, el base de 4B en cuantizacion de 4 bits ocupa del orden de 2-3 GB, por lo que es viable en GPUs consumer con 8 GB o mas.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga junto al base con la libreria `peft` y `transformers`; para serving se puede usar vLLM o TGI fusionando el adaptador con el base, o llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft-band-early (este) | ~4B (base) + LoRA | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en la informacion | benchmarks publicados por el autor del base, no incluidos aqui | apache-2.0 | Hugging Face |
| Otros adaptadores LoRA de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia solido es el modelo base, del que este adaptador hereda arquitectura y licencia.

## Limitaciones y advertencias

- Es un artefacto de competicion con cero descargas y cero likes; no hay evidencia de uso en produccion ni validacion externa.
- No hay benchmarks publicados; el rendimiento real frente al base es desconocido.
- El ajuste se ha realizado sobre un dataset pequeno (1955 filas) y una sola epoca, lo que limita la generalizacion fuera del dominio de kernels de la competicion.
- Riesgo de alucinacion y de sobreajuste al formato de las trayectorias de entrenamiento; puede degradar capacidades generales del base fuera del dominio objetivo.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue del adaptador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 y de los datos de entrenamiento (`Tonic/halo-kernel-traj-v2`).
- La model card esta incompleta (resultados en curso) y el repositorio tiene un tamano de 0.0 GB en el momento de la consulta, lo que puede indicar que los pesos no estan completamente subidos o que el adaptador es de muy pocos parametros.
- No se documentan sesgos conocidos; al heredar del base, arrastra los sesgos de este.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-band-early
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de la competicion (referenciado en la model card): https://huggingface.co/Tonic/halo-demo-v1
- No se han encontrado en la busqueda web enlaces relevantes al modelo; los resultados devueltos corresponden a entidades no relacionadas (Tonic App, agua tonica).
