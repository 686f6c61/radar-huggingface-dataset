# Tonic/halo-kernel-w-sft

## Resumen

halo-kernel-w-sft es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario Tonic para la White Circle Halo Competition, una competición de generación de kernels (track `ft-hf` con fecha de corte el 10 de diciembre de 2026). El adaptador se entrena sobre un conjunto de datos propio de trayectorias multi-turno verificado (train.jsonl, 12.463 trayectorias) generado de forma procedimental, sin datos de terceros.

El modelo hereda del base Qwen3-4B-Instruct-2507 la arquitectura transformer densa, el contexto largo y las capacidades de generación de texto, razonamiento y código. El adaptador se distribuye en formato safetensors mediante la librería PEFT, con un tamaño de repositorio de 1,5 GB, y está pensado para evaluarse con el pipeline de la competición (`competition.eval_kernel_api`).

Es relevante ahora por su carácter especializado: no es un modelo generalista, sino un ajuste orientado a la escritura de kernels y a tareas de razonamiento multi-paso en un entorno de competición. Su licencia Apache-2.0 permite uso, evaluación y benchmarking libres, aunque los pesos base de Qwen mantienen sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); los pesos base se rigen por los terminos de Qwen |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El ajuste es un SFT completo sobre el conjunto de datos Tonic/halo-kernel-mt-data, compuesto por 12.463 trayectorias multi-turno verificadas y generadas de forma procedimental para la competicion. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales mas alla del SFT supervisado.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del ajuste (rango LoRA, alpha, learning rate, epocas). El adaptador se produjo con el script `competition/modal_w_sft.py` del repositorio `Josephrp/halo-1` (rama `submission`), con commit `f4bbd0941675782c46b47e3c366a2e1fcae0ed13`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del base Qwen3-4B-Instruct-2507.
- Generacion y ajuste de kernels (kernel SFT), orientado a tareas de la Halo Competition.
- Razonamiento multi-turno: el adaptador se entrena especificamente sobre trayectorias conversacionales de varios turnos.
- Capacidades de codigo y matematicas propias del base Qwen3, aunque no se documentan metricas especificas.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente: no documentadas explicitamente; el formato multi-turno sugiere uso en pipelines de varios pasos.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion en la White Circle Halo Competition: el adaptador esta disenado para ejecutarse con `competition.eval_kernel_api` y compararse en el track `ft-hf` frente a otros ajustes del mismo base.
- Generacion de kernels especializados: se puede usar para producir y refinar codigo de kernels en tareas de computo, aprovechando el SFT sobre trayectorias verificadas.
- Investigacion en ajuste LoRA: sirve como referencia reproducible de un SFT multi-turno sobre Qwen3-4B, con dataset y script de produccion documentados.
- Prototipado de asistentes de codigo de bajo coste: al ser un adaptador de 1,5 GB sobre un base de 4B, permite desplegar un asistente especializado en GPUs de gama media.
- Benchmarking de tecnicas de SFT: util para comparar el efecto del ajuste sobre el base en tareas de razonamiento y generacion de codigo.
- Experimentacion academica: el formato PEFT facilita aplicar y retirar el adaptador para estudiar diferencias de comportamiento respecto al base sin recargar pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; como referencia, un base denso de 4B en FP16 requiere aproximadamente 8-9 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB, mas el overhead del adaptador LoRA.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, cabria en RTX 3090, RTX 4090, A10, L4 o superiores.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) con cuantizacion, aunque no esta confirmado por el autor.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), vLLM, TGI o llama.cpp si se fusionan y convierten los pesos; no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| halo-kernel-w-sft | 4B (base) + LoRA | No disponible | Apache-2.0 (adaptador) | SFT especializado en kernels para competicion |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Terminos Qwen | Modelo base generalista |
| Otros ajustes del track `ft-hf` | No disponible | No disponible | No disponible | No se dispone de datos publicos de los competidores |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3-4B, puede heredar sesgos del base.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el ajuste sobre datos procedimentales no elimina este riesgo.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los pesos base Qwen3-4B-Instruct-2507 mantienen sus propios terminos, que deben respetarse en uso comercial.
- Caveat de produccion: el adaptador esta pensado para la competicion y su evaluacion; no hay evidencia de validacion fuera de ese entorno.
- Datos de entrenamiento generados de forma procedimental: pueden no cubrir la distribucion de tareas reales fuera de la competicion.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta, lo que limita la validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio del proyecto: `Josephrp/halo-1` (rama `submission`), script `competition/modal_w_sft.py`
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web.
