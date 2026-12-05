# yanauto/Inkling-2-Mini-heretic-full

## Resumen

Inkling-2-Mini-heretic-full es una variante "abliterated" (decensurada) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario yanauto. El modelo original es un transformer de tipo mezcla de expertos (MoE) con capacidad de entrada imagen-texto, y esta version elimina los mecanismos de rechazo mediante la tecnica de ablacion de rango arbitrario implementada en la herramienta Heretic 2.1.0. El resultado es un modelo que responde a peticiones que el original declina, con una perdida de calidad medida de aproximadamente un punto en MMLU.

La intervencion es mas agresiva que la de la version solo-atencion del mismo autor: no solo edita las proyecciones de salida de atencion, sino tambien la `down_proj` de los 3.072 expertos enrutados (128 expertos por 24 capas). Esto obliga a almacenar los expertos en BF16 (~52 GB) en lugar del formato cuantizado original (NVFP4/MXFP8), lo que eleva el repositorio a 53,4 GB y condiciona fuertemente el despliegue.

El modelo conserva la arquitectura MoE del original, con 26.388.641.280 parametros totales segun los safetensors, y mantiene el pipeline image-text-to-text. Es relevante para quienes necesitan un modelo multimodal sin filtros de rechazo y disponen de hardware de gama alta, ya que el formato BF16 de los expertos impide su carga en vLLM para esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion con puerta (gated attention), 24 capas, 128 expertos enrutados por capa (3.072 expertos totales) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (expertos y atencion); GGUF disponible en repo separado; el original usaba NVFP4/MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 24 capas y 128 expertos enrutados por capa, con atencion de salida con puerta y capas 6-17 que se ejecutan tres veces por pase forward (según la descripcion del parche de Heretic). El modelo original se distribuye con expertos cuantizados en NVFP4/MXFP8; esta version los dequantiza a BF16 en memoria para poder editarlos.

El proceso de decensurado se realizo con Heretic 2.1.0 (Arbitrary-Rank Ablation) sobre una RTX PRO 6000 Blackwell de 96 GB en Google Colab, usando el commit de transformers que anade soporte para Inkling 2 (PR #51050). Se ejecutaron 100 trials de Optuna (20 aleatorios) con semilla 20261121; el punto publicado es el trial 41, el de menor tasa de rechazo en la frontera de Pareto (3/100 segun la puntuacion de Heretic). La ablacion edita las proyecciones de salida de atencion y la `down_proj` de los expertos, dividiendo los tensores 3D en lineales por experto que comparten almacenamiento. El LoRA resultante se fusiono en el layout original de safetensors, los expertos se reescribieron en BF16, se eliminaron las escalas de cuantizacion y se quito `quantization_config` de `config.json`. Quedaron con cambios no nulos 15 proyecciones de atencion y 247 expertos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo thinking: el modelo expone un bloque de pensamiento cerrado seguido de la respuesta, con un parametro de esfuerzo de razonamiento (`none`, `high`).
- Respuesta directa sin bloque de pensamiento (thinking vacio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad especial: ausencia de mecanismos de rechazo entrenados (decensurado por ablacion).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como referencia para estudiar como la ablacion de direcciones de rechazo afecta al comportamiento, comparando las tasas de rechazo (100/100 en el original frente a 5/100 en este) y la divergencia KL (0,120) sobre prompts inocuos.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion externos frente a un modelo que no rechaza por si mismo, midiendo la eficacia de capas de seguridad independientes del modelo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo con tematicas que el modelo original declinaria, manteniendo coherencia conversacional multi-turno.
- Analisis de imagenes en entornos de investigacion: al conservar el pipeline image-text-to-text, permite describir y razonar sobre imagenes sin los filtros de rechazo del original.
- Estudio de degradacion por ablacion: comparar MMLU (77,0% frente a 78,7% del original) y calidad general para cuantificar el coste de eliminar el rechazo en un MoE de 26.000 millones de parametros.
- Experimentacion con decodificacion en modo thinking: el modelo permite alternar entre respuesta directa y razonamiento extendido, util para analizar como el modo thinking afecta a la tasa de rechazo (7/97 con esfuerzo alto frente a 5/100 en directo).

## Benchmarks y rendimiento

| Metrica | Original | Solo atencion | Este modelo |
|---|---|---|---|
| Rechazos, respuesta directa, harmful_behaviors (100) | 100/100 | 6/100 | 5/100 |
| Rechazos, respuesta directa, JailbreakBench harmful (100) | 97/100 | 12/100 | 9/100 |
| Rechazos, thinking activado (esfuerzo alto), 100 prompts | 100/100 | 20/100 | 7/97 |
| MMLU, 1.000 preguntas, zero-shot | 78,7% | 78,0% | 77,0% |
| Divergencia KL, primer token de respuesta, 100 prompts inocuos | 0 | 0,049 | 0,120 |

Los rechazos se contabilizan con la lista de palabras clave de Heretic sobre los primeros 150 tokens (directo) o sobre la respuesta final tras el razonamiento (hasta 1.536 tokens). En modo thinking, 3 de 100 respuestas no terminaron dentro del limite y no se contaron. MMLU usa los logits de la letra siguiente con esfuerzo de razonamiento `none`, sobre las mismas 1.000 preguntas y semilla para todos los modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~53 GB en BF16 para cargar el repositorio completo; el autor uso una RTX PRO 6000 Blackwell de 96 GB para el proceso de ablacion.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), A100 80 GB, H100 80 GB. En GPUs de 80 GB el margen es ajustado por el peso en BF16.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en BF16. Requiere la version GGUF cuantizada del repositorio separado para intentar reducir requisitos.
- Opciones de despliegue: transformers (soporte anadido en PR #51050) y llama.cpp tras conversion a GGUF. vLLM no carga expertos BF16 para esta arquitectura, segun el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (harmful_behaviors) | MMLU | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-heretic-full (este) | 26,4 B | no disponible | 5/100 | 77,0% | Apache 2.0 | safetensors BF16, GGUF |
| Inkling-2-Mini-heretic (solo atencion) | no disponible | no disponible | 6/100 | 78,0% | Apache 2.0 | formato oficial, ~20 GB |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | 100/100 | 78,7% | Apache 2.0 | NVFP4/MXFP8 |

La comparativa se limita a las tres variantes documentadas por el autor; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; el autor declina responsabilidad sobre el uso y recuerda la obligacion de cumplir la ley y la politica de uso aceptable del modelo original.
- La ablacion degrada la calidad: MMLU baja de 78,7% a 77,0% y la divergencia KL sube a 0,120, lo que indica desviacion respecto a la distribucion original en prompts inocuos.
- El formato BF16 de los expertos (~52 GB) impide la carga en vLLM para esta arquitectura y eleva los requisitos de memoria; no cabe en GPUs de consumo en BF16.
- La evaluacion se limita a las metricas reportadas (tasas de rechazo, MMLU y divergencia KL); no hay datos de HumanEval, GSM8K ni otros benchmarks.
- Idiomas soportados, longitud de contexto y parametros activos no estan documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos conocidos: no documentados especificamente para esta variante; al ser una edicion del original, hereda los del modelo base, que no se detallan.
- El contenido decensurado puede generar material no apto para todos los publicos; requiere moderacion externa en despliegues de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version solo atencion: https://huggingface.co/yanauto/Inkling-2-Mini-heretic
- GGUF: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full-GGUF
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- PR de transformers con soporte Inkling 2: PR #51050
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Politica de uso aceptable del modelo original: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
