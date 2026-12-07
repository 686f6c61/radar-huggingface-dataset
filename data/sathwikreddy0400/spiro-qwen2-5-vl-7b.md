# sathwikreddy0400/SPIRO-Qwen2.5-VL-7B

## Resumen

SPIRO-Qwen2.5-VL-7B es un adaptador LoRA sobre el modelo vision-lenguaje Qwen2.5-VL-7B-Instruct, desarrollado por sathwikreddy0400. Su objetivo es reducir las alucinaciones en la generacion de descripciones detalladas de imagenes mediante aprendizaje por refuerzo (GRPO) guiado por sondas (probes) internas del propio modelo base congelado. La innovacion principal es que la recompensa del RL no depende de un modelo juez externo, un detector de objetos ni anotaciones de verdad terreno durante el entrenamiento: se calcula a partir de tres cabezas MLP ligeras entrenadas sobre los estados ocultos de la capa 21 del modelo base.

El adaptador modifica unicamente las proyecciones query, key, value y output del modelo de lenguaje (rango 16, alpha 32); el codificador visual permanece intacto. El repositorio incluye tambien el checkpoint de recompensa (`reward_probe.pt`) con las sondas de claim, objeto y alucinacion, lo que permite reproducir el pipeline de evaluacion.

Es relevante porque propone una via de mitigacion de alucinaciones en modelos vision-lenguaje sin depender de supervisores externos costosos, y porque el adaptador es ligero (repo de 0,1 GB) y se aplica sobre un modelo base ampliamente utilizado con licencia Apache 2.0. El modelo esta pensado exclusivamente para descripcion de imagenes en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL-7B-Instruct) con adaptador LoRA sobre proyecciones q, k, v y o del modelo de lenguaje |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es de rango 16 y alpha 32 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y `reward_probe.pt` (checkpoint de sondas en PyTorch) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-VL-7B-Instruct, un transformer vision-lenguaje. El adaptador SPIRO aplica LoRA de rango 16 y alpha 32 exclusivamente sobre las proyecciones query, key, value y output del modelo de lenguaje; el codificador visual no se modifica. El entrenamiento se realiza con GRPO (TRL 0.29, 300 pasos), con 4 imagenes por paso y 8 captions muestreados por imagen (temperatura 1.0, top-p 0.95), un presupuesto de 200 tokens por completion, learning rate 2e-5 y coeficiente KL de 0.04. Cada ejecucion ve 1.200 imagenes sin etiquetar de COCO train2014; semilla 42.

La innovacion tecnica reside en la funcion de recompensa. Cada caption se divide en tramos de cinco tokens y se representa por la media de sus estados ocultos en la capa 21 del modelo base congelado. Sobre esa representacion se entrenan offline tres cabezas MLP con 8.000 captions muestreados del modelo base para 1.000 imagenes de COCO train2014: una sonda de claim (si el tramo nombra por primera vez una categoria de objeto COCO), una sonda de objeto (si ese objeto esta ausente de la imagen, con etiquetas de anotaciones COCO) y una sonda de alucinacion (si un juez GPT-5.1 marco el tramo como alucinado). La recompensa combina estas sondas con los hiperparametros tau = 0.35, theta = 0.3, lambda = 0.1 y tau_r = 0.35, y cada caption se compara solo con los demas captions muestreados para la misma imagen, todos recortados a la misma longitud.

## Capacidades

- Descripcion detallada de imagenes en ingles con menor tasa de alucinacion que el modelo base.
- Generacion de texto e image-text-to-text (pipeline declarado: image-text-to-text).
- Razonamiento visual heredado del modelo base Qwen2.5-VL-7B-Instruct.
- Soporte de tool calling y function calling: heredado del modelo base (no validado especificamente en el adaptador).
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base (no validadas en el adaptador).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: reduccion de alucinaciones en descripciones mediante RL con sondas internas; incluye checkpoint de recompensa reutilizable.

## Casos de uso

- Descripcion automatica de imagenes en catalogo de productos: el adaptador genera descripciones detalladas en ingles con menor probabilidad de inventar objetos ausentes, adecuado para fichas de e-commerce donde la precision factual es critica.
- Accesibilidad (texto alternativo para imagenes): generacion de descripciones largas para lectores de pantalla, donde la reduccion de alucinaciones evita describir elementos que no estan en la imagen.
- Anotacion asistida de datasets: uso del adaptador para pregenerar captions que luego se revisan, reduciendo el coste de correccion manual gracias a la menor tasa de objetos fantasma.
- Moderacion y verificacion de contenido visual: descripcion de imagenes para pipelines de revision donde afirmar objetos inexistentes genera falsos positivos.
- Investigacion en mitigacion de alucinaciones: el repositorio incluye `reward_probe.pt` y el codigo de recompensa, lo que permite reproducir y extender el metodo SPIRO sobre otros modelos vision-lenguaje.
- Generacion de informes visuales en ingles: descripcion detallada de capturas, graficos o fotografias para documentacion tecnica, con menor riesgo de afirmaciones no sustentadas.
- Evaluacion comparativa de modelos VLM: uso como referencia de un VLM afinado con RL para medir el impacto de la recompensa basada en sondas frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper ("Mitigating Hallucinations in Vision-Language Models using Probes as Rewards") para la evaluacion y sus limitaciones, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 7B parametros; en bfloat16 requiere aproximadamente 14-16 GB de VRAM solo para pesos, mas memoria para activaciones y procesamiento de imagenes. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB puede requerir cuantizacion del modelo base (no documentada en la model card).
- Opciones de despliegue: transformers (probado con `transformers==5.5.0` y `peft==0.18.1`), con `AutoModelForImageTextToText` y `PeftModel`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-Qwen2.5-VL-7B | 7B base + LoRA r16 | no disponible | Mitigacion de alucinaciones via RL con sondas | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | VLM generalista instruido | Apache 2.0 | Hugging Face |
| Otros adaptadores anti-alucinacion sobre Qwen2.5-VL | no disponible | no disponible | RLHF/DPO con jueces externos | variable | no disponible |

La comparativa con alternativas especificas de mitigacion de alucinaciones no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas de imagenes, pero no las elimina.
- Entrenado y evaluado exclusivamente en ingles y para descripcion de imagenes; su comportamiento en otras tareas o idiomas no esta validado.
- Las sondas de recompensa se entrenaron sobre categorias de objetos COCO y con un juez GPT-5.1; pueden no generalizar a dominios visuales fuera de COCO.
- El prompt de entrenamiento y evaluacion es fijo ("Describe this image in detail.") y las imagenes se limitan a 1.003.520 pixeles (`max_pixels`); otros prompts o resoluciones pueden degradar el comportamiento.
- Riesgo de sesgos heredados del modelo base Qwen2.5-VL-7B-Instruct y de los datos COCO.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado del modelo base, se aplican tambien las condiciones de este.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion independiente.
- La cita del paper incluye campos "TODO" (autor, arXiv), por lo que la publicacion formal no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-Qwen2.5-VL-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Codigo del metodo SPIRO: https://github.com/vishnusathwikreddy/SPIRO
